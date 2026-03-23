import streamlit as st
import pymysql
import pandas as pd
from config import DB_CONFIG



ROLES = [
    "Batsman", "Bowler", "All-rounder",
    "WK-Batsman", "Batting All-rounder", "Bowling All-rounder",
]
BATTING_STYLES = ["Right-hand bat", "Left-hand bat"]
BOWLING_STYLES = [
    "Right-arm fast", "Right-arm medium", "Right-arm medium-fast",
    "Right-arm off-break", "Right-arm leg-break",
    "Left-arm fast", "Left-arm medium", "Left-arm medium-fast",
    "Left-arm orthodox", "Left-arm chinaman",
    "None / Not a bowler",
]



# PUBLIC ENTRY POINT  (called from app.py)


def _get_conn():
    return pymysql.connect(**DB_CONFIG)


def _run_select(sql: str, params=None) -> pd.DataFrame:
    """Run SELECT — always returns DataFrame with correct named columns."""
    conn = None
    try:
        conn = _get_conn()
        with conn.cursor() as cur:
            cur.execute(sql, params or ())
            rows      = cur.fetchall()
            col_names = [d[0] for d in cur.description] if cur.description else []
        return pd.DataFrame(rows, columns=col_names) if rows else pd.DataFrame(columns=col_names)
    except Exception as e:
        st.error(f"❌ Database error: {e}")
        return pd.DataFrame()
    finally:
        if conn:
            conn.close()



def _run_write(sql: str, params=None) -> tuple[bool, str]:
    conn = None
    try:
        conn = _get_conn()
        with conn.cursor() as cur:
            cur.execute(sql, params or ())
        conn.commit()
        return True, ""
    except pymysql.err.IntegrityError as e:
        return False, f"Integrity error: {e}"
    except Exception as e:
        return False, str(e)
    finally:
        if conn:
            conn.close()


def _player_exists(player_id: int) -> bool:
    df = _run_select("SELECT player_id FROM players WHERE player_id = %s", (player_id,))
    return not df.empty


def _safe_index(options: list, current_value) -> int:
    try:
        val = str(current_value).strip() if current_value else ""
        return options.index(val) if val in options else 0
    except (ValueError, AttributeError):
        return 0


def _get_distinct(column: str) -> list:
    """Get distinct non-null values from a players column — safe version."""
    df = _run_select(
        f"SELECT DISTINCT `{column}` FROM players "
        f"WHERE `{column}` IS NOT NULL AND `{column}` != '' "
        f"ORDER BY `{column}`"
    )
    # Guard: check column actually came back
    if df.empty or column not in df.columns:
        return []
    return df[column].dropna().tolist()



# PUBLIC ENTRY POINT  ← called from app.py


def render_crud_page():
    st.markdown("### 📝 Create, Read, Update, Delete Player Records")
    st.markdown("---")

    OPERATIONS = {
        "📋 Read (View Players)"    : "read",
        "+ Create (Add Player)"     : "create",
        "🔧 Update (Edit Player)"   : "update",
        "🗑️ Delete (Remove Player)" : "delete",
    }

    operation = OPERATIONS[
        st.selectbox("Choose an operation:", list(OPERATIONS.keys()))
    ]
    st.markdown("---")

    if   operation == "read":   _render_read()
    elif operation == "create": _render_create()
    elif operation == "update": _render_update()
    elif operation == "delete": _render_delete()




# READ

def _render_read():
    st.markdown("#### 📋 View & Search Players")

    col1, col2, col3, col4 = st.columns([3, 2, 2, 1])

    with col1:
        search_name = st.text_input("🔍 Search by name", placeholder="e.g. Kohli, Smith…")

    with col2:
        country_list = _get_distinct("country")
        sel_country  = st.selectbox("🌍 Country", ["All Countries"] + country_list)

    with col3:
        role_list = _get_distinct("player_role")
        sel_role  = st.selectbox("🎯 Role", ["All Roles"] + role_list)

    with col4:
        
        limit = st.selectbox("Rows", [25, 50, 100, 200, 500])

    where  = ["1=1"]
    params = []

    if search_name.strip():
        where.append("player_name LIKE %s")
        params.append(f"%{search_name.strip()}%")
    if sel_country != "All Countries":
        where.append("country = %s")
        params.append(sel_country)
    if sel_role != "All Roles":
        where.append("player_role = %s")
        params.append(sel_role)

    df = _run_select(
        f"""
        SELECT player_id, player_name, country, player_role, batting_style, bowling_style
        FROM players
        WHERE {' AND '.join(where)}
        ORDER BY player_id
        LIMIT {limit}
        """,
        params,
    )
 
    if df.empty:
        st.warning("⚠️ No players found.")
    else:
        st.success(f"✅ Showing **{len(df)}** player(s)")
        st.dataframe(df, use_container_width=True, height=420)
        st.download_button(
            "📥 Download CSV",
            df.to_csv(index=False),
            file_name="players.csv",
            mime="text/csv",
        )



# CREATE


def _render_create():
    st.markdown("#### ➕ Add New Player")

    col1, col2 = st.columns(2)

    with col1:
        new_id      = st.number_input("Player ID *",  min_value=1, value=1, step=1)
        new_name    = st.text_input("Name *",         placeholder="e.g. Virat Kohli")
        new_country = st.text_input("Country *",      placeholder="e.g. India")
        new_role    = st.selectbox("Role *",          ROLES)

    with col2:
        new_batting = st.selectbox("Batting Style",   BATTING_STYLES)
        new_bowling = st.selectbox("Bowling Style",   BOWLING_STYLES)

    col_btn, _ = st.columns([1, 4])
    with col_btn:
        add_btn = st.button("➕ Add Player", type="primary", use_container_width=True)

    if not add_btn:
        return

    errors = []
    if not new_name.strip():
        errors.append("Name is required.")
    if not new_country.strip():
        errors.append("Country is required.")
    if _player_exists(new_id):
        errors.append(f"Player ID {new_id} already exists.")

    if errors:
        for e in errors:
            st.error(f"❌ {e}")
        return

    ok, msg = _run_write(
        """
        INSERT INTO players
            (player_id, player_name, country, player_role, batting_style, bowling_style)
        VALUES (%s, %s, %s, %s, %s, %s)
        """,
        (new_id, new_name.strip(), new_country.strip(),
         new_role, new_batting, new_bowling),
    )

    if ok:
        st.success(f"✅ **{new_name.strip()}** (ID: {new_id}) added!")
        st.balloons()
    else:
        st.error(f"❌ {msg}")



# UPDATE


def _render_update():
    st.markdown("#### 🔧 Update Player Information")
    st.markdown("**Step 1: Find the player**")

    sc1, sc2 = st.columns([2, 3])
    with sc1:
        search_id = st.number_input("Player ID", min_value=1, value=1, step=1)
    with sc2:
        search_nm = st.text_input("Or search by name", placeholder="type name…")

    if search_nm.strip():
        found = _run_select(
            "SELECT * FROM players WHERE player_name LIKE %s ORDER BY player_id LIMIT 20",
            (f"%{search_nm.strip()}%",),
        )
    else:
        found = _run_select(
            "SELECT * FROM players WHERE player_id = %s", (search_id,)
        )

    if found.empty:
        st.warning("⚠️ No player found. Try a different ID or name.")
        return

    if len(found) > 1:
        name_map = {
            f"{r['player_id']} — {r.get('player_name', '')} ({r.get('country', '')})"
            : r["player_id"]
            for _, r in found.iterrows()
        }
        edit_id = name_map[st.selectbox("Select player:", list(name_map.keys()))]
        row     = found[found["player_id"] == edit_id].iloc[0]
    else:
        row     = found.iloc[0]
        edit_id = row["player_id"]

    st.markdown(f"**Step 2: Edit — {row.get('player_name', '')} (ID: {edit_id})**")

    ec1, ec2 = st.columns(2)

    with ec1:
        upd_name    = st.text_input("Name",    value=str(row.get("player_name",    "") or ""))
        upd_country = st.text_input("Country", value=str(row.get("country", "") or ""))
        upd_role    = st.selectbox(
            "Role", ROLES,
            index=_safe_index(ROLES, row.get("player_role", "")),
        )

    with ec2:
        upd_batting = st.selectbox(
            "Batting Style", BATTING_STYLES,
            index=_safe_index(BATTING_STYLES, row.get("batting_style", "")),
        )
        upd_bowling = st.selectbox(
            "Bowling Style", BOWLING_STYLES,
            index=_safe_index(BOWLING_STYLES, row.get("bowling_style", "")),
        )

    if not st.button("💾 Save Changes", type="primary"):
        return

    if not upd_name.strip():
        st.error("❌ Name cannot be empty.")
        return

    ok, msg = _run_write(
        """
        UPDATE players
        SET player_name   = %s,
            country       = %s,
            player_role   = %s,
            batting_style = %s,
            bowling_style = %s
        WHERE player_id = %s
        """,
        (upd_name.strip(), upd_country.strip(),
         upd_role, upd_batting, upd_bowling, edit_id),
    )

    if ok:
        st.success(f"✅ **{upd_name.strip()}** updated successfully!")
    else:
        st.error(f"❌ {msg}")



# DELETE


def _render_delete():
    st.markdown("#### 🗑️ Delete Player Record")
    st.warning("⚠️ **Warning:** Deleting a player is permanent and cannot be undone.")

    dc1, dc2 = st.columns([2, 3])
    with dc1:
        del_id = st.number_input("Player ID", min_value=1, value=1, step=1)
    with dc2:
        del_search = st.text_input("Or search by name", placeholder="type to find player…")

    if del_search.strip():
        preview = _run_select(
            "SELECT * FROM players WHERE player_name LIKE %s ORDER BY player_id LIMIT 10",
            (f"%{del_search.strip()}%",),
        )
        if preview.empty:
            st.info("ℹ️ No players matched.")
            return
        st.dataframe(preview, use_container_width=True)
        name_map = {
            f"{r['player_id']} — {r.get('player_name', '')}" : r["player_id"]
            for _, r in preview.iterrows()
        }
        del_id = name_map[st.selectbox("Select player to delete:", list(name_map.keys()))]
    else:
        preview = _run_select(
            "SELECT * FROM players WHERE player_id = %s", (del_id,)
        )
        if preview.empty:
            st.info("ℹ️ Enter a Player ID or name to find a player.")
            return
        st.markdown("**Player to be deleted:**")
        st.dataframe(preview, use_container_width=True)

    player_name = str(preview.iloc[0].get("player_name", str(del_id)))
    confirm     = st.text_input(f"Type  **{player_name}**  to confirm deletion:")

    if not st.button("🗑️ Delete Player", type="primary"):
        return

    if confirm.strip() != player_name:
        st.error("❌ Name does not match. Deletion cancelled.")
        return

    ok, msg = _run_write(
        "DELETE FROM players WHERE player_id = %s", (del_id,)
    )
    if ok:
        st.success(f"✅ **{player_name}** (ID: {del_id}) deleted.")
    else:
        st.error(f"❌ {msg}")



import streamlit as st
from api_handler import CricketAPI

def display_match_stats(all_matches):
    """Display statistics about current matches"""
    total_matches = len(all_matches)
    live_matches = sum(1 for m in all_matches if m.get('matchInfo', {}).get('state') == 'In Progress')
    completed_matches = sum(1 for m in all_matches if m.get('matchInfo', {}).get('state') == 'Complete')
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="stats-box">
            <div class="stats-number">{total_matches}</div>
            <div class="stats-label">Total Matches</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="stats-box">
            <div class="stats-number">{live_matches}</div>
            <div class="stats-label">🔴 Live Now</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="stats-box">
            <div class="stats-number">{completed_matches}</div>
            <div class="stats-label">✅ Completed</div>
        </div>
        """, unsafe_allow_html=True)


def get_status_badge(state):
    """Get status badge HTML based on match state"""
    if state == 'In Progress':
        return '<span class="status-badge status-live">🔴 LIVE</span>'
    elif state == 'Complete':
        return '<span class="status-badge status-complete">✅ COMPLETED</span>'
    else:
        return f'<span class="status-badge status-live">⚪ {state}</span>'


def get_status_emoji(state):
    """Get status emoji based on match state"""
    if state == 'In Progress':
        return '🔴'
    elif state == 'Complete':
        return '✅'
    else:
        return '⚪'


def display_match_card(match_data):
    """Display a single match card with all details"""
    match_info = match_data.get('matchInfo', {})
    match_score = match_data.get('matchScore', {})
    
    with st.container():
        
        # Match title
        team1 = match_info.get('team1', {}).get('teamName', 'Team 1')
        team2 = match_info.get('team2', {}).get('teamName', 'Team 2')
        st.markdown(f'<div class="match-title">🏏 {team1} vs {team2}</div>', unsafe_allow_html=True)
        
        # Match information
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div class="match-info">
                📺 <b>Series:</b> {match_info.get('seriesName', 'Unknown')}<br>
                🏆 <b>Match:</b> {match_info.get('matchDesc', 'Unknown')}<br>
                🎯 <b>Format:</b> {match_info.get('matchFormat', 'Unknown')}<br>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="match-info">
                🏟️ <b>Venue:</b> {match_info.get('venueInfo', {}).get('ground', 'Unknown')}<br>
                📍 <b>City:</b> {match_info.get('venueInfo', {}).get('city', 'Unknown')}<br>
                ✅ <b>Status:</b> {match_info.get('status', 'Unknown')}<br>
            </div>
            """, unsafe_allow_html=True)
        
        # State badge
        state = match_info.get('state', '')
        st.markdown(get_status_badge(state), unsafe_allow_html=True)
        
        # Current Score
        st.markdown('<div class="score-section">', unsafe_allow_html=True)
        st.markdown('<div class="score-title">📊 Current Score</div>', unsafe_allow_html=True)
        
        score_col1, score_col2 = st.columns(2)
        
        # Team 1 Score
        team1_score = match_score.get('team1Score', {})
        if team1_score:
            inngs1 = team1_score.get('inngs1', {})
            if inngs1:
                with score_col1:
                    st.markdown(f"""
                    <div class="score-detail">
                        TeamName: <b>{team1}</b><br>
                        Innings 1: {inngs1.get('runs', 0)}<br>
                        Wickets: {inngs1.get('wickets', 0)}<br>
                        Overs: {inngs1.get('overs', 0)} overs
                    </div>
                     """, unsafe_allow_html=True)
        
        # Team 2 Score
        team2_score = match_score.get('team2Score', {})
        if team2_score:
            inngs1 = team2_score.get('inngs1', {})
            if inngs1:
                with score_col2:
                    st.markdown(f"""
                    <div class="score-detail">
                        TeamName: <b>{team2}</b><br>
                        Innings 1: {inngs1.get('runs', 0)}<br>
                        Wickets: {inngs1.get('wickets', 0)}<br>
                        Overs: {inngs1.get('overs', 0)} overs
                    </div>
                    """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('<br>', unsafe_allow_html=True)


def display_all_matches(all_matches):
    """Display all matches in a grid"""
    st.markdown("### 🔴 All Live Matches")
    
    if not all_matches:
        st.info("No live matches available at the moment.")
        return
    
    # Display matches in grid format
    for i in range(0, len(all_matches), 2):
        cols = st.columns(2)
        
        for j, col in enumerate(cols):
            if i + j < len(all_matches):
                match = all_matches[i + j]
                match_info = match.get('matchInfo', {})
                match_score = match.get('matchScore', {})
                
                with col:
                    with st.container():
                        team1 = match_info.get('team1', {}).get('teamName', 'Team 1')
                        team2 = match_info.get('team2', {}).get('teamName', 'Team 2')
                        state = match_info.get('state', '')
                        
                        status_emoji = get_status_emoji(state)
                        
                        st.markdown(f"**{status_emoji} {team1} vs {team2}**")
                        st.caption(f"{match_info.get('matchDesc', '')} - {match_info.get('seriesName', '')}")
                        
                        # Show scores if available
                        team1_score = match_score.get('team1Score', {}).get('inngs1', {})
                        team2_score = match_score.get('team2Score', {}).get('inngs1', {})
                        
                        if team1_score:
                            st.text(f"{team1}: {team1_score.get('runs', 0)}/{team1_score.get('wickets', 0)}")
                        if team2_score:
                            st.text(f"{team2}: {team2_score.get('runs', 0)}/{team2_score.get('wickets', 0)}")
                        
                        st.markdown("---")


def display_scorecard(data):
    scorecard = data.get("scorecard", [])

    if not scorecard:
        st.warning("No scorecard data available")
        return

   
    #  create tabs (Innings 1 & 2)
   
    tab_names = []
    for innings in scorecard:
        team = innings.get("batteamname", "")
        tab_names.append(team)

    tabs = st.tabs(tab_names)


    # Loop through each innings
  
    for idx, innings in enumerate(scorecard):
        with tabs[idx]:

            team = innings.get("batteamname", "")
            st.subheader(f"🏏 {team} Innings")

          
            # Summary
            
            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Score", f'{innings["score"]}/{innings["wickets"]}')
            col2.metric("Overs", innings["overs"])
            col3.metric("Run Rate", innings["runrate"])
            col4.metric("Extras", innings["extras"]["total"])

            #  Find top scorer
           
            batsmen = innings.get("batsman", [])
            top_scorer = max(batsmen, key=lambda x: x["runs"]) if batsmen else None

            

        
            # Batting table
          
            st.markdown("### 🏏 Batting")

            batting_data = []
            for p in batsmen:
                name = p["name"]

                # ⭐ Highlight top scorer
                if top_scorer and p["id"] == top_scorer["id"]:
                    name = f"⭐ {name}"

                batting_data.append({
                    "Batsman": name,
                    "Runs": p["runs"],
                    "Balls": p["balls"],
                    "4s": p["fours"],
                    "6s": p["sixes"],
                    "SR": p["strkrate"],
                    "Status": p["outdec"] if p["outdec"] else "Not Out"
                })

            st.dataframe(batting_data, use_container_width=True)

           
            # Bowling table
            
            st.markdown("### 🎯 Bowling")

            bowling_data = []

            for b in innings.get("bowler",[]):
                bowling_data.append({
                    "Bowler": b["name"],
                    "Overs": b["overs"],
                    "Runs":b["runs"],
                    "Wickets":b["wickets"],
                    "Economy":b["economy"]
                })

            st.dataframe(bowling_data,use_container_width = True)

def render_live_page(api: CricketAPI):
    """Main render function for live matches page"""
    st.markdown('<div class="main-header">🏏 Cricbuzz Live Match Dashboard</div>', unsafe_allow_html=True)
    
    # Fetch live matches
    with st.spinner("Fetching live matches from API..."):
        try:
            data = api.fetch_live_matches()
            all_matches, match_options = api.parse_matches(data)
        except Exception as e:
            st.error(f"Error: {str(e)}")
            st.stop()
    
    # Display match statistics
    if all_matches:
        display_match_stats(all_matches)
        st.markdown("---")
    
    st.markdown("### 🔴 Select a Match for Details")
    
    if all_matches:
        selected_match_label = st.selectbox(
            "Choose a match:",
            match_options,
            label_visibility="collapsed"
        )
        
        # Find and display selected match
        selected_index = match_options.index(selected_match_label)
        selected_match = all_matches[selected_index]
        
        st.markdown("---")
        display_match_card(selected_match)

        match_id = selected_match.get("matchInfo",{}).get("matchId")

        if "show_scorecard" not in st.session_state:
         st.session_state.show_scorecard = False

        if st.button("📊 Detailed Scorecard"):
          st.session_state.show_scorecard = not st.session_state.show_scorecard

        if st.session_state.show_scorecard:
         with st.spinner("Loading scorecard..."):
            scorecard_data = api.fetch_scorecard(match_id)
            display_scorecard(scorecard_data)


    else:
        st.info("No live matches available at the moment.")



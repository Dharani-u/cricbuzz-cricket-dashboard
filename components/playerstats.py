# components/PlayerStats.py
"""Player statistics page component"""

import streamlit as st


def display_batting_stats_table(batting_data):
    """Display batting statistics in table format"""
    if not batting_data:
        st.info("No batting statistics available.")
        return
    
    headers = batting_data.get('headers', [])
    values = batting_data.get('values', [])
    
    if not headers or not values:
        st.info("No batting statistics available.")
        return
    
    # Create a table data structure
    import pandas as pd
    
    # Build the data dictionary
    table_data = {}
    for row in values:
        row_values = row.get('values', [])
        if row_values:
            stat_name = row_values[0]  # First column is the stat name
            table_data[stat_name] = row_values[1:]  # Rest are the values
    
    # Create DataFrame with headers (excluding first header which is "ROWHEADER")
    df = pd.DataFrame(table_data, index=headers[1:]).T
    
    # Display the table
    st.markdown("### 📊 Career Batting Statistics")
    st.dataframe(df, use_container_width=True)
    
    # Display series spinner if available
    series_spinner = batting_data.get('seriesSpinner', [])
    if series_spinner and len(series_spinner) > 1:
        st.markdown("---")
        st.markdown("### 🏆 Available Series")
        for series in series_spinner:
            series_name = series.get('seriesName', 'Unknown')
            st.markdown(f"• {series_name}")


def display_bowling_stats_table(bowling_data):
    """Display bowling statistics in table format"""
    if not bowling_data:
        st.info("No bowling statistics available.")
        return
    
    headers = bowling_data.get('headers', [])
    values = bowling_data.get('values', [])
    
    if not headers or not values:
        st.info("No bowling statistics available.")
        return
    
    # Create a table data structure
    import pandas as pd
    
    # Build the data dictionary
    table_data = {}
    for row in values:
        row_values = row.get('values', [])
        if row_values:
            stat_name = row_values[0]  # First column is the stat name
            table_data[stat_name] = row_values[1:]  # Rest are the values
    
    # Create DataFrame with headers (excluding first header which is "ROWHEADER")
    df = pd.DataFrame(table_data, index=headers[1:]).T
    
    # Display the table
    st.markdown("### 🎳 Career Bowling Statistics")
    st.dataframe(df, use_container_width=True)
    
    # Display series spinner if available
    series_spinner = bowling_data.get('seriesSpinner', [])
    if series_spinner and len(series_spinner) > 1:
        st.markdown("---")
        st.markdown("### 🏆 Available Series")
        for series in series_spinner:
            series_name = series.get('seriesName', 'Unknown')
            st.markdown(f"• {series_name}")


def display_player_profile(player_info, player_id, api):
    """Display comprehensive player profile"""
    st.markdown("---")
    st.markdown(f'<div class="main-header">📊 {player_info.get("name", "Unknown Player")} - Player Profile</div>', unsafe_allow_html=True)
    
    # Player name and nickname
    col = st.columns([1, 2])
    with col[0]:
        st.markdown(f"### {player_info.get('name', 'N/A')}")
        st.markdown(f"**Nickname:** {player_info.get('nickName', 'N/A')}")
    
    # Tabs for different sections
    tab1, tab2, tab3 = st.tabs(["📋 Profile", "⚡ Batting Stats", "🎳 Bowling Stats"])
    
    with tab1:
        display_profile_tab(player_info)
    
    with tab2:
        # Fetch and display batting statistics
        try:
            batting_data = api.get_player_batting_stats(player_id)
            display_batting_stats_table(batting_data)
        except Exception as e:
            st.error(f"Error fetching batting statistics: {str(e)}")
    
    with tab3:
        # Fetch and display bowling statistics
        try:
            bowling_data = api.get_player_bowling_stats(player_id)
            display_bowling_stats_table(bowling_data)
        except Exception as e:
            st.error(f"Error fetching bowling statistics: {str(e)}")


def display_profile_tab(player_info):
    """Display player profile tab content"""
    st.markdown("---")
    st.markdown('<div class="section-header">🏏 Personal Information</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("#### 🏏 Cricket Details")
        st.markdown(f"**Role:** {player_info.get('role', 'N/A')}")
        st.markdown(f"**Batting:** {player_info.get('bat', 'N/A')}")
        st.markdown(f"**Bowling:** {player_info.get('bowl', 'N/A')}")
        st.markdown(f"**International Team:** {player_info.get('intlTeam', 'N/A')}")
    
    with col2:
        st.markdown("#### 👤 Personal Details")
        st.markdown(f"**Date of Birth:** {player_info.get('DoB', 'N/A')}")
        st.markdown(f"**Birth Place:** {player_info.get('birthPlace', 'N/A')}")
        st.markdown(f"**Height:** {player_info.get('height', 'N/A')}")
    
    with col3:
        st.markdown("#### 🏆 Teams Played For")
        teams = player_info.get('teams', 'N/A')
        if teams and teams != 'N/A':
            team_list_items = [t.strip() for t in teams.split(',')]
            for team in team_list_items:
                st.markdown(f"• {team}")
        else:
            st.markdown("N/A")


def display_team_selector(teams_data, api):
    """Display team and player selector, return selected player info and player_id"""
    team_list = []
    if isinstance(teams_data, dict) and 'list' in teams_data:
        team_list = [team for team in teams_data['list'] if 'teamName' in team]
    
    if not team_list:
        st.warning("No teams found in the response.")
        return None, None
    
    # Team selection
    col1, col2 = st.columns([2, 1])
    
    with col1:
        team_names = [team.get('teamName', 'Unknown') for team in team_list if team.get('teamId')]
        default_index = team_names.index("India") if "India" in team_names else 0
        selected_team_name = st.selectbox("Select Team", team_names, index=default_index)
        
        selected_team = next((team for team in team_list if team.get('teamName') == selected_team_name), None)
        team_id = selected_team.get('teamId') if selected_team else None
    
    if not team_id:
        return None, None
    
    # Fetch and display players
    players_data = api.get_players_by_team(team_id)
    
    if not players_data or 'player' not in players_data:
        st.warning("Could not fetch players for this team.")
        return None, None
    
    players = [p for p in players_data['player'] if p.get('id')]
    
    if not players:
        st.warning("No players found for this team.")
        return None, None
    
    # Player selection
    player_names = [p.get('name', 'Unknown') for p in players]
    selected_player_name = st.selectbox("Select Player", player_names)
    
    selected_player = next((p for p in players if p.get('name') == selected_player_name), None)
    player_id = selected_player.get('id') if selected_player else None
    
    if not player_id:
        return None, None
    
    # Fetch player info
    player_info = api.get_player_info(player_id)
    
    if not player_info:
        st.warning("Could not fetch player information.")
        return None, None
    
    return player_info, player_id


def render_player_stats_page(api):
    """Main render function for player statistics page"""
    st.markdown('<div class="main-header">🏏 Cricket Player Statistics</div>', unsafe_allow_html=True)
    
    # Fetch teams
    teams_data = api.get_teams()
    
    if teams_data:
        player_info, player_id = display_team_selector(teams_data, api)
        
        if player_info and player_id:
            display_player_profile(player_info, player_id, api)
    else:
        st.error("Could not fetch teams. Please check your API key and configuration.")
# app.py
"""Main application entry point for Cricket Dashboard"""

import streamlit as st
from api_handler import CricketAPI
from styles import get_custom_css
from config import PAGE_CONFIG, NAVIGATION_PAGES

# Import page components
from components.livepage import render_live_page
from components.playerstats import render_player_stats_page
from components.sqlanalytics import render_sql_analytics_page
from components.adminpanel import render_crud_page

# Page configuration
st.set_page_config(**PAGE_CONFIG)

# Apply custom CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)

# Initialize API handler
api: CricketAPI = CricketAPI()


def display_sidebar():
    """Display sidebar navigation"""
    with st.sidebar:
        st.markdown('<div class="sidebar-title">🏏 Cricket Dashboard</div>', unsafe_allow_html=True)
        
        page = st.selectbox("Choose a page:", NAVIGATION_PAGES)
        
        st.markdown("---")
        st.markdown("### 📋 Features:")
        st.markdown("- 🔴 Real-time match data")
        st.markdown("- 📊 Detailed scorecards")
        st.markdown("- 🏆 Series information")
        st.markdown("- 🎯 Multiple match formats")
        st.markdown("- 👥 Player statistics")
        
        st.markdown("---")
        
        return page


# Display sidebar and get page selection
page = display_sidebar()

# Route to appropriate page
if page == "Live Scores":
    render_live_page(api)

elif page == "Player Stats":
    render_player_stats_page(api)

elif page == "SQL Analytics":
    render_sql_analytics_page()  # Reusing live page for grid view

elif page == "CRUD Operations":
  render_crud_page() 
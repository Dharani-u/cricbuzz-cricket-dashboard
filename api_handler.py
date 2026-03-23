import requests
import streamlit as st
from config import RAPIDAPI_CONFIG


class CricketAPI:
    """Centralized Cricket API handler with caching support"""
    
    def __init__(self):
        self.config = RAPIDAPI_CONFIG
        self.headers = {
            "x-rapidapi-key": self.config['key'],
            "x-rapidapi-host": self.config['host']
        }
    
    def _make_request(self, endpoint):
        """Generic method to make API requests with error handling"""
        url = f"{self.config['base_url']}/{endpoint}"
        
        try:
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"API Error: {str(e)}")
    
    # ===== LIVE MATCHES METHODS =====
    def fetch_live_matches(self):
        """Fetch live matches from Cricbuzz API"""
        return self._make_request("matches/v1/live")
    
    def fetch_match_details(self, match_id):
        """Fetch detailed information for a specific match"""
        return self._make_request(f"mcenter/v1/{match_id}")

    def fetch_scorecard(self, match_id):
        """Fetch detailed scorecard information for a specific match"""
        return self._make_request(f"mcenter/v1/{match_id}/hscard")
    
    def parse_matches(self, api_response):
        """Parse API response and extract match data"""
        all_matches = []
        match_options = []
        
        type_matches = api_response.get('typeMatches', [])
        
        for type_match in type_matches:
            series_matches = type_match.get('seriesMatches', [])
            
            for series_match in series_matches:
                if 'seriesAdWrapper' in series_match:
                    series_wrapper = series_match['seriesAdWrapper']
                    matches = series_wrapper.get('matches', [])
                    
                    for match in matches:
                        match_info = match.get('matchInfo', {})
                        team1 = match_info.get('team1', {}).get('teamName', 'Team 1')
                        team2 = match_info.get('team2', {}).get('teamName', 'Team 2')
                        match_desc = match_info.get('matchDesc', '')
                        state = match_info.get('state', '')
                        
                        match_label = f"{team1} vs {team2} - {match_desc} ({state})"
                        match_options.append(match_label)
                        all_matches.append(match)
        
        return all_matches, match_options
    
    # ===== TEAMS AND PLAYERS METHODS (with caching) =====
    
    @st.cache_data(ttl=3600)
    def get_player_batting_stats(_self, player_id):
        """Fetch batting statistics for a specific player (cached for 1 hour)"""
        return _self._make_request(f"stats/v1/player/{player_id}/batting")
    
    @st.cache_data(ttl=3600)
    def get_player_bowling_stats(_self, player_id):
        """Fetch bowling statistics for a specific player (cached for 1 hour)"""
        return _self._make_request(f"stats/v1/player/{player_id}/bowling")

    
    # ===== TEAMS AND PLAYERS METHODS (with caching) =====
    @st.cache_data(ttl=3600)
    def get_teams(_self):
        """Fetch all teams from API (cached for 1 hour)"""
        return _self._make_request("teams/v1/international")
    
    @st.cache_data(ttl=3600)
    def get_players_by_team(_self, team_id):
        """Fetch players for a specific team (cached for 1 hour)"""
        return _self._make_request(f"teams/v1/{team_id}/players")
    
    @st.cache_data(ttl=3600)
    def get_player_info(_self, player_id):
        """Fetch detailed information for a specific player (cached for 1 hour)"""
        return _self._make_request(f"stats/v1/player/{player_id}")


















        
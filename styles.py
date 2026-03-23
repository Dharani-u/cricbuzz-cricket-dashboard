# styles.py
"""Centralized CSS styling for the Cricket Dashboard"""

def get_custom_css():
    """Return comprehensive custom CSS for the entire dashboard"""
    return """
    <style>
        /* Main Headers */
        .main-header {
            font-size: 2.5rem;
            font-weight: bold;
            color: #2c3e50;
            margin-bottom: 2rem;
        }
        
        .section-header {
            font-size: 1.25rem;
            font-weight: bold;
            color: #34495e;
            margin-top: 1.25rem;
            margin-bottom: 0.625rem;
        }
        
        .sidebar-header {
            font-size: 1.125rem;
            font-weight: bold;
            color: #e74c3c;
        }
        
        .sidebar-title {
            font-size: 1.3rem;
            font-weight: bold;
            color: #2c3e50;
            margin-bottom: 1rem;
        }
        
        /* Match Cards */
        .match-card {
            background-color: #f8f9fa;
            padding: 1.5rem;
            border-radius: 10px;
            border-left: 5px solid #ff6b35;
            margin-bottom: 1rem;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        
        .match-title {
            font-size: 1.5rem;
            font-weight: bold;
            color: #2c3e50;
            margin-bottom: 1rem;
        }
        
        .match-info {
            font-size: 0.95rem;
            color: #555;
            line-height: 1.8;
        }
        
        /* Score Sections */
        .score-section {
            background-color: #e8f5e9;
            padding: 1rem;
            border-radius: 8px;
            margin-top: 1rem;
        }
        
        .score-title {
            font-size: 1.2rem;
            font-weight: bold;
            color: #2e7d32;
            margin-bottom: 0.5rem;
        }
        
        .score-detail {
            font-size: 1.1rem;
            color: #1b5e20;
        }
        
        /* Status Badges */
        .status-badge {
            display: inline-block;
            padding: 0.3rem 0.8rem;
            border-radius: 15px;
            font-size: 0.85rem;
            font-weight: bold;
            margin-top: 0.5rem;
        }
        
        .status-live {
            background-color: #ff6b6b;
            color: white;
        }
        
        .status-complete {
            background-color: #51cf66;
            color: white;
        }
        
        /* Statistics Boxes */
        .stats-box {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1rem;
            border-radius: 10px;
            text-align: center;
            margin-bottom: 1rem;
        }
        
        .stats-number {
            font-size: 2rem;
            font-weight: bold;
        }
        
        .stats-label {
            font-size: 0.9rem;
            opacity: 0.9;
        }
        
        /* Info Labels */
        .info-label {
            font-weight: bold;
            color: #7f8c8d;
        }
        
        .info-value {
            color: #2c3e50;
        }
    </style>
    """
"""
Cricket SQL Analytics Questions
This module contains all predefined SQL queries for the cricket analytics dashboard.
"""

from typing import Dict



# Define all 25 questions with their SQL queries
QUESTIONS: Dict[int, Dict[str, str]] = {
    1: {
        "question": "Find all players who represent India",
        "query": """SELECT 
    p.player_name,
    p.player_role,
    p.batting_style,
    p.bowling_style
FROM players p
JOIN teams t 
ON p.team_id = t.team_id
WHERE t.country_name = 'India';"""
    },
    2: {
        "question": "Show all cricket matches played in the last few days",
        "query": """SELECT 
    m.match_desc,
    t1.team_name AS team1,
    t2.team_name AS team2,
    v.ground,
    v.city,
    m.startdate
FROM matches m
JOIN teams t1 ON m.team1id = t1.team_id
JOIN teams t2 ON m.team2id = t2.team_id
JOIN venue v ON m.venue_id = v.venue_id
WHERE m.startdate >= DATE_SUB(CURDATE(), INTERVAL 7 DAY)
ORDER BY m.startdate DESC;"""
    },
    3: {
        "question": "Top 10 highest run scorers in ODI cricket",
        "query": """SELECT 
    p.player_name,
    SUM(sb.runs) AS total_runs,
    AVG(sb.runs) AS batting_average,
    SUM(CASE WHEN sb.runs >= 100 THEN 1 ELSE 0 END) AS centuries
FROM scorecard_batting sb
JOIN players p ON sb.player_id = p.player_id
JOIN matches m ON sb.match_id = m.match_id
WHERE m.match_format = 'ODI'
GROUP BY p.player_id
ORDER BY total_runs DESC
LIMIT 10;  """  }, # correct one
    4: {
        "question": "Display all cricket venues with capacity > 25,000",
        "query": """SELECT 
    ground,
    city,
    country,
    capacity
FROM venue
WHERE capacity > 25000
ORDER BY capacity DESC
LIMIT 10;"""
    },
  
    5: {
        "question": "Show team name and total number of wins",
        "query": """SELECT 
    t.team_name,
    COUNT(m.match_id) AS total_wins
FROM matches m
JOIN teams t ON m.winning_team_id = t.team_id
GROUP BY t.team_id
ORDER BY total_wins DESC;"""
    },
    6: {
        "question": "the role and count of players for each role",
        "query": """
SELECT 
    player_role,
    COUNT(*) AS total_players
FROM players
GROUP BY player_role;
"""
    },
    7: {
        "question": " highest individual batting score achieved in each cricket format ",
        "query": """SELECT 
    m.match_format,
    MAX(sb.runs) AS highest_score
FROM scorecard_batting sb
JOIN matches m ON sb.match_id = m.match_id
GROUP BY m.match_format;"""
    },
    8: {"question":"Show all cricket series that started in the year 2024.",
         "query": """
SELECT 
    s.series_name,
    s.category,
    s.start_date,
    COUNT(m.match_id) AS total_matches
FROM series s
LEFT JOIN matches m 
ON s.series_id = m.series_id
WHERE YEAR(s.start_date) = 2024
GROUP BY s.series_id;
"""},
   9: {"question":"All-rounders with 1000+ runs AND 50+ wickets",
         "query": """
        SELECT 
    p.player_name,
    SUM(sb.runs) AS total_runs,
    SUM(sbo.wickets) AS total_wickets
FROM players p
JOIN scorecard_batting sb ON p.player_id = sb.player_id
JOIN scorecard_bowling sbo ON p.player_id = sbo.player_id
GROUP BY p.player_id
HAVING total_runs > 1000 AND total_wickets > 50;
"""},
   10: {"question":"Get details of last 20 completed matches",
         "query": """
SELECT 
    m.match_desc,
    t1.team_name AS team1,
    t2.team_name AS team2,
    wt.team_name AS winner,
    m.victory_margin,
    m.victory_type,
    v.ground
FROM matches m
JOIN teams t1 ON m.team1id = t1.team_id
JOIN teams t2 ON m.team2id = t2.team_id
LEFT JOIN teams wt ON m.winning_team_id = wt.team_id
JOIN venue v ON m.venue_id = v.venue_id
WHERE m.match_state = 'Complete'
ORDER BY m.startdate DESC
LIMIT 20;
"""},
   11: {"question":"Player performance across different cricket formats",
         "query": """
SELECT 
    p.player_name,
    SUM(CASE WHEN m.match_format='Test' THEN sb.runs ELSE 0 END) AS test_runs,
    SUM(CASE WHEN m.match_format='ODI' THEN sb.runs ELSE 0 END) AS odi_runs,
    SUM(CASE WHEN m.match_format='T20I' THEN sb.runs ELSE 0 END) AS t20_runs,
    AVG(sb.runs) AS overall_avg
FROM scorecard_batting sb
JOIN players p ON sb.player_id=p.player_id
JOIN matches m ON sb.match_id=m.match_id
GROUP BY p.player_id
HAVING COUNT(DISTINCT m.match_format)>=2;
"""},
   12: {"question":"Analyze home vs away performance",
         "query": """
SELECT 
    t.team_name,
    SUM(CASE WHEN v.country = t.country_name THEN 1 ELSE 0 END) AS home_wins,
    SUM(CASE WHEN v.country <> t.country_name THEN 1 ELSE 0 END) AS away_wins
FROM matches m
JOIN teams t ON m.winning_team_id = t.team_id
JOIN venue v ON m.venue_id = v.venue_id
WHERE m.winning_team_id IS NOT NULL
GROUP BY t.team_id, t.team_name
ORDER BY home_wins DESC;
"""}, 
    13: {"question":"Batting partnerships with 100+ combined runs",
         "query": """
SELECT 
    p1.player_name AS batsman1,
    p2.player_name AS batsman2,
    pr.runs,
    pr.innings_no
FROM partnerships pr
JOIN players p1 ON pr.bat1_id = p1.player_id
JOIN players p2 ON pr.bat2_id = p2.player_id
WHERE pr.runs >= 100
ORDER BY pr.runs DESC;
"""},
    14: {"question":"Bowling performance at different venues",
         "query": """
SELECT 
    p.player_name,
    v.ground,
    COUNT(DISTINCT sb.match_id) AS matches_played,
    SUM(sb.wickets) AS total_wickets,
    ROUND(SUM(sb.runs_conceded) / SUM(sb.overs),2) AS avg_economy
FROM scorecard_bowling sb
JOIN players p ON sb.player_id = p.player_id
JOIN matches m ON sb.match_id = m.match_id
JOIN venue v ON m.venue_id = v.venue_id
WHERE sb.overs >= 4
GROUP BY 
    p.player_id,
    p.player_name,
    v.venue_id,
    v.ground
HAVING COUNT(DISTINCT sb.match_id) >= 3
ORDER BY avg_economy ASC;
"""},
    15: {"question":"Players performing well in close matches",
         "query": """
 SELECT 
    p.player_name,
    COUNT(DISTINCT m.match_id) AS close_matches_played,
    ROUND(AVG(sb.runs),2) AS avg_runs_in_close_matches,
    SUM(CASE WHEN sb.team_id = m.winning_team_id THEN 1 ELSE 0 END) AS matches_team_won
FROM matches m
JOIN scorecard_batting sb ON m.match_id = sb.match_id
JOIN players p ON sb.player_id = p.player_id
WHERE (m.victory_type = 'runs' AND m.victory_margin < 50) OR
      (m.victory_type = 'wickets' AND m.victory_margin < 5)
GROUP BY p.player_id, p.player_name
ORDER BY avg_runs_in_close_matches DESC;
"""},
    16: {"question":"Track batting performance changes over years (since 2020)",
         "query": """
         SELECT 
    p.player_name,
    YEAR(m.startdate) AS year,
    COUNT(m.match_id) AS matches,
    AVG(sb.runs) AS avg_runs,
    AVG(sb.strike_rate) AS avg_strike_rate
FROM scorecard_batting sb
JOIN players p ON sb.player_id=p.player_id
JOIN matches m ON sb.match_id=m.match_id
WHERE m.startdate >= '2020-01-01'
GROUP BY p.player_id, year
HAVING matches >= 5;
"""}, 
    17: {"question":"Does winning the toss give an advantage?",
         "query": """
SELECT 
    toss_decision,
    COUNT(*) AS total_matches,
    SUM(CASE WHEN toss_winner_id = winning_team_id THEN 1 ELSE 0 END) AS toss_winner_wins,
    ROUND(100 * SUM(CASE WHEN toss_winner_id = winning_team_id THEN 1 ELSE 0 END)/COUNT(*),2) AS win_percentage
FROM matches
GROUP BY toss_decision;
"""},
    18: {"question":"Most economical bowlers in ODI & T20I",
         "query": """
SELECT 
    b.player_id,
    COUNT(DISTINCT b.match_id) AS matches_played,
    SUM(b.overs) AS total_overs,
    SUM(b.runs_conceded) AS total_runs_conceded,
    SUM(b.wickets) AS total_wickets,
    ROUND(SUM(b.runs_conceded) / SUM(b.overs), 2) AS economy_rate
FROM scorecard_bowling b
JOIN matches m ON b.match_id = m.match_id
WHERE m.match_format IN ('ODI', 'T20')
GROUP BY b.player_id
HAVING COUNT(DISTINCT b.match_id) >= 10 AND (SUM(b.overs) / COUNT(DISTINCT b.match_id)) >= 2
ORDER BY economy_rate ASC;
"""},
    19: {"question":"Most consistent batsmen — lowest std deviation (since 2022)",
         "query": """
SELECT 
    p.player_id,
    p.player_name,
    COUNT(*) AS innings_played,
    ROUND(AVG(sb.runs),2) AS avg_runs,
    ROUND(STDDEV(sb.runs),2) AS run_stddev
FROM scorecard_batting sb
JOIN players p ON sb.player_id = p.player_id
JOIN matches m ON sb.match_id = m.match_id
WHERE m.startdate >= '2022-01-01'
AND sb.balls >= 10
GROUP BY p.player_id, p.player_name
HAVING COUNT(*) >= 5
ORDER BY run_stddev ASC;
"""},
    20: {"question":"Format-wise matches and batting averages (min 20 matches)",
         "query": """
SELECT 
    p.player_name,

    COUNT(DISTINCT CASE WHEN m.matchtype = 'TEST' THEN sb.match_id END) AS test_matches,
    COUNT(DISTINCT CASE WHEN m.matchtype = 'ODI' THEN sb.match_id END) AS odi_matches,
    COUNT(DISTINCT CASE WHEN m.matchtype = 'T20' THEN sb.match_id END) AS t20_matches,

    ROUND(SUM(CASE WHEN m.matchtype = 'TEST' THEN sb.runs END) /
          NULLIF(SUM(CASE WHEN m.matchtype = 'TEST' THEN sb.is_out END),0),2) AS test_avg,

    ROUND(SUM(CASE WHEN m.matchtype = 'ODI' THEN sb.runs END) /
          NULLIF(SUM(CASE WHEN m.matchtype= 'ODI' THEN sb.is_out END),0),2) AS odi_avg,

    ROUND(SUM(CASE WHEN m.matchtype = 'T20' THEN sb.runs END) /
          NULLIF(SUM(CASE WHEN m.matchtype = 'T20' THEN sb.is_out END),0),2) AS t20_avg

FROM scorecard_batting sb
JOIN matches m ON sb.match_id = m.match_id
JOIN players p ON sb.player_id = p.player_id
GROUP BY p.player_id, p.player_name
HAVING COUNT(DISTINCT sb.match_id) >= 20
ORDER BY p.player_name;
"""},
    21: {"question":"Comprehensive performance ranking system",
         "query": """
WITH batting_stats AS (
    SELECT 
        sb.player_id,
        m.match_format,
        SUM(sb.runs) AS total_runs,
        SUM(CASE WHEN sb.is_out = 1 THEN 1 ELSE 0 END) AS outs,
        AVG(sb.strike_rate) AS strike_rate
    FROM scorecard_batting sb
    JOIN matches m ON sb.match_id = m.match_id
    GROUP BY sb.player_id, m.match_format
),

bowling_stats AS (
    SELECT
        sbo.player_id,
        m.match_format,
        SUM(sbo.wickets) AS wickets,
        SUM(sbo.runs_conceded) AS runs_conceded,
        AVG(sbo.economy) AS economy_rate
    FROM scorecard_bowling sbo
    JOIN matches m ON sbo.match_id = m.match_id
    GROUP BY sbo.player_id, m.match_format
)

SELECT
    p.player_name,
    b.match_format,
    b.total_runs,
    ROUND(b.total_runs / NULLIF(b.outs,0),2) AS batting_average,
    b.strike_rate,
    bw.wickets,
    ROUND(bw.runs_conceded / NULLIF(bw.wickets,0),2) AS bowling_average,
    bw.economy_rate,

    (
        (b.total_runs * 0.01)
        + ((b.total_runs / NULLIF(b.outs,0)) * 0.5)
        + (b.strike_rate * 0.3)
        + (bw.wickets * 2)
        + ((50 - (bw.runs_conceded / NULLIF(bw.wickets,0))) * 0.5)
        + ((6 - bw.economy_rate) * 2)
    ) AS performance_score,

    RANK() OVER(
        PARTITION BY b.match_format
        ORDER BY (
            (b.total_runs * 0.01)
            + ((b.total_runs / NULLIF(b.outs,0)) * 0.5)
            + (b.strike_rate * 0.3)
            + (bw.wickets * 2)
            + ((50 - (bw.runs_conceded / NULLIF(bw.wickets,0))) * 0.5)
            + ((6 - bw.economy_rate) * 2)
        ) DESC
    ) AS player_rank

FROM batting_stats b
LEFT JOIN bowling_stats bw
ON b.player_id = bw.player_id 
AND b.match_format = bw.match_format

JOIN players p
ON b.player_id = p.player_id

ORDER BY match_format, player_rank;
"""}, 
    22: {"question":"Head-to-head analysis — teams with 5+ meetings in last 3 years",
         "query": """
SELECT 
    t1.team_name AS team1,
    t2.team_name AS team2,
    COUNT(*) AS matches_played,
    
    SUM(CASE WHEN m.winning_team_id = t1.team_id THEN 1 ELSE 0 END) AS team1_wins,
    SUM(CASE WHEN m.winning_team_id = t2.team_id THEN 1 ELSE 0 END) AS team2_wins,

    ROUND(
        SUM(CASE WHEN m.winning_team_id = t1.team_id THEN 1 ELSE 0 END) 
        / COUNT(*) * 100,2
    ) AS team1_win_pct,

    ROUND(
        SUM(CASE WHEN m.winning_team_id = t2.team_id THEN 1 ELSE 0 END) 
        / COUNT(*) * 100,2
    ) AS team2_win_pct

FROM matches m
JOIN teams t1 ON m.team1id = t1.team_id
JOIN teams t2 ON m.team2id = t2.team_id

WHERE m.startdate >= DATE_SUB(CURDATE(), INTERVAL 3 YEAR)

GROUP BY t1.team_id, t2.team_id
HAVING COUNT(*) >= 5;
"""},
    23: {"question":"Recent player form — last 10 batting performances",
         "query": """
WITH ranked_innings AS (
    SELECT
        sb.player_id,
        sb.match_id,
        sb.runs,
        sb.balls,
        m.startdate,
        ROW_NUMBER() OVER (
            PARTITION BY sb.player_id
            ORDER BY m.startdate DESC
        ) AS rn
    FROM scorecard_batting sb
    JOIN matches m
        ON sb.match_id = m.match_id
),

last10 AS (
    SELECT *
    FROM ranked_innings
    WHERE rn <= 10
),

last5 AS (
    SELECT *
    FROM ranked_innings
    WHERE rn <= 5
),

player_stats AS (
    SELECT
        l10.player_id,

        AVG(l5.runs) AS avg_last_5,
        AVG(l10.runs) AS avg_last_10,

        SUM(l10.runs) * 100.0 / NULLIF(SUM(l10.balls),0) AS recent_strike_rate,

        SUM(CASE WHEN l10.runs >= 50 THEN 1 ELSE 0 END) AS fifties_last_10,

        STDDEV(l10.runs) AS consistency_score

    FROM last10 l10
    LEFT JOIN last5 l5
        ON l10.player_id = l5.player_id

    GROUP BY l10.player_id
)

SELECT
    player_id,
    ROUND(avg_last_5,2) AS avg_last_5,
    ROUND(avg_last_10,2) AS avg_last_10,
    ROUND(recent_strike_rate,2) AS recent_strike_rate,
    fifties_last_10,
    ROUND(consistency_score,2) AS consistency_score,

    CASE
        WHEN avg_last_5 >= 50 AND fifties_last_10 >= 4 AND consistency_score < 20
        THEN 'Excellent Form'

        WHEN avg_last_5 >= 40
        THEN 'Good Form'

        WHEN avg_last_5 >= 25
        THEN 'Average Form'

        ELSE 'Poor Form'
    END AS form_category

FROM player_stats;
"""},
    24: {"question":"Best batting partnership combinations (5+ partnerships)",
         "query": """
SELECT 
    p1.player_name AS batsman1,
    p2.player_name AS batsman2,

    COUNT(*) AS total_partnerships,

    ROUND(AVG(pr.runs),2) AS avg_partnership_runs,

    SUM(CASE 
        WHEN pr.runs >= 50 THEN 1 
        ELSE 0 
    END) AS partnerships_above_50,

    MAX(pr.runs) AS highest_partnership,

    ROUND(
        SUM(CASE WHEN pr.runs >= 50 THEN 1 ELSE 0 END) * 100.0 
        / COUNT(*)
    ,2) AS success_rate,

    RANK() OVER (
        ORDER BY AVG(pr.runs) DESC
    ) AS partnership_rank

FROM partnerships pr

JOIN players p1 
    ON pr.bat1_id = p1.player_id

JOIN players p2 
    ON pr.bat2_id = p2.player_id

GROUP BY 
    pr.bat1_id, 
    pr.bat2_id,
    p1.player_name,
    p2.player_name

HAVING COUNT(*) >= 5

ORDER BY partnership_rank;
"""},
    25: {"question":"Time-series career trajectory (6+ quarters, 3+ matches/quarter)",
         "query": """
WITH quarterly_stats AS (
    SELECT
        sb.player_id,
        p.player_name,
        YEAR(m.startdate) AS year,
        QUARTER(m.startdate) AS quarter,
        COUNT(*) AS matches,
        AVG(sb.runs) AS avg_runs,
        AVG(sb.strike_rate) AS avg_strike_rate
    FROM scorecard_batting sb
    JOIN matches m 
        ON sb.match_id = m.match_id
    JOIN players p 
        ON sb.player_id = p.player_id
         WHERE p.country = 'India'
    GROUP BY sb.player_id, p.player_name, year, quarter
    HAVING COUNT(*) >= 3
),

player_quarters AS (
    SELECT
        *,
        LAG(avg_runs) OVER (
            PARTITION BY player_id
            ORDER BY year, quarter
        ) AS prev_avg_runs
    FROM quarterly_stats
)

SELECT
    player_id,
    player_name,
    year,
    CONCAT('Q', quarter) AS quarter,
    matches,
    ROUND(avg_runs,2) AS avg_runs,
    ROUND(avg_strike_rate,2) AS avg_strike_rate,
    prev_avg_runs,

    CASE
        WHEN prev_avg_runs IS NULL THEN 'Start'
        WHEN avg_runs > prev_avg_runs THEN 'Improving'
        WHEN avg_runs < prev_avg_runs THEN 'Declining'
        ELSE 'Stable'
    END AS performance_trend

FROM player_quarters
ORDER BY player_id, year, quarter;
"""}
}


def get_question(question_num: int) -> Dict[str, str]:
    """
    Get a specific question by number.
    
    Args:
        question_num: Question number (1-20)
        
    Returns:
        Dictionary containing 'question' and 'query' keys
    """
    return QUESTIONS.get(question_num, {})


def get_all_questions() -> Dict[int, Dict[str, str]]:
    """
    Get all questions.
    
    Returns:
        Dictionary of all questions
    """
    return QUESTIONS


def get_question_list() -> list:
    """
    Get a list of all question titles for display.
    
    Returns:
        List of formatted question strings
    """
    return [f"{num}. {QUESTIONS[num]['question']}" for num in range(1, 26)]


def get_total_questions() -> int:
    """
    Get the total number of questions.
    
    Returns:
        Total count of questions
    """
    return len(QUESTIONS)
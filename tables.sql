-- tables need to create for database

CREATE TABLE teams (
    team_id INT PRIMARY KEY,
    team_name VARCHAR(100),
    short_name VARCHAR(10),
    team_type VARCHAR(50),
    country_name VARCHAR(100)
);

CREATE TABLE players (
    player_id INT PRIMARY KEY,
    player_name VARCHAR(100),
    batting_style VARCHAR(50),
    bowling_style VARCHAR(50),
    player_role VARCHAR(50),
    is_captain BOOLEAN,
    is_keeper BOOLEAN,
    team_id INT,
    country VARCHAR(50)
);

CREATE TABLE venue (
    venue_id INT PRIMARY KEY,
    ground VARCHAR(255),
    city VARCHAR(100),
    country VARCHAR(100),
    capacity INT
);

CREATE TABLE series (
    series_id INT PRIMARY KEY,
    series_name VARCHAR(255),
    start_date DATE,
    end_date DATE,
    category VARCHAR(50)
);


CREATE TABLE matches (
    match_id INT PRIMARY KEY,
    typematches VARCHAR(100),
    matchtype VARCHAR(50),
    series_id INT,
    match_desc VARCHAR(255),
    match_format VARCHAR(50),
    startdate DATETIME,
    enddate DATETIME,
    status VARCHAR(255),
    team1id INT,
    team2id INT,
    venue_id INT,
    innings INT,
    runs INT,
    wickets INT,
    overs DECIMAL(4,1),
    winning_team_id INT,
    victory_margin INT,
    victory_type VARCHAR(20),
    match_state VARCHAR(50),
    toss_winner_id INT,
    toss_decision VARCHAR(20),
    target INT, 

    FOREIGN KEY (series_id) REFERENCES series(series_id),
    FOREIGN KEY (venue_id) REFERENCES venue(venue_id)
);

CREATE TABLE match_innings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    match_id INT,
    innings_no INT,
    team_id INT,
    total_runs INT,
    wickets INT,
    overs FLOAT,
    target INT,

    FOREIGN KEY (match_id) REFERENCES matches(match_id)
);

CREATE TABLE scorecard_batting (
    id INT AUTO_INCREMENT PRIMARY KEY,
    match_id BIGINT,
    player_id BIGINT,
    team_id BIGINT,
    innings_no INT,
    runs INT,
    balls INT,
    fours INT,
    sixes INT,
    strike_rate FLOAT,
    is_out TINYINT(1),
    dismissal_type VARCHAR(100),

    FOREIGN KEY (match_id) REFERENCES matches(match_id)
);

CREATE TABLE scorecard_bowling (
    id INT AUTO_INCREMENT PRIMARY KEY,
    match_id BIGINT,
    player_id BIGINT,
    team_id BIGINT,
    innings_no INT,
    overs FLOAT,
    maidens INT,
    runs_conceded INT,
    wickets INT,
    economy FLOAT,

    FOREIGN KEY (match_id) REFERENCES matches(match_id)
);

CREATE TABLE partnerships (
    id INT AUTO_INCREMENT PRIMARY KEY,
    match_id INT,
    innings_no INT,
    bat1_id INT,
    bat2_id INT,
    runs INT,
    balls INT
);

CREATE TABLE fall_of_wickets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    match_id INT,
    innings_no INT,
    player_id INT,
    team_score INT,
    over_number FLOAT
);


CREATE TABLE match_awards (
    id INT AUTO_INCREMENT PRIMARY KEY,
    match_id INT,
    player_id INT,
    award_type VARCHAR(20)
);
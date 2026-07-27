create DATABASE IPL_database;
Use IPL_database;
show tables;
describe matches;
describe deliveries;

select batting_team,inning, count(*) as batting_team from deliveries
group by batting_team,inning
order by count(match_id) desc;)


SELECT  batter,
SUM(batsman_runs) AS total_runs
FROM deliveries
GROUP BY batter
ORDER BY total_runs DESC
LIMIT 10;

SELECT
    bowler,
    COUNT(*) AS wickets
FROM deliveries
WHERE is_wicket = 1
AND dismissal_kind NOT IN ('run out', 'retired hurt', 'obstructing the field')
GROUP BY bowler
ORDER BY wickets DESC
LIMIT 10;

SELECT
    winner,
    COUNT(*) AS matches_won
FROM matches
WHERE winner IS NOT NULL
GROUP BY winner
ORDER BY matches_won DESC;

SELECT
    match_id,
    inning,
    batting_team,
    SUM(total_runs) AS team_score
FROM deliveries
GROUP BY match_id, inning, batting_team
ORDER BY team_score DESC
LIMIT 10;

SELECT
    m.season,
    d.batter,
    SUM(d.batsman_runs) AS total_runs
FROM deliveries d
JOIN matches m
ON d.match_id = m.id
GROUP BY m.season, d.batter
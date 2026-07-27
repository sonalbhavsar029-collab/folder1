## Insights

- The cleaned IPL dataset contains 1095 matches and 19 columns after removing unnecessary fields and handling missing values.

- Duplicate row analysis showed 0 duplicate records, indicating that the dataset contains unique match information.

- The result_margin column contains 121 outliers, showing some matches were won by extremely large margins compared to normal games.

- The team with the highest number of victories can be identified using GROUP BY and COUNT aggregation queries.

- Matches with higher target runs generally show variation in winning margins, which indicates a relationship between scoring targets and match outcomes.

- Most IPL matches were won by a small group of consistently performing teams, visible from the win count bar chart.

- Missing values in categorical columns such as city, player_of_match, and winner were successfully handled using mode imputation.

- The average winning margin differs across teams, showing differences in team dominance and match performance.
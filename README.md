# NBA Player Efficiency Leaderboard


This program manipulates 2025-26 NBA player stats to determine the most efficient scorers in the league


It calculates each player's True Shooting Percentage using the formula: PTS / (2* (FGA + 0.44 * FTA)), filters out players with low volume to ensure statistical significance, then graphs the top ten using matplotlib.


## How to Run 

pip install -r requirements.txt

python main.py


## Graph

![Leaderboard](outputs/leaderboard.png)

## Key Finding

Jalen Duren led all qualified players in TS%, which is notable given he is a center who primarily scores at the rim. Shai Gilgeous-Alexander was close behind, which is impressive for a point guard who creates his own shot at such a high volume.

from nba_api.stats.endpoints import leaguedashplayerstats
import pandas as pd
import matplotlib.pyplot as plt

stats = leaguedashplayerstats.LeagueDashPlayerStats(season="2025-26")

df = stats.get_data_frames()[0]
# Necessary columns PTS, FGA, FTA

TS = df["PTS"] / (2 * (df["FGA"] + 0.44 * df["FTA"]))
df["TS%"] = TS
df = df[(df["FGA"] >= 750)]

df = df.sort_values(by="TS%", ascending=False)
plt.barh(df["PLAYER_NAME"].head(10), df["TS%"].head(10))
for index, value in enumerate(df["TS%"].head(10)):
    plt.text(value, index, f"{value:.1%}")
plt.xlabel("True Shooting Percentage")
plt.title("Top 10 Players by True Shooting Percentage")
plt.ylabel("Player Name")
plt.gca().invert_yaxis()
plt.xlim(0, df["TS%"].head(10).max() + 0.075)
plt.savefig("outputs/leaderboard.png")
plt.show()

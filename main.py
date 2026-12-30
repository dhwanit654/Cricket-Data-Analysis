import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("cricket.csv")

# Strike Rate
df["Strike_Rate"] = (df["Runs"] / df["Balls"]) * 100

# Batting Average (practice approximation)
df["Batting_Average"] = df["Runs"] / df["Matches"]

# Top 10 Batsman
top_batsman = df.sort_values(
    "Runs", ascending=False
).head(10)

print("\nTOP 10 BATSMAN")
print(top_batsman[["Player", "Runs", "Strike_Rate"]])

# Top 10 Bowlers
top_bowler = df.sort_values(
    "Wickets", ascending=False
).head(10)

print("\nTOP 10 BOWLERS")
print(top_bowler[["Player", "Wickets"]])

# Graph 1
plt.figure(figsize=(12, 5))
sns.barplot(data=top_batsman, x="Player", y="Runs")
plt.title("Top 10 Run Scorers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Graph 2
plt.figure(figsize=(12, 5))
sns.barplot(data=top_bowler, x="Player", y="Wickets")
plt.title("Top 10 Wicket Takers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
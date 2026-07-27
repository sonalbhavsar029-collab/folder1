import pandas as pd
import matplotlib.pyplot as plt


# Load cleaned dataset

df = pd.read_csv("cleaned_matches.csv")


# -------------------------------
# 1. Box Plot - Outlier Check
# -------------------------------

plt.figure(figsize=(8,5))

plt.boxplot(df["result_margin"].dropna())

plt.title("Outlier Detection in Match Winning Margin")
plt.xlabel("Result Margin")
plt.ylabel("Runs")

plt.show()



# -------------------------------
# 2. Histogram
# -------------------------------

plt.figure(figsize=(8,5))

plt.hist(df["result_margin"].dropna(), bins=20)

plt.title("Distribution of Match Winning Margin")
plt.xlabel("Winning Margin (Runs)")
plt.ylabel("Number of Matches")

plt.show()



# -------------------------------
# 3. Bar Chart using value_counts()
# -------------------------------

team_wins = df["winner"].value_counts().head(10)


plt.figure(figsize=(10,5))

team_wins.plot(kind="bar")

plt.title("Top 10 Teams Based on Number of Wins")
plt.xlabel("Team Name")
plt.ylabel("Number of Wins")

plt.xticks(rotation=45)

plt.show()



# -------------------------------
# 4. Scatter Plot
# Relationship between two numeric columns
# -------------------------------

plt.figure(figsize=(8,5))

plt.scatter(
    df["target_runs"],
    df["result_margin"]
)

plt.title("Relationship Between Target Runs and Winning Margin")
plt.xlabel("Target Runs")
plt.ylabel("Winning Margin")

plt.show()



# -------------------------------
# 5. Groupby Aggregation Chart
# -------------------------------

average_margin = (
    df.groupby("winner")["result_margin"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)


plt.figure(figsize=(10,5))

average_margin.plot(kind="bar")

plt.title("Average Winning Margin of Top Teams")
plt.xlabel("Team Name")
plt.ylabel("Average Winning Margin")

plt.xticks(rotation=45)

plt.show()
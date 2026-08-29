import pandas as pd
import numpy as np

# Load the cleaned data from Task 2
df = pd.read_csv("data/trends_clean.csv")

print("Loaded data:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nAverage score:", df["score"].mean())
print("Average comments:", df["num_comments"].mean())
# NumPy statistics for score
scores = df["score"].to_numpy()

mean_score = np.mean(scores)
median_score = np.median(scores)
std_score = np.std(scores)
max_score = np.max(scores)
min_score = np.min(scores)

print("\n--- NumPy Stats ---")
print("Mean score:", mean_score)
print("Median score:", median_score)
print("Std deviation:", std_score)
print("Max score:", max_score)
print("Min score:", min_score)

# Find the category with the most stories
category_counts = df["category"].value_counts()
most_category = category_counts.idxmax()
most_category_count = category_counts.max()

print("\nMost stories in:", most_category,
      "(", most_category_count, "stories)")

# Find the story with the most comments
most_commented = df.loc[df["num_comments"].idxmax()]

print("\nMost commented story:",
      most_commented["title"],
      "—", most_commented["num_comments"], "comments")
# Calculate average score
average_score = df["score"].mean()

# Engagement shows how much discussion a story gets
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# Mark stories as popular if their score is above average
df["is_popular"] = df["score"] > average_score

print("\nNew columns added:")
print(df[["title", "score", "num_comments", "engagement", "is_popular"]].head())
# Save the analysed data for Task 4
output_file = "data/trends_analysed.csv"

df.to_csv(output_file, index=False)

print("\nSaved to", output_file)
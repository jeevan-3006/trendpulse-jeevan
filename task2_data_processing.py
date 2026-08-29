import pandas as pd

file_path = "data/trends_20260829.json"

df = pd.read_json(file_path)

print("Loaded", len(df), "stories")
df = df.drop_duplicates(subset="post_id")

print("After removing duplicates:", len(df))
df = df.dropna(subset=["post_id", "title", "score"])

print("After removing nulls:", len(df))
# Convert score and num_comments to integer values
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)# Convert score and num_comments to integer values
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)
# Remove stories with a score less than 5
df = df[df["score"] >= 5]

print("After removing low scores:", len(df))
df["title"] = df["title"].str.strip()
output_file = "data/trends_clean.csv"

df.to_csv(output_file, index=False)

print(f"Saved {len(df)} rows to {output_file}")
print("\nStories per category:")

category_counts = df["category"].value_counts()

print(category_counts)
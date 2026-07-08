import pandas as pd
from pathlib import Path

folder = Path("data/raw")

df = pd.concat([
    pd.read_csv(f)
    for f in folder.glob("google_*.csv")
], ignore_index=True)

print("=" * 50)
print("Total Reviews")
print(len(df))
print()

print("=" * 50)
print("Ratings Distribution")
print(df["rating"].value_counts().sort_index())
print()

print("=" * 50)
print("Missing Reviews")
print(df["review"].isna().sum())
print()

print("=" * 50)
print("Duplicate Review IDs")
print(df["reviewId"].duplicated().sum())
print()

print("=" * 50)
print("Date Range")
print(df["date"].min())
print(df["date"].max())
print()

print("=" * 50)
print("Countries")
print(df["country"].value_counts())

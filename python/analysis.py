import pandas as pd
from itertools import combinations
from collections import Counter
from pathlib import Path

# 1. Project directory
BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data"

# 2. Load the dataset
df = pd.read_csv(DATA / "groceries.csv")

print("\n--- ORIGINAL DATASET ---")
print(df.head())
print("Total raw records:", len(df))

# 3. Data cleaning
missing = df.isnull().sum()
duplicates = df.duplicated().sum()

df = df.dropna(subset=["transaction_id", "item"])
df["item"] = df["item"].str.strip().str.title()
df = df[df["item"] != ""]
df = df.drop_duplicates()

df.to_csv(DATA / "cleaned_transactions.csv", index=False)

print("\n--- DATA QUALITY ---")
print("Missing values:\n", missing)
print("Duplicate records:", duplicates)
print("Cleaned records:", len(df))

# 4. Create shopping baskets
baskets = df.groupby("transaction_id")["item"].apply(list)

total_transactions = len(baskets)

# 5. Count individual products and product pairs
item_counts = Counter()
pair_counts = Counter()

for basket in baskets:
    items = sorted(set(basket))
    item_counts.update(items)
    pair_counts.update(combinations(items, 2))

# 6. Calculate association rules
results = []

for (item_a, item_b), count in pair_counts.items():

    support = count / total_transactions

    confidence_ab = count / item_counts[item_a]
    confidence_ba = count / item_counts[item_b]

    lift = (
        count * total_transactions
        / (item_counts[item_a] * item_counts[item_b])
    )

    results.append({
        "item_a": item_a,
        "item_b": item_b,
        "pair_count": count,
        "support": support,
        "confidence_a_to_b": confidence_ab,
        "confidence_b_to_a": confidence_ba,
        "lift": lift
    })

# 7. Convert results into a DataFrame
rules = pd.DataFrame(results)

rules = rules.sort_values(
    ["pair_count", "item_a", "item_b"],
    ascending=[False, True, True]
).reset_index(drop=True)

# 8. Find top 10 product pairs
top_10 = rules.head(10)

# 9. Export results
rules.to_csv(
    DATA / "association_rules.csv", index=False
)

top_10.to_csv(
    DATA / "top_10_pairs.csv", index=False
)

# 10. Display results
print("\n--- PROJECT SUMMARY ---")
print("Total transactions:", total_transactions)
print("Unique products:", df["item"].nunique())
print("Unique product pairs:", len(rules))

print("\n--- TOP 10 PRODUCT PAIRS ---")
print(top_10.to_string(index=False))

# 11. Test cases
print("\n--- TEST CASES ---")

print("Single-item baskets:",
      sum(len(b) == 1 for b in baskets))

print("Rare products:",
      {k: v for k, v in item_counts.items() if v <= 5})

print("Remaining duplicates:", df.duplicated().sum())

print("\nAnalysis completed successfully!")
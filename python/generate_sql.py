import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE / "data" / "cleaned_transactions.csv")

rules = pd.read_csv(BASE / "data" / "association_rules.csv")

sql_file = BASE / "sql" / "market_basket.sql"

with open(sql_file, "w", encoding="utf-8") as f:

    f.write("""
CREATE TABLE basket_transactions (
    transaction_id NUMBER NOT NULL,
    item VARCHAR2(100) NOT NULL,
    PRIMARY KEY (transaction_id, item)
);

CREATE TABLE python_pair_counts (
    item_a VARCHAR2(100),
    item_b VARCHAR2(100),
    pair_count NUMBER,
    PRIMARY KEY (item_a, item_b)
);

""")

    # Load cleaned transactions in batches
    for start in range(0, len(df), 100):
        batch = df.iloc[start:start + 100]

        f.write("INSERT ALL\n")

        for _, row in batch.iterrows():
            item = str(row["item"]).replace("'", "''")
            tid = int(row["transaction_id"])

            f.write(
                f" INTO basket_transactions "
                f"VALUES ({tid}, '{item}')\n"
            )

        f.write("SELECT 1 FROM dual;\n\n")

    # Load Python pair counts for verification
    for start in range(0, len(rules), 100):
        batch = rules.iloc[start:start + 100]

        f.write("INSERT ALL\n")

        for _, row in batch.iterrows():
            a = str(row["item_a"]).replace("'", "''")
            b = str(row["item_b"]).replace("'", "''")
            count = int(row["pair_count"])

            f.write(
                f" INTO python_pair_counts "
                f"VALUES ('{a}', '{b}', {count})\n"
            )

        f.write("SELECT 1 FROM dual;\n\n")

    f.write("""
COMMIT;

-- Verify loaded data
SELECT COUNT(*) AS total_records,
       COUNT(DISTINCT transaction_id) AS total_transactions,
       COUNT(DISTINCT item) AS unique_products
FROM basket_transactions;

-- Create product pairs using a self-join
CREATE OR REPLACE VIEW product_pairs AS
SELECT a.item AS item_a,
       b.item AS item_b,
       COUNT(*) AS pair_count
FROM basket_transactions a
JOIN basket_transactions b
ON a.transaction_id = b.transaction_id
AND a.item < b.item
GROUP BY a.item, b.item;

-- Calculate association metrics
CREATE OR REPLACE VIEW association_metrics AS
WITH item_counts AS (
    SELECT item, COUNT(*) AS item_count
    FROM basket_transactions
    GROUP BY item
),
total_baskets AS (
    SELECT COUNT(DISTINCT transaction_id) AS total
    FROM basket_transactions
)
SELECT p.item_a,
       p.item_b,
       p.pair_count,
       ROUND(p.pair_count / t.total, 6) AS support,
       ROUND(p.pair_count / a.item_count, 6)
           AS confidence_a_to_b,
       ROUND(p.pair_count / b.item_count, 6)
           AS confidence_b_to_a,
       ROUND(
           p.pair_count * t.total /
           (a.item_count * b.item_count), 6
       ) AS lift
FROM product_pairs p
JOIN item_counts a ON p.item_a = a.item
JOIN item_counts b ON p.item_b = b.item
CROSS JOIN total_baskets t;

-- Top 10 product pairs
SELECT *
FROM association_metrics
ORDER BY pair_count DESC, item_a, item_b
FETCH FIRST 10 ROWS ONLY;

-- Compare all SQL and Python pair counts
SELECT COUNT(*) AS mismatched_pairs
FROM product_pairs s
FULL OUTER JOIN python_pair_counts p
ON s.item_a = p.item_a
AND s.item_b = p.item_b
WHERE NVL(s.pair_count, -1)
   <> NVL(p.pair_count, -1);

-- Test case 1: Single-item baskets
SELECT COUNT(*) AS single_item_baskets
FROM (
    SELECT transaction_id
    FROM basket_transactions
    GROUP BY transaction_id
    HAVING COUNT(*) = 1
);

-- Test case 2: Rare products
SELECT item, COUNT(*) AS frequency
FROM basket_transactions
GROUP BY item
HAVING COUNT(*) <= 5;

-- Test case 3: Duplicate records
SELECT COUNT(*) AS duplicate_groups
FROM (
    SELECT transaction_id, item
    FROM basket_transactions
    GROUP BY transaction_id, item
    HAVING COUNT(*) > 1
);
""")

print("SQL script generated successfully!")
print("Location:", sql_file)
# Data Quality Report

**Project:** Market Basket Analysis

**Prepared by:** Amish Waqar

## 1. Dataset Overview

The synthetic grocery dataset contains 4,305 raw records with two attributes: transaction_id and item.

## 2. Data Quality Assessment

| Parameter | Result |
|---|---:|
| Raw records | 4,305 |
| Missing transaction IDs | 0 |
| Missing product names | 10 |
| Duplicate records | 25 |
| Cleaned records | 4,270 |
| Total valid transactions | 1,000 |
| Unique products | 16 |
| Remaining duplicates | 0 |
| Data retention | 99.19% |

## 3. Data Cleaning Techniques

- Removed records containing missing values.
- Removed unnecessary whitespace.
- Standardized product names.
- Removed duplicate transaction-product combinations.
- Grouped products using transaction IDs.

## 4. Test Cases

| Test Case | Expected Behaviour | Observed Result |
|---|---|---|
| Single-item baskets | Included in transaction totals but generate no product pairs | 97 baskets |
| Rare products | Retained for analysis | Saffron occurred once |
| Duplicate records | Removed before pair generation | 0 remaining duplicates |
| Missing values | Invalid records removed | 10 missing product names removed |
| Python-SQL comparison | Identical product pair counts | 0 mismatched pairs |

## 5. Validation

Oracle SQL self-joins were used to independently calculate product pair frequencies. A full outer join compared SQL-generated counts against Python-generated counts.

The verification query returned zero mismatched pairs, confirming consistency between both implementations.

## 6. Conclusion

The cleaned dataset is suitable for Market Basket Analysis. Missing and duplicate records were removed, while valid single-item baskets and rare products were retained. Python and Oracle SQL produced consistent product pair counts.
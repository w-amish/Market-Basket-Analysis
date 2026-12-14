# Market Basket Analysis — Insights Summary

**Developed by:** Amish Waqar

## Executive Summary

Market Basket Analysis was performed on 1,000 synthetic grocery transactions containing 16 unique products. A total of 110 unique product pairs were identified. Python and Oracle SQL pair counts were successfully validated with zero mismatches.

## Top 10 Frequently Purchased Product Pairs

| Product A | Product B | Count | Support | Confidence A to B | Lift |
|---|---|---:|---:|---:|---:|
| Bread | Milk | 408 | 40.80% | 81.44% | 1.59 |
| Sugar | Tea | 259 | 25.90% | 71.75% | 1.99 |
| Milk | Pasta | 190 | 19.00% | 37.18% | 1.10 |
| Pasta | Tomatoes | 187 | 18.70% | 55.33% | 1.69 |
| Bread | Pasta | 185 | 18.50% | 36.93% | 1.09 |
| Bread | Tea | 183 | 18.30% | 36.53% | 1.01 |
| Milk | Tea | 183 | 18.30% | 35.81% | 0.99 |
| Milk | Tomatoes | 181 | 18.10% | 35.42% | 1.08 |
| Milk | Sugar | 179 | 17.90% | 35.03% | 0.97 |
| Bread | Tomatoes | 175 | 17.50% | 34.93% | 1.06 |

## Key Insights

### 1. Bread and Milk

Bread and Milk were the most frequently purchased product pair, appearing together in 408 transactions. The pair has a support of 40.80% and a lift of 1.59.

### 2. Sugar and Tea

Sugar and Tea appeared together in 259 transactions. Their lift of 1.99 indicates a strong positive association relative to their individual purchase frequencies.

### 3. Pasta and Tomatoes

Pasta and Tomatoes have a lift of approximately 1.69, indicating a positive purchasing association and a potential opportunity for meal-based product bundles.

### 4. Frequency Versus Association Strength

Milk and Sugar appear frequently together but have a lift below 1. This demonstrates that high purchase frequency does not necessarily indicate a strong positive association.

### 5. Rare Products

Saffron appeared in only one transaction. Association metrics involving rare products should be interpreted cautiously because small sample sizes can produce misleadingly high lift values.

## Business Recommendations

- Place Bread and Milk in convenient nearby locations.
- Test promotional bundles involving Sugar and Tea.
- Offer meal-based combinations involving Pasta and Tomatoes.
- Use association metrics alongside product frequency when designing promotions.
- Avoid making business decisions based solely on rare-product associations.

## Limitations

The analysis uses synthetic data. The recommendations illustrate potential retail applications and should be validated using real customer transactions before implementation.

## Conclusion

Market Basket Analysis can help retail businesses identify purchasing patterns and potential cross-selling opportunities. Python, Oracle SQL and Power BI provide a consistent workflow for analysing and visualizing product associations.
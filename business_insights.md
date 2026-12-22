# Business Insights Report

## Dataset Summary

- Source: anonymized synthetic retail customer dataset (`data/customers.csv`)
- Raw records: 253
- Cleaning steps: removed 3 duplicate rows; filled missing numeric values (`Age`: 1, `AnnualIncome`: 2, `SpendingScore`: 1) with median; filled missing `Gender` (1) with mode
- Cleaned records used for clustering: 250
- Features scaled for K-Means and PCA: `Age`, `AnnualIncome`, `SpendingScore`

## Cluster Profile Summary (K = 5)

| Cluster | Customers | Share | Avg Age | Avg Income (k$) | Avg Spending Score |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 46 | 18.4% | 47.0 | 26.7 | 21.7 |
| 1 | 58 | 23.2% | 25.6 | 28.3 | 74.4 |
| 2 | 44 | 17.6% | 45.1 | 55.5 | 49.5 |
| 3 | 48 | 19.2% | 41.6 | 85.4 | 17.6 |
| 4 | 54 | 21.6% | 30.9 | 85.7 | 81.3 |

## Key Hypotheses and Suggested Actions

These points are hypotheses for the business team to investigate further, not guaranteed outcomes of clustering.

1. **Largest segment (Cluster 1 — 58 customers, 23.2%)**
   Younger shoppers (average age 25.6) with lower average income (\$28.3k) but high spending score (74.4). Because this is the biggest segment, testing affordable bundle offers, seasonal promotions, or app-first campaigns here could reach the widest audience.

2. **High-value spenders (Cluster 4 — 54 customers, 21.6%)**
   Highest average spending score (81.3) and highest average income (\$85.7k), with an average age of 30.9. This segment may respond well to a loyalty program, early access to new products, or referral incentives.

3. **High income, low spending gap (Cluster 3 — 48 customers, 19.2%)**
   Strong average income (\$85.4k) but the lowest average spending score (17.6). It may be worth investigating potential barriers to purchase such as checkout friction, delivery options, product relevance, or brand trust.

4. **Budget-conscious older group (Cluster 0 — 46 customers, 18.4%)**
   Oldest average age (47.0), lowest average income (\$26.7k), and low spending score (21.7). Clear pricing, essential-item discounts, or lower-frequency email reminders may fit this group better than premium upsells.

5. **Steady middle segment (Cluster 2 — 44 customers, 17.6%)**
   Balanced profile with average age 45.1, average income \$55.5k, and average spending score 49.5. Cross-selling complementary items or testing small personalized offers could help explore whether part of this group can move toward higher engagement.

## Privacy Note

All customer records in this project are anonymized and synthetically generated (`C1001` to `C1250`). No real personal information is included or displayed in the dashboard.

# Customer Segmentation - Results

Goal: Group customers so offers can be matched to each group.
Features scaled with StandardScaler. k chosen with Elbow + Silhouette. Final k=4, n_init=10, random_state=42.

| Segment | Name | Size | Avg Income | Avg Spending | Profile |
|---|---|---|---|---|---|
| 0 | Careful Spenders | ~50 | Low ~25 | Low ~25 | Low income, low spending. Price sensitive. |
| 1 | High-Value Fans | ~50 | Medium ~55 | High ~80 | Medium income but spend a lot. Loyal. |
| 2 | Rich but Careful | ~50 | High ~85 | High ~85 | High income, high spending. Premium buyers. |
| 3 | Average Shoppers | ~50 | Medium ~45 | Medium ~45 | Average in both. Occasional buyers. |

# Actions and Risks
- Careful Spenders: Action - Give budget offers / discounts. Risk - Too much discount reduces profit.
- High-Value Fans: Action - Give loyalty rewards, early access. Risk - If ignored, they go to competitor.
- Rich but Careful: Action - Show premium products, personal service. Risk - They expect high quality, one bad experience = leave.
- Average Shoppers: Action - Send reminders, small coupons to increase spending. Risk - May not respond, waste marketing money.

# Limits
- Clusters change if data changes. K-Means finds groups even if real groups don't exist.
- Only income + spending used. Age, location not used.
- Silhouette score checked to confirm groups are real.

import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# 1. Goal: Customers ni groups ga divide chesi, prathi group ki different offer ivvali
np.random.seed(42)
# Mall style fake data - 200 customers
income = np.concatenate([np.random.normal(25,5,50), np.random.normal(55,6,50), np.random.normal(85,7,50), np.random.normal(45,5,50)])
spending = np.concatenate([np.random.normal(25,8,50), np.random.normal(80,8,50), np.random.normal(85,7,50), np.random.normal(45,7,50)])
df = pd.DataFrame({"annual_income": income, "spending_score": spending})
print(df.head())
print("Missing:", df.isna().sum().sum())

# 2. Scale - K-Means distance based kabatti scaling compulsory
X = StandardScaler().fit_transform(df)

# 3. Choose k - Elbow + Silhouette k=2 to 8
print("\nk | inertia | silhouette")
for k in range(2,9):
    m = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X)
    print(k, round(m.inertia_,1), round(silhouette_score(X, m.labels_),3))

# Elbow plot
inertias = [KMeans(n_clusters=k, n_init=10, random_state=42).fit(X).inertia_ for k in range(2,9)]
plt.figure(); plt.plot(range(2,9), inertias, marker='o'); plt.xlabel('k'); plt.ylabel('Inertia'); plt.title('Elbow Method - Elbow at k=4'); plt.savefig('elbow.png'); plt.show()

# 4. Final model k=4 - elbow akkada bend avuthundi, silhouette kuda bagundi
final = KMeans(n_clusters=4, n_init=10, random_state=42).fit(X)
df["segment"] = final.labels_

# 5. Profile each segment
profile = df.groupby("segment").agg(count=("segment","size"), avg_income=("annual_income","mean"), avg_spending=("spending_score","mean")).round(1)
print("\nPROFILE:")
print(profile)

# Names - business language lo
names = {0:"Careful Spenders", 1:"High-Value Fans", 2:"Rich but Careful", 3:"Average Shoppers"}
df["segment_name"] = df["segment"].map(names)
print(df.groupby("segment_name").size())

# 6. Scatter plot coloured by segment
plt.figure(figsize=(7,5))
for seg in sorted(df["segment"].unique()):
    sub = df[df["segment"]==seg]
    plt.scatter(sub["annual_income"], sub["spending_score"], label=names[seg])
plt.xlabel("Annual Income (k$)"); plt.ylabel("Spending Score (1-100)"); plt.title("Customer Segments"); plt.legend(); plt.savefig('segments_plot.png'); plt.show()

df.to_csv("segmented_customers.csv", index=False)
print("Saved: segmented_customers.csv, elbow.png, segments_plot.png")

import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("data/customers.csv")
print("Raw rows:", len(df))
print("Missing values:")
print(df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates().reset_index(drop=True)
num_cols = ["Age", "AnnualIncome", "SpendingScore"]
for col in num_cols:
    df[col] = df[col].fillna(df[col].median())
df["Gender"] = df["Gender"].fillna(df["Gender"].mode()[0])
df["Age"] = df["Age"].round().astype(int)
df["SpendingScore"] = df["SpendingScore"].round().astype(int)
df.to_csv("data/customers_cleaned.csv", index=False)

scaled = StandardScaler().fit_transform(df[num_cols])

for k in [3, 4, 5]:
    labels = KMeans(n_clusters=k, random_state=42, n_init=10).fit_predict(scaled)
    order = df.groupby(labels)[["AnnualIncome", "SpendingScore"]].mean()
    order = order.sort_values(["AnnualIncome", "SpendingScore"]).index
    new_names = {old: new for new, old in enumerate(order)}
    df[f"Cluster_K{k}"] = pd.Series(labels).map(new_names)

df["Cluster"] = df["Cluster_K5"]

pca = PCA(n_components=2)
coords = pca.fit_transform(scaled)
df["PCA1"] = coords[:, 0]
df["PCA2"] = coords[:, 1]
df.to_csv("data/customers_clustered.csv", index=False)

colors = sns.color_palette("Set2", 5)
counts = df["Cluster"].value_counts().sort_index()

plt.figure(figsize=(7, 4.5))
bars = plt.bar(counts.index.astype(str), counts.values, color=colors)
plt.bar_label(bars)
plt.title("Customers per Cluster")
plt.xlabel("Cluster")
plt.ylabel("Customers")
plt.tight_layout()
plt.savefig("charts/cluster_size.png", dpi=150)
plt.close()

plt.figure(figsize=(6.5, 5))
plt.pie(counts, labels=[f"Cluster {i}" for i in counts.index], autopct="%1.1f%%", colors=colors)
plt.title("Customer Share by Cluster")
plt.tight_layout()
plt.savefig("charts/cluster_percentage.png", dpi=150)
plt.close()

centers = df.groupby("Cluster")[["AnnualIncome", "SpendingScore"]].mean()
plt.figure(figsize=(7.5, 5))
sns.scatterplot(data=df, x="AnnualIncome", y="SpendingScore", hue="Cluster", palette=colors, s=60)
plt.scatter(centers["AnnualIncome"], centers["SpendingScore"], marker="X", s=200, c="black", label="Centroid")
plt.title("Annual Income vs Spending Score")
plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.savefig("charts/income_vs_spending.png", dpi=150)
plt.close()

profile = df.groupby("Cluster")[num_cols].mean()
plt.figure(figsize=(7, 4.5))
sns.heatmap(profile, annot=True, fmt=".1f", cmap="YlGnBu")
plt.title("Cluster Profile (Average Values)")
plt.tight_layout()
plt.savefig("charts/cluster_profile_heatmap.png", dpi=150)
plt.close()

plt.figure(figsize=(7.5, 5))
sns.scatterplot(data=df, x="PCA1", y="PCA2", hue="Cluster", palette=colors, s=60)
plt.title(f"PCA 2D ({pca.explained_variance_ratio_.sum() * 100:.1f}% variance)")
plt.tight_layout()
plt.savefig("charts/pca_2d.png", dpi=150)
plt.close()

fig = px.scatter(df, x="AnnualIncome", y="SpendingScore", color=df["Cluster"].astype(str),
                 hover_data=["CustomerID", "Gender", "Age"], labels={"color": "Cluster"},
                 title="Customer Clusters")
fig.write_html("charts/interactive_plotly.html")

print(profile.round(1))

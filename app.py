import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Customer Cluster Dashboard", layout="wide")

df = pd.read_csv("data/customers_clustered.csv")

st.title("Customer Cluster Visualization Dashboard")
st.write("K-Means customer segments from synthetic retail data.")

st.sidebar.header("Filters")
k = st.sidebar.radio("Number of clusters (K)", [3, 4, 5], index=2, horizontal=True)
col = f"Cluster_K{k}"

clusters = list(range(k))
picked = st.sidebar.multiselect("Select cluster", clusters, default=clusters, key=f"cluster_{k}")
genders = st.sidebar.multiselect("Gender", ["Female", "Male"], default=["Female", "Male"])
ages = st.sidebar.slider("Age", int(df.Age.min()), int(df.Age.max()), (int(df.Age.min()), int(df.Age.max())))
low, high = float(df.AnnualIncome.min()), float(df.AnnualIncome.max())
incomes = st.sidebar.slider("Annual income (k$)", low, high, (low, high))

data = df[
    df[col].isin(picked)
    & df.Gender.isin(genders)
    & df.Age.between(*ages)
    & df.AnnualIncome.between(*incomes)
].copy()

if data.empty:
    st.warning("No customers match these filters.")
    st.stop()

data["Segment"] = "Cluster " + data[col].astype(str)
palette = sns.color_palette("Set2", k).as_hex()
color_map = {f"Cluster {i}": palette[i] for i in clusters}

counts = data[col].value_counts().sort_index()
names = [f"Cluster {i}" for i in counts.index]
colors = [palette[i] for i in counts.index]

st.subheader("Key Performance Indicators")
a, b, c, d = st.columns(4)
a.metric("Total customers", len(data))
b.metric("Number of clusters", data[col].nunique())
c.metric("Largest cluster", f"Cluster {counts.idxmax()}")
d.metric("Average spending score", f"{data.SpendingScore.mean():.1f}")

st.subheader("Cluster Distribution")
left, right = st.columns(2)

fig, ax = plt.subplots()
bars = ax.bar(names, counts.values, color=colors)
ax.bar_label(bars)
ax.set_title("Cluster size")
left.pyplot(fig)
plt.close(fig)

fig, ax = plt.subplots()
ax.pie(counts.values, labels=names, colors=colors, autopct="%1.1f%%")
ax.set_title("Customer percentage")
right.pyplot(fig)
plt.close(fig)

st.subheader("Annual Income vs Spending Score")
centers = df[df[col].isin(picked)].groupby(col)[["AnnualIncome", "SpendingScore"]].mean()

fig, ax = plt.subplots(figsize=(9, 4.5))
for i in counts.index:
    part = data[data[col] == i]
    ax.scatter(part.AnnualIncome, part.SpendingScore, color=palette[i], label=f"Cluster {i}")
ax.scatter(centers.AnnualIncome, centers.SpendingScore, marker="X", s=200, c="black", label="Centroid")
ax.set_xlabel("Annual Income (k$)")
ax.set_ylabel("Spending Score")
ax.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
st.pyplot(fig)
plt.close(fig)

st.subheader("Cluster Profile")
profile = data.groupby(col).agg(
    Customers=("CustomerID", "count"),
    AvgAge=("Age", "mean"),
    AvgIncome=("AnnualIncome", "mean"),
    AvgSpending=("SpendingScore", "mean"),
).round(1)
profile.index.name = "Cluster"

left, right = st.columns(2)
left.dataframe(profile)

fig, ax = plt.subplots()
sns.heatmap(profile[["AvgAge", "AvgIncome", "AvgSpending"]], annot=True, fmt=".1f", cmap="YlGnBu", ax=ax)
right.pyplot(fig)
plt.close(fig)

st.subheader("Compare Clusters")
metric = st.selectbox("Compare by", ["AvgAge", "AvgIncome", "AvgSpending", "Customers"])
fig = px.bar(x=names, y=profile[metric], color=names, color_discrete_map=color_map,
             labels={"x": "Cluster", "y": metric, "color": "Cluster"})
st.plotly_chart(fig)

hover = ["CustomerID", "Gender", "Age", "AnnualIncome", "SpendingScore"]

st.subheader("PCA View")
fig = px.scatter(data, x="PCA1", y="PCA2", color="Segment", color_discrete_map=color_map, hover_data=hover)
st.plotly_chart(fig)

st.subheader("Explore Features")
options = ["AnnualIncome", "SpendingScore", "Age"]
left, right = st.columns(2)
x = left.selectbox("X axis", options, index=0)
y = right.selectbox("Y axis", options, index=1)
fig = px.scatter(data, x=x, y=y, color="Segment", color_discrete_map=color_map, hover_data=hover)
st.plotly_chart(fig)

st.subheader("Customer Records")
records = data[hover + [col]].rename(columns={col: "Cluster"}).sort_values(["Cluster", "CustomerID"])
st.dataframe(records, hide_index=True)
st.download_button("Download CSV", records.to_csv(index=False), "filtered_customers.csv", "text/csv")

st.subheader("Business Insights")
st.caption("Based on all customers for the selected K. These are ideas to test, not guaranteed results.")

s = df.groupby(col)[["Age", "AnnualIncome", "SpendingScore"]].mean()
size = df[col].value_counts()
top = s.SpendingScore.idxmax()
bottom = s.SpendingScore.idxmin()
rich = s.AnnualIncome.idxmax()
young = s.Age.idxmin()
old = s.Age.idxmax()

st.markdown(f"""
1. Cluster {size.idxmax()} is the largest group with {size.max()} customers ({size.max() / len(df):.1%}). Retention offers could be tested here first.
2. Cluster {top} spends the most (score {s.SpendingScore[top]:.1f}). A loyalty program may suit this group.
3. Cluster {bottom} spends the least (score {s.SpendingScore[bottom]:.1f}, income {s.AnnualIncome[bottom]:.1f}k). It is worth checking what stops them from buying.
4. Cluster {rich} has the highest income ({s.AnnualIncome[rich]:.1f}k) with a spending score of {s.SpendingScore[rich]:.1f}. Premium products could be tested with them.
5. Cluster {young} is the youngest ({s.Age[young]:.1f} years) and Cluster {old} is the oldest ({s.Age[old]:.1f} years), so they may need different marketing channels.
""")

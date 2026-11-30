import pandas as pd
import matplotlib.pyplot as plt

# Clean data
df = pd.read_csv("store.csv")
df["Order Date"] = df["Order Date"] = pd.to_datetime(df["Order Date"], format="mixed")
df["Ship Date"] = df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="mixed")
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_").str.replace("-", "_")
df["year"] = df["order_date"].dt.year
df["month"] = df["order_date"].dt.month
df["shipping_days"] = df["ship_date"] - df["order_date"]
df.set_index('row_id', inplace=True)

# Plotting
fig, ax = plt.subplots(2, 3, figsize=(15, 8))

# Yearly sales and profit
yearly = df.groupby("year")[["profit", "sales"]].sum().sort_index()
yearly.plot(kind="line", ax=ax[0, 0], marker="o", color=["red", "blue"], linestyle="--")
ax[0, 0].set_title("Yearly Sales & Profits")
ax[0, 0].set_xlabel("Years")
ax[0, 0].set_ylabel("Amount")
ax[0, 0].set_xticks(yearly.index)
ax[0, 0].set_xticklabels(yearly.index.astype(int))

# Monthly sales and profit
monthly = df.groupby("month")[["profit", "sales"]].sum().sort_index()
monthly.plot(kind="bar", ax=ax[0, 1], color=["red", "blue"])
ax[0, 1].set_title("Monthly Sales & Profits")
ax[0, 1].set_xlabel("Month")
ax[0, 1].set_ylabel("Amount")

# Category sales and profit
category = df.groupby("category")[["sales", "profit"]].sum().sort_index()
category.plot(kind="barh", ax=ax[0,2], color=["red", "blue"])
ax[0, 2].set_title("Category Sales & Profits")
ax[0, 2].set_xlabel("Category")
ax[0, 2].set_ylabel("Amount",)

# Segment sales and profit
seg_prof = df.groupby("segment")["profit"].sum().sort_values()
seg_prof.plot(kind="pie", ax = ax[1,1])
ax[1, 1].set_title("Profit by Segment")

# Statewise sales and profit
statewise = df.groupby("state", as_index=False)["profit"].sum()
statewise.plot(kind="scatter", x="state", y="profit", ax = ax[1, 2]) 
ax[1, 2].set_title("Profits by state")
ax[1, 2].set_xlabel("State")
ax[1, 2].set_ylabel("Profit")
ax[1, 2].set_xticks(range(len(statewise)))
ax[1, 2].set_xticklabels(statewise["state"], rotation=90, fontsize=4)

# Top 5 Customer
topcustomer = df.groupby("customer_name")["sales"].sum().sort_values().head(5)
topcustomer.plot(kind="barh", ax=ax[1, 0])
ax[1, 0].set_title("Top 10 Customers by Sales")
ax[1, 0].set_xlabel("Total Sales")
ax[1, 0].invert_yaxis()


plt.tight_layout()
plt.savefig("Graph.png")
plt.show()
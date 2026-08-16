import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/sales.csv", parse_dates=["date"])

print("Dataset shape:", df.shape)
print("\nMissing values:\n", df.isna().sum())

product_summary = (
    df.groupby("product", as_index=False)
      .agg(revenue=("revenue", "sum"), units_sold=("quantity", "sum"))
      .sort_values("revenue", ascending=False)
)

region_summary = (
    df.groupby("region", as_index=False)
      .agg(revenue=("revenue", "sum"))
      .sort_values("revenue", ascending=False)
)

monthly = (
    df.assign(month=df["date"].dt.to_period("M").astype(str))
      .groupby("month", as_index=False)["revenue"].sum()
)

print("\nRevenue by product:\n", product_summary)
print("\nRevenue by region:\n", region_summary)

plt.figure(figsize=(9, 5))
plt.bar(product_summary["product"], product_summary["revenue"])
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("outputs/revenue_by_product.png", dpi=150)
plt.close()

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/monthly_revenue.png", dpi=150)
plt.close()

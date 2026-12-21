#!/usr/bin/env python3
"""Analyze the synthetic retail CSV used in the MIS guide.

Run: python examples/analyze_retail.py
All amounts are INR. Revenue = quantity * unit_price; gross profit = revenue -
(quantity * unit_cost). This is an instructional dataset, not company data.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "examples" / "retail_orders.csv"
CHART = ROOT / "examples" / "monthly_revenue.png"

orders = pd.read_csv(DATA, parse_dates=["order_date"])
required = {
    "order_id", "order_date", "region", "channel", "category", "product",
    "quantity", "unit_price_inr", "unit_cost_inr", "payment_method"
}
assert required.issubset(orders.columns)
assert orders["order_id"].is_unique
assert (orders["quantity"] > 0).all()
assert (orders["unit_price_inr"] >= 0).all()
assert (orders["unit_cost_inr"] >= 0).all()

orders["revenue_inr"] = orders["quantity"] * orders["unit_price_inr"]
orders["cost_inr"] = orders["quantity"] * orders["unit_cost_inr"]
orders["gross_profit_inr"] = orders["revenue_inr"] - orders["cost_inr"]
orders["month"] = orders["order_date"].dt.to_period("M").astype(str)

monthly = orders.groupby("month", as_index=False).agg(
    orders=("order_id", "count"),
    revenue_inr=("revenue_inr", "sum"),
    gross_profit_inr=("gross_profit_inr", "sum"),
)
category = orders.groupby("category", as_index=False).agg(
    revenue_inr=("revenue_inr", "sum"),
    gross_profit_inr=("gross_profit_inr", "sum"),
).sort_values("revenue_inr", ascending=False)
region = orders.groupby("region", as_index=False).agg(
    revenue_inr=("revenue_inr", "sum"),
).sort_values("revenue_inr", ascending=False)

total_revenue = int(orders["revenue_inr"].sum())
total_profit = int(orders["gross_profit_inr"].sum())
assert len(orders) == 12
assert total_revenue == 33869
assert total_profit == 15619
assert monthly["revenue_inr"].tolist() == [6990, 9986, 16893]
assert category.iloc[0]["category"] == "Electronics"
assert region.iloc[0]["region"] == "West"

print(f"Rows analyzed: {len(orders)}")
print(f"Total revenue (INR): {total_revenue:,}")
print(f"Gross profit (INR): {total_profit:,}")
print("\nMonthly summary:")
print(monthly.to_string(index=False, formatters={
    "revenue_inr": lambda x: f"{x:,.0f}",
    "gross_profit_inr": lambda x: f"{x:,.0f}",
}))
print("\nRevenue by category:")
print(category.to_string(index=False, formatters={
    "revenue_inr": lambda x: f"{x:,.0f}",
    "gross_profit_inr": lambda x: f"{x:,.0f}",
}))
print("\nRevenue by region:")
print(region.to_string(index=False, formatters={"revenue_inr": lambda x: f"{x:,.0f}"}))

fig, ax = plt.subplots(figsize=(7.2, 3.6))
ax.bar(monthly["month"], monthly["revenue_inr"])
ax.set_title("Synthetic retail revenue by month")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (INR)")
ax.grid(axis="y", alpha=0.25)
fig.tight_layout()
fig.savefig(CHART, dpi=180)
print(f"\nChart saved: {CHART.relative_to(ROOT)}")
print("All assertions: PASS")

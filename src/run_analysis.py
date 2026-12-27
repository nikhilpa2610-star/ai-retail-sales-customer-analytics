"""Recompute headline KPIs from data/retail_orders.csv and print them. Full model training: notebooks/analysis.ipynb logic in README."""
import pandas as pd, json, pathlib
base=pathlib.Path(__file__).resolve().parents[1]
df=pd.read_csv(base/"data/retail_orders.csv",parse_dates=["order_date"])
print(f"Orders: {len(df):,} | Customers: {df.customer_id.nunique():,} | Revenue: ₹{df.revenue.sum():,.0f} | AOV: ₹{df.revenue.mean():,.0f}")
print(df.groupby("category").revenue.sum().sort_values(ascending=False))
print((base/"data/metrics.json").read_text())

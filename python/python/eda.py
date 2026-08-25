import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

FILE = BASE_DIR / "data" / "processed" / "fact_sales.csv"


df = pd.read_csv(FILE)

df["order_date"] = pd.to_datetime(
    df["order_date"]
)


# Only delivered orders
sales = df[
    df["order_status"] == "Delivered"
]


print("=" * 60)
print("E-COMMERCE SALES ANALYSIS")
print("=" * 60)


# ==========================================
# KPI
# ==========================================

revenue = sales["net_sales"].sum()

profit = sales["profit"].sum()

orders = sales["order_id"].nunique()

customers = sales["customer_id"].nunique()

units = sales["quantity"].sum()

aov = revenue / orders

margin = profit / revenue


print("\nBUSINESS KPIs")

print(f"Revenue          : ₹{revenue:,.2f}")
print(f"Profit           : ₹{profit:,.2f}")
print(f"Profit Margin    : {margin:.2%}")
print(f"Orders           : {orders:,}")
print(f"Customers        : {customers:,}")
print(f"Units Sold       : {units:,}")
print(f"Average Order    : ₹{aov:,.2f}")


# ==========================================
# CATEGORY
# ==========================================

print("\nTOP CATEGORIES")

category = (
    sales
    .groupby("category")
    .agg(
        revenue=("net_sales", "sum"),
        profit=("profit", "sum"),
        units=("quantity", "sum")
    )
    .sort_values(
        "revenue",
        ascending=False
    )
)

print(category.round(2))


# ==========================================
# CITY
# ==========================================

print("\nTOP CITIES")

city = (
    sales
    .groupby("city")
    .agg(
        revenue=("net_sales", "sum"),
        profit=("profit", "sum"),
        orders=("order_id", "nunique")
    )
    .sort_values(
        "revenue",
        ascending=False
    )
)

print(city.round(2))


# ==========================================
# CHANNEL
# ==========================================

print("\nSALES CHANNEL")

channel = (
    sales
    .groupby("sales_channel")
    .agg(
        revenue=("net_sales", "sum"),
        profit=("profit", "sum"),
        orders=("order_id", "nunique")
    )
    .sort_values(
        "revenue",
        ascending=False
    )
)

print(channel.round(2))


# ==========================================
# MONTHLY TREND
# ==========================================

print("\nMONTHLY SALES")

sales["month"] = (
    sales["order_date"]
    .dt.to_period("M")
    .astype(str)
)

monthly = (
    sales
    .groupby("month")
    .agg(
        revenue=("net_sales", "sum"),
        profit=("profit", "sum"),
        orders=("order_id", "nunique")
    )
)

print(monthly.round(2))


print("\nAnalysis completed.")
import pandas as pd
from pathlib import Path


# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# LOAD RAW DATA
# ==========================================

print("Loading raw datasets...")

customers = pd.read_csv(
    RAW_DIR / "customers.csv"
)

products = pd.read_csv(
    RAW_DIR / "products.csv"
)

orders = pd.read_csv(
    RAW_DIR / "orders.csv"
)

order_items = pd.read_csv(
    RAW_DIR / "order_items.csv"
)


# ==========================================
# DISPLAY RAW DATA INFORMATION
# ==========================================

print("\n========== RAW DATA INFO ==========")

print(f"Customers    : {len(customers):,}")
print(f"Products     : {len(products):,}")
print(f"Orders       : {len(orders):,}")
print(f"Order Items  : {len(order_items):,}")


# ==========================================
# DATA TYPE CONVERSION
# ==========================================

customers["signup_date"] = pd.to_datetime(
    customers["signup_date"],
    errors="coerce"
)

orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
)


# ==========================================
# REMOVE DUPLICATES
# ==========================================

customers = customers.drop_duplicates(
    subset=["customer_id"]
)

products = products.drop_duplicates(
    subset=["product_id"]
)

orders = orders.drop_duplicates(
    subset=["order_id"]
)

order_items = order_items.drop_duplicates()


# ==========================================
# HANDLE MISSING VALUES
# ==========================================

customers["email"] = customers["email"].fillna(
    "unknown@example.com"
)

customers["segment"] = customers["segment"].fillna(
    "Unknown"
)

products["category"] = products["category"].fillna(
    "Unknown"
)

orders["payment_method"] = orders["payment_method"].fillna(
    "Unknown"
)

orders["sales_channel"] = orders["sales_channel"].fillna(
    "Unknown"
)


# ==========================================
# NUMERIC VALIDATION
# ==========================================

order_items["quantity"] = pd.to_numeric(
    order_items["quantity"],
    errors="coerce"
)

order_items["unit_price"] = pd.to_numeric(
    order_items["unit_price"],
    errors="coerce"
)

order_items["discount"] = pd.to_numeric(
    order_items["discount"],
    errors="coerce"
)


# ==========================================
# REMOVE INVALID RECORDS
# ==========================================

order_items = order_items[
    (order_items["quantity"] > 0)
    &
    (order_items["unit_price"] >= 0)
    &
    (order_items["discount"] >= 0)
    &
    (order_items["discount"] <= 1)
]


# ==========================================
# CREATE PROCESSED DATA
# ==========================================

customers.to_csv(
    PROCESSED_DIR / "customers_clean.csv",
    index=False
)

products.to_csv(
    PROCESSED_DIR / "products_clean.csv",
    index=False
)

orders.to_csv(
    PROCESSED_DIR / "orders_clean.csv",
    index=False
)

order_items.to_csv(
    PROCESSED_DIR / "order_items_clean.csv",
    index=False
)


# ==========================================
# CREATE ANALYTICAL FACT TABLE
# ==========================================

print("\nCreating fact_sales table...")

fact_sales = (
    order_items
    .merge(
        orders,
        on="order_id",
        how="inner"
    )
    .merge(
        customers[
            [
                "customer_id",
                "city",
                "state",
                "segment"
            ]
        ],
        on="customer_id",
        how="left"
    )
    .merge(
        products,
        on="product_id",
        how="left"
    )
)


# ==========================================
# BUSINESS CALCULATIONS
# ==========================================

fact_sales["gross_sales"] = (
    fact_sales["quantity"]
    *
    fact_sales["unit_price"]
)


fact_sales["discount_amount"] = (
    fact_sales["gross_sales"]
    *
    fact_sales["discount"]
)


fact_sales["net_sales"] = (
    fact_sales["gross_sales"]
    -
    fact_sales["discount_amount"]
)


fact_sales["cost"] = (
    fact_sales["quantity"]
    *
    fact_sales["cost_price"]
)


fact_sales["profit"] = (
    fact_sales["net_sales"]
    -
    fact_sales["cost"]
)


fact_sales["profit_margin"] = (
    fact_sales["profit"]
    /
    fact_sales["net_sales"]
).fillna(0)


# ==========================================
# MONTH COLUMN
# ==========================================

fact_sales["month"] = (
    fact_sales["order_date"]
    .dt.to_period("M")
    .astype(str)
)


# ==========================================
# SAVE FACT TABLE
# ==========================================

fact_sales.to_csv(
    PROCESSED_DIR / "fact_sales.csv",
    index=False
)


# ==========================================
# FINAL SUMMARY
# ==========================================

print("\n==========================================")
print("DATA CLEANING COMPLETED SUCCESSFULLY")
print("==========================================")

print(f"Customers      : {len(customers):,}")
print(f"Products       : {len(products):,}")
print(f"Orders         : {len(orders):,}")
print(f"Order Items    : {len(order_items):,}")
print(f"Fact Sales     : {len(fact_sales):,}")

print("\nProcessed files created:")
print("customers_clean.csv")
print("products_clean.csv")
print("orders_clean.csv")
print("order_items_clean.csv")
print("fact_sales.csv")
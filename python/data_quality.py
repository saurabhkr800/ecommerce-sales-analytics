import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"


print("=" * 60)
print("DATA QUALITY CHECK")
print("=" * 60)


# ==========================================
# LOAD DATA
# ==========================================

customers = pd.read_csv(
    PROCESSED_DIR / "customers_clean.csv"
)

products = pd.read_csv(
    PROCESSED_DIR / "products_clean.csv"
)

orders = pd.read_csv(
    PROCESSED_DIR / "orders_clean.csv"
)

order_items = pd.read_csv(
    PROCESSED_DIR / "order_items_clean.csv"
)

fact_sales = pd.read_csv(
    PROCESSED_DIR / "fact_sales.csv"
)


# ==========================================
# 1. DUPLICATE CHECK
# ==========================================

print("\n1. DUPLICATE CHECK")

print(
    "Customer duplicates:",
    customers["customer_id"].duplicated().sum()
)

print(
    "Product duplicates:",
    products["product_id"].duplicated().sum()
)

print(
    "Order duplicates:",
    orders["order_id"].duplicated().sum()
)


# ==========================================
# 2. NULL CHECK
# ==========================================

print("\n2. NULL CHECK")

print("\nCustomers:")
print(customers.isnull().sum())

print("\nProducts:")
print(products.isnull().sum())

print("\nOrders:")
print(orders.isnull().sum())


# ==========================================
# 3. NEGATIVE VALUE CHECK
# ==========================================

print("\n3. NEGATIVE VALUE CHECK")

print(
    "Negative quantity:",
    (order_items["quantity"] < 0).sum()
)

print(
    "Negative price:",
    (order_items["unit_price"] < 0).sum()
)

print(
    "Negative discount:",
    (order_items["discount"] < 0).sum()
)


# ==========================================
# 4. ORDER STATUS CHECK
# ==========================================

print("\n4. ORDER STATUS CHECK")

valid_status = [
    "Delivered",
    "Cancelled",
    "Returned"
]

invalid_status = (
    ~orders["order_status"]
    .isin(valid_status)
).sum()

print(
    "Invalid order statuses:",
    invalid_status
)


# ==========================================
# 5. REFERENTIAL INTEGRITY
# ==========================================

print("\n5. REFERENTIAL INTEGRITY")

invalid_customer_ids = (
    ~orders["customer_id"]
    .isin(customers["customer_id"])
).sum()

invalid_product_ids = (
    ~order_items["product_id"]
    .isin(products["product_id"])
).sum()

invalid_order_ids = (
    ~order_items["order_id"]
    .isin(orders["order_id"])
).sum()


print(
    "Invalid customer references:",
    invalid_customer_ids
)

print(
    "Invalid product references:",
    invalid_product_ids
)

print(
    "Invalid order references:",
    invalid_order_ids
)


# ==========================================
# 6. BUSINESS METRICS VALIDATION
# ==========================================

print("\n6. BUSINESS METRICS VALIDATION")

calculated_net_sales = (
    fact_sales["gross_sales"]
    -
    fact_sales["discount_amount"]
)

difference = (
    fact_sales["net_sales"]
    -
    calculated_net_sales
).abs().sum()

print(
    "Net sales calculation difference:",
    difference
)


# ==========================================
# FINAL RESULT
# ==========================================

print("\n" + "=" * 60)

if (
    customers["customer_id"].duplicated().sum() == 0
    and products["product_id"].duplicated().sum() == 0
    and orders["order_id"].duplicated().sum() == 0
    and invalid_customer_ids == 0
    and invalid_product_ids == 0
    and invalid_order_ids == 0
    and invalid_status == 0
    and difference < 0.01
):
    print("ALL DATA QUALITY CHECKS PASSED")
else:
    print("DATA QUALITY ISSUES FOUND")

print("=" * 60)
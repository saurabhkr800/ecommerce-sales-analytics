import os
from pathlib import Path

import pandas as pd
import psycopg2
from dotenv import load_dotenv


# =========================================
# PATH
# =========================================

BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DIR = BASE_DIR / "data" / "processed"


# =========================================
# ENV
# =========================================

load_dotenv(BASE_DIR / ".env")


# =========================================
# DATABASE CONNECTION
# =========================================

connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cursor = connection.cursor()

print("PostgreSQL connection successful!")


# =========================================
# LOAD CSV FILES
# =========================================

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


# =========================================
# CLEAR STAGING TABLES
# =========================================

cursor.execute(
    "TRUNCATE TABLE staging.order_items;"
)

cursor.execute(
    "TRUNCATE TABLE staging.orders;"
)

cursor.execute(
    "TRUNCATE TABLE staging.products;"
)

cursor.execute(
    "TRUNCATE TABLE staging.customers;"
)


# =========================================
# CUSTOMERS
# =========================================

print("Loading customers...")

for _, row in customers.iterrows():

    cursor.execute(
        """
        INSERT INTO staging.customers
        (
            customer_id,
            customer_name,
            email,
            city,
            state,
            signup_date,
            segment
        )
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            row["customer_id"],
            row["customer_name"],
            row["email"],
            row["city"],
            row["state"],
            row["signup_date"],
            row["segment"]
        )
    )


# =========================================
# PRODUCTS
# =========================================

print("Loading products...")

for _, row in products.iterrows():

    cursor.execute(
        """
        INSERT INTO staging.products
        (
            product_id,
            product_name,
            category,
            cost_price,
            selling_price
        )
        VALUES (%s,%s,%s,%s,%s)
        """,
        (
            row["product_id"],
            row["product_name"],
            row["category"],
            row["cost_price"],
            row["selling_price"]
        )
    )


# =========================================
# ORDERS
# =========================================

print("Loading orders...")

for _, row in orders.iterrows():

    cursor.execute(
        """
        INSERT INTO staging.orders
        (
            order_id,
            customer_id,
            order_date,
            payment_method,
            order_status,
            sales_channel
        )
        VALUES (%s,%s,%s,%s,%s,%s)
        """,
        (
            row["order_id"],
            row["customer_id"],
            row["order_date"],
            row["payment_method"],
            row["order_status"],
            row["sales_channel"]
        )
    )


# =========================================
# ORDER ITEMS
# =========================================

print("Loading order items...")

for _, row in order_items.iterrows():

    cursor.execute(
        """
        INSERT INTO staging.order_items
        (
            order_id,
            product_id,
            quantity,
            unit_price,
            discount
        )
        VALUES (%s,%s,%s,%s,%s)
        """,
        (
            row["order_id"],
            row["product_id"],
            row["quantity"],
            row["unit_price"],
            row["discount"]
        )
    )


connection.commit()

print()
print("=" * 50)
print("STAGING ETL COMPLETED SUCCESSFULLY")
print("=" * 50)


cursor.close()
connection.close()
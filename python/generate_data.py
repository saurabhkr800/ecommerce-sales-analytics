import pandas as pd
import numpy as np
from faker import Faker
import random
from pathlib import Path
from datetime import date

fake = Faker("en_IN")
np.random.seed(42)
random.seed(42)

# Project root
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)


# =========================
# 1. CUSTOMERS
# =========================

customers = []

cities = [
    ("Bengaluru", "Karnataka"),
    ("Mumbai", "Maharashtra"),
    ("Delhi", "Delhi"),
    ("Hyderabad", "Telangana"),
    ("Pune", "Maharashtra"),
    ("Chennai", "Tamil Nadu"),
    ("Kolkata", "West Bengal"),
    ("Ahmedabad", "Gujarat"),
    ("Jaipur", "Rajasthan"),
    ("Lucknow", "Uttar Pradesh")
]

segments = [
    "Consumer",
    "Corporate",
    "Small Business"
]

for i in range(1, 1001):

    city, state = random.choice(cities)

    customers.append({
        "customer_id": f"C{i:05d}",
        "customer_name": fake.name(),
        "email": fake.email(),
        "city": city,
        "state": state,
        "signup_date": fake.date_between(
            start_date=date(2024, 1, 1),
            end_date=date(2025, 12, 31)
        ),
        "segment": random.choice(segments)
    })

customers_df = pd.DataFrame(customers)

customers_df.to_csv(
    RAW_DIR / "customers.csv",
    index=False
)


# =========================
# 2. PRODUCTS
# =========================

product_data = [
    ("Laptop", "Electronics"),
    ("Smartphone", "Electronics"),
    ("Headphones", "Electronics"),
    ("Monitor", "Electronics"),
    ("Keyboard", "Electronics"),
    ("Mouse", "Electronics"),

    ("Mixer", "Home & Kitchen"),
    ("Air Fryer", "Home & Kitchen"),
    ("Coffee Maker", "Home & Kitchen"),
    ("Vacuum Cleaner", "Home & Kitchen"),

    ("T-Shirt", "Fashion"),
    ("Jeans", "Fashion"),
    ("Sneakers", "Fashion"),
    ("Jacket", "Fashion"),

    ("Face Wash", "Beauty"),
    ("Shampoo", "Beauty"),
    ("Perfume", "Beauty"),
    ("Moisturizer", "Beauty"),

    ("Cricket Bat", "Sports"),
    ("Football", "Sports"),
    ("Yoga Mat", "Sports"),
    ("Dumbbells", "Sports"),
    ("Running Shoes", "Sports")
]

products = []

for i in range(1, 181):

    product_name, category = random.choice(product_data)

    cost_price = round(
        np.random.uniform(200, 50000),
        2
    )

    selling_price = round(
        cost_price * np.random.uniform(1.15, 1.60),
        2
    )

    products.append({
        "product_id": f"P{i:05d}",
        "product_name": f"{product_name} {i}",
        "category": category,
        "cost_price": cost_price,
        "selling_price": selling_price
    })

products_df = pd.DataFrame(products)

products_df.to_csv(
    RAW_DIR / "products.csv",
    index=False
)


# =========================
# 3. ORDERS
# =========================

orders = []

payment_methods = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Net Banking",
    "COD"
]

order_statuses = [
    "Delivered",
    "Cancelled",
    "Returned"
]

sales_channels = [
    "Website",
    "Mobile App",
    "Marketplace"
]

for i in range(1, 7001):

    orders.append({
        "order_id": f"O{i:06d}",
        "customer_id": random.choice(
            customers_df["customer_id"].tolist()
        ),
        "order_date": fake.date_between(
            start_date=date(2025, 1, 1),
            end_date=date(2025, 12, 31)
        ),
        "payment_method": random.choice(
            payment_methods
        ),
        "order_status": random.choices(
            order_statuses,
            weights=[85, 9, 6]
        )[0],
        "sales_channel": random.choice(
            sales_channels
        )
    })

orders_df = pd.DataFrame(orders)

orders_df.to_csv(
    RAW_DIR / "orders.csv",
    index=False
)


# =========================
# 4. ORDER ITEMS
# =========================

order_items = []

for order_id in orders_df["order_id"]:

    number_of_products = random.randint(1, 4)

    selected_products = products_df.sample(
        number_of_products
    )

    for _, product in selected_products.iterrows():

        quantity = random.randint(1, 3)

        discount = random.choice([
            0,
            0.05,
            0.10,
            0.15,
            0.20
        ])

        order_items.append({
            "order_id": order_id,
            "product_id": product["product_id"],
            "quantity": quantity,
            "unit_price": product["selling_price"],
            "discount": discount
        })


order_items_df = pd.DataFrame(order_items)

order_items_df.to_csv(
    RAW_DIR / "order_items.csv",
    index=False
)


# =========================
# COMPLETED
# =========================

print("=" * 50)
print("DATA GENERATION COMPLETED")
print("=" * 50)

print(f"Customers     : {len(customers_df)}")
print(f"Products      : {len(products_df)}")
print(f"Orders        : {len(orders_df)}")
print(f"Order Items   : {len(order_items_df)}")

print("\nFiles created:")
print("customers.csv")
print("products.csv")
print("orders.csv")
print("order_items.csv")
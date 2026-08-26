import os
import psycopg2
from pathlib import Path
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cursor = connection.cursor()


print("Loading customer dimension...")


cursor.execute("""
    INSERT INTO analytics.dim_customer
    (
        customer_id,
        customer_name,
        email,
        city,
        state,
        signup_date,
        segment
    )
    SELECT
        customer_id,
        customer_name,
        email,
        city,
        state,
        signup_date,
        segment
    FROM staging.customers
    ON CONFLICT (customer_id)
    DO NOTHING;
""")


print("Loading product dimension...")


cursor.execute("""
    INSERT INTO analytics.dim_product
    (
        product_id,
        product_name,
        category,
        cost_price,
        selling_price
    )
    SELECT
        product_id,
        product_name,
        category,
        cost_price,
        selling_price
    FROM staging.products
    ON CONFLICT (product_id)
    DO NOTHING;
""")


connection.commit()

print()
print("Dimension tables loaded successfully!")


cursor.close()
connection.close()
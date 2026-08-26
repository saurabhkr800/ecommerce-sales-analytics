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


print("Loading fact_sales...")


cursor.execute("""
    INSERT INTO analytics.fact_sales
    (
        order_id,
        customer_key,
        product_key,
        date_key,
        quantity,
        unit_price,
        discount,
        gross_sales,
        discount_amount,
        net_sales,
        cost,
        profit,
        profit_margin,
        payment_method,
        order_status,
        sales_channel
    )

    SELECT
        oi.order_id,

        c.customer_key,

        p.product_key,

        TO_CHAR(
            o.order_date,
            'YYYYMMDD'
        )::INTEGER,

        oi.quantity,

        oi.unit_price,

        oi.discount,

        oi.quantity * oi.unit_price,

        oi.quantity *
        oi.unit_price *
        oi.discount,

        (
            oi.quantity * oi.unit_price
        )
        -
        (
            oi.quantity *
            oi.unit_price *
            oi.discount
        ),

        oi.quantity * p.cost_price,

        (
            oi.quantity * oi.unit_price
        )
        -
        (
            oi.quantity *
            oi.unit_price *
            oi.discount
        )
        -
        (
            oi.quantity * p.cost_price
        ),

        (
            (
                oi.quantity * oi.unit_price
            )
            -
            (
                oi.quantity *
                oi.unit_price *
                oi.discount
            )
            -
            (
                oi.quantity *
                p.cost_price
            )
        )
        /
        NULLIF(
            (
                oi.quantity * oi.unit_price
            )
            -
            (
                oi.quantity *
                oi.unit_price *
                oi.discount
            ),
            0
        ),

        o.payment_method,

        o.order_status,

        o.sales_channel

    FROM staging.order_items oi

    INNER JOIN staging.orders o
        ON oi.order_id = o.order_id

    INNER JOIN analytics.dim_customer c
        ON o.customer_id = c.customer_id

    INNER JOIN analytics.dim_product p
        ON oi.product_id = p.product_id;
""")


connection.commit()


print("Fact table loaded successfully!")


cursor.close()
connection.close()
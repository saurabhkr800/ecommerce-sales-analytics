CREATE SCHEMA IF NOT EXISTS analytics;


-- =========================================
-- CUSTOMER DIMENSION
-- =========================================

CREATE TABLE analytics.dim_customer (
    customer_key SERIAL PRIMARY KEY,
    customer_id VARCHAR(20) UNIQUE NOT NULL,
    customer_name VARCHAR(100),
    email VARCHAR(150),
    city VARCHAR(100),
    state VARCHAR(100),
    signup_date DATE,
    segment VARCHAR(50)
);


-- =========================================
-- PRODUCT DIMENSION
-- =========================================

CREATE TABLE analytics.dim_product (
    product_key SERIAL PRIMARY KEY,
    product_id VARCHAR(20) UNIQUE NOT NULL,
    product_name VARCHAR(150),
    category VARCHAR(100),
    cost_price NUMERIC(12,2),
    selling_price NUMERIC(12,2)
);


-- =========================================
-- DATE DIMENSION
-- =========================================

CREATE TABLE analytics.dim_date (
    date_key INTEGER PRIMARY KEY,
    full_date DATE UNIQUE NOT NULL,
    year INTEGER,
    quarter INTEGER,
    month INTEGER,
    month_name VARCHAR(20),
    week INTEGER,
    day INTEGER
);


-- =========================================
-- FACT SALES
-- =========================================

CREATE TABLE analytics.fact_sales (
    sales_key BIGSERIAL PRIMARY KEY,

    order_id VARCHAR(20) NOT NULL,

    customer_key INTEGER
        REFERENCES analytics.dim_customer(customer_key),

    product_key INTEGER
        REFERENCES analytics.dim_product(product_key),

    date_key INTEGER
        REFERENCES analytics.dim_date(date_key),

    quantity INTEGER,

    unit_price NUMERIC(12,2),

    discount NUMERIC(5,4),

    gross_sales NUMERIC(15,2),

    discount_amount NUMERIC(15,2),

    net_sales NUMERIC(15,2),

    cost NUMERIC(15,2),

    profit NUMERIC(15,2),

    profit_margin NUMERIC(8,4),

    payment_method VARCHAR(50),

    order_status VARCHAR(30),

    sales_channel VARCHAR(50)
);
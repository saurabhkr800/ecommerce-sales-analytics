CREATE SCHEMA IF NOT EXISTS staging;

DROP TABLE IF EXISTS staging.order_items;
DROP TABLE IF EXISTS staging.orders;
DROP TABLE IF EXISTS staging.products;
DROP TABLE IF EXISTS staging.customers;


CREATE TABLE staging.customers (
    customer_id VARCHAR(20),
    customer_name VARCHAR(100),
    email VARCHAR(150),
    city VARCHAR(100),
    state VARCHAR(100),
    signup_date DATE,
    segment VARCHAR(50)
);


CREATE TABLE staging.products (
    product_id VARCHAR(20),
    product_name VARCHAR(150),
    category VARCHAR(100),
    cost_price NUMERIC(12,2),
    selling_price NUMERIC(12,2)
);


CREATE TABLE staging.orders (
    order_id VARCHAR(20),
    customer_id VARCHAR(20),
    order_date DATE,
    payment_method VARCHAR(50),
    order_status VARCHAR(30),
    sales_channel VARCHAR(50)
);


CREATE TABLE staging.order_items (
    order_id VARCHAR(20),
    product_id VARCHAR(20),
    quantity INTEGER,
    unit_price NUMERIC(12,2),
    discount NUMERIC(5,4)
);
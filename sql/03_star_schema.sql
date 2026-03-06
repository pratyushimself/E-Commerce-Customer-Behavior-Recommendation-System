USE DATABASE ECOMMERCE_DB;
USE SCHEMA ANALYTICS;

CREATE OR REPLACE TABLE DIM_CUSTOMERS AS
SELECT
    customer_id,
    customer_unique_id,
    customer_city,
    customer_state
FROM ECOMMERCE_DB.RAW.CUSTOMERS_RAW;

CREATE OR REPLACE TABLE DIM_PRODUCTS AS
SELECT
    product_id,
    product_category_name,
    product_weight_g,
    product_length_cm,
    product_height_cm,
    product_width_cm
FROM ECOMMERCE_DB.RAW.PRODUCTS_RAW;

CREATE OR REPLACE TABLE FACT_SALES AS
SELECT
    oi.order_id,
    o.customer_id,
    oi.product_id,
    o.order_purchase_timestamp,
    oi.price,
    oi.freight_value,
    (oi.price + oi.freight_value) AS total_amount
FROM ECOMMERCE_DB.RAW.ORDER_ITEMS_RAW oi
JOIN ECOMMERCE_DB.RAW.ORDERS_RAW o
    ON oi.order_id = o.order_id;
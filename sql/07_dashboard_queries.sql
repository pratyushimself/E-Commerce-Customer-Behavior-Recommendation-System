USE DATABASE ECOMMERCE_DB;
USE SCHEMA ANALYTICS;

SELECT ROUND(SUM(total_amount),2) AS total_revenue
FROM FACT_SALES;

SELECT COUNT(DISTINCT order_id) AS total_orders
FROM FACT_SALES;

SELECT ROUND(SUM(total_amount) / COUNT(DISTINCT order_id),2) AS avg_order_value
FROM FACT_SALES;

SELECT 
    DATE_TRUNC('MONTH', order_purchase_timestamp) AS month,
    ROUND(SUM(total_amount),2) AS revenue
FROM FACT_SALES
GROUP BY month
ORDER BY month;

SELECT 
    product_id,
    ROUND(SUM(total_amount),2) AS revenue
FROM FACT_SALES
GROUP BY product_id
ORDER BY revenue DESC
LIMIT 10;

SELECT 
    customer_id,
    ROUND(SUM(total_amount),2) AS revenue
FROM FACT_SALES
GROUP BY customer_id
ORDER BY revenue DESC
LIMIT 10;
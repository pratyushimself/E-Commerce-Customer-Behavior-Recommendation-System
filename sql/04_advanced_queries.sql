USE DATABASE ECOMMERCE_DB;
USE SCHEMA ANALYTICS;

WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('MONTH', order_purchase_timestamp) AS month,
        SUM(total_amount) AS revenue
    FROM FACT_SALES
    GROUP BY 1
)
SELECT *
FROM monthly_revenue
ORDER BY month;

SELECT *
FROM (
    SELECT
        customer_id,
        SUM(total_amount) AS total_spent,
        RANK() OVER (ORDER BY SUM(total_amount) DESC) AS rank_position
    FROM FACT_SALES
    GROUP BY customer_id
)
WHERE rank_position <= 10;

SELECT
    DATE_TRUNC('MONTH', order_purchase_timestamp) AS month,
    SUM(total_amount) AS monthly_revenue,
    SUM(SUM(total_amount)) OVER (
        ORDER BY DATE_TRUNC('MONTH', order_purchase_timestamp)
    ) AS cumulative_revenue
FROM FACT_SALES
GROUP BY 1
ORDER BY month;
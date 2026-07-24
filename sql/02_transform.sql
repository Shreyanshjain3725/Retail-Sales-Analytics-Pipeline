-- Retail Sales Analytics Pipeline - Data Transformations & Views (Gold Layer)
USE retail_analytics;

-- 1. Monthly Revenue View
CREATE OR REPLACE VIEW gold_monthly_revenue AS
SELECT 
    DATE_FORMAT(date, '%Y-%m') AS sale_month,
    SUM(total_amount) AS revenue,
    COUNT(DISTINCT transaction_id) AS total_transactions
FROM fact_sales
GROUP BY DATE_FORMAT(date, '%Y-%m')
ORDER BY sale_month;

-- 2. Top-Selling Products View
CREATE OR REPLACE VIEW gold_top_products AS
SELECT 
    p.product_id,
    p.category,
    SUM(s.quantity) AS units_sold,
    SUM(s.total_amount) AS total_revenue
FROM fact_sales s
JOIN dim_product p ON s.product_id = p.product_id
GROUP BY p.product_id, p.category
ORDER BY total_revenue DESC;

-- 3. Customer Purchase Trends View (Repeat vs One-time)
CREATE OR REPLACE VIEW gold_customer_trends AS
SELECT 
    customer_id,
    COUNT(transaction_id) AS num_purchases,
    SUM(total_amount) AS lifetime_value,
    MIN(date) AS first_purchase_date,
    MAX(date) AS last_purchase_date
FROM fact_sales
GROUP BY customer_id;

-- 4. Category-Wise Sales View
CREATE OR REPLACE VIEW gold_category_sales AS
SELECT 
    p.category,
    SUM(s.total_amount) AS category_revenue,
    SUM(s.quantity) AS category_units,
    ROUND(AVG(s.total_amount), 2) AS avg_transaction_value
FROM fact_sales s
JOIN dim_product p ON s.product_id = p.product_id
GROUP BY p.category
ORDER BY category_revenue DESC;

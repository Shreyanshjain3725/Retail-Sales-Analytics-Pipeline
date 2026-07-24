-- Sample Queries for Ad-Hoc Analytics and KPI Reporting
USE retail_analytics;

-- Q1: What is the average order value (AOV) across all sales?
SELECT 
    ROUND(AVG(total_amount), 2) AS average_order_value 
FROM fact_sales;

-- Q2: Find the top 3 best-selling product categories by revenue
SELECT 
    category,
    category_revenue
FROM gold_category_sales
LIMIT 3;

-- Q3: Analyze repeat customers (Customers with more than 1 purchase)
SELECT 
    COUNT(*) AS total_customers,
    SUM(CASE WHEN num_purchases > 1 THEN 1 ELSE 0 END) AS repeat_customers,
    ROUND((SUM(CASE WHEN num_purchases > 1 THEN 1 ELSE 0 END) / COUNT(*)) * 100, 2) AS repeat_customer_rate
FROM gold_customer_trends;

-- Q4: Trace monthly revenue growth
SELECT 
    sale_month, 
    revenue 
FROM gold_monthly_revenue;

-- Q5: Identify anomalies (e.g., negative quantities representing returns, if not filtered out)
SELECT * FROM fact_sales WHERE quantity < 0;

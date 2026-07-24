-- Retail Sales Analytics Pipeline - Database Schema (Bronze/Silver Layer)
-- This assumes a MySQL database environment

CREATE DATABASE IF NOT EXISTS retail_analytics;
USE retail_analytics;

-- Drop existing tables to ensure a clean slate if re-running
DROP TABLE IF EXISTS fact_sales;
DROP TABLE IF EXISTS dim_product;
DROP TABLE IF EXISTS dim_customer;

-- ==========================================
-- DIMENSION TABLES (Silver Layer)
-- ==========================================

CREATE TABLE dim_customer (
    customer_id INT PRIMARY KEY,
    -- additional customer attributes could be added here later (segment, geography, etc.)
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE dim_product (
    product_id VARCHAR(50) PRIMARY KEY,
    category VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ==========================================
-- FACT TABLE (Silver Layer)
-- ==========================================

CREATE TABLE fact_sales (
    transaction_id VARCHAR(50) PRIMARY KEY,
    date DATE NOT NULL,
    customer_id INT,
    product_id VARCHAR(50),
    quantity INT,
    unit_price DECIMAL(10, 2),
    total_amount DECIMAL(12, 2) GENERATED ALWAYS AS (quantity * unit_price) STORED,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (customer_id) REFERENCES dim_customer(customer_id),
    FOREIGN KEY (product_id) REFERENCES dim_product(product_id)
);

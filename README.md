<div align="center">
  <h1>Retail Sales Analytics Pipeline</h1>
  <p>An end-to-end data engineering pipeline featuring a Medallion Architecture, CI/CD automation, and business-ready analytics.</p>

  [![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
  [![Pandas](https://img.shields.io/badge/Pandas-2.2+-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
  [![MySQL](https://img.shields.io/badge/MySQL-8.0+-4479A1?style=for-the-badge&logo=mysql&logoColor=white)](https://www.mysql.com/)
  [![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-Automation-2088FF?style=for-the-badge&logo=github-actions&logoColor=white)](https://github.com/features/actions)

  <h3><a href="https://shreyanshjain3725.github.io/Retail-Sales-Analytics-Pipeline/">🔴 View Live Web Dashboard</a></h3>
</div>

---

## 🚀 Problem Statement & Goal

Raw retail transaction data is often plagued with anomalies such as missing fields, duplicated records, and inconsistent formats. The goal of this pipeline is to process this raw unstructured data into an analytics-ready **Star Schema**. 

This pipeline models products and customers as **Dimensions** and transactions as **Facts**, providing a solid foundation for business intelligence tasks, such as tracking MRR (Monthly Recurring Revenue), finding top-selling items, and identifying repeat customer behaviors.

## 🏗 Architecture & Workflow

The pipeline strictly follows a modern ETL methodology distributed across Medallion layers (Bronze, Silver, Gold):

1. **Extract (Bronze)**: Ingests raw transactional data (`sales.csv`, `customers.csv`) mimicking a real retail environment.
2. **Transform (Silver)**: 
   - Handles missing categories algorithmically (e.g., median imputations).
   - Standardizes highly mixed date formats (`YYYY-MM-DD`, `DD/MM/YYYY`).
   - Normalizes flat data into dimensional models (`dim_customer`, `dim_product`, `fact_sales`).
3. **Load**: Safely performs physical manifestation of facts and dimensions into a **MySQL** database (configurable via SQLAlchemy).
4. **Analytics (Gold)**: Offline Python/Pandas logic generates high-level key performance indicators (KPIs).
5. **CI/CD & Reporting**: A **GitHub Actions** workflow runs daily to execute the pipeline. Upon completion, a Python engine physically renders the KPIs as an HTML dashboard which is automatically pushed to GitHub Pages.

> **Note on Scalability:** While this pipeline uses pandas for single-node execution, the logic maps directly to **dbt** transformations or distributed processing using **PySpark** or **Microsoft Fabric** for terabyte-scale environments.

## 📁 Project Structure

```text
Retail-Sales-Analytics-Pipeline/
├── .github/workflows/       # CI/CD pipelines (Automated daily runs & Deployment)
├── data/
│   ├── raw/                 # Bronze Layer: Raw datasets
│   └── processed/           # Silver/Gold Layer: Cleaned data artifacts
├── src/
│   ├── config.py            # Environment configurations (MySQL setup)
│   ├── data_generator.py    # Generates synthetic anomalous data
│   ├── extract.py           # Ingestion logic
│   ├── transform.py         # Star schema modeling & validation
│   ├── load.py              # SQLAlchemy MySQL loading strategy
│   ├── analytics.py         # Pandas-based KPI calculations
│   ├── visualize.py         # Matplotlib chart rendering
│   └── dashboard.py         # Generates the physical HTML Web Dashboard
├── sql/                     # dbt-style specific views & MySQL schema
├── main.py                  # Entry point for the core pipeline
├── requirements.txt         # Core dependencies
└── README.md
```

## ▶️ Setup & Local Execution

### 1. Install Dependencies
```bash
python -m venv venv
source venv/bin/activate       # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Generate Synthetic Data
This script simulates real-world disorganized data with missing values, dupes, and varied date formats:
```bash
python src/data_generator.py
```

### 3. Database Configuration (Optional)
If running MySQL locally, ensure the server is active. Configure credentials via an `.env` file at the root:
```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=retail_analytics
```

### 4. Run the ETL Pipeline
```bash
python main.py
```
After successful execution, check the `reports/` folder for visual KPIs. The script automatically renders a beautiful `index.html` file that serves as a BI Dashboard!

---

## 📈 Key Insights Addressed

1. **Revenue Trends**: Identifies growth via month-over-month (MoM) revenue aggregations.
2. **Category Performance**: Maps out the top-grossing categories vs. units sold.
3. **Data Quality Reliability**: Rejects an average of 4-6% of invalid records dynamically before they pollute BI tools.

---

## 🔥 Resume Bullets

Feel free to copy these directly to your resume under the Experience/Projects section for **Data Engineering** roles!

- **Architected an end-to-end Python/SQL ETL pipeline** to ingest, process, and normalize unstructured retail sales data into a Medallion-patterned Star Schema (fact & dimension tables).
- **Built automated CI/CD workflows using GitHub Actions** to trigger daily cloud execution of the pipeline, dynamically generating and deploying a live web dashboard (GitHub Pages) for business intelligence reporting.
- **Implemented rigorous data validation checks using Pandas** to handle implicit missing values, standardize varied date formats, and filter out duplicated/anomalous transactions, vastly improving data reliability for downstream consumers.
- **Integrated an offline Gold-layer analytics engine** utilizing Matplotlib and custom HTML bindings to visually map out Monthly Recurring Revenue (MRR), Top-Selling Products, and Customer Retention KPIs.

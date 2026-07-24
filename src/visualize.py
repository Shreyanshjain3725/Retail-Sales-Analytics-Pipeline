import matplotlib.pyplot as plt
import os
import logging
from .config import REPORTS_DIR

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def plot_visualizations(kpis: dict):
    """
    Generates and saves visual charts based on KPIs to the reports directory.
    """
    os.makedirs(REPORTS_DIR, exist_ok=True)
    logger.info("Generating visualization charts...")
    
    # 1. Plot Monthly Revenue
    monthly_rev = kpis['monthly_revenue']
    plt.figure(figsize=(10, 6))
    plt.plot(monthly_rev['sale_month'], monthly_rev['total_amount'], marker='o', linestyle='-', color='b')
    plt.title("Monthly Revenue Growth")
    plt.xlabel("Month")
    plt.ylabel("Revenue ($)")
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(REPORTS_DIR, "monthly_revenue.png"))
    plt.close()
    
    # 2. Plot Category Sales (Bar Chart)
    cat_sales = kpis['category_sales']
    plt.figure(figsize=(10, 6))
    plt.bar(cat_sales['category'], cat_sales['total_revenue'], color='orange')
    plt.title("Revenue by Product Category")
    plt.xlabel("Category")
    plt.ylabel("Revenue ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(REPORTS_DIR, "category_sales.png"))
    plt.close()
    
    logger.info(f"Visualizations saved successfully in {REPORTS_DIR}")

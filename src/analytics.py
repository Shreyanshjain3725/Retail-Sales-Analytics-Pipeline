import logging
import pandas as pd
from .extract import extract_data
from .transform import clean_data

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def generate_kpis(df: pd.DataFrame):
    """
    Simulates the Gold Layer analytics directly in Python (Pandas) 
    so the pipeline can generate reports even without MySQL running.
    """
    logger.info("Generating KPIs for Analytics...")
    
    # Needs quantity * unit_price
    df['total_amount'] = df['quantity'] * df['unit_price']
    
    # 1. Total Revenue
    total_rev = df['total_amount'].sum()
    
    # 2. Monthly Revenue
    df['sale_month'] = df['date'].dt.to_period('M')
    monthly_rev = df.groupby('sale_month')['total_amount'].sum().reset_index()
    monthly_rev['sale_month'] = monthly_rev['sale_month'].astype(str)
    
    # 3. Category Sales
    category_sales = df.groupby('category').agg(
        total_revenue=('total_amount', 'sum'),
        units_sold=('quantity', 'sum')
    ).reset_index().sort_values(by='total_revenue', ascending=False)
    
    return {
        'total_revenue': total_rev,
        'monthly_revenue': monthly_rev,
        'category_sales': category_sales
    }

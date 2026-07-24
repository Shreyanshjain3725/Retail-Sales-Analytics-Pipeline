import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Performs data cleaning:
    - Removes duplicates
    - Handles missing values
    - Standardizes date formats
    - Filters invalid quantities
    """
    logger.info("Starting data cleaning...")
    
    # 1. Drop duplicates
    initial_len = len(df)
    df = df.drop_duplicates(subset=['transaction_id'])
    logger.info(f"Removed {initial_len - len(df)} duplicate records based on transaction_id.")
    
    # 2. Handle missing categories and prices
    df['category'] = df['category'].fillna('Unknown')
    
    # Impute missing price with median by category
    df['unit_price'] = df.groupby('category')['unit_price'].transform(
        lambda x: x.fillna(x.median())
    )
    
    # 3. Standardize dates
    def parse_mixed_dates(d):
        try:
            # First try the standard format
            return pd.to_datetime(d, format='%Y-%m-%d')
        except ValueError:
            # Fallback for mixed formats (e.g. DD/MM/YYYY)
            return pd.to_datetime(d, format='%d/%m/%Y', errors='coerce')
            
    df['date'] = df['date'].apply(parse_mixed_dates)
    df = df.dropna(subset=['date']) # drop instances where date is completely invalid
    
    # 4. Filter invalid negative quantities (or flag them for review)
    # We will remove them for the core fact table to ensure clean analytics
    invalid_qty = len(df[df['quantity'] <= 0])
    logger.info(f"Found {invalid_qty} records with negative or zero quantity (returns/errors). Removing.")
    df = df[df['quantity'] > 0]
    
    logger.info("Data cleaning completed.")
    return df

def model_data(df: pd.DataFrame):
    """
    Transforms the flat DataFrame into dimensional tables.
    Returns a dictionary of DataFrames.
    """
    logger.info("Modeling data into star schema (Customers, Products, Sales)...")
    
    # 1. Dimension Table: Customers
    dim_customer = df[['customer_id']].drop_duplicates().reset_index(drop=True)
    
    # 2. Dimension Table: Products
    dim_product = df[['product_id', 'category']].drop_duplicates(subset=['product_id']).reset_index(drop=True)
    
    # 3. Fact Table: Sales
    fact_sales = df[['transaction_id', 'date', 'customer_id', 'product_id', 'quantity', 'unit_price']]
    
    logger.info(f"Created dim_customer: {len(dim_customer)} records")
    logger.info(f"Created dim_product: {len(dim_product)} records")
    logger.info(f"Created fact_sales: {len(fact_sales)} records")
    
    return {
        'dim_customer': dim_customer,
        'dim_product': dim_product,
        'fact_sales': fact_sales
    }

def transform_data(df: pd.DataFrame):
    cleaned_df = clean_data(df)
    models = model_data(cleaned_df)
    return models

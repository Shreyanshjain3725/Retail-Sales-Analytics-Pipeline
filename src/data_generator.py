import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def generate_retail_data(num_records=5000, output_path="../data/raw/retail_sales.csv"):
    np.random.seed(42)
    
    # Base data arrays
    customer_ids = np.random.randint(1000, 2000, size=num_records)
    product_ids = np.random.randint(101, 150, size=num_records)
    categories = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Toys']
    
    # Generate somewhat realistic prices and costs
    category_prices = {
        'Electronics': (200.0, 1500.0),
        'Clothing': (15.0, 150.0),
        'Home & Garden': (50.0, 500.0),
        'Sports': (20.0, 300.0),
        'Toys': (10.0, 100.0)
    }
    
    data = []
    
    start_date = datetime(2023, 1, 1)
    
    for i in range(num_records):
        transaction_id = f"TXN_{100000 + i}"
        cust_id = customer_ids[i]
        prod_id = product_ids[i]
        
        # Product category determined by product_id range for consistency
        category_idx = (prod_id - 100) % len(categories)
        category = categories[category_idx]
        
        # Price and quantity
        min_p, max_p = category_prices[category]
        unit_price = round(np.random.uniform(min_p, max_p), 2)
        quantity = np.random.randint(1, 6)
        
        # Date with some seasonal weighting (e.g. more sales in Q4)
        days_offset = int(np.random.beta(a=2, b=1) * 365)
        txn_date = start_date + timedelta(days=days_offset)
        
        # Format date inconsistently to demonstrate cleaning
        if np.random.random() < 0.1:
            date_str = txn_date.strftime("%d/%m/%Y") # DD/MM/YYYY
        else:
            date_str = txn_date.strftime("%Y-%m-%d") # YYYY-MM-DD
            
        data.append({
            "transaction_id": transaction_id,
            "date": date_str,
            "customer_id": cust_id,
            "product_id": f"PRD_{prod_id}",
            "category": category,
            "quantity": quantity,
            "unit_price": unit_price
        })
        
    df = pd.DataFrame(data)
    
    # Introduce data quality issues
    
    # 1. Missing values
    mask_category = np.random.random(size=num_records) < 0.05
    df.loc[mask_category, 'category'] = np.nan
    mask_price = np.random.random(size=num_records) < 0.02
    df.loc[mask_price, 'unit_price'] = np.nan
    
    # 2. Duplicates
    # Append 50 random rows from the dataframe again
    duplicates = df.sample(n=50, random_state=42)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # 3. Negative quantities (returns or errors)
    mask_qty = np.random.random(size=len(df)) < 0.03
    df.loc[mask_qty, 'quantity'] = df.loc[mask_qty, 'quantity'] * -1
    
    # Ensure raw directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save to CSV
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df)} records at {output_path}")

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    target_path = os.path.join(current_dir, "..", "data", "raw", "retail_sales.csv")
    generate_retail_data(output_path=target_path)

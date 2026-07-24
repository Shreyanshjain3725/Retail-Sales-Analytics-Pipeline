import logging
import pandas as pd
from src.extract import extract_data
from src.transform import clean_data, model_data
from src.load import load_data
from src.analytics import generate_kpis
from src.visualize import plot_visualizations

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def main():
    logger.info("=== Starting Retail Sales Analytics Pipeline ===")
    
    try:
        # Step 1: Extract
        raw_df = extract_data()
        
        # Step 2: Transform
        cleaned_df = clean_data(raw_df)
        models = model_data(cleaned_df)
        
        # Step 3: Analytics (Offline KPIs via Pandas)
        kpis = generate_kpis(cleaned_df)
        
        # Step 4: Visualize
        plot_visualizations(kpis)
        
        # Step 4.5: Generate HTML Dashboard
        from src.dashboard import generate_dashboard
        generate_dashboard(kpis)
        
        # Step 5: Load to MySQL Database (Silver/Gold layer physicalization)
        # Note: If MySQL is not set up locally, this step will log an error but won't crash the program entirely
        # due to our try-catch in load.py.
        load_data(models)
        
        logger.info("=== Pipeline Execution Completed Successfully ===")
        
    except Exception as e:
        logger.error(f"Pipeline failed: {e}")

if __name__ == "__main__":
    main()

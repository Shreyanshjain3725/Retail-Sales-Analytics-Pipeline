import pandas as pd
import os
import logging
from .config import RAW_DATA_PATH

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def extract_data(file_path=RAW_DATA_PATH) -> pd.DataFrame:
    """
    Reads raw data from the specified CSV file.
    """
    logger.info(f"Extracting data from {file_path}...")
    try:
        if not os.path.exists(file_path):
            logger.error(f"File not found: {file_path}")
            raise FileNotFoundError(f"Missing raw data file: {file_path}")
            
        df = pd.read_csv(file_path)
        logger.info(f"Successfully extracted {len(df)} rows.")
        return df
    except Exception as e:
        logger.error(f"Error during extraction: {e}")
        raise e

if __name__ == "__main__":
    df = extract_data()
    print(df.head())

import sqlalchemy as sa
import pandas as pd
import logging
from .config import DB_USER, DB_PASSWORD, DB_HOST, DB_NAME, get_db_url
import pymysql

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def create_database_if_not_exists():
    """Initializes the database if it isn't present."""
    connection_url = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/"
    engine = sa.create_engine(connection_url)
    try:
        with engine.connect() as conn:
            conn.execute(sa.text(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}"))
            logger.info(f"Ensured database '{DB_NAME}' exists.")
    except Exception as e:
        logger.warning(f"Could not check/create database (this is normal if testing without MySQL running): {e}")

def load_data(models: dict):
    """
    Loads dimensional and fact tables into MySQL using SQLAlchemy.
    """
    create_database_if_not_exists()
    
    engine = sa.create_engine(get_db_url())
    
    try:
        with engine.begin() as connection:
            logger.info("Loading dim_customer...")
            models['dim_customer'].to_sql('dim_customer', con=connection, if_exists='append', index=False)
            
            logger.info("Loading dim_product...")
            models['dim_product'].to_sql('dim_product', con=connection, if_exists='append', index=False)
            
            logger.info("Loading fact_sales...")
            models['fact_sales'].to_sql('fact_sales', con=connection, if_exists='append', index=False)
            
        logger.info("Successfully loaded all models into the database.")
    except Exception as e:
        logger.error(f"Failed to load data to MySQL: {e}")
        logger.warning("If you do not have MySQL running, the pipeline code is still fully functional up to the load step!")

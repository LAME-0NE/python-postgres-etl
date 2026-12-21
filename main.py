from extract import extract_users
from transform import transform_users
from load import load_users
import logging
import requests
import psycopg

logging.basicConfig(
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/etl_pipeline.log"),
        logging.StreamHandler()
    ]
)

try:
    logging.info("API request started")


    # Extract the API data.
    extracted_data = extract_users()
    logging.info("Data extracted successfully")
    logging.info(f"Total users fetched: {len(extracted_data)}")


    # Transform the extracted data.
    logging.info("Data transformation started")
    transformed_data = transform_users(extracted_data)
    logging.info("Data transformed successfully")


    # Load the transformed data into PostgreSQL.
    logging.info("Loading data into PostgreSQL")
    load_users(transformed_data)

except requests.exceptions.Timeout:
    logging.exception("API request timed out")
    raise

except requests.exceptions.ConnectionError:
    logging.exception("Connection Failed")
    raise

except requests.exceptions.HTTPError:
    logging.exception("HTTP error occurred")
    raise

except psycopg.OperationalError:
    logging.exception("Database connection or operational problem")
    raise

except psycopg.ProgrammingError:
    logging.exception("SQL or programming mistake")
    raise

except psycopg.IntegrityError:
    logging.exception("Data violates a database constraint")
    raise        

except Exception:
    logging.exception("An unexpected error occurred")
    raise

else:
    logging.info("Data loading completed successfully")
    logging.info("ETL pipeline completed successfully")

finally:
    logging.info("Data process finished")


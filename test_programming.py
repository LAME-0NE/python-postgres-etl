# Test handling of SQL programming errors, such as invalid SQL syntax.

from db_connection import get_connection
import psycopg
import logging

logging.basicConfig(
    filename="etl_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE users
                SET city = 'old city'
                WHEREE id = 1; 
                """
            )

except psycopg.ProgrammingError:
    logging.exception("SQL or programming mistake")
    print("Programming error caught successfully!")
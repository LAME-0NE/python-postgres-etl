# Test handling of database integrity errors, such as duplicate primary keys.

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
                INSERT INTO users (id, name, email, city, company)
                VALUES (1, 'Test User', 'test@example.com', 'Test City', 'Test Company')
                """
            )

except psycopg.IntegrityError:
    logging.exception("Database integrity error: duplicate or constraint violation")
    print("Integrity error caught successfully!")
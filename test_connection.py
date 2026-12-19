# Test that Python can connect to the PostgreSQL database.

from db_connection import get_connection

connection = get_connection()

print("Successfully connected to PostgreSQL!")

connection.close()
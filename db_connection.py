from config import DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD

import psycopg

def get_connection():
    connection = psycopg.connect(
    host=DB_HOST,
    port=DB_PORT,
    dbname=DB_NAME,
    user=DB_USER,
    password=DB_PASSWORD
)   

    return connection   
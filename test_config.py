# Test that database configuration values load from the .env file.

from config import DB_HOST, DB_NAME, DB_PORT, DB_USER

print("Host:", DB_HOST)
print("Port:", DB_PORT)
print("Database:", DB_NAME)
print("User:", DB_USER)
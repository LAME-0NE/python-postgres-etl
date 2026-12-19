# Python PostgreSQL ETL Pipeline

A beginner-friendly ETL pipeline built using Python and PostgreSQL.

This project extracts user data from a REST API, transforms and validates the data, and loads the cleaned records into a PostgreSQL database.

## Technologies Used

- Python 3.13
- PostgreSQL 17
- Docker
- Psycopg 3
- Requests
- python-dotenv
- Git and GitHub

## Features

- Extracts user data from a REST API.
- Transforms and validates incoming data.
- Connects Python to PostgreSQL.
- Loads records into the database.
- Updates existing records using `ON CONFLICT`.
- Handles API and database exceptions.
- Maintains logs of ETL pipeline execution.
- Uses environment variables to manage database configuration.
- Includes tests for configuration, connectivity, data validation, and database errors.

## Project Structure

```text
python-postgres-etl/
│
├── config.py
├── db_connection.py
├── extract.py
├── transform.py
├── load.py
├── main.py
│
├── test_config.py
├── test_connection.py
├── test_data_validation.py
├── test_integrity.py
├── test_programming.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/LAME-0NE/python-postgres-etl.git
```

### 2. Navigate to the project folder

```bash
cd python-postgres-etl
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment (Windows)

```bash
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Database Prerequisites

Before running the ETL pipeline:

1. Install and start PostgreSQL.
2. Create a PostgreSQL database.
3. Ensure the database connection details are correctly configured in the `.env` file.
4. The pipeline requires a `users` table with the expected columns. The table must be created before running the pipeline.

### Users Table

Create the following table in your PostgreSQL database:

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(150),
    city VARCHAR(100),
    company VARCHAR(150)
);
```

## Environment Variables

Create a `.env` file in the project root directory and add your PostgreSQL database configuration:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
```

## Run the ETL Pipeline

Execute the following command from the project root directory:

```bash
python main.py
```
## Testing

The project includes test scripts to verify:

- Database configuration.
- PostgreSQL connectivity.
- Data validation.
- Database integrity error handling.
- SQL programming error handling.

Run individual test files using Python. For example:

```bash
python test_connection.py
```

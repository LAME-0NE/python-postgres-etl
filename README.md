# Python PostgreSQL ETL Pipeline

A beginner-friendly ETL pipeline built using Python and PostgreSQL.

This project extracts user data from a REST API, transforms and validates the data, and loads the cleaned records into a PostgreSQL database.

## Technologies Used

- Python 3.13
- PostgreSQL 17
- Docker
- Docker Compose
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
- Runs the ETL application inside a Docker container.
- Supports automated ETL execution using Windows Task Scheduler.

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
├── logs/
│   └── etl_pipeline.log       # Generated at runtime; not committed
│
├── Dockerfile
├── compose.yaml
├── run_etl.ps1
├── .dockerignore
├── .gitignore
├── requirements.txt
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

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Database Prerequisites

Before running the ETL pipeline, PostgreSQL must be installed and running, and a database must be created.

The pipeline requires a `users` table with the expected columns.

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

## Docker Setup

This project uses Docker to run the Python ETL application in a container and connect it to an existing PostgreSQL container.

### Architecture

- **Python ETL:** Runs inside a Docker container managed by Docker Compose.
- **PostgreSQL:** Runs in a separate PostgreSQL container named `my-postgres`.
- **Docker Network:** Both containers communicate through the external Docker network `my-data-network`.

### Prerequisites

- Docker Desktop installed and running.
- A configured `.env` file in the project root.
- A PostgreSQL container named `my-postgres`.
- A Docker network named `my-data-network`.

### 1. Create the Docker Network

```bash
docker network create my-data-network
```

Run this command only if the `my-data-network` network does not already exist.

### 2. Start the PostgreSQL Container

If you don't already have a PostgreSQL container, create one using:

```bash
docker run -d \
  --name my-postgres \
  --network my-data-network \
  -e POSTGRES_DB=your_database_name \
  -e POSTGRES_USER=your_database_user \
  -e POSTGRES_PASSWORD=your_database_password \
  -p 127.0.0.1:5432:5432 \
  -v postgres-data:/var/lib/postgresql/data \
  postgres:17
```

Replace the example database settings with the values from your `.env` file.

Create the required `users` table in PostgreSQL before running the ETL pipeline.

If you already have a PostgreSQL container and network, reuse them instead of creating another container.

### 3. Build the ETL Image

```bash
docker compose build
```

### 4. Run the ETL Pipeline in Docker

```bash
docker compose run --rm etl
```

### 5. Verify Database Records

```bash
docker exec -it my-postgres psql -U your_database_user -d your_database_name -c "SELECT COUNT(*) FROM users;"
```

### Important Configuration

When Python runs directly on Windows, it connects to PostgreSQL using:

```text
DB_HOST=localhost
```

When Python runs inside Docker, it connects using the PostgreSQL container hostname:

```text
DB_HOST=my-postgres
```

Docker Compose provides the appropriate `DB_HOST` value to the ETL container.

The PostgreSQL container must be running before executing the ETL pipeline.

## Run the ETL Pipeline Locally

Execute the following command from the project root directory:

```bash
python main.py
```

## Automated ETL Execution

The ETL pipeline can be executed automatically using Windows Task Scheduler.

### Automation Setup

- `run_etl.ps1` runs the Dockerized ETL pipeline.
- Windows Task Scheduler is configured to execute the script daily at 10:00 AM.
- The task runs only when the user is logged in.
- The computer must be awake, with Docker Desktop and the PostgreSQL container running.

### Manual Execution

Run the following command from the project directory:

```powershell
.\run_etl.ps1
```

### Logging

Pipeline logs are stored persistently in:

`logs/etl_pipeline.log`

The Docker Compose bind mount keeps the log file available on the Windows host even after the temporary ETL container is removed.

To view the latest log entries:

```powershell
Get-Content .\logs\etl_pipeline.log -Tail 10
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

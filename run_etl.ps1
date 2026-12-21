Set-Location "C:\Users\ABC\python-postgres-etl"

# Run the Dockerized ETL pipeline
docker compose run --rm etl

# Check whether the ETL pipeline succeeded
if ($LASTEXITCODE -eq 0) {
    Write-Host "ETL pipeline completed successfully."
}
else {
    Write-Host "ETL pipeline failed. Check the logs."
    exit 1
}
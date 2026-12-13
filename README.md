
# Automated Weather Data Pipeline

A data engineering project implementing an ETL pipeline to collect, transform and store weather forecast data for Tirana, Albania.

## Features

- Weather API integration
- JSON data extraction
- Data transformation and validation
- SQL database storage
- Duplicate record prevention
- PostgreSQL compatibility
- Support for scheduled execution

## Technologies Used

- Python
- Pandas
- Requests
- SQLAlchemy
- SQLite
- PostgreSQL
- REST APIs

## Data Source

[Open-Meteo Weather API](https://open-meteo.com/en/docs)

The pipeline collects hourly forecasts for temperature, humidity and wind speed.

## Pipeline Architecture

```text
Weather API
    |
    v
Extract Data
    |
    v
Transform and Clean Data
    |
    v
SQL Database
    |
    v
Data Analysis
```

## Project Workflow

1. Retrieve weather data from an external API.
2. Convert JSON responses into structured data.
3. Clean and validate weather records.
4. Store processed records in a SQL database.
5. Prevent duplicate database entries.
6. Retrieve stored records for analysis.

## Installation

```bash
pip install pandas requests sqlalchemy "psycopg[binary]"
```

## Run the Pipeline

```bash
python app.py
```

## Future Improvements

- Automated scheduling
- Docker integration
- Cloud database deployment
- Interactive weather dashboard
- Advanced logging and error handling

## Project Status

AI-assisted learning project. Live API testing, database validation and scheduled execution are pending. SQLite is the default database, with optional PostgreSQL support.

## Author

Rejan Isufi | Data Science & Artificial Intelligence Student

[GitHub Profile](https://github.com/rejan-isufi)

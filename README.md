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

Use Python 3.11 or 3.12. Clone the repository and create a virtual environment (macOS/Linux):

```bash
git clone https://github.com/rejan-isufi/automated-weather-data-pipeline.git
cd automated-weather-data-pipeline
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the Pipeline

```bash
python app.py
```

## Configuration and scheduling

Run `python app.py` from the repository root. SQLite creates `weather.db` locally. After the first successful run, inspect stored forecasts with `python app.py --report-only`.

For PostgreSQL, create a database and set the `DATABASE_URL` environment variable locally to a `postgresql+psycopg://` connection URI. Never commit database credentials.

To schedule repeated runs on macOS or Linux, configure cron to invoke the virtual environment's Python executable and the absolute path to `app.py`, with the repository root as the working directory. The repository does not install a scheduler automatically. Each timestamp stores the latest forecast, not an observed weather record or a history of revisions.

## Repository structure

| File | Purpose |
| --- | --- |
| `app.py` | Main application |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excludes local environments, data and secrets |
| `tests/test_smoke.py` | Basic automated smoke tests |
| `.github/workflows/tests.yml` | GitHub Actions test workflow |

## Testing

```bash
python -m unittest discover -s tests -v
```

The [Actions tab](https://github.com/rejan-isufi/automated-weather-data-pipeline/actions) shows automated test runs. Smoke tests check basic behavior, not production readiness.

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

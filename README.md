# Retail Sales ETL Mini Project

## Project Overview
A Python and SQL Server based ETL pipeline that processes retail sales data, performs data quality checks, and loads clean records into a SQL Server database.

## Architecture

CSV Source → Python (Pandas) → Data Validation & Transformation → SQL Server Staging → Incremental Load → Target Tables

## Tech Stack
- Python 3
- Pandas
- SQL Server
- SQLAlchemy
- pyodbc
- Git & GitHub

## Project Features
- CSV data extraction
- Data cleaning and validation
- Conflicting duplicate detection
- Rejected-record tracking with rejection reasons
- Sales amount calculation
- SQL Server staging tables
- Incremental INSERT and UPDATE
- Idempotent pipeline execution
- ETL audit logging

## Project Structure

```text
Retail_ETL_Mini_Project/
├── data/
│   ├── raw/
│   └── processed/
├── src/
│   ├── audit.py
│   ├── db_connection.py
│   ├── load.py
│   ├── test.py
│   └── transform.py
├── sql/
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run

1. Create and activate a Python virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure your local `.env` file with SQL Server connection details.
4. Create the required database, schemas, and tables using SQL scripts.
5. Run the ETL pipeline:

```bash
python src/load.py
```

## Learning Objectives
This project demonstrates fundamental data engineering concepts, including ETL development, data quality management, incremental loading, database integration, audit logging, and version control.
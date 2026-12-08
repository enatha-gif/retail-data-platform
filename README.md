# Online Retail Data Platform

## 1. Project Overview

An end-to-end data engineering platform for an online retail company.

The project extracts data from a read-only Supabase PostgreSQL database, loads it into a local PostgreSQL data warehouse, and transforms it using dbt into an analytical star schema.

The platform supports business reporting through SQL analysis, data quality checks, automated testing, and warehouse documentation.

## 2. Technologies

- Python 3.12
- PostgreSQL 18
- SQL
- dbt Core
- dbt-postgres
- SQLAlchemy
- Git and GitHub
- pytest

## 3. Architecture

The platform follows this data flow:

```text
Supabase PostgreSQL
        |
        v
Python ETL Pipeline
        |
        v
PostgreSQL Staging Schema
        |
        v
dbt Transformations
        |
        v
Analytics Star Schema
        |
        v
Business Analysis and Reporting
```

### Warehouse Star Schema

The warehouse uses dimension and fact tables to support analytical queries. See `docs/warehouse_erd.md` for the detailed entity relationship diagrams.

## 4. Project Structure

```text
retail-data-platform/
├── docs/
│   ├── images/
│   ├── data_quality.md
│   ├── warehouse_erd.md
│   ├── data_dictionary.md
│   ├── business_insights.md
│   ├── final_validation_report.md
│   └── demo_script.md
├── sql/
│   ├── analysis_queries.sql
│   ├── warehouse_ddl.sql
│   └── etl_metadata.sql
├── src/
│   ├── db_connection.py
│   ├── extract.py
│   ├── load.py
│   ├── logger.py
│   └── etl_pipeline.py
├── tests/
├── retail_analytics/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 5. Extraction and Loading

Python performs incremental extraction using `updated_at` timestamps.

The ETL pipeline includes:
- Read-only source database access.
- Batch extraction for large tables.
- Incremental data extraction.
- PostgreSQL upsert loading.
- Retry handling.
- ETL logging and execution history.
- Watermark management.

## 6. Data Warehouse

The warehouse contains three main schemas:

- `staging` — extracted source records.
- `etl_metadata` — ETL watermarks and execution logs.
- `analytics` — transformed analytical models.

The analytical layer contains four dimensions and three fact tables.

## 7. dbt Transformations and Testing

The dbt project includes:
- Seven staging models.
- Four dimension models.
- Three fact models.
- One incremental fact model.
- One reference seed.
- 49 data quality tests.

Recorded validation results:
- 14 dbt models passed.
- 49 dbt tests passed.
- Six seed records loaded successfully.
- dbt documentation generated successfully.

## 8. Business Analysis

Five SQL business analysis queries are available in `sql/analysis_queries.sql`:

1. Monthly revenue trends.
2. Top five products per category.
3. Customer lifetime value.
4. Payment success rates by method.
5. New versus returning customers.

The findings are summarized in `docs/business_insights.md`.

## 9. Data Quality

Source profiling covered 7,565 records across seven tables.

The project documents missing values, invalid business values, relationship checks, order reconciliation issues, and future-dated records.

See `docs/data_quality.md` for the detailed findings and treatment decisions.

## 10. Installation and Setup

### Prerequisites

- Python 3.12 or later
- PostgreSQL 18
- Git
- dbt Core
- dbt-postgres adapter

### Clone the repository

```cmd
git clone https://github.com/enatha-gif/retail-data-platform.git
cd retail-data-platform
```

### Create and activate a virtual environment

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### Install dependencies

```cmd
python -m pip install -r requirements.txt
```

### Configure environment variables

Copy `.env.example` to `.env` and configure the source database and local warehouse connection variables.

Never commit `.env` or publish database credentials.

### Set up the warehouse

Create a local PostgreSQL database named `retail_dw`.

Run the setup scripts from the project root:

```cmd
"C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -h localhost -p 5432 -d retail_dw -f "sql\warehouse_ddl.sql"
```

```cmd
"C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -h localhost -p 5432 -d retail_dw -f "sql\etl_metadata.sql"
```

### Run the ETL pipeline

```cmd
python -m src.etl_pipeline
```

### Run dbt

```cmd
dbt debug --project-dir retail_analytics
dbt seed --project-dir retail_analytics
dbt run --project-dir retail_analytics
dbt test --project-dir retail_analytics
```

### Run automated Python tests

```cmd
python -m pytest tests/test_etl_logic.py -v
```

## 11. Documentation

- `docs/data_quality.md` — Source data quality findings.
- `docs/warehouse_erd.md` — Warehouse architecture and ERD.
- `docs/data_dictionary.md` — Warehouse table descriptions.
- `docs/business_insights.md` — Business analysis findings.
- `docs/final_validation_report.md` — Project validation results.
- `docs/demo_script.md` — Project demonstration guide.
- `docs/images/dbt_lineage.png` — dbt model lineage visualization.

## 12. Project Status

The core retail data engineering platform has been implemented and validated.

It demonstrates source extraction, incremental loading, warehouse transformation, automated testing, data quality assessment, and business analysis.

The repository includes technical documentation and a demonstration guide.
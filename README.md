# Online Retail Data Platform

## Project Overview

An end-to-end data engineering platform for an online retail company.

The project extracts data from a read-only Supabase PostgreSQL database, loads it into a local PostgreSQL data warehouse, and transforms it using dbt into an analytical star schema.

## Technologies

- Python
- PostgreSQL
- SQL
- dbt
- Git and GitHub

##Architecture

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
Business Analysis
### Warehouse Star Schema

The following ERD shows the analytical warehouse design, including its fact tables, dimension tables and relationships.
## Extraction Method

Python incremental extraction using updated_at.

## Project Status

The core data engineering pipeline has been implemented.

Completed components:
- Python ETL pipeline with incremental extraction and loading.
- PostgreSQL staging and metadata schemas.
- dbt staging and dimensional models.
- Four analytical dimensions and three fact tables.
- Incremental fact model.
- Seed data and 49 passing dbt tests.
- Five SQL business analysis queries.
- Data quality documentation and warehouse ERD.

Further work includes final end-to-end validation, documentation improvements, and project demonstration.

## Prerequisites

Before running the project, install:

- Python 3.12 or later
- PostgreSQL 18
- Git
- dbt Core
- dbt-postgres adapter

## Installation

Clone the repository:

```bash
git clone https://github.com/enatha-gif/retail-data-platform.git
cd retail-data-platform```

## Python Environment

Create a virtual environment and activate it on Windows:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```cmd
python -m pip install -r requirements.txt
```

## Environment Configuration

Copy `.env.example` to `.env` and configure the required source database and local warehouse connection variables.

Never commit `.env` or publish database credentials.

## Database Setup

Create the local PostgreSQL database named `retail_dw`.

Run the warehouse setup scripts from the project root:

```cmd
"C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -h localhost -p 5432 -d retail_dw -f "sql\warehouse_ddl.sql"
```

```cmd
"C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -h localhost -p 5432 -d retail_dw -f "sql\etl_metadata.sql"
```

## Running the ETL Pipeline

Run the Python ETL pipeline:

```cmd
python -m src.etl_pipeline
```

The pipeline extracts source data, loads it into PostgreSQL staging tables, and records ETL execution information.

## Running dbt

Run these commands from the project root:

```cmd
dbt debug --project-dir retail_analytics
dbt seed --project-dir retail_analytics
dbt run --project-dir retail_analytics
dbt test --project-dir retail_analytics
```

## Business Analysis

The five business analysis queries are available in:

`sql/analysis_queries.sql`

Run them against the `retail_dw` database.

## Documentation

- `docs/data_quality.md` — Source data quality findings and treatment decisions.
- `docs/warehouse_erd.md` — Warehouse architecture and entity relationship diagrams.
- `docs/images/dbt_lineage.png` — dbt lineage graph showing data flow from source tables through staging models to analytical dimensions and facts.
- `retail_analytics/` — dbt models, seeds, and project configuration.
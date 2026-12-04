# Retail Data Engineering Platform — Project Demonstration

**Presentation duration:** 5–10 minutes

## 1. Project Introduction (1 minute)

Good morning. Today I am presenting my Retail Data Engineering Platform.

The purpose of this project is to build a data pipeline that extracts retail data from a source PostgreSQL database, loads it into a local data warehouse, transforms it using dbt, and produces useful business insights.

The project uses Python, PostgreSQL, SQL and dbt.

## 2. Project Architecture (1 minute)

The project follows three main stages:

1. **Extraction and Loading:** Python extracts data from the source database and loads it into the local PostgreSQL data warehouse.
2. **Transformation:** dbt cleans and organizes the data into staging models, dimensions and fact tables.
3. **Analysis:** SQL queries produce business insights that can help a retail business understand its performance.

The warehouse has three main schemas:

- `staging` — stores the extracted source data.
- `etl_metadata` — stores ETL run information and incremental loading watermarks.
- `analytics` — contains the transformed analytical tables.

## 3. Python ETL Pipeline (1–2 minutes)

The Python ETL pipeline is responsible for extracting and loading the retail data.

It supports:

- Incremental data extraction.
- Batch processing for large tables.
- Database upserts to prevent duplicate records.
- Retry handling for temporary failures.
- Logging and ETL run history.

The source contains seven tables with a total of 7,565 records.

I also tested the pipeline by running it again. The warehouse record counts remained unchanged, demonstrating that the loading process is idempotent.

## 4. dbt Transformations and Testing (2 minutes)

I used dbt to transform the staging data into analytical models.

The project contains:

- Seven staging models.
- Four dimension models.
- Three fact models.
- One seed containing order status reference data.

The dimension tables describe categories, customers, products and dates.

The fact tables store information about orders, order items and payments.

The project also uses an incremental model for `fct_orders`, which processes updated records without rebuilding the entire table.

I implemented 49 dbt data tests covering uniqueness, not-null values, relationships and accepted values.

The latest test execution passed all 49 tests without warnings or errors.

## 5. Business Analysis (1–2 minutes)

I developed five SQL queries to answer important retail business questions:

1. **Monthly Revenue:** Compares monthly revenue with the previous month.
2. **Top Products:** Identifies the five best-selling products in each category.
3. **Customer Lifetime Value:** Identifies valuable customers based on their purchase history.
4. **Payment Performance:** Compares successful, failed, pending and refunded payments across payment methods.
5. **Customer Retention:** Compares new and returning customers each month.

These analyses demonstrate how the warehouse can support business decisions.

## 6. Data Quality and Documentation (1 minute)

I also investigated the quality of the source data.

The checks identified missing customer contact information, missing postal codes, unusual order totals, non-positive order item quantities and future-dated records.

I documented these findings and explained how the ETL pipeline and analytical models handle relevant issues.

The project documentation includes:

- `docs/data_quality.md`
- `docs/warehouse_erd.md`
- `docs/images/dbt_lineage.png`

The lineage graph illustrates how data moves from the source tables through staging and into the analytical models.

## 7. Conclusion (30 seconds)

In conclusion, this project demonstrates a complete retail data engineering workflow, from data extraction and loading to transformation, testing and business analysis.

It provides a structured data warehouse that can support retail reporting and decision-making.

Thank you.

---

## Demonstration checklist

Before presenting, make sure you can show:

- [ ] The project folder and README on GitHub.
- [ ] The Python ETL source files.
- [ ] The PostgreSQL warehouse schemas.
- [ ] The dbt models and seed.
- [ ] The successful dbt test results.
- [ ] The five SQL business analyses.
- [ ] The data quality report and warehouse ERD.
- [ ] The dbt lineage screenshot.

**Important:** Do not display your `.env` file, database passwords or private connection details during the demonstration.


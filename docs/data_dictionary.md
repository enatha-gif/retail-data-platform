# Retail Data Warehouse Data Dictionary

## 1. Overview

The retail data warehouse uses a dimensional model with staging,
dimension, and fact tables. It supports reporting and business
analysis.

## 2. Staging Tables

The staging schema stores data extracted from the source database.

| Table | Description |
|---|---|
| categories | Product category records |
| customers | Customer details |
| addresses | Customer address information |
| products | Product details and prices |
| orders | Customer order records |
| order_items | Individual products within orders |
| payments | Payment transactions |

## 3. Dimension Tables

Dimension tables provide descriptive information for analysis.

| Table | Description |
|---|---|
| dim_categories | Product category descriptions |
| dim_customers | Customer information for segmentation |
| dim_products | Product details and category information |
| dim_dates | Calendar attributes for time-based analysis |

## 4. Fact Tables

Fact tables contain measurable business transactions.

| Table | Description |
|---|---|
| fct_orders | Order-level measures and order information |
| fct_order_items | Individual order item quantities and values |
| fct_payments | Payment transaction amounts and statuses |

## 5. Supporting Table

| Table | Description |
|---|---|
| order_status_reference | Reference values for standardized order statuses |

## 6. Data Model

- Dimension tables provide descriptive context.
- Fact tables store measurable business events.
- Surrogate keys support consistent relationships in the analytical
  warehouse.
- The date dimension supports monthly and other time-based reporting.

## 7. Intended Use

The warehouse supports:

- Revenue trend analysis.
- Product and category performance.
- Customer lifetime value analysis.
- Payment performance monitoring.
- New and returning customer analysis.
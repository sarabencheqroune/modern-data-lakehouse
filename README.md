# Modern Data Lakehouse

An end-to-end data engineering and analytics project
for e-commerce intelligence, combining distributed
data processing, Medallion Architecture, dimensional
modeling, machine learning, workflow orchestration,
and data observability.

## Project Overview

Modern e-commerce platforms generate heterogeneous
data from transactions, customers, deliveries,
product catalogs, customer reviews, and images.

This project explores how these data sources can be
integrated into a unified Lakehouse environment,
transformed into reliable analytical datasets, and
used to support business intelligence and predictive
analytics.

## Architecture

```mermaid
flowchart TD
    A[E-commerce Data Sources] --> B[Bronze Layer]
    B --> C[Silver Layer]
    C --> D[Gold Layer]
    D --> E[Business Intelligence]
    D --> F[Machine Learning and NLP]
    G[Apache Airflow] -. Orchestration .-> B
    G -. Orchestration .-> C
    G -. Orchestration .-> D
    H[Grafana and Prometheus] -. Monitoring .-> G
    I[Marquez] -. Data Lineage .-> G
    J[Apache Spark and Apache Iceberg] --- B
    J --- C
    J --- D
```

## Key Features

- Multi-source data ingestion
- Bronze, Silver, and Gold Medallion Architecture
- Distributed data transformation with PySpark
- Apache Iceberg table management
- Incremental data processing
- Dimensional modeling using dbt
- Automated data quality validation
- Delivery delay prediction
- Customer review analysis using NLP
- Product image processing and vectorization
- Airflow workflow orchestration
- Interactive analytical dashboards
- Iceberg maintenance and optimization
- Infrastructure monitoring and data lineage

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline and application development |
| SQL | Analytical queries and transformations |
| Apache Spark | Distributed data processing |
| PySpark | Python-based Spark transformations |
| Apache Iceberg | Lakehouse table format |
| Iceberg REST Catalog | Table and metadata management |
| RustFS | S3-compatible object storage |
| PostgreSQL | Relational source data |
| dbt | Dimensional modeling and data testing |
| Apache Airflow | Workflow orchestration |
| Trino | Distributed SQL query engine |
| Apache Superset | Business intelligence |
| Streamlit | Interactive analytical dashboards |
| scikit-learn | Machine learning and NLP |
| Grafana | Monitoring dashboards |
| Prometheus | Infrastructure metrics |
| Marquez | Data lineage and observability |
| Docker Compose | Containerized infrastructure |
| Jupyter | Interactive development and exploration |

## Data Processing Pipeline

### Bronze Layer - Raw Data Ingestion

Collects and stores raw data from multiple sources,
preserving the original information for traceability
and downstream processing.

### Silver Layer - Data Transformation

Transforms raw datasets into structured and
validated information through cleaning, normalization,
JSON processing, and data quality controls.

Invalid product images are separated into a
quarantine dataset for further inspection.

### Gold Layer - Analytical Modeling

Develops business-ready datasets for reporting,
analysis, and machine learning.

The dimensional model includes:

**Fact tables**

- Sales
- Deliveries
- Customer reviews

**Dimension tables**

- Customers
- Products
- Sellers
- Dates

dbt tests support uniqueness, referential integrity,
accepted values, and data consistency.

## Machine Learning and NLP

The project includes notebooks dedicated to:

- Delivery delay prediction
- Customer review text processing
- Natural language processing
- Predictive analytics
- Product image vectorization

These components demonstrate how analytical
Lakehouse datasets can support machine learning
and unstructured data analysis.

## Workflow Orchestration

Apache Airflow coordinates the product image
processing pipeline across the Bronze, Silver,
and Gold layers.

Additional workflows address:

- Data quality controls
- Iceberg maintenance
- Pipeline failure simulation
- Operational monitoring

## Business Intelligence

Trino provides SQL access to analytical tables,
while Apache Superset and Streamlit support
business reporting and dashboard visualization.

## Observability and Optimization

The project explores:

- Infrastructure monitoring with Prometheus
- Monitoring dashboards with Grafana
- Data lineage with Marquez
- Iceberg table optimization and maintenance
- Comparison of Iceberg and Delta Lake concepts
- Pipeline failure detection and recovery scenarios

## Execution Results

The following record counts were observed during
the original environment execution:

| Dataset | Records |
|---|---:|
| Bronze product images | 2,982 |
| Bronze raw products | 2,906 |
| Silver validated images | 2,849 |
| Silver quarantined images | 133 |
| Gold image vectors | 2,849 |
| Gold image quality records | 2,849 |
| Gold customer reviews | 99,993 |
| Gold deliveries | 97,451 |
| Gold sales | 112,643 |

## Repository Structure

```text
modern-data-lakehouse/
├── README.md
├── .gitignore
└── notebooks/
    └── mon_travail/
        ├── dashboard_tp1.py
        ├── tp1/
        ├── tp2/
        │   └── dbt_etoile/
        │       ├── models/
        │       └── tests/
        └── tp3/
            ├── dags/
            └── pipeline/
```

## Running the Project

This repository documents my implementation and
experiments within a containerized Lakehouse
environment.

Execution requires compatible Spark, Iceberg,
object storage, PostgreSQL, dbt, Airflow, and
analytics services, together with the source datasets.

The notebooks and pipeline scripts are included.
Runtime infrastructure, datasets, credentials,
generated databases, and trained model binaries
are not bundled in this repository.

## Acknowledgments

The implementation uses the foundational environment
available at:
https://github.com/mohamedKachmar/lakehouse-tp

This repository focuses on my data engineering,
analytics, and pipeline implementation work.

## Author

Sara Bencheqroune

GitHub: https://github.com/sarabencheqroune

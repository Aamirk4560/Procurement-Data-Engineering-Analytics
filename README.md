# Procurement — Data Engineering & Analytics Platform

**End-to-End Procurement Data Engineering, Analytics & Reporting Project**

![Microsoft Fabric](https://img.shields.io/badge/Microsoft%20Fabric-Data%20Engineering-blue)
![PySpark](https://img.shields.io/badge/PySpark-ETL-orange)
![SQL](https://img.shields.io/badge/SQL-Data%20Processing-lightgrey)
![Power BI](https://img.shields.io/badge/Power%20BI-Analytics-yellow)
![Python](https://img.shields.io/badge/Python-Data%20Engineering-blue)

> **From 20+ hand-merged Excel files and a monthly refresh to a governed, daily-refreshed lakehouse.** This production-grade Microsoft Fabric platform ingests ERP procurement data, cleans and de-duplicates it with PySpark, models it in a star-schema warehouse, and serves secure, self-service Power BI analytics and natural-language Q&A to every region.

<p align="center"><img src="assets/business-impact.svg" alt="Before and after: monthly to daily refresh, 20+ manual Excel files to automated pipelines, hundreds of ad hoc measures to one star-schema warehouse, open access to region-level security" width="100%"/></p>

| ⏱️ Refresh | 📥 Sources automated | 🏛️ Model | 🔐 Security | 🤖 Self-service |
|:---:|:---:|:---:|:---:|:---:|
| Monthly → **Daily incremental** | **20+** ERP Excel feeds | **1** star-schema Gold Warehouse | Row, column & schema level | T-SQL access + **Fabric Data Agent** |

---

## 📌 Project Overview

**Procurement** is an end-to-end procurement data engineering and analytics platform designed to transform raw procurement data into structured, reliable, and business-ready datasets for reporting and decision-making.

The project demonstrates how modern data engineering practices can be used to build a complete data platform covering:

* Data ingestion
* Data transformation
* Data cleansing
* Data quality
* Incremental processing
* Deduplication
* Data warehousing
* Business logic
* Analytics
* Row-Level Security
* Process monitoring
* Automated reporting and notifications

The platform is built using **Microsoft Fabric, OneLake, Lakehouse, PySpark, SQL, Power BI, DAX, and Python**.

> 🔒 **Portfolio Note:** This repository contains a sanitized portfolio implementation. Confidential organizational data, credentials, internal infrastructure details, and proprietary datasets are intentionally excluded.

---

## 💡 Business Impact

This design is based on a production solution I built at The Aga Khan University. The results there:

| Before | After |
|---|---|
| Manual, Excel-driven procurement reporting refreshed **monthly** | Automated Fabric pipelines with **daily incremental loads** |
| 20+ ERP-exported Excel files combined by hand | Pipelines and notebooks ingest **20+ files** into a Bronze/Silver/Gold lakehouse, with archiving, audit logs and email alerts |
| Duplicate tables in Power BI to work around row limits | One **star-schema Gold Warehouse** and a clean semantic model that replaces hundreds of ad hoc measures and calculated columns |
| Everyone sees all data | **Row-, column- and schema-level security** so each region sees only its own data |
| Departments depend on report requests | **Self-service** T-SQL access to the Gold Warehouse and a **Fabric Data Agent** for natural-language questions |

The Silver layer also feeds downstream **demand forecasting and price anomaly detection** models.

---

# 🏗️ Architecture

The project follows a layered data architecture:

```mermaid
flowchart LR
    subgraph SRC["📁 Sources"]
        S1[ERP Excel exports<br/>20+ files]
        S2[Reference & mapping files]
    end
    subgraph FAB["Microsoft Fabric · OneLake"]
        direction LR
        P{{Data Pipeline<br/>orchestration}}
        B[(🥉 Bronze<br/>raw landing)]
        N[[PySpark notebooks<br/>clean · validate · dedupe]]
        SL[(🥈 Silver<br/>Delta tables)]
        W[(🥇 Gold Warehouse<br/>star schema · SQL)]
        L[(📋 Process log<br/>& audit)]
        A[(🗄️ Archive)]
    end
    subgraph BI["📊 Consumption"]
        SM[Power BI semantic model<br/>DAX · RLS]
        R[Dashboards & reports]
        DA[Fabric Data Agent<br/>natural-language Q&A]
        SQL[Self-service T-SQL]
        ML[Forecasting & anomaly<br/>detection models]
    end
    S1 & S2 --> P --> B --> N --> SL --> W
    P -. move processed files .-> A
    N -. status, row counts, timings .-> L
    W --> SM --> R
    W --> DA
    W --> SQL
    SL --> ML
    L -. failures .-> E[📧 Email alerts]

    classDef bronze fill:#f3e3d3,stroke:#b07a4a,color:#191919;
    classDef silver fill:#eceff3,stroke:#8a96a8,color:#191919;
    classDef gold fill:#fbefc4,stroke:#c9a227,color:#191919;
    class B bronze; class SL silver; class W gold;
```

### Architecture Layers

| Layer                | Purpose                                     |
| -------------------- | ------------------------------------------- |
| **Source**           | Raw procurement source data                 |
| **Bronze**           | Initial landing and staging of source data  |
| **Silver**           | Cleansed, transformed and standardized data |
| **Warehouse / Gold** | Business-ready analytical data              |
| **Semantic Model**   | Power BI analytical layer                   |
| **Reporting**        | KPIs, dashboards and business insights      |

---

# 🔄 Data Engineering Pipeline

The overall pipeline follows:

**Source → Bronze → Silver → Warehouse/Gold → Power BI**

### Daily run, step by step

```mermaid
sequenceDiagram
    autonumber
    participant SCH as ⏰ Schedule
    participant PL as Fabric Pipeline
    participant BR as Bronze
    participant NB as PySpark Notebook
    participant SV as Silver (Delta)
    participant WH as Gold Warehouse
    participant LOG as Process Log
    participant PBI as Power BI
    SCH->>PL: Trigger daily run
    PL->>BR: Copy new ERP files
    PL->>NB: Run transformations
    NB->>NB: Clean, validate, build business keys, dedupe
    NB->>SV: MERGE (update changed / insert new)
    NB->>LOG: Write status, row counts, duration
    PL->>WH: Refresh facts & dimensions (SQL)
    PL->>PL: Archive processed files
    WH-->>PBI: Semantic model refresh
    alt Any step fails
        PL->>LOG: Record failure
        PL-->>SCH: 📧 Email alert to data team
    end
```

### 1. Source Data

Raw procurement data is received from source systems in structured file-based formats.

The source data contains information required for procurement analysis, including transactional and master-data information.

---

### 2. Bronze Layer

The Bronze layer acts as the initial landing and staging layer.

Key responsibilities include:

* Ingesting source files
* Maintaining raw data structure
* Initial validation
* File-level processing
* Supporting downstream transformation

The Bronze layer is designed as a controlled staging area rather than the final analytical dataset.

---

### 3. Silver Layer

The Silver layer contains transformed and cleansed data.

Processing includes:

* Data cleansing
* Data type standardization
* Business-rule implementation
* Duplicate handling
* Incremental processing
* Data validation
* Key generation
* Transformation of source-system structures into analytical structures

PySpark is used extensively for transformation and processing.

---

### 4. Warehouse / Gold Layer

The Warehouse/Gold layer provides business-ready datasets for analytics.

This layer contains:

* Fact tables
* Dimension tables
* Business calculations
* Procurement-related analytical structures
* Reporting-ready datasets

SQL is used to implement additional business logic and warehouse processing.

---

# 🧹 Data Quality & Deduplication

Data quality is an important component of the platform.

The project implements techniques such as:

* Duplicate detection
* Record deduplication
* Business-key generation
* Data validation
* Incremental processing
* Data consistency checks

A hash-based business key strategy is used where appropriate to identify records based on relevant business attributes.

Records can then be evaluated using processing timestamps so that the appropriate version of a record is retained.

```mermaid
flowchart LR
    I[Incoming rows] --> T[Trim, standardise,<br/>cast types] --> N{Required fields<br/>present?}
    N -- no --> Q[(Flag &<br/>log issue)]
    N -- yes --> K[Build hash<br/>business key] --> D{Duplicate key?}
    D -- yes --> R[Keep latest by<br/>execution timestamp]
    D -- no --> OK[✅ Clean record]
    R --> OK
```

---

# ⚡ Incremental Data Processing

The platform is designed to avoid unnecessarily processing the complete historical dataset during every execution.

Incremental processing is used to:

* Process newly received data
* Update existing records where required
* Reduce unnecessary processing
* Improve pipeline efficiency
* Maintain historical analytical data

This approach makes the solution more scalable as data volume increases.

```mermaid
flowchart TD
    S[New batch from Bronze] --> D[dropDuplicates on business_key]
    D --> M{Delta MERGE<br/>target.business_key = source.business_key}
    M -- matched --> U[UPDATE existing row]
    M -- not matched --> I[INSERT new row]
    U & I --> L[Log rows affected<br/>& run duration]
```

See [`notebooks/transformations/02_incremental_processing.py`](notebooks/transformations/02_incremental_processing.py) for the implementation.

---

# 📊 Analytics & Power BI

The processed warehouse data is consumed by **Power BI** for business reporting and analytics.

The analytical layer includes procurement-focused KPIs such as:

* Purchase quantity
* Purchase value
* Consumption
* Discounts
* Average unit cost
* Procurement trends
* Category analysis
* Supplier-related analysis
* Inventory movement
* Year-to-date analysis

DAX is used to implement analytical calculations and dynamic reporting logic.

### Gold layer star schema

```mermaid
erDiagram
    FACT_PROCUREMENT }o--|| DIM_ITEM : item_id
    FACT_PROCUREMENT }o--|| DIM_DATE : date_key
    FACT_PROCUREMENT }o--|| DIM_SUPPLIER : supplier_id
    FACT_PROCUREMENT }o--|| DIM_BUSINESS_UNIT : business_unit
    FACT_CONSUMPTION }o--|| DIM_ITEM : item_id
    FACT_CONSUMPTION }o--|| DIM_DATE : date_key
    FACT_CONSUMPTION }o--|| DIM_BUSINESS_UNIT : business_unit
    DIM_BUSINESS_UNIT ||--o{ SECURITY_MAPPING : "RLS filter"
    FACT_PROCUREMENT {
        string business_key PK
        int item_id FK
        int date_key FK
        int supplier_id FK
        string business_unit FK
        decimal quantity
        decimal purchase_value
        decimal discount_value
    }
    FACT_CONSUMPTION {
        string business_key PK
        int item_id FK
        int date_key FK
        string business_unit FK
        decimal consumed_qty
    }
    DIM_ITEM {
        int item_id PK
        string item_description
        string category
        date last_transaction_date
        string movement_status
    }
    DIM_DATE {
        int date_key PK
        date full_date
        int fiscal_year
        int month
    }
    DIM_SUPPLIER {
        int supplier_id PK
        string supplier_name
    }
    DIM_BUSINESS_UNIT {
        string business_unit PK
        string region
    }
    SECURITY_MAPPING {
        string user_email
        string business_unit
    }
```

### Dashboard preview

<p align="center"><img src="assets/dashboard-preview.svg" alt="Dashboard preview with KPI cards, monthly purchase value, spend by category and item movement status" width="100%"/></p>

> 🖼️ The preview is redrawn from **synthetic sample data** so that no organisational figures are shown. Its layout and KPIs mirror the production report. Measures come from [`powerbi/dax/`](powerbi/dax/) and [`sql/03_kpi_queries.sql`](sql/03_kpi_queries.sql). To rebuild it, run `python scripts/generate_visuals.py`.

---

# 🔐 Security & Row-Level Access

The project also demonstrates implementation of **Row-Level Security (RLS)**.

A mapping-based security approach is used to control which business data a user can access.

The design includes:

* User-to-business-unit mapping
* Security predicates
* Role-based access
* Restricted data visibility
* Power BI security integration

This allows the same analytical model to support users with different data-access requirements.

```mermaid
flowchart LR
    U[👤 User signs in] --> M[(Security mapping<br/>user → business unit)]
    M --> F{RLS role filter<br/>USERPRINCIPALNAME}
    F --> R1[Region A sees<br/>only Region A]
    F --> R2[Region B sees<br/>only Region B]
    F --> HQ[Head office sees<br/>all regions]
```

---

# 📋 ETL Monitoring & Process Logging

Pipeline execution is monitored through an ETL process logging mechanism.

The logging approach is designed to capture information such as:

* Pipeline execution
* Processing status
* Processing stages
* Success/failure information
* Execution timing
* Data-processing events

This provides better visibility into pipeline health and simplifies troubleshooting.

<p align="center"><img src="assets/pipeline-monitoring.svg" alt="Rows loaded per daily incremental run over 30 days, with one failed and re-run day highlighted" width="100%"/></p>

<sub>Illustrative chart drawn from synthetic process-log data.</sub>

---

# 📧 Automation & Notifications

The solution also integrates automation into the reporting workflow.

Automated processes can be used for:

* Report generation
* File processing
* Workflow execution
* Status notifications
* Email alerts

This reduces manual intervention and helps ensure that important processing or reporting events are communicated to stakeholders.

---

# 🛠️ Technology Stack

### Data Engineering

* Microsoft Fabric
* OneLake
* Lakehouse
* Data Pipelines
* PySpark
* Python
* SQL
* Delta Lake

### Analytics

* Power BI
* DAX
* Power BI Semantic Models
* Data Warehousing

### Automation

* Power Automate
* Email Notifications
* Automated File Processing

### Development

* Visual Studio Code
* Git
* GitHub

---

# 📁 Repository Structure

```text
Procurement-Data-Engineering-Analytics/
├── architecture/            # Layer-by-layer design docs + architecture diagram
│   ├── Procurement-architecture.png
│   ├── bronze-ingestion.md · silver-processing.md · warehouse-layer.md · data-flow.md
├── notebooks/transformations/
│   ├── 01_consumption_transformation.py   # PySpark cleansing, business keys, dedupe
│   └── 02_incremental_processing.py       # Delta Lake MERGE upsert
├── sql/
│   ├── 01_warehouse_business_logic.sql    # Latest-record logic, movement status rules
│   ├── 02_data_quality_checks.sql         # Duplicate / null / integrity checks
│   └── 03_kpi_queries.sql                 # Reporting KPIs
├── powerbi/dax/              # Core KPIs, time intelligence, item analysis measures
├── assets/                   # README charts and infographics (SVG)
├── scripts/generate_visuals.py  # Rebuilds the charts from synthetic sample data
├── pipelines/ · automation/ · data/ · docs/
└── README.md
```

Each directory documents one component of the platform.

---

# 🎯 Key Engineering Concepts Demonstrated

This project demonstrates practical experience with:

* Modern data platform architecture
* Medallion architecture
* ETL / ELT
* Microsoft Fabric
* Lakehouse architecture
* Data warehousing
* PySpark transformations
* SQL development
* Incremental data processing
* Data deduplication
* Business-key design
* Data quality
* Process monitoring
* Power BI semantic modeling
* DAX
* Row-Level Security
* Workflow automation
* Business analytics

---

# 📈 Project Goals

The main goals of the project are to:

1. Build a reliable procurement data platform.
2. Automate data ingestion and transformation.
3. Improve data quality and consistency.
4. Create reusable analytical datasets.
5. Provide business-ready procurement KPIs.
6. Implement secure data access.
7. Improve pipeline monitoring and operational visibility.
8. Reduce manual reporting activities.
9. Demonstrate modern data engineering practices.

---

# 🚀 Future Improvements

Potential future enhancements include:

* Metadata-driven ingestion
* Automated data-quality testing
* More comprehensive pipeline monitoring
* CI/CD integration
* Automated deployment between environments
* Additional analytical models
* Advanced procurement forecasting
* Machine-learning integration
* Automated documentation
* Enhanced observability and alerting

---

# 🔒 Data & Security Disclaimer

This repository is intended for **portfolio and demonstration purposes**.

No confidential organizational data, credentials, production connection information, internal server information, proprietary source files, or sensitive business information should be committed to this repository.

Where necessary, project examples will use:

* Synthetic data
* Sample datasets
* Sanitized SQL
* Generic configuration
* Architectural diagrams
* Representative code

---

# 👨‍💻 Author

**Aamir Ali**

**Data Analyst & Data Engineer** · Microsoft Certified Fabric Data Engineer (DP-700) & Fabric Analytics Engineer (DP-600)

[GitHub](https://github.com/Aamirk4560) · [LinkedIn](https://www.linkedin.com/in/aamir-ali-4275a21a3/)

---

⭐ If you find this project useful, feel free to explore the repository and its individual components.

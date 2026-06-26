# 🏥 Healthcare Data Engineering Pipeline

An end-to-end Healthcare Data Engineering Pipeline built using **Python, DuckDB, SQL, REST APIs, and Dimensional Modeling**. The project ingests healthcare data from multiple public APIs, stores raw data in a partitioned data lake, transforms it into a star schema data warehouse, and exports analytics-ready datasets for BI tools such as Power BI.

---

# 📌 Project Overview

Modern healthcare organizations generate data from multiple systems and APIs. This project demonstrates how to build a production-inspired ETL pipeline that:

* Extracts data from multiple healthcare REST APIs
* Stores raw JSON in a partitioned Data Lake
* Loads data into a DuckDB warehouse
* Builds a Star Schema using SQL transformations
* Exports CSV and Parquet datasets for analytics
* Generates detailed pipeline logs

The architecture follows common Data Engineering principles used in modern data platforms.

---

# 🏗️ Architecture

```
                  Healthcare REST APIs
          ┌──────────────┬──────────────┬──────────────┐
          │              │              │
       OpenFDA     ClinicalTrials.gov    RxNorm
          │              │              │
          └──────────────┴──────────────┴──────────────┘
                             │
                      Data Ingestion Layer
                             │
                             ▼
                  Raw JSON Data Lake (Partitioned)
                             │
                             ▼
                     DuckDB Landing Tables
                             │
                             ▼
                    SQL Transformation Layer
                             │
                             ▼
                      Star Schema Warehouse
               ┌─────────────┴─────────────┐
               │                           │
         Dimension Tables             Fact Table
               │                           │
               └─────────────┬─────────────┘
                             ▼
                   CSV & Parquet Exports
                             │
                             ▼
                     Power BI / Analytics
```

---

# 🚀 Features

* REST API Integration
* Modular ETL Pipeline
* Data Lake Architecture
* DuckDB Data Warehouse
* Star Schema Modeling
* SQL-Based Transformations
* CSV Export
* Parquet Export
* Structured Logging
* Configurable Environment Variables
* Production-style Project Structure

---

# 📊 APIs Used

## OpenFDA

* Drug Adverse Event Reports
* Patient Information
* Drug Information
* Reactions

## ClinicalTrials.gov

* Clinical Studies
* Conditions
* Enrollment Information
* Trial Phases

## RxNorm

* Drug Names
* Drug Synonyms
* RxCUI Codes

---

# 🛠 Tech Stack

| Category          | Technology   |
| ----------------- | ------------ |
| Language          | Python 3     |
| Warehouse         | DuckDB       |
| Database Modeling | Star Schema  |
| SQL               | ANSI SQL     |
| APIs              | REST APIs    |
| Data Format       | JSON         |
| Export            | CSV, Parquet |
| Logging           | Loguru       |
| Configuration     | dotenv       |
| HTTP Client       | Requests     |
| Retry             | Tenacity     |

---

# 📂 Project Structure

```
healthcare_data/

├── analytics/
│   ├── exports/
│   └── screenshots/
│
├── app/
│   └── run_pipeline.py
│
├── data/
│   ├── raw/
│   │   ├── openfda/
│   │   ├── clinical_trials/
│   │   └── rxnorm/
│   └── logs/
│
├── ingestion/
│   ├── api_clients/
│   ├── services/
│   ├── config.py
│   └── logger.py
│
├── warehouse/
│   ├── duckdb_loader.py
│   ├── warehouse_service.py
│   ├── schema.sql
│   └── transform.sql
│
├── scripts/
├── requirements.txt
└── README.md
```

---

# ⚙️ ETL Workflow

## 1. Extract

Data is fetched from:

* OpenFDA
* ClinicalTrials.gov
* RxNorm

using REST APIs.

---

## 2. Load Raw Data

API responses are stored as partitioned JSON files.

```
data/raw/

year=2026/
    month=06/
        day=26/
```

---

## 3. Load into DuckDB

Landing tables:

* landing_openfda
* landing_clinical_trials
* landing_rxnorm

---

## 4. Transform

SQL transformations generate a Star Schema:

Dimension Tables

* dim_drug
* dim_condition

Fact Table

* fact_adverse_events

---

## 5. Export

Analytics-ready datasets are exported as:

* CSV
* Parquet

---

# ⭐ Star Schema

```
                 dim_drug
                    │
                    │
                    │
fact_adverse_events ├──────── dim_condition
```

---

# 📈 Sample Warehouse Summary

```
landing_openfda              100 rows
landing_clinical_trials       10 rows
landing_rxnorm               165 rows

dim_drug                      36 rows
dim_condition                 70 rows

fact_adverse_events          100 rows
```

---

# 📊 Sample Analytics

The exported datasets can be used to build dashboards showing:

* Top Reported Drugs
* Most Common Adverse Reactions
* Serious vs Non-Serious Cases
* Patient Gender Distribution
* Patient Age Distribution
* Clinical Trial Phases
* Clinical Trial Enrollment

---

# ▶️ Running the Project

## Clone

```bash
git clone https://github.com/yourusername/healthcare-data-engineering-pipeline.git

cd healthcare-data-engineering-pipeline
```

---

## Create Virtual Environment

```bash
python -m venv env
```

Activate

Windows

```bash
env\Scripts\activate
```

Linux/Mac

```bash
source env/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment

Create a `.env` file.

```env
OPENFDA_BASE_URL=https://api.fda.gov

CLINICAL_TRIALS_BASE_URL=https://clinicaltrials.gov/api/v2

RXNORM_BASE_URL=https://rxnav.nlm.nih.gov/REST

REQUEST_TIMEOUT=30

MAX_RETRIES=3

LOG_LEVEL=INFO
```

---

## Run Pipeline

```bash
python -m app.run_pipeline
```

---

# 📁 Output

Generated outputs include:

* Raw JSON Files
* DuckDB Warehouse
* CSV Exports
* Parquet Exports
* Pipeline Logs

---

# 💡 Data Engineering Concepts Demonstrated

* REST API Integration
* ETL Pipeline
* ELT Workflow
* Data Warehousing
* Dimensional Modeling
* Star Schema
* Landing Tables
* SQL Transformations
* Data Lake Architecture
* Logging
* Modular Software Design
* Analytics Data Export

---

# 🚀 Future Enhancements

* Apache Airflow Scheduling
* Snowflake Data Warehouse
* Azure Data Factory Integration
* dbt Transformations
* Docker Deployment
* CI/CD Pipeline
* Data Quality Validation
* Power BI Dashboard
* Incremental Loading
* Automated Monitoring

---

# 👨‍💻 Author

**Pravin Gholap**

If you found this project helpful, feel free to ⭐ the repository.

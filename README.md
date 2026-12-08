# Retail ETL Pipeline

A production-style ETL (Extract, Transform, Load) pipeline built in Python that processes raw retail data and loads it into a structured PostgreSQL data warehouse using a star schema (fact and dimension tables).

---

## 🔍 Project Overview

This project simulates a real-world retail data engineering workflow. Raw CSV data from three sources — sales transactions, store information, and promotional features — is extracted, cleaned, transformed into an analytical schema, and loaded into PostgreSQL for downstream reporting and analysis.

---

## 🏗️ Architecture

```
Raw CSV Files
    │
    ▼
extract.py       → Loads raw data from CSV files into Pandas DataFrames
    │
    ▼
transform.py     → Cleans data, handles nulls, builds fact & dimension tables
    │
    ▼
load.py          → Loads transformed tables into PostgreSQL
    │
    ▼
main.py          → Orchestrates the full pipeline end-to-end
```

---

## 📁 Data Sources

| File | Description |
|------|-------------|
| `sales_dataset.csv` | Weekly sales transactions per store and department |
| `stores_dataset.csv` | Store metadata including type and size |
| `Features_dataset.csv` | External factors — temperature, fuel price, promotions, CPI, unemployment |

---

## ⚙️ Tech Stack

- **Python** — core pipeline logic
- **Pandas** — data extraction and transformation
- **PostgreSQL** — data warehouse destination
- **SQLAlchemy** — database connection and loading

---

## 🗄️ Data Warehouse Schema (Star Schema)

**Fact Table:**
- `fact_sales` — weekly sales per store and department

**Dimension Tables:**
- `dim_store` — store type and size
- `dim_date` — date breakdowns (week, month, year, holiday flag)
- `dim_features` — economic indicators and promotional markdowns

---

## 🚀 How to Run

**1. Clone the repository**
```bash
git clone https://github.com/Robin6551/retail-etl-project.git
cd retail-etl-project
```

**2. Install dependencies**
```bash
pip install pandas sqlalchemy psycopg2-binary
```

**3. Configure your PostgreSQL connection**

Update the connection string in `load.py`:
```python
DATABASE_URL = "postgresql://username:password@localhost:5432/retail_db"
```

**4. Run the pipeline**
```bash
python main.py
```

---

## 📊 What This Pipeline Does

- Extracts data from 3 raw CSV files containing 400,000+ retail records
- Cleans missing values, standardizes data types, and handles outliers
- Transforms flat CSV data into an optimized star schema
- Loads structured fact and dimension tables into PostgreSQL
- Enables fast analytical queries for sales reporting and trend analysis

---

## 💡 Key Learnings

- Designing star schema data models for analytical workloads
- Building modular, maintainable ETL pipelines in Python
- Data cleaning and transformation with Pandas
- Loading data into relational databases using SQLAlchemy
- Separating concerns across extract, transform, and load layers

---

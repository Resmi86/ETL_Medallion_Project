# 🚀 ETL Automation Testing Framework using Databricks

## 📌 Project Overview

This is a **self-initiated ETL Automation Testing project** developed to gain hands-on experience in testing modern data engineering pipelines.

The project simulates an end-to-end ETL pipeline using the **Medallion Architecture (Bronze and Silver layers)** in Databricks. Incremental sales data is appended to the Bronze layer, transformed using business rules, and loaded into the Silver layer using **Delta Lake MERGE** operations. An automated testing framework built with **PyTest, PySpark, and Spark SQL** validates the ETL pipeline by verifying data quality, business transformations, incremental processing, and reconciliation.

---

## 🏗️ Architecture

```text
                    Incremental Sales Data
                             │
                             ▼
                     Bronze Layer (History)
                             │
                             ▼
                 Business Transformations
          ┌─────────────────────────────────────┐
          │ • Remove NULL values                │
          │ • Remove negative amounts           │
          │ • Standardize Customer IDs          │
          │ • Referential Integrity Validation  │
          │ • Watermark Filtering               │
          └─────────────────────────────────────┘
                             │
                             ▼
                     Transformed Sales
                             │
                             ▼
                Delta Lake MERGE (INSERT / UPDATE)
                             │
                             ▼
                     Silver Sales Layer
                             │
                             ▼
                     Update Watermark
```

### Customer Pipeline

```text
Customer Source
       │
       ▼
bronze_customers
       │
Remove NULL customer names
       │
       ▼
silver_customers
       │
Used for Referential Integrity Validation
```

---

## ⚙️ Technologies Used

| Category | Technologies |
|-----------|--------------|
| Programming Language | Python |
| Data Processing | PySpark |
| Query Language | Spark SQL |
| Platform | Databricks |
| Storage | Delta Lake |
| Testing Framework | PyTest |

---

## 🔄 ETL Workflow

1. Simulate an incremental sales batch.
2. Append incoming records to the Bronze layer.
3. Apply business transformation rules.
4. Validate customer referential integrity.
5. MERGE transformed records into the Silver layer.
6. Update the watermark after successful processing.
7. Execute automated ETL validation using PyTest.

---

## ✅ Automated Test Coverage

The framework includes **19 automated test cases** covering:

### Data Quality Validation

- Schema Validation
- Data Type Validation
- Null Validation
- Duplicate Validation

### Business Validation

- Data Transformation Validation
- Referential Integrity Validation

### Incremental Processing Validation

- Watermark Validation
- Delta MERGE Validation
- INSERT Validation
- UPDATE Validation

### End-to-End Validation

- Row Count Validation
- SHA256 Hash-Based Reconciliation

---

## 📁 Project Structure

```text
ETL_Medallion_Project/
│
├── tests/
│   ├── reports/
│   │   └── ETL_Test_Report.html
│   ├── test_bronze_sales.py
│   ├── test_incremental_sales.py
│   ├── test_silver_customers.py
│   └── test_silver_sales.py
│
├── utils/
│   ├── __init__.py
│   ├── databricks_connection.py
│   └── databricks_reader.py
│
├── .gitignore
├── config_template.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## ⚙️ Configuration

Before running the test suite:

1. Copy `config_template.py` and rename it to `config.py`.
2. Update the following values with your Databricks workspace credentials:

```python
SERVER_HOSTNAME = "<your_databricks_hostname>"
HTTP_PATH = "<your_http_path>"
ACCESS_TOKEN = "<your_access_token>"
```

> **Note:** `config.py` is excluded from version control through `.gitignore` to prevent sensitive credentials from being committed to the repository.

---

## 🎯 Key Features

- End-to-End ETL Automation Testing
- Medallion Architecture (Bronze & Silver)
- Incremental Data Processing
- Watermark-Based Loading
- Delta Lake MERGE Operations
- Referential Integrity Validation
- Reusable Validation Utilities
- SHA256 Hash-Based Reconciliation
- Automated Testing using PyTest

---

## 📈 Learning Outcomes

This project strengthened my practical understanding of:

- ETL Automation Testing
- Medallion Architecture
- Incremental Data Processing
- Delta Lake MERGE Operations
- Watermark-Based Processing
- Data Quality Validation
- Spark SQL & PySpark
- Test Automation with PyTest
- End-to-End ETL Reconciliation

---

## 🚀 Future Enhancements

- Implement Gold Layer validations
- Integrate CI/CD using GitHub Actions
- Add exception handling and logging
- Parameterize test execution for multiple datasets

---

## 👩‍💻 Author

**Resmi Kurup**

QA Automation Engineer specializing in Test Automation and expanding expertise in ETL Automation Testing, Databricks, PySpark, and Delta Lake.

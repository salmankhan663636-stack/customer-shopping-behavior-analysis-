# Customer Shopping Behavior & Revenue Analysis

An end-to-end data analytics and engineering project that transforms raw retail transaction records into an interactive data architecture for corporate finance reporting. This project spans the entire data lifecycle: **ETL & Preprocessing (Python)**, **Relational Database Storage & Advanced Business Logic Queries (PostgreSQL)**, and **Executive Visual Reporting (Power BI)**.

---

## Project Architecture & Data Pipeline
1. **Extract & Clean:** Processed raw shopping behavioral metrics using Python/Pandas to standardize schemas, handle missing metrics, and execute quantile segmentation.
2. **Transform & Load:** Structured and optimized the clean dataset to migrate it smoothly into a target PostgreSQL database via SQLAlchemy.
3. **Analyze:** Executed deep-dive business logic SQL queries to evaluate revenue contribution by demographic layers, promotional efficacy, and customer loyalty cohorts.
4. **Visualize:** Developed a high-impact, interactive Power BI dashboard featuring dynamic matrix filters and KPI summary metrics for business decision-making.

---

## Technical Stack
*   **Data Engineering:** Python, Pandas, SQLAlchemy
*   **Database Management:** PostgreSQL
*   **Business Intelligence & Visualization:** Power BI, DAX

---

## Repository Structure
```text
├── data/
│   ├── customer_shopping_behavior.csv         # Raw dataset
│   └── customer_shopping_behavior_cleaned.csv # Standardized dataset
├── scripts/
│   └── etl_pipeline.py                       # Python cleaning & migration script
├── sql/
│   └── analytical_queries.sql                # PostgreSQL business analysis scripts
├── dashboard/
│   └── Customer_Behavior_Dashboard.pbix      # Power BI Dashboard file
└── README.md                                 # Project documentation

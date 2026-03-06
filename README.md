# E-Commerce Customer Behavior & Recommendation System

## Project Overview

This project implements a complete **modern data engineering and analytics pipeline** for analyzing customer purchasing behavior in an e-commerce environment. The system processes raw transactional data, stores it in a cloud data warehouse, performs analytical queries, builds a recommendation model, and visualizes insights through dashboards.

The goal of this project was to simulate a **real-world data platform architecture** using tools commonly used in industry such as **Python, Snowflake, Apache Spark, SQL, and BI dashboards**.

The project demonstrates how raw business data can be transformed into **actionable insights and recommendation systems**.

---

## Technologies Used

- **Python** – ETL pipelines and data processing
- **Snowflake** – Cloud data warehouse
- **SQL** – Data transformation and analytical queries
- **Apache Spark** – Batch and streaming data processing
- **Machine Learning** – Customer recommendation engine
- **Graphviz** – Architecture and schema diagrams
- **Dashboard (Snowflake Visualization)** – Business insights
- **GitHub** – Version control and project documentation

---

## Dataset

The project uses the **Brazilian Olist E-commerce Dataset**, which contains real-world transactional data from an online marketplace.

The dataset includes information such as:

- Orders
- Customers
- Products
- Sellers
- Payments
- Shipping details

Dataset source:

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

---

## Project Architecture

The system follows a **modern data platform architecture** consisting of the following stages:

1. Raw datasets are ingested from CSV files.
2. Python ETL pipelines clean and transform the data.
3. Cleaned data is loaded into **Snowflake data warehouse**.
4. A **star schema data warehouse model** is implemented.
5. SQL queries perform analytical processing.
6. Apache Spark processes batch and streaming transformations.
7. A **machine learning recommendation system** generates product suggestions.
8. Business dashboards visualize insights for decision making.

Architecture diagram:

<img width="4800" height="520" alt="architecture_diagram (1)" src="https://github.com/user-attachments/assets/978a3cc9-a906-41d4-b895-6bde708183ac" />

---

## Data Warehouse Design

A **Star Schema** was implemented to optimize analytical queries.

### Fact Table
- `FACT_ORDER_ITEMS`
  - order_id
  - customer_id
  - product_id
  - price
  - freight_value
  - purchase_timestamp

### Dimension Tables
- `DIM_CUSTOMERS`
- `DIM_PRODUCTS`
- `DIM_DATE`

This schema enables efficient **OLAP style queries and business analytics**.

Schema Diagram:

<img width="836" height="230" alt="star_schema" src="https://github.com/user-attachments/assets/a57274a7-0f2b-4da2-b74c-71022953fe6d" />

---

## ETL Pipeline

A Python-based ETL pipeline was implemented to:

1. Extract raw CSV files
2. Clean missing or inconsistent data
3. Transform columns into proper formats
4. Load processed data into Snowflake tables

The ETL pipeline ensures that the warehouse contains **structured and reliable data for analytics**.

Example ETL tasks include:

- Timestamp conversion
- Data normalization
- Dataset merging
- Column formatting

---

## Advanced SQL Analytics

Advanced SQL queries were implemented to analyze customer behavior and product performance.

Techniques used include:

- **CTEs (Common Table Expressions)**
- **Window Functions**
- **Aggregations**
- **Joins across fact and dimension tables**

Example analysis:

- Top customers by revenue
- Monthly sales trends
- Product popularity ranking
- Customer purchase patterns

---

## Apache Spark Processing

Apache Spark was used to simulate **large-scale data processing workflows**.

Two types of processing were implemented:

### Batch Processing
Spark processes historical datasets to compute metrics such as:

- Customer revenue
- Product sales totals
- Order distributions

### Streaming Simulation
A simulated streaming pipeline demonstrates how new order data could be processed in real time.

Spark enables scalable processing when datasets grow to **millions or billions of records**.

---

## Recommendation System

A collaborative filtering based recommendation engine was implemented using Python.

The model analyzes customer purchase history to recommend products that similar users purchased.

Steps involved:

1. Extract customer-product interaction data
2. Build a user-product matrix
3. Compute similarity between users
4. Recommend products for a target user

Example output:


Target User: 0d861a5e4dd6a9079d89e1330848f0ab

Recommended Products:

26facbccf840188b92bcc8cb89fe1f64

d6fa8b99ed80bff9dcddd3fdefa6e68d

507914b4af243e0589c389ac50545ef6

bf1a9a02e2160143755052e6bf59740f

5b1f3328a2c6f837ecce21bca1489939


This simulates the recommendation systems used by platforms like **Amazon and Netflix**.

---

## Data Visualization Dashboard

An interactive dashboard was built to visualize key business metrics such as:

- Total orders
- Monthly revenue trends
- Top performing products
- Customer purchasing patterns

These dashboards allow stakeholders to quickly understand **business performance and trends**.

---

## Data Security and Governance

Snowflake security features were implemented including:

- **Role-Based Access Control (RBAC)**
- Data masking policies
- Controlled data access for analysts

These features simulate real enterprise governance practices.

---

## Performance Optimization

Snowflake optimization techniques were applied to improve query performance:

- **Clustering**
- Query optimization
- Efficient warehouse usage
- Data partitioning

These ensure that analytics queries run efficiently even with large datasets.

---

## Project Learnings

Through this project, several important data engineering and analytics concepts were learned:

- Designing cloud-based data warehouse architectures
- Building scalable ETL pipelines
- Implementing advanced SQL analytics
- Processing large datasets with Apache Spark
- Creating machine learning recommendation systems
- Applying data governance and security practices
- Building dashboards for business decision making

The project helped develop a **complete understanding of modern data engineering workflows** from raw data ingestion to business insights.

---

## Future Improvements

Several improvements can extend this system further:

- Implement real-time streaming pipelines using Kafka
- Deploy the recommendation model as an API
- Add product category analysis and segmentation
- Use deep learning recommendation models
- Deploy dashboards using tools such as Power BI or Tableau
- Implement automated pipeline orchestration with Airflow

These improvements would make the system closer to a **production-grade data platform**.

---

## Author

This project was designed and implemented independently as part of a data engineering learning project.

All architecture design, ETL pipelines, analytics queries, recommendation models, and dashboards were developed as part of this project implementation.

---

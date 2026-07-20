# Dashboard Performance Tuning Report

## Student Details

**Name:** Kusuma C  
**Task:** Task 13 – Dashboard Performance Tuning  
**Domain:** Data Analyst  
**Tools Used:** Python, SQLite, Pandas, Streamlit, Matplotlib

---

# 1. Introduction

Dashboard performance plays an important role in data analysis because slow dashboards reduce the efficiency of decision-making. The objective of this project is to improve dashboard performance by optimizing SQL queries and reducing dashboard loading time.

The project measures the dashboard performance before optimization and compares it with the performance after applying optimization techniques.

---

# 2. Objective

The main objectives of this project are:

- Measure dashboard loading time.
- Identify slow SQL queries.
- Optimize database performance.
- Apply indexing on frequently used columns.
- Implement query caching.
- Compare dashboard performance before and after optimization.
- Display the optimized dashboard using Streamlit.

---

# 3. Dataset

**Dataset Name:** Sample Superstore

The dataset contains sales transactions with information such as:

- Order ID
- Customer Name
- Product Name
- Category
- Region
- Sales
- Profit
- Quantity
- Order Date

The CSV dataset was imported into a SQLite database for executing SQL queries.

---

# 4. Software and Tools Used

- Python
- SQLite
- Pandas
- Streamlit
- Matplotlib
- Visual Studio Code

---

# 5. Project Workflow

The following steps were performed during the project:

### Step 1

Downloaded the sales dataset and imported it into SQLite.

### Step 2

Measured the dashboard loading time before optimization.

### Step 3

Executed multiple SQL queries to simulate a dashboard.

### Step 4

Created indexes on frequently used database columns.

### Step 5

Implemented query caching for repeated queries.

### Step 6

Compared dashboard performance before and after optimization.

### Step 7

Developed a simple Streamlit dashboard to display KPIs and charts.

---

# 6. Optimization Techniques Used

## Query Profiling

Dashboard query execution time was measured to identify slow-performing queries.

---

## Database Indexing

Indexes were created on the following columns:

- Region
- Category
- Product Name
- Order Date

This reduced the time required for searching and grouping data.

---

## Query Caching

Repeated SQL query results were stored in memory to avoid unnecessary database execution.

---

## Performance Comparison

Dashboard loading time was measured before and after optimization to evaluate performance improvement.

---

# 7. Results

The dashboard executed successfully after optimization.

Performance improvements were observed after applying indexing and query caching.

The optimized dashboard became more responsive while displaying the same analytical results.

---

# 8. Challenges Faced

During the project, a few challenges were encountered:

- Creating the SQLite database from the CSV dataset.
- Resolving SQL syntax errors.
- Identifying slow queries.
- Measuring execution time accurately.
- Implementing indexing correctly.

These issues were resolved through debugging and testing.

---

# 9. Conclusion

This project demonstrates how SQL optimization techniques can improve dashboard performance.

By measuring execution time, creating indexes, and implementing caching, the dashboard became faster and more responsive while maintaining accurate results.

The project also provided practical experience in SQL optimization, dashboard performance tuning, and data visualization.

---

# 10. Future Scope

The project can be enhanced by:

- Connecting to MySQL or PostgreSQL.
- Using larger datasets.
- Deploying the dashboard online.
- Adding more business KPIs.
- Implementing advanced dashboard filtering.

---

# 11. Project Files

- database.py
- dashboard.py
- optimization.py
- app.py
- check_columns.py
- indexes.sql
- README.md
- report.md

---

# 12. References

- Python Documentation
- SQLite Documentation
- Streamlit Documentation
- Pandas Documentation
- Sample Superstore Dataset
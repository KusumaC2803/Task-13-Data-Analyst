# Dashboard Performance Tuning

## Project Overview

This project focuses on improving the performance of a sales dashboard by identifying slow SQL queries and applying optimization techniques. The dashboard performance is measured before and after optimization to compare the improvement.

---

## Objective

- Measure dashboard loading time.
- Identify slow queries.
- Improve query performance using indexing.
- Implement query caching.
- Compare performance before and after optimization.
- Display the results using a simple Streamlit dashboard.

---

## Technologies Used

- Python
- SQLite
- Pandas
- Streamlit
- Matplotlib

---

## Project Structure

```
Task13-Dashboard-Performance-Tuning/
│
├── data/
│   ├── Sample_Superstore.csv
│   └── sales.db
│
├── results/
│   ├── load_time_report.txt
│   └── performance_summary.txt
│
├── screenshots/
│   ├── dashboard_before.png
│   ├── dashboard_after.png
│   └── streamlit_dashboard.png
│
├── sql/
│   └── indexes.sql
│
├── src/
│   ├── app.py
│   ├── dashboard.py
│   ├── database.py
│   ├── optimization.py
│   └── check_columns.py
│
├── README.md
├── report.md
└── requirements.txt
```

---

## Features

- Import sales data into SQLite
- Execute dashboard queries
- Measure dashboard load time
- Identify slow queries
- Apply database indexing
- Implement query caching
- Compare performance before and after optimization
- Display dashboard using Streamlit

---

## Optimization Techniques

### 1. Query Profiling
Measured the execution time of dashboard queries to identify slow-performing operations.

### 2. Database Indexing
Created indexes on frequently used columns to improve query execution speed.

### 3. Query Caching
Stored query results to avoid executing the same SQL query multiple times.

### 4. Performance Comparison
Compared dashboard loading time before and after optimization.

---

## How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create the Database

```bash
cd src
python database.py
```

### Apply Optimization

```bash
python optimization.py
```

### Run Dashboard Performance Script

```bash
python dashboard.py
```

### Launch Streamlit Dashboard

```bash
streamlit run app.py
```

---

## Results

The dashboard performance improved after applying indexing and caching techniques. Dashboard load times were measured before and after optimization, and the improvement was documented in the results folder.

---

## Screenshots

The project includes:

- Dashboard execution
- Dashboard performance after optimization
- Streamlit dashboard
- Performance reports

---

## Future Improvements

- Add more dashboard visualizations
- Support larger datasets
- Connect to MySQL or PostgreSQL
- Deploy the dashboard online

---

## Author

**Kusuma C**

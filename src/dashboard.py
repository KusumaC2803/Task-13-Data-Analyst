import sqlite3
import time

cache = {}

conn = sqlite3.connect("../data/sales.db")
cursor = conn.cursor()

def execute_query(query):
    if query in cache:
        return cache[query]
    cursor.execute(query)
    result = cursor.fetchall()
    cache[query] = result
    return result

queries = {
    "Total Sales by Region": """
SELECT Region, SUM(Sales)
FROM sales
GROUP BY Region;
""",

    "Sales by Category": """
SELECT Category, SUM(Sales)
FROM sales
GROUP BY Category;
""",

    "Top 10 Products": """
SELECT "Product Name", SUM(Sales) AS TotalSales
FROM sales
GROUP BY "Product Name"
ORDER BY TotalSales DESC
LIMIT 10;
""",

    "Monthly Sales": """
SELECT substr("Order Date", 1, 7) AS Month,
       SUM(Sales) AS TotalSales
FROM sales
GROUP BY Month;
"""
}

print("=" * 50)
print("Dashboard Performance Report")
print("=" * 50)

total_start = time.time()

for name, query in queries.items():
    start = time.time()

    execute_query(query)
    
    end = time.time()
    print(f"{name:<25} : {(end-start):.4f} sec")
total_end = time.time()

print("-" * 50)
print(f"Total Dashboard Load Time : {(total_end-total_start):.4f} sec")

conn.close()
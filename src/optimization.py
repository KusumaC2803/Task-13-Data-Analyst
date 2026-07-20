import sqlite3
import time

conn = sqlite3.connect("../data/sales.db")
cursor = conn.cursor()
print("Applying database indexes...")
start = time.time()

cursor.executescript("""
CREATE INDEX IF NOT EXISTS idx_region
ON sales(Region);

CREATE INDEX IF NOT EXISTS idx_category
ON sales(Category);

CREATE INDEX IF NOT EXISTS idx_product_name
ON sales("Product Name");

CREATE INDEX IF NOT EXISTS idx_order_date
ON sales("Order Date");
""")

conn.commit()
end = time.time()
print(f"Indexes created successfully in {(end-start):.4f} seconds")
conn.close()
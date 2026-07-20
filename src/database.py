import sqlite3
import pandas as pd

#Read the CSV dataset
df = pd.read_csv("../data/dataset.csv", encoding="latin1")

#Create SQLite Database
conn = sqlite3.connect("../data/sales.db")

#Store data into SQLite
df.to_sql("sales", conn, if_exists="replace", index=False)

print("Database created successfully!")
conn.close()
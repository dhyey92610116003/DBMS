import pandas as pd
import sqlite3
import time
start = time.time()
conn = sqlite3.connect("students.db")
db_df = pd.read_sql_query("SELECT * FROM students", conn)
end = time.time()
print(db_df)
print("DB Read Time:", end - start, "seconds")
conn.close()

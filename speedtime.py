import pandas as pd
import sqlite3
import time
start= time.time()
df=pd.read_csv('students.csv')
end= time.time()
print(df)
print("CSV Read Time:", end-start, "seconds")


# Database Read Time
start = time.time()
conn = sqlite3.connect("students.db")
db_df = pd.read_sql_query("SELECT * FROM students", conn)
conn.close()
end = time.time()
print("DB Read Time:", end - start, "seconds")
import pandas as pd
import sqlite3
df = pd.read_csv('students.csv')
conn= sqlite3.connect('students.db')
df.to_sql('students', conn, if_exists='replace', index=False)
print("Data inserted successfully into the database")
conn.close()
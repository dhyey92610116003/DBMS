import pandas as pd
df=pd.read_csv('students.csv')
print("Student records are:")
print(df)
print("\nTotal number of students are:",len(df))
print("\nColumn Names:")
print(df.columns)
import pandas as pd
import numpy as np

emp_dict = {
    "Id": [1, 2, 3, 4],
    "Name": ["Pankaj", "Meghna", "David", "Lisa"],
    "Role": ["CEO", np.nan, np.nan, np.nan],
    "Salary": [100, 200, np.nan, np.nan]
}

df = pd.DataFrame(emp_dict)

print("Original DataFrame:")
print(df)

print("\nFirst 2 Rows:")
print(df.head(2))

print("\nLast 2 Rows:")
print(df.tail(2))

print("\nTotal Number of Null Values:")
print(df.isnull().sum().sum())

print("\nDataFrame Information:")
df.info()

df_rows_dropped = df.dropna()
print("\nDataFrame After Dropping Rows with Null Values:")
print(df_rows_dropped)

df_cols_dropped = df.dropna(axis=1)
print("\nDataFrame After Dropping Columns with Null Values:")
print(df_cols_dropped)

df_salary_filled = df.copy()
df_salary_filled["Salary"] = df_salary_filled["Salary"].fillna(300)

print("\nDataFrame After Filling Salary Null Values with 300:")
print(df_salary_filled)

df_role_filled = df.copy()
df_role_filled["Role"] = df_role_filled["Role"].fillna("CEO")

print("\nDataFrame After Filling Role Null Values with 'CEO':")
print(df_role_filled)
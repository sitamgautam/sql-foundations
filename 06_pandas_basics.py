# ============================================
# Pandas Basics for Data Engineering
# read_csv, head, describe, dtypes,
# fillna, dropna, groupby, agg, merge
# ============================================

import pandas as pd
import numpy as np

# ============================================
# FIRST -- CREATE SAMPLE DATA TO PRACTICE ON
# ============================================

# Sample employees dataset
employees_data = {
    'employee_id': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve',
             'Frank', 'Grace', 'Henry', 'Iris', 'Jack'],
    'department': ['Engineering', 'Sales', 'Engineering', 'HR',
                   'Sales', 'Engineering', 'HR', 'Sales',
                   'Engineering', 'HR'],
    'salary': [95000, 62000, 88000, 71000, None,
               105000, 68000, None, 91000, 74000],
    'age': [28, 34, 31, 45, 29, 38, 52, 27, 33, 41],
    'join_date': ['2021-03-15', '2019-07-01', '2020-11-20',
                  '2018-05-10', '2022-01-08', '2017-09-30',
                  '2016-12-01', '2023-02-14', '2021-08-22',
                  '2019-04-17']
}

# Sample orders dataset for merge practice
orders_data = {
    'order_id': [101, 102, 103, 104, 105, 106],
    'employee_id': [1, 2, 3, 1, 5, 99],
    'product': ['Laptop', 'Mouse', 'Monitor', 'Keyboard', 'Webcam', 'Desk'],
    'amount': [1200, 25, 350, 75, 90, 500]
}

# Create dataframes
df_employees = pd.DataFrame(employees_data)
df_orders = pd.DataFrame(orders_data)

# Save as CSV files so you can practice read_csv
df_employees.to_csv('employees.csv', index=False)
df_orders.to_csv('orders.csv', index=False)

print("Sample CSV files created: employees.csv and orders.csv")
print("=" * 60)


# ============================================
# 1. READ_CSV -- Load data from a file
# ============================================

print("\n1. READ_CSV")
print("-" * 40)

# Basic read
df = pd.read_csv('employees.csv')
print("Basic read_csv:")
print(df)

# Read with specific dtypes
df = pd.read_csv(
    'employees.csv',
    dtype={'employee_id': int, 'name': str, 'department': str},
    parse_dates=['join_date']
)
print("\nread_csv with dtypes and parse_dates:")
print(df.dtypes)


# ============================================
# 2. HEAD, DESCRIBE, DTYPES -- Explore your data
# ============================================

print("\n\n2. HEAD, DESCRIBE, DTYPES")
print("-" * 40)

# head -- first 5 rows by default
print("df.head():")
print(df.head())

# head with custom number
print("\ndf.head(3) -- first 3 rows only:")
print(df.head(3))

# tail -- last 5 rows
print("\ndf.tail(3) -- last 3 rows:")
print(df.tail(3))

# describe -- statistical summary of numeric columns
print("\ndf.describe():")
print(df.describe())

# dtypes -- data type of each column
print("\ndf.dtypes:")
print(df.dtypes)

# shape -- rows and columns count
print(f"\ndf.shape: {df.shape}")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# info -- full overview including nulls
print("\ndf.info():")
df.info()

# Check missing values per column
print("\nMissing values per column:")
print(df.isnull().sum())


# ============================================
# 3. FILLNA AND DROPNA -- Handle missing data
# ============================================

print("\n\n3. FILLNA AND DROPNA")
print("-" * 40)

# Show rows with missing values
print("Rows with missing salary:")
print(df[df['salary'].isnull()])

# dropna -- remove rows with any missing value
df_dropped = df.dropna()
print(f"\ndf.dropna() -- rows before: {len(df)}, rows after: {len(df_dropped)}")

# dropna on specific column only
df_dropped_col = df.dropna(subset=['salary'])
print(f"df.dropna(subset=['salary']) -- rows after: {len(df_dropped_col)}")

# fillna with a fixed value
df_filled_zero = df.copy()
df_filled_zero['salary'] = df_filled_zero['salary'].fillna(0)
print("\ndf.fillna(0) -- missing salary replaced with 0:")
print(df_filled_zero[['name', 'salary']])

# fillna with column mean -- most common in data engineering
df_filled_mean = df.copy()
mean_salary = df_filled_mean['salary'].mean()
df_filled_mean['salary'] = df_filled_mean['salary'].fillna(mean_salary)
print(f"\ndf.fillna(mean) -- missing salary replaced with mean ({mean_salary:.0f}):")
print(df_filled_mean[['name', 'salary']])

# fillna with forward fill -- use previous row value
df_filled_ffill = df.copy()
df_filled_ffill['salary'] = df_filled_ffill['salary'].ffill()
print("\ndf.ffill() -- missing salary filled from previous row:")
print(df_filled_ffill[['name', 'salary']])


# ============================================
# 4. GROUPBY AND AGG -- Summarise data
# ============================================

print("\n\n4. GROUPBY AND AGG")
print("-" * 40)

# Use filled dataframe for groupby (no nulls)
df_clean = df.copy()
df_clean['salary'] = df_clean['salary'].fillna(df_clean['salary'].mean())

# Basic groupby -- average salary per department
print("Average salary per department:")
print(df_clean.groupby('department')['salary'].mean().round(0))

# groupby with multiple aggregations using agg
print("\nMultiple aggregations per department:")
dept_summary = df_clean.groupby('department').agg(
    employee_count=('name', 'count'),
    avg_salary=('salary', 'mean'),
    max_salary=('salary', 'max'),
    min_salary=('salary', 'min'),
    avg_age=('age', 'mean')
).round(0)
print(dept_summary)

# groupby with count
print("\nEmployee count per department:")
print(df_clean.groupby('department')['name'].count())

# groupby with sort
print("\nDepartments sorted by average salary:")
avg_by_dept = df_clean.groupby('department')['salary'].mean().sort_values(ascending=False)
print(avg_by_dept.round(0))

# groupby multiple columns
print("\nAverage salary by department and age group:")
df_clean['age_group'] = pd.cut(df_clean['age'],
                                bins=[0, 30, 40, 100],
                                labels=['Under 30', '30-40', 'Over 40'])
print(df_clean.groupby(['department', 'age_group'])['salary'].mean().round(0))


# ============================================
# 5. MERGE -- Join two dataframes
# ============================================

print("\n\n5. MERGE")
print("-" * 40)

df_orders = pd.read_csv('orders.csv')

print("Employees dataframe:")
print(df_clean[['employee_id', 'name', 'department']].head())

print("\nOrders dataframe:")
print(df_orders)

# INNER MERGE -- only employees who have orders
inner_merge = pd.merge(
    df_clean[['employee_id', 'name', 'department']],
    df_orders,
    on='employee_id',
    how='inner'
)
print("\nINNER merge -- only employees with orders:")
print(inner_merge)

# LEFT MERGE -- all employees, even those without orders
left_merge = pd.merge(
    df_clean[['employee_id', 'name', 'department']],
    df_orders,
    on='employee_id',
    how='left'
)
print("\nLEFT merge -- all employees, NaN where no order:")
print(left_merge)

# Find employees with no orders -- same as SQL WHERE IS NULL
print("\nEmployees with no orders:")
no_orders = left_merge[left_merge['order_id'].isnull()]
print(no_orders[['employee_id', 'name', 'department']])

# Total amount spent per employee using merge + groupby
print("\nTotal order amount per employee:")
total_per_employee = left_merge.groupby('name')['amount'].sum().sort_values(ascending=False)
print(total_per_employee)


# ============================================
# 6. FULL MINI ETL PIPELINE
# Combining everything together
# ============================================

print("\n\n6. FULL MINI ETL PIPELINE")
print("-" * 40)
print("Load -> Inspect -> Clean -> Transform -> Merge -> Export")

# Step 1: Load
print("\nStep 1: Load")
df_emp = pd.read_csv('employees.csv', parse_dates=['join_date'])
df_ord = pd.read_csv('orders.csv')
print(f"Employees loaded: {len(df_emp)} rows")
print(f"Orders loaded: {len(df_ord)} rows")

# Step 2: Inspect
print("\nStep 2: Inspect")
print(f"Missing values: {df_emp.isnull().sum().sum()} total")
print(f"Columns: {list(df_emp.columns)}")

# Step 3: Clean
print("\nStep 3: Clean")
df_emp['salary'] = df_emp['salary'].fillna(df_emp['salary'].mean())
print(f"Missing values after cleaning: {df_emp.isnull().sum().sum()}")

# Step 4: Transform
print("\nStep 4: Transform")
df_emp['seniority'] = df_emp['salary'].apply(
    lambda x: 'Senior' if x > 85000 else ('Mid' if x > 65000 else 'Junior')
)
dept_stats = df_emp.groupby('department').agg(
    headcount=('name', 'count'),
    avg_salary=('salary', 'mean')
).round(0)
print(dept_stats)

# Step 5: Merge
print("\nStep 5: Merge")
final = pd.merge(df_emp, df_ord, on='employee_id', how='left')
print(f"Final dataset rows: {len(final)}")

# Step 6: Export
final.to_csv('final_output.csv', index=False)
dept_stats.to_csv('department_summary.csv')
print("\nStep 6: Exported to final_output.csv and department_summary.csv")
print("\nETL pipeline complete.")
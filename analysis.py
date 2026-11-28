import pandas as pd

# Load CSV file
df = pd.read_csv("expenses.csv")

# Display first 5 rows
print(df.head())
# Number of rows and columns
print(df.shape)

# Column names and data types
print(df.info())

# Missing values
print(df.isnull().sum())

# Duplicate records
print(df.duplicated().sum())

# Statistical summary
print(df.describe())
print("Dataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print(df.dtypes)
df["Date"] = pd.to_datetime(df["Date"])

print(df.dtypes)
print(df["Date"].head())
total_expense = df["Amount"].sum()

print("Total Expenses:", total_expense)
average_expense = df["Amount"].mean()

print("Average Transaction:", average_expense)
category_expense = df.groupby("Category")["Amount"].sum()

print(category_expense)
highest_category = category_expense.idxmax()

print("Highest Spending Category:", highest_category)
df["Month"] = df["Date"].dt.to_period("M").astype(str)

monthly_expense = df.groupby("Month")["Amount"].sum()

print(monthly_expense)
payment_analysis = df.groupby("Payment")["Amount"].sum()

print("Payment Method Analysis:")
print(payment_analysis)
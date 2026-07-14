"""
WEEK 3: NUMPY AND PANDAS FOR DATA MANIPULATION
--------------------------------------------
Topics covered: NumPy arrays, operations, broadcasting,
Pandas DataFrames, Series, indexing, and data grouping.

Dataset used: ../datasets/sales_dataset.csv
(A synthetic retail sales dataset with Region, Category, Quantity,
UnitPrice, and Sales columns — including some missing values on purpose,
so the cleaning steps below have something real to do.)

This file contains:
1. Hands-On Task 1 - NumPy arrays, operations, broadcasting
2. Hands-On Task 2 - Pandas DataFrame/Series basics, indexing, grouping
3. Client Project - Clean and aggregate the sales dataset
"""

import numpy as np
import pandas as pd
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "datasets", "sales_dataset.csv")


# ============================================================
# HANDS-ON TASK 1: NUMPY ARRAYS, OPERATIONS, BROADCASTING
# ============================================================
def numpy_demo():
    print("=" * 50)
    print("NUMPY DEMO")
    print("=" * 50)

    # Creating arrays
    arr1 = np.array([10, 20, 30, 40, 50])
    arr2 = np.array([1, 2, 3, 4, 5])
    print(f"arr1: {arr1}")
    print(f"arr2: {arr2}")

    # Basic operations
    print(f"arr1 + arr2 = {arr1 + arr2}")
    print(f"arr1 - arr2 = {arr1 - arr2}")
    print(f"arr1 * arr2 = {arr1 * arr2}")
    print(f"arr1 / arr2 = {arr1 / arr2}")

    # Aggregate functions
    print(f"\nSum: {arr1.sum()}, Mean: {arr1.mean()}, Std Dev: {arr1.std():.2f}")
    print(f"Max: {arr1.max()}, Min: {arr1.min()}")

    # 2D array (matrix)
    matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    print(f"\n2D Matrix:\n{matrix}")
    print(f"Matrix shape: {matrix.shape}")
    print(f"Transpose:\n{matrix.T}")

    # BROADCASTING: applying an operation to every element without a loop
    # Here, a single number (scalar) is "broadcast" across the whole array.
    prices = np.array([100, 200, 300, 400])
    discount_applied = prices * 0.9  # 10% discount broadcast to all elements
    print(f"\nOriginal prices: {prices}")
    print(f"After 10% discount (broadcasting): {discount_applied}")

    # Broadcasting a 1D array across a 2D matrix
    tax_per_column = np.array([1.05, 1.10, 1.18])  # different tax rate per column
    matrix_with_tax = matrix * tax_per_column
    print(f"\nMatrix with per-column tax broadcasting:\n{matrix_with_tax}")


# ============================================================
# HANDS-ON TASK 2: PANDAS BASICS - DATAFRAME, SERIES, INDEXING, GROUPING
# ============================================================
def pandas_basics_demo():
    print("\n" + "=" * 50)
    print("PANDAS BASICS DEMO")
    print("=" * 50)

    # Series: a single labeled column of data
    marks_series = pd.Series([85, 90, 78, 92, 88], name="Marks")
    print(f"Pandas Series:\n{marks_series}")

    # DataFrame: a table (multiple columns)
    df = pd.DataFrame({
        "Name": ["Arun", "Divya", "Karthik", "Meena", "Priya"],
        "Marks": [85, 90, 78, 92, 88],
        "Subject": ["Python", "SQL", "Python", "Stats", "SQL"],
    })
    print(f"\nDataFrame:\n{df}")

    # Indexing / selecting data
    print(f"\nFirst 3 rows (head):\n{df.head(3)}")
    print(f"\nSelecting the 'Marks' column:\n{df['Marks']}")
    print(f"\nRows where Marks > 85:\n{df[df['Marks'] > 85]}")
    print(f"\nRow at index 2 (using iloc):\n{df.iloc[2]}")

    # Grouping
    grouped = df.groupby("Subject")["Marks"].mean()
    print(f"\nAverage marks grouped by Subject:\n{grouped}")


# ============================================================
# CLIENT PROJECT: CLEAN AND AGGREGATE THE SALES DATASET
# ============================================================
def client_project_demo():
    print("\n" + "=" * 50)
    print("CLIENT PROJECT: CLEAN & AGGREGATE SALES DATASET")
    print("=" * 50)

    # Load the dataset
    df = pd.read_csv(DATA_PATH)
    print(f"\nOriginal dataset shape: {df.shape}")
    print(f"Missing values before cleaning:\n{df.isnull().sum()}")

    # STEP 1: Handle missing values
    # For Quantity: fill missing with the median quantity (robust to outliers)
    df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())

    # For Sales: recompute it from Quantity * UnitPrice where missing,
    # since we can derive it rather than guessing
    df["Sales"] = df["Sales"].fillna(df["Quantity"] * df["UnitPrice"])

    print(f"\nMissing values after cleaning:\n{df.isnull().sum()}")

    # STEP 2: Aggregate - total and average sales by Region
    region_summary = df.groupby("Region")["Sales"].agg(["sum", "mean", "count"])
    region_summary.columns = ["Total_Sales", "Average_Sales", "Order_Count"]
    region_summary = region_summary.round(2).sort_values("Total_Sales", ascending=False)
    print(f"\nSales Summary by Region:\n{region_summary}")

    # STEP 3: Aggregate - total sales by Category
    category_summary = df.groupby("Category")["Sales"].sum().round(2).sort_values(ascending=False)
    print(f"\nTotal Sales by Category:\n{category_summary}")

    # STEP 4: Top 5 highest value orders
    top_orders = df.sort_values("Sales", ascending=False).head(5)
    print(f"\nTop 5 Highest Value Orders:\n{top_orders[['OrderID', 'Region', 'Category', 'Sales']]}")

    # Save cleaned dataset for Week 4 visualization tasks
    output_path = os.path.join(os.path.dirname(__file__), "cleaned_sales_dataset.csv")
    df.to_csv(output_path, index=False)
    print(f"\nCleaned dataset saved to: {output_path}")


if __name__ == "__main__":
    numpy_demo()
    pandas_basics_demo()
    client_project_demo()

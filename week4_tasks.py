"""
WEEK 4: DATA VISUALIZATION WITH MATPLOTLIB AND SEABORN
--------------------------------------------
Topics covered: Matplotlib basic plots, Seaborn advanced plots
(heatmaps, pairplots).

Dataset used: ../week3_numpy_pandas/cleaned_sales_dataset.csv
(the cleaned dataset produced at the end of Week 3)

This file contains:
1. Hands-On Task 1 - Matplotlib basic plots (line, bar, pie)
2. Hands-On Task 2 - Seaborn advanced plots (heatmap, pairplot)
3. Client Project - A one-page visual dashboard of the sales dataset
   (scatter plot, histogram, and more)

All charts are saved as PNG files in this folder instead of using plt.show(),
so they work in a headless environment. Open the images after running.
"""

import matplotlib
matplotlib.use("Agg")  # non-interactive backend, saves files instead of popping up windows

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "week3_numpy_pandas", "cleaned_sales_dataset.csv")
OUTPUT_DIR = os.path.dirname(__file__)

sns.set_style("whitegrid")


def load_data():
    return pd.read_csv(DATA_PATH)


# ============================================================
# HANDS-ON TASK 1: MATPLOTLIB BASIC PLOTS
# ============================================================
def matplotlib_basic_plots(df):
    print("=" * 50)
    print("MATPLOTLIB BASIC PLOTS")
    print("=" * 50)

    # 1. LINE PLOT - total sales trend by OrderID (as a simple sequence)
    plt.figure(figsize=(10, 5))
    plt.plot(df["OrderID"], df["Sales"], color="steelblue", linewidth=1)
    plt.title("Sales Trend Across Orders")
    plt.xlabel("Order ID")
    plt.ylabel("Sales (₹)")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "01_line_plot_sales_trend.png"), dpi=120)
    plt.close()
    print("Saved: 01_line_plot_sales_trend.png")

    # 2. BAR PLOT - total sales by region
    region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    plt.bar(region_sales.index, region_sales.values, color="coral")
    plt.title("Total Sales by Region")
    plt.xlabel("Region")
    plt.ylabel("Total Sales (₹)")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "02_bar_plot_sales_by_region.png"), dpi=120)
    plt.close()
    print("Saved: 02_bar_plot_sales_by_region.png")

    # 3. PIE CHART - proportion of sales by category
    category_sales = df.groupby("Category")["Sales"].sum()
    plt.figure(figsize=(7, 7))
    plt.pie(category_sales.values, labels=category_sales.index, autopct="%1.1f%%", startangle=90)
    plt.title("Sales Share by Category")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "03_pie_chart_category_share.png"), dpi=120)
    plt.close()
    print("Saved: 03_pie_chart_category_share.png")


# ============================================================
# HANDS-ON TASK 2: SEABORN ADVANCED PLOTS
# ============================================================
def seaborn_advanced_plots(df):
    print("\n" + "=" * 50)
    print("SEABORN ADVANCED PLOTS")
    print("=" * 50)

    # 1. HEATMAP - correlation between numeric columns
    numeric_df = df[["Quantity", "UnitPrice", "Sales"]]
    correlation = numeric_df.corr()

    plt.figure(figsize=(6, 5))
    sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
    plt.title("Correlation Heatmap (Quantity, UnitPrice, Sales)")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "04_heatmap_correlation.png"), dpi=120)
    plt.close()
    print("Saved: 04_heatmap_correlation.png")

    # 2. PAIRPLOT - relationships between numeric variables, colored by Region
    pairplot_fig = sns.pairplot(df[["Quantity", "UnitPrice", "Sales", "Region"]], hue="Region")
    pairplot_fig.fig.suptitle("Pairplot of Sales Data by Region", y=1.02)
    pairplot_fig.savefig(os.path.join(OUTPUT_DIR, "05_pairplot_by_region.png"), dpi=120)
    plt.close("all")
    print("Saved: 05_pairplot_by_region.png")


# ============================================================
# CLIENT PROJECT: SALES DASHBOARD (MULTIPLE PLOTS IN ONE FIGURE)
# ============================================================
def client_project_dashboard(df):
    print("\n" + "=" * 50)
    print("CLIENT PROJECT: SALES DASHBOARD")
    print("=" * 50)

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Sales Data Dashboard", fontsize=16, fontweight="bold")

    # Panel 1: Scatter plot - Quantity vs Sales
    axes[0, 0].scatter(df["Quantity"], df["Sales"], alpha=0.6, color="teal")
    axes[0, 0].set_title("Quantity vs Sales")
    axes[0, 0].set_xlabel("Quantity")
    axes[0, 0].set_ylabel("Sales (₹)")

    # Panel 2: Histogram - distribution of Sales
    axes[0, 1].hist(df["Sales"], bins=20, color="mediumpurple", edgecolor="black")
    axes[0, 1].set_title("Distribution of Sales")
    axes[0, 1].set_xlabel("Sales (₹)")
    axes[0, 1].set_ylabel("Frequency")

    # Panel 3: Boxplot - Sales by Region (spotting outliers)
    sns.boxplot(data=df, x="Region", y="Sales", ax=axes[1, 0], hue="Region", legend=False)
    axes[1, 0].set_title("Sales Distribution by Region")

    # Panel 4: Bar chart - Average Sales by Category
    avg_by_category = df.groupby("Category")["Sales"].mean().sort_values(ascending=False)
    axes[1, 1].bar(avg_by_category.index, avg_by_category.values, color="goldenrod")
    axes[1, 1].set_title("Average Sales by Category")
    axes[1, 1].tick_params(axis="x", rotation=30)

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig(os.path.join(OUTPUT_DIR, "06_client_dashboard.png"), dpi=120)
    plt.close()
    print("Saved: 06_client_dashboard.png")


if __name__ == "__main__":
    df = load_data()
    print(f"Loaded cleaned dataset: {df.shape[0]} rows, {df.shape[1]} columns\n")

    matplotlib_basic_plots(df)
    seaborn_advanced_plots(df)
    client_project_dashboard(df)

    print("\nAll charts generated successfully. Check the PNG files in this folder.")

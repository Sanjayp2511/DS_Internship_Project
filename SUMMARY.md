# Week 4 Summary — Data Visualization with Matplotlib and Seaborn

## Concepts Learned
- **Matplotlib Basic Plots**: line plots (trends over a sequence), bar plots (comparing
  categories), pie charts (proportions of a whole).
- **Seaborn Advanced Plots**: heatmaps (visualizing correlation matrices with color intensity),
  pairplots (grid of scatter plots showing relationships between every pair of numeric variables,
  optionally colored by a category).
- **Dashboards**: combining multiple plots into a single figure using `plt.subplots()` to tell a
  complete visual story in one view.

## What I Built
1. **Matplotlib plots** — sales trend line chart, total sales by region bar chart, and a sales
   share by category pie chart.
2. **Seaborn plots** — a correlation heatmap between Quantity, UnitPrice, and Sales, and a
   pairplot colored by Region to spot regional patterns.
3. **Client Project: Sales Dashboard** — a single 2x2 dashboard figure combining a scatter plot
   (Quantity vs Sales), a histogram (Sales distribution), a boxplot (Sales by Region, useful for
   spotting outliers), and a bar chart (average Sales by Category).

All charts are saved as PNG files in this folder (`01_...png` through `06_...png`).

## Key Takeaway
Different chart types answer different questions: a bar chart compares totals, a histogram
shows distribution shape, a boxplot reveals outliers and spread, and a heatmap condenses a whole
correlation table into an intuitive color grid. Picking the right chart for the question is as
important as making the chart itself.

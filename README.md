# Month 1 – Python Basics and Data Manipulation

This repository contains my complete Month 1 internship project, covering all four weekly
tasks: Python fundamentals, data structures, NumPy/Pandas, and data visualization.

## Objectives
- Learn Python programming basics.
- Practice data manipulation with basic Python, NumPy, and Pandas.
- Implement basic Python scripts for data processing and visualization.

## Project Structure

```
month1_project/
├── week1_python_basics/
│   ├── week1_tasks.py       # Temperature converter, calculator, avg-temp client project
│   └── SUMMARY.md           # Concepts learned
├── week2_data_structures/
│   ├── week2_tasks.py       # Data structures, functions, lambda, recursion, data cleaning
│   └── SUMMARY.md
├── week3_numpy_pandas/
│   ├── week3_tasks.py       # NumPy arrays/broadcasting, Pandas basics, clean & aggregate data
│   ├── cleaned_sales_dataset.csv   # generated after running week3_tasks.py
│   └── SUMMARY.md
├── week4_visualization/
│   ├── week4_tasks.py       # Matplotlib + Seaborn plots, dashboard client project
│   ├── 01-06_*.png          # generated chart images after running week4_tasks.py
│   └── SUMMARY.md
├── datasets/
│   └── sales_dataset.csv    # synthetic sales dataset used across weeks 3 & 4
├── requirements.txt
└── README.md
```

## How to Run

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd month1_project
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run each week's script in order (Week 3 generates a cleaned CSV that Week 4 depends on):
   ```bash
   python week1_python_basics/week1_tasks.py
   python week2_data_structures/week2_tasks.py
   python week3_numpy_pandas/week3_tasks.py
   python week4_visualization/week4_tasks.py
   ```

4. Week 4 will generate 6 PNG chart files inside `week4_visualization/`.

## Weekly Breakdown

| Week | Topic | Client Project Deliverable |
|------|-------|------------------------------|
| 1 | Python Basics | Weekly average temperature report |
| 2 | Data Structures & Functions | Data cleaning script (remove duplicates, filter invalid records) |
| 3 | NumPy & Pandas | Cleaned & aggregated sales dataset (by Region and Category) |
| 4 | Visualization | Sales dashboard (scatter, histogram, boxplot, bar chart) |

## Tech Stack
- Python 3
- NumPy
- Pandas
- Matplotlib
- Seaborn

## Author
Sanjay — BCA Final Year, Sri Paramakalyani College, Tirunelveli, Tamil Nadu

# Python, Pandas and Visualisation — Practice Tasks

Four weeks of Python and data analysis tasks, kept as a record of the fundamentals: Python
syntax and data structures, functions, NumPy, Pandas cleaning and aggregation, and
Matplotlib/Seaborn charts.

## What is in here

| Path | Covers |
| --- | --- |
| `week1_tasks.py` | Python basics: temperature converter, calculator, weekly average temperature report |
| `week2_tasks.py` | Data structures, functions, lambdas, recursion, a data-cleaning script |
| `week3_tasks.py` | NumPy arrays and broadcasting, Pandas cleaning and aggregation |
| `week4_tasks.py` | Matplotlib and Seaborn plots, a 2x2 sales dashboard |
| `01_...png` – `06_...png` | The six charts `week4_tasks.py` writes |
| `SUMMARY.md` | Notes from week 4 |
| `sales_dataset.csv` | Synthetic sales data used in weeks 3 and 4 |
| `cleaned_sales_dataset.csv` | Output of `week3_tasks.py`, and the input to week 4 |
| `month_2/` | Titanic survival prediction: logistic regression notebook and written report |

## How to run

```bash
git clone https://github.com/Sanjayp2511/DS_Internship_Project.git
cd DS_Internship_Project
pip install -r requirements.txt

python week1_tasks.py
python week2_tasks.py
python week3_tasks.py   # writes cleaned_sales_dataset.csv
python week4_tasks.py   # writes the six chart PNGs
```

Week 3 has to run before week 4: week 4 reads the cleaned CSV.

## Month 2 — Titanic survival prediction

`month_2/titanic.ipynb` trains a logistic regression model on the Titanic dataset and reaches
81.01% accuracy. `month_2/Titanic_Survival_Prediction_Report.pdf` is the written report and
`month_2/README.md` has the method and results.

## Tech

Python 3 · NumPy · Pandas · Matplotlib · Seaborn · scikit-learn

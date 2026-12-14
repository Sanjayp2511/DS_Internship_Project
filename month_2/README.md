# Titanic Survival Prediction

### Project overview

The objective is to build a simple predictive model on the Titanic dataset to predict whether a
passenger survived, from selected passenger and travel features.

### Dataset

The Titanic dataset contains 891 passenger records and 12 columns. The target variable is
`Survived`: 0 did not survive, 1 survived.

### Data preprocessing

- Missing `Age` values were replaced with the median age.
- Missing `Embarked` values were replaced with the most frequent value.
- The `Cabin` column was removed because of its large number of missing values.
- Categorical features were converted into numerical features using one-hot encoding.

### Features used

`Pclass`, `Sex`, `Age`, `SibSp`, `Parch`, `Fare`, `Embarked`

### Model

A **Logistic Regression** model was used for binary classification. The dataset was split 80/20:
712 training records and 179 test records.

### Model performance

**Accuracy: 81.01%**

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| 0 — did not survive | 0.83 | 0.86 | 0.84 |
| 1 — survived | 0.79 | 0.74 | 0.76 |

### Confusion matrix

```text
[[90 15]
 [19 55]]
```

### Files

- `titanic.ipynb` — the notebook
- `Titanic_Survival_Prediction_Report.pdf` — the written report

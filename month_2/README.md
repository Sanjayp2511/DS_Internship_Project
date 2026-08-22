# Skybrisk Internship – Month 2
## Titanic Survival Prediction

### Project Overview

This project was completed as part of the Skybrisk Data Science Internship – Month 2.

The objective is to build a simple predictive model using the Titanic dataset to predict whether a passenger survived based on selected passenger and travel-related features.

### Dataset

The Titanic dataset contains 891 passenger records and 12 columns.

The target variable is:

- `Survived` – 0 represents did not survive and 1 represents survived.

### Data Preprocessing

The following preprocessing steps were performed:

- Missing `Age` values were replaced with the median age.
- Missing `Embarked` values were replaced with the most frequent value.
- The `Cabin` column was removed because of its large number of missing values.
- Categorical features were converted into numerical features using one-hot encoding.

### Features Used

- `Pclass`
- `Sex`
- `Age`
- `SibSp`
- `Parch`
- `Fare`
- `Embarked`

### Model

A **Logistic Regression** model was used for binary classification.

The dataset was divided into:

- 80% training data – 712 records
- 20% testing data – 179 records

### Model Performance

**Accuracy: 81.01%**

| Class | Precision | Recall | F1-Score |
|---|---:|---:|---:|
| 0 – Did not survive | 0.83 | 0.86 | 0.84 |
| 1 – Survived | 0.79 | 0.74 | 0.76 |

### Confusion Matrix

```text
[[90 15]
 [19 55]]


# Curriculum-Industry Skill Gap Feature Store Using Feast

## Student Details

- Name: SAI KARTHIK REDDY SAVANAM
- Register Number: 231FA04133
- Section: Sec-09

---

## Problem Statement

The curriculum-industry skill-gap problem focuses on identifying the difference between the skills students currently possess and the skill levels expected by industry.

This project converts a curriculum-industry skill-gap dataset into a Feast-based feature store. Feature engineering is performed on the original dataset, and the engineered features are stored as Parquet offline data. Feast is then used for historical feature retrieval, online feature retrieval, and integration with a machine-learning model.

---

## Dataset

### Dataset Size

- Number of records: 5000
- Number of original columns: 12

### Original Dataset Columns

1. REG NUMBER
2. Graduation Year
3. Skill Name
4. Skill Category
5. Curriculum Coverage
6. Practical Exposure
7. Student Skill Level
8. Project Experience
9. Industry Importance
10. Job Demand
11. Future Demand
12. Required Skill Level

### Target

The machine-learning target is:

- Required Skill Level

### Dataset Creation

The dataset was created as a curriculum-industry skill-gap dataset containing student skill information, curriculum exposure, practical experience, industry requirements, job demand, and future demand.

---

## Feature Engineering

The following engineered features were created.

### 1. Skill Gap

Skill Gap measures the difference between the industry-required skill level and the student's current skill level.

Formula:

Skill Gap = Required Skill Level - Student Skill Level

### 2. Industry Relevance Score

This feature combines industry importance, job demand, and future demand.

Formula:

Industry Relevance Score =
(Industry Importance + Job Demand + Future Demand) / 3

### 3. Learning Exposure Score

This feature combines curriculum coverage and practical exposure.

Formula:

Learning Exposure Score =
(Curriculum Coverage + Practical Exposure) / 2

---

## Feast Features

The FeatureView contains:

| Feature | Meaning |
|---|---|
| Student Skill Level | Current skill level of the student |
| Required Skill Level | Skill level required by industry |
| Skill Gap | Difference between required and current skill level |
| Industry Relevance Score | Combined industry importance, job demand and future demand |
| Learning Exposure Score | Combined curriculum and practical exposure |
| Project Experience | Student project experience |

---

## Feast Entity

The Feast entity is:

- Entity: Student
- Entity key: REG NUMBER

REG NUMBER uniquely identifies a student and is therefore used as the entity join key.

---

## Feast Architecture

Original Dataset

↓

Feature Engineering

↓

Parquet Offline Data

↓

Feast Data Source

↓

Feast FeatureView

↓

Historical Feature Retrieval

↓

Model Training

↓

Materialization

↓

Online Store

↓

Online Feature Retrieval

↓

Prediction

---

## Feast Implementation

### Entity

The `student` entity uses `REG NUMBER` as the join key.

### Data Source

The engineered features are stored in:

`data/skill_gap_features.parquet`

### FeatureView

The FeatureView is:

`student_skill_gap_features`

### Registration

The Feast repository was registered using:

`feast apply`

### Historical Retrieval

Historical features were retrieved using:

`get_historical_features()`

### Model

A Random Forest Regressor was trained using the Feast historical features.

### Online Retrieval

Features were retrieved from the SQLite online store using:

`get_online_features()`

---

## Results

### Historical Feature Output

Historical feature retrieval successfully produced the student-level feature dataset containing:

- REG NUMBER
- event_timestamp
- Student Skill Level
- Required Skill Level
- Skill Gap
- Industry Relevance Score
- Learning Exposure Score
- Project Experience

### Model Performance

Model:

Random Forest Regressor

- MAE: 0.0
- MSE: 0.0
- R² Score: 1.0

The perfect score is influenced by the feature construction because Skill Gap is directly derived from Required Skill Level and Student Skill Level.

### Online Feature Output

The trained Feast feature store was materialized into a SQLite online store and features were retrieved for an individual student using online feature retrieval.

### Final Prediction

The retrieved online features were supplied to the trained Random Forest model to generate the final Required Skill Level prediction.

---

# Required Analysis

## 1. What is the entity in your Feast implementation?

The entity is `student`.

`REG NUMBER` is used as the entity join key because it identifies each student.

## 2. List the features stored in your FeatureView.

The features are:

- Student Skill Level
- Required Skill Level
- Skill Gap
- Industry Relevance Score
- Learning Exposure Score
- Project Experience

## 3. Explain how one feature was calculated.

Skill Gap was calculated as:

Skill Gap = Required Skill Level - Student Skill Level

For example, if the required skill level is 5 and the student's skill level is 3:

Skill Gap = 5 - 3 = 2

## 4. What is the difference between your original dataset and the feature dataset?

The original dataset contains the complete curriculum-industry skill-gap information with 12 original columns.

The feature dataset contains selected information and engineered features required for the Feast FeatureView.

## 5. What is the purpose of the offline store?

The offline store contains historical feature data and is used for historical feature retrieval and model training.

## 6. What is the purpose of the online store?

The online store provides features for low-latency retrieval during prediction or inference.

## 7. What is the purpose of feast apply?

`feast apply` registers the entities, data sources and FeatureViews defined in the Feast repository.

## 8. What does materialization do?

Materialization transfers feature data into the online store so that features can be retrieved for online inference.

## 9. What is the advantage of retrieving features through Feast instead of manually calculating them separately during training and prediction?

Feast provides a centralized feature definition and retrieval mechanism. The same feature definitions can be used for historical training data and online prediction, reducing duplicated feature-calculation logic.

## 10. State two limitations of your current dataset.

1. The dataset represents a limited set of curriculum and industry skill information.
2. The dataset does not contain continuously updated real-world industry data.

## 11. State two ways your feature store could be improved when more curriculum and industry evidence becomes available.

1. Add more curriculum, job-market and industry skill data and update the feature store regularly.
2. Add additional engineered features based on real-time industry demand and emerging technologies.

---

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Feast
- Parquet
- SQLite
- Google Colab
- GitHub

---

## Project Structure

```text
MLOps-Feast-SkillGap/
│
├── data/
│   └── skill_gap_features.parquet
│
├── feature_repo/
│   ├── feature_store.yaml
│   ├── features.py
│   └── __init__.py
│
├── README.md
│
└── MLOps_Feast_SkillGap.ipynb

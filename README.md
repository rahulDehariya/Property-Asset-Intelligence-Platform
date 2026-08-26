# 🏢 Property Asset Intelligence Platform

An end-to-end Machine Learning and Analytics platform for predicting property maintenance needs, prioritizing inspections, and monitoring portfolio health using PostgreSQL, Python, Scikit-learn, and Streamlit.

---

## 🚀 Project Overview

Managing hundreds of commercial and residential buildings requires proactive decision-making.

This platform combines Machine Learning with Business Intelligence to help property managers:

- Predict buildings that require maintenance
- Prioritize inspection schedules
- Monitor the overall health of the property portfolio
- Visualize operational KPIs through an interactive dashboard

---

## ✨ Features

### 🔧 Maintenance Prediction (Classification)

Predicts whether a building requires maintenance based on operational and inspection data.

**Algorithm**

- Random Forest Classifier

**Output**

- Maintenance Required
- Prediction Probability

---

### 📋 Inspection Priority (Regression)

Predicts an inspection priority score for each building.

**Algorithm**

- Random Forest Regressor

**Output**

- Inspection Score (0–100)
- Priority Level
    - 🔴 Critical
    - 🟠 High
    - 🟡 Medium
    - 🟢 Low

---

### 📊 Asset Health Dashboard

Executive dashboard providing portfolio-level insights.

Includes:

- Portfolio Health Score
- Total Buildings
- Maintenance Jobs
- Maintenance Cost
- Average Inspection Score
- Property Type Distribution
- Maintenance Cost by Site
- Inspection Score Distribution
- Top 10 Highest Risk Buildings

---

# 🏗 Project Architecture

```text
                         PostgreSQL Database
                                  │
                                  │
                    SQL + CTE Analytical Queries
                                  │
                                  ▼
                    Dashboard / ML Datasets
                                  │
                 ┌────────────────┴────────────────┐
                 │                                 │
                 ▼                                 ▼
       Maintenance Module               Inspection Module
      (Classification)                 (Regression)
                 │                                 │
                 └──────────────┬──────────────────┘
                                │
                       Trained Models (.pkl)
                                │
                                ▼
                      Inference & Prediction
                                │
                                ▼
                        Streamlit Dashboard
                                │
                                ▼
                          End User Interface
```

---

# 📂 Project Structure

```text
Property-Asset-Intelligence-Platform/

│
├── config
│   ├── db_config.py
│
├── database/
│   ├── schema.sql
│   ├── db_config.py
│   ├── load_data.py
│   └── generators/
│
├── models/
│
├── modules/
│
│   ├── maintenance/
│   │
│   ├── inspection/
│   │
│   ├── dashboard/
│   │
│   └── common/
│
├── dashboard/
│   ├── Home.py
│   └── pages/
│
├── requirements.txt
└── README.md
```

---

# ⚙️ Tech Stack

## Database

- PostgreSQL

## Backend

- Python 3.11
- SQLAlchemy
- Pandas

## Machine Learning

- Scikit-learn
- Random Forest Classifier
- Random Forest Regressor

## Visualization

- Streamlit
- Plotly

---

# 📊 Machine Learning Workflow

```text
Database

↓

SQL Dataset

↓

Feature Engineering

↓

Preprocessing

↓

Model Training

↓

Evaluation

↓

Feature Importance

↓

Model Saving

↓

Inference

↓

Prediction

↓

Streamlit Dashboard
```

---

# 📈 Model Performance

## Maintenance Prediction

| Metric | Score |
|---------|--------|
| Accuracy | 98% |
| Precision | 96.8% |
| Recall | 96.8% |
| F1 Score | 96.8% |
| ROC-AUC | 97.7% |

---

## Inspection Priority

| Metric | Score |
|---------|--------|
| MAE | 1.65 |
| RMSE | 2.30 |
| R² Score | 0.9916 |

---

# 🚀 Getting Started

## Clone Repository

```bash
git clone https://github.com/your-username/property-asset-intelligence-platform.git

cd property-asset-intelligence-platform
```

---

## Create Virtual Environment

```bash
python -m venv .venv
```

Activate

```bash
source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment

Create a `.env`

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=property_asset_intelligence
DB_USER=your_username
DB_PASSWORD=your_password
```

---

## Load Database

```bash
python database/load_data.py
```

---

## Train Models

Maintenance

```bash
python -m modules.maintenance.train
```

Inspection

```bash
python -m modules.inspection.train
```

---

## Launch Dashboard

```bash
streamlit run dashboard/Home.py
```

---

# Future Improvements

- SHAP Explainability
- Hyperparameter Tuning
- Docker Deployment
- CI/CD Pipeline
- Cloud Deployment
- REST API using FastAPI
- Real-time Prediction Service

---

# Author

**Rahul Dehariya**

Built with ❤️ using Python, PostgreSQL, Scikit-learn and Streamlit.
## 🔬 Point-in-Time-Correct Maintenance ML Dataset

The maintenance classifier now uses a historical snapshot design instead of a rule-generated target.

For each building and monthly snapshot date:

```text
Previous 180 days                         Next monthly observation
------------------                        ------------
maintenance jobs                         maintenance jobs
maintenance cost                         ↓
emergency/high-priority jobs          TARGET
inspection condition                     maintenance_required
complaints
building/property attributes
        ↓
    ML FEATURES
```

### Target definition

`maintenance_required = 1` when the building has at least one maintenance job strictly after the snapshot date and before the next monthly observation. The target comes from a future maintenance outcome, so it is not built from the same historical features used by the model.

### Leakage controls

- Historical features are limited to records available on or before the snapshot date.
- Future maintenance events are used only to construct the label.
- Monthly chronological snapshots are used instead of random row-level sampling.
- `incident` is excluded from this predictive dataset because the current schema has no incident event date; using its total count would risk future-data leakage.
- `snapshot_date` is retained for temporal splitting but is not a model feature.

The reproducible dataset builder is `database/build_ml_dataset.py` and the validation checks are in `database/validate_ml_dataset.py`.

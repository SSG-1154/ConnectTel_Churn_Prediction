# ConnectTel Customer Churn Prediction

An end-to-end Machine Learning project that predicts customer churn and provides actionable business insights to help telecom companies improve customer retention.

## Project Overview

Customer churn occurs when customers stop using a company's services. Retaining existing customers is important for business growth.

This project uses Machine Learning to identify customers who are likely to leave ConnectTel and helps the business take proactive retention actions.

## Objectives

- Perform Exploratory Data Analysis (EDA).
- Understand customer churn patterns.
- Perform data preprocessing and feature engineering.
- Train and compare Machine Learning models.
- Evaluate model performance.
- Explain predictions using SHAP.
- Build an interactive Streamlit dashboard.
- Provide business recommendations for customer retention.

## Dataset

**Dataset:** Telco Customer Churn Dataset

**Source:** [IBM Telco Customer Churn Dataset](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)

- Total Records: 7,043
- Total Columns: 21
- Target Variable: `Churn`
- Target Classes: Yes / No

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- SHAP
- Streamlit
- FastAPI
- SQLAlchemy
- SQLite
- Git and GitHub

## Machine Learning Models

The following models were trained and evaluated:

1. Logistic Regression
2. Random Forest Classifier

### Model Performance

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 73.81% | 76.37% |
| Precision | 50.43% | 54.85% |
| Recall | 78.34% | 62.03% |
| F1 Score | 61.36% | 58.22% |

**Selected Model:** Logistic Regression

Logistic Regression was selected based on its higher F1 score, which provides a better balance between precision and recall for this project.

## Exploratory Data Analysis

Key observations:

- Overall customer churn rate is approximately 26.54%.
- Month-to-month contract customers show higher churn.
- Customers with shorter tenure are more likely to churn.
- Long-term contracts are associated with lower churn.

## Explainable AI (SHAP)

SHAP was used to understand how different customer features influence model predictions.

Generated visualizations:

- `reports/shap_summary.png`
- `reports/shap_bar.png`

Feature importance visualizations:

- `reports/feature_importance.png`
- `reports/feature_importance.csv`

## Streamlit Dashboard

The interactive dashboard provides:

- Customer overview and KPIs.
- Churn distribution.
- Churn analysis by contract.
- Customer information and search.
- Individual customer churn prediction.
- Estimated churn probability.
- Retention recommendations.

## Project Structure

```text
ConnectTel_Churn_Prediction/
│
├── app/
│   ├── auth_routes.py
│   ├── config.py
│   ├── email_service.py
│   └── otp.py
│
├── data/
│   └── raw/
│       └── WA_Fn-UseC_-Telco-Customer-Churn.csv
│
├── database/
│   └── models.py
│
├── models/
│   └── best_churn_model.pkl
│
├── notebooks/
│   └── 03_Model_Training.ipynb
│
├── pages/
│   ├── 1_Login.py
│   ├── 2_Register.py
│   ├── 3_Forgot_Password.py
│   ├── 4_Dashboard.py
│   └── 5_Delete_Account.py
│
├── reports/
│   ├── business_insights.md
│   ├── feature_importance.csv
│   ├── feature_importance.png
│   ├── model_comparison.csv
│   ├── shap_bar.png
│   └── shap_summary.png
│
├── src/
│   ├── train_model.py
│   ├── evaluate_model.py
│   ├── feature_analysis.py
│   └── shap_analysis.py
│
├── streamlit_app.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/SSG-1154/ConnectTel_Churn_Prediction.git
cd ConnectTel_Churn_Prediction
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Backend

```bash
python -m uvicorn app.main:app --reload
```

### 6. Run the Streamlit Application

Open another terminal:

```bash
python -m streamlit run streamlit_app.py
```

## Business Recommendations

Based on the analysis, ConnectTel can consider:

- Offering personalized retention plans to month-to-month customers.
- Providing loyalty benefits to new customers.
- Encouraging customers to choose long-term contracts.
- Identifying high-risk customers for proactive support.
- Using customer feedback to improve service quality.

## Project Limitations

- Model performance depends on the available historical dataset.
- Predictions are estimates and not guarantees of customer behavior.
- Business recommendations should be validated through real-world experiments.
- The dataset may not represent every telecom customer segment.

## Future Improvements

- Hyperparameter optimization.
- Advanced ensemble models.
- Improved customer segmentation.
- Production deployment.
- Real-time churn monitoring.

## Author

**Sachin Gadekar**

Computer Science Graduate

GitHub: [SSG-1154](https://github.com/SSG-1154)

## Acknowledgements

Thanks to the providers of the Telco Customer Churn dataset and the open-source Python Machine Learning community.

---

**ConnectTel Customer Churn Prediction — Turning Customer Data into Retention Insights.**
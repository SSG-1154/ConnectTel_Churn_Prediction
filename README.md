# 📊 ConnectTel – Customer Churn Prediction

An end-to-end Machine Learning application that predicts customer churn, analyzes customer behavior, and provides actionable business insights to help telecom companies improve customer retention.

**Live Application:** [ConnectTel Dashboard](https://connecttelchurnprediction-dvzf8e69mc5mxncmr6pucs.streamlit.app/)

**Backend API:** [ConnectTel FastAPI](https://connecttel-churn-prediction.onrender.com/)

**API Documentation:** [Swagger UI](https://connecttel-churn-prediction.onrender.com/docs)

---

## 🚀 Project Overview

Customer churn occurs when customers stop using a company's products or services. High customer churn can negatively affect business growth and revenue.

ConnectTel uses Machine Learning to identify customers who are more likely to leave a telecom service. The application provides customer analytics, churn predictions, and retention recommendations through an interactive dashboard.

The project combines Machine Learning, FastAPI, Streamlit, and database-based authentication into a complete application.

## 🎯 Project Objectives

- Perform Exploratory Data Analysis (EDA).
- Identify important customer churn patterns.
- Perform data preprocessing and feature engineering.
- Train and compare Machine Learning models.
- Evaluate model performance using multiple metrics.
- Explain model predictions using SHAP.
- Develop an interactive customer analytics dashboard.
- Implement user registration and login authentication.
- Provide business recommendations for customer retention.

## 📁 Dataset

**Dataset:** IBM Telco Customer Churn Dataset

**Source:** [Telco Customer Churn – Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)

| Dataset Information | Details |
|---|---|
| Total Records | 7,043 |
| Total Columns | 21 |
| Target Variable | Churn |
| Target Classes | Yes / No |
| Churned Customers | 1,869 |
| Overall Churn Rate | 26.54% |

## 🛠️ Technologies Used

**Programming Language**
- Python

**Data Analysis and Visualization**
- Pandas
- NumPy
- Matplotlib
- Seaborn

**Machine Learning**
- Scikit-learn
- Logistic Regression
- Random Forest
- SHAP

**Backend and Frontend**
- FastAPI
- Streamlit
- Requests

**Database and Authentication**
- SQLAlchemy
- SQLite
- PostgreSQL
- JWT Authentication

**Deployment and Development**
- Git
- GitHub
- Render
- Streamlit Community Cloud

## 🤖 Machine Learning Models

The following models were trained and evaluated:

1. Logistic Regression
2. Random Forest Classifier

### Model Performance

| Evaluation Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 73.81% | 76.37% |
| Precision | 50.43% | 54.85% |
| Recall | 78.34% | 62.03% |
| F1 Score | 61.36% | 58.22% |

**Selected Model: Logistic Regression**

Logistic Regression was selected because it achieved a higher F1 score, providing a better balance between precision and recall for this project.

## 📈 Exploratory Data Analysis

Important observations:

- Overall customer churn rate is approximately 26.54%.
- Month-to-month contract customers show higher churn.
- Customers with shorter tenure are more likely to churn.
- Long-term contracts are associated with lower churn.

These findings help identify customer groups that may benefit from targeted retention strategies.

## 🔍 Explainable AI (SHAP)

SHAP (SHapley Additive exPlanations) was used to understand how customer features influence Machine Learning predictions.

Generated visualizations:

- `reports/shap_summary.png`
- `reports/shap_bar.png`
- `reports/feature_importance.png`
- `reports/feature_importance.csv`

## 📊 Application Features

### 1. User Authentication
- User registration.
- Secure password hashing.
- Login authentication.
- JWT-based access control.
- Account deletion.

### 2. Customer Analytics Dashboard
- Total customer count.
- Churned customer count.
- Overall churn percentage.
- Churn distribution chart.
- Churn analysis by contract.

### 3. Customer Details
- View customer information.
- Search customers using Customer ID.
- Display customer records in a structured table.

### 4. Churn Prediction
- Enter customer information.
- Predict whether a customer is likely to churn.
- Display estimated churn probability.
- Provide retention recommendations.

### 5. Account Management
- Protected account deletion.
- Logout functionality.
- Forgot Password page.

## 🌐 Live Deployment

| Component | Platform | Link |
|---|---|---|
| Frontend | Streamlit Cloud | [Open Dashboard](https://connecttelchurnprediction-dvzf8e69mc5mxncmr6pucs.streamlit.app/) |
| Backend | Render | [Open API](https://connecttel-churn-prediction.onrender.com/) |
| API Documentation | FastAPI Swagger | [View API Docs](https://connecttel-churn-prediction.onrender.com/docs) |

The deployed application uses PostgreSQL for its hosted database configuration.

## 🏗️ Project Architecture

```text
                  User
                   |
                   v
           Streamlit Frontend
                   |
          Login / Registration
                   |
                   v
              FastAPI
                   |
          JWT Authentication
                   |
                   v
              Database
                   |
                   v
          Customer Dashboard
                   |
                   v
           Machine Learning
                   |
                   v
           Churn Prediction
                   |
                   v
         Retention Recommendations
```

## 📂 Project Structure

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

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/SSG-1154/ConnectTel_Churn_Prediction.git

cd ConnectTel_Churn_Prediction
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Configure the required backend environment variables before starting the backend:

- `DATABASE_URL`
- `SECRET_KEY`

Use your own local database configuration and a secure secret key. Do not commit secrets or database credentials to GitHub.

### 6. Run the FastAPI Backend

```bash
python -m uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Run the Streamlit Application

Open another terminal and run:

```bash
python -m streamlit run streamlit_app.py
```

The application will open in your browser.

## 💡 Business Recommendations

Based on the analysis, telecom companies can consider:

- Offering personalized retention plans to month-to-month customers.
- Providing loyalty benefits to new customers.
- Encouraging customers to choose long-term contracts.
- Identifying high-risk customers for proactive support.
- Improving customer support and service quality.
- Monitoring customer feedback to reduce churn.

## ⚠️ Project Limitations

- Model performance depends on the available historical dataset.
- Predictions are estimates, not guarantees of customer behavior.
- Business recommendations should be validated through real-world experiments.
- The dataset may not represent every telecom customer segment.

## 🔮 Future Improvements

- Experiment with advanced ensemble Machine Learning models.
- Improve model performance through further hyperparameter optimization.
- Add more customer segmentation techniques.
- Introduce automated model monitoring.
- Improve password recovery functionality.
- Add real-time customer data integration.

## 👨‍💻 Author

**Sachin Gadekar**

Computer Science Graduate

**GitHub:** [SSG-1154](https://github.com/SSG-1154)

**Project Repository:** [ConnectTel Customer Churn Prediction](https://github.com/SSG-1154/ConnectTel_Churn_Prediction)

## 🙏 Acknowledgements

- IBM Telco Customer Churn Dataset.
- Kaggle dataset community.
- Open-source Python and Machine Learning community.

---

**ConnectTel Customer Churn Prediction – Turning Customer Data into Retention Insights.**

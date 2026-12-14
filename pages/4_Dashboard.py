
import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(
    page_title="ConnectTel Dashboard",
    page_icon="📊",
    layout="wide"
)

# LOGIN CHECK
if not st.session_state.get("access_token"):
    st.warning("Please login first.")
    st.page_link("pages/1_Login.py", label="Go to Login")
    st.stop()

# PATHS
DATA_PATH = "data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv"
MODEL_PATH = "models/best_churn_model.pkl"

# LOAD DATA
@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


st.title("📊 ConnectTel Customer Churn Dashboard")
st.write("Customer analytics and Machine Learning prediction platform.")
st.divider()

# CHECK FILES
if not os.path.exists(DATA_PATH):
    st.error("Dataset not found. Check data/raw folder.")
    st.stop()

if not os.path.exists(MODEL_PATH):
    st.error("Trained model not found. Train the model first.")
    st.stop()

df = load_data()
model = load_model()

# METRICS
total_customers = len(df)
churn_count = (df["Churn"] == "Yes").sum()
churn_percentage = churn_count / total_customers * 100

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Churned Customers", f"{churn_count:,}")
col3.metric("Churn Percentage", f"{churn_percentage:.2f}%")

st.divider()

# CHURN ANALYSIS
st.subheader("📈 Customer Churn Analysis")

chart1, chart2 = st.columns(2)

with chart1:
    st.write("Churn Distribution")
    st.bar_chart(df["Churn"].value_counts())

with chart2:
    st.write("Churn by Contract")
    contract_churn = pd.crosstab(
        df["Contract"], df["Churn"]
    )
    st.bar_chart(contract_churn)

st.divider()

# CUSTOMER SEARCH
st.subheader("👥 Customer Details")

search = st.text_input("Search Customer ID")

filtered_df = df.copy()

if search:
    filtered_df = filtered_df[
        filtered_df["customerID"].str.contains(
            search, case=False, na=False
        )
    ]

st.dataframe(
    filtered_df.head(100),
    use_container_width=True,
    hide_index=True
)

st.divider()

# CHURN PREDICTION
st.subheader("🤖 Customer Churn Prediction")
st.write("Enter customer information to predict churn risk.")

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        gender = st.selectbox(
            "Gender", ["Male", "Female"]
        )

        senior = st.selectbox(
            "Senior Citizen", [0, 1]
        )

        partner = st.selectbox(
            "Partner", ["Yes", "No"]
        )

        dependents = st.selectbox(
            "Dependents", ["Yes", "No"]
        )

        tenure = st.slider(
            "Tenure (Months)", 0, 72, 12
        )

        phone = st.selectbox(
            "Phone Service", ["Yes", "No"]
        )

        multiple_lines = st.selectbox(
            "Multiple Lines",
            ["Yes", "No", "No phone service"]
        )

        internet = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )

    with col2:
        online_security = st.selectbox(
            "Online Security",
            ["Yes", "No", "No internet service"]
        )

        online_backup = st.selectbox(
            "Online Backup",
            ["Yes", "No", "No internet service"]
        )

        device_protection = st.selectbox(
            "Device Protection",
            ["Yes", "No", "No internet service"]
        )

        tech_support = st.selectbox(
            "Tech Support",
            ["Yes", "No", "No internet service"]
        )

        streaming_tv = st.selectbox(
            "Streaming TV",
            ["Yes", "No", "No internet service"]
        )

        streaming_movies = st.selectbox(
            "Streaming Movies",
            ["Yes", "No", "No internet service"]
        )

        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )

        paperless = st.selectbox(
            "Paperless Billing", ["Yes", "No"]
        )

        payment = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )

    monthly_charges = st.number_input(
        "Monthly Charges",
        min_value=0.0,
        max_value=2000.0,
        value=70.0
    )

    total_charges = st.number_input(
        "Total Charges",
        min_value=0.0,
        max_value=100000.0,
        value=840.0
    )

    submitted = st.form_submit_button(
        "Predict Churn",
        use_container_width=True
    )

    if submitted:

        customer = pd.DataFrame([{
            "gender": gender,
            "SeniorCitizen": senior,
            "Partner": partner,
            "Dependents": dependents,
            "tenure": tenure,
            "PhoneService": phone,
            "MultipleLines": multiple_lines,
            "InternetService": internet,
            "OnlineSecurity": online_security,
            "OnlineBackup": online_backup,
            "DeviceProtection": device_protection,
            "TechSupport": tech_support,
            "StreamingTV": streaming_tv,
            "StreamingMovies": streaming_movies,
            "Contract": contract,
            "PaperlessBilling": paperless,
            "PaymentMethod": payment,
            "MonthlyCharges": monthly_charges,
            "TotalCharges": total_charges
        }])

        prediction = model.predict(customer)[0]
        probability = model.predict_proba(customer)[0][1]

        st.divider()
        st.subheader("Prediction Result")

        if prediction == 1:
            st.error("⚠️ Customer is predicted to CHURN")
            st.write(
                "Recommended action: Consider personalized retention support."
            )
        else:
            st.success("✅ Customer is predicted to STAY")
            st.write("Continue regular customer engagement.")

        st.metric(
            "Estimated Churn Probability",
            f"{probability * 100:.2f}%"
        )

        st.progress(float(probability))


# SIDEBAR
with st.sidebar:

    st.title("ConnectTel")
    st.caption("Customer Analytics Platform")

    st.divider()

    st.write("Logged in as:")

    # FIX: Handle None or empty email
    user_email = st.session_state.get("user_email") or "User"
    st.write(user_email)

    if st.button("Logout", use_container_width=True):
        st.session_state.pop("access_token", None)
        st.session_state.pop("user_email", None)
        st.switch_page("streamlit_app.py")

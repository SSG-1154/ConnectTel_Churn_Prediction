
import streamlit as st

st.set_page_config(
    page_title="ConnectTel | Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

st.title("📊 ConnectTel Customer Churn Prediction")

st.markdown("""
### Welcome to ConnectTel!

An intelligent platform to predict customer churn
and help businesses improve customer retention.
""")

st.info("Please login or register to continue.")

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Platform", "Machine Learning")

with col2:
    st.metric("Backend", "FastAPI")

with col3:
    st.metric("Database", "SQLite")

st.caption("ConnectTel Customer Churn Prediction | Version 1.0")

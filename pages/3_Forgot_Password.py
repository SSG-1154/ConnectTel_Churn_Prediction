
import os
import streamlit as st
import requests

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
).rstrip("/")

st.set_page_config(
    page_title="Change Password | ConnectTel",
    page_icon="🔑",
    layout="centered"
)

st.title("🔑 Change Password")

st.info(
    "Password reset is temporarily unavailable. "
    "Please contact the administrator for help."
)

st.divider()

st.page_link(
    "pages/1_Login.py",
    label="← Back to Login"
)

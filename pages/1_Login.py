
import os
import streamlit as st
import requests

# Backend API URL
try:
    API_URL = st.secrets["API_URL"].rstrip("/")
except (KeyError, FileNotFoundError):
    API_URL = os.getenv(
        "API_URL",
        "http://127.0.0.1:8000"
    ).rstrip("/")


st.set_page_config(
    page_title="Login | ConnectTel",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 ConnectTel Login")
st.subheader("Welcome Back!")
st.write("Login to access your Customer Churn Dashboard.")

# Initialize session state
if "access_token" not in st.session_state:
    st.session_state.access_token = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None


# Login form
with st.form("login_form"):
    email = st.text_input(
        "Email Address",
        placeholder="Enter your email"
    )

    password = st.text_input(
        "Password",
        type="password",
        placeholder="Enter your password"
    )

    login_button = st.form_submit_button(
        "Login",
        use_container_width=True
    )


# Login authentication
if login_button:
    if not email or not password:
        st.warning("Please enter email and password.")

    else:
        try:
            response = requests.post(
                f"{API_URL}/auth/login",
                json={
                    "email": email,
                    "password": password
                },
                timeout=30
            )

            if response.status_code == 200:
                result = response.json()

                st.session_state.access_token = result["access_token"]
                st.session_state.user_email = email

                st.success("Login successful!")
                st.info("You are now authenticated.")

            else:
                try:
                    error = response.json().get(
                        "detail",
                        "Login failed."
                    )
                except ValueError:
                    error = "Login failed."

                st.error(error)

        except requests.exceptions.RequestException:
            st.error(
                "Cannot connect to backend. Please try again."
            )


# Navigation links
st.divider()

st.write("New to ConnectTel?")

st.page_link(
    "pages/2_Register.py",
    label="Create an Account"
)

st.page_link(
    "pages/3_Forgot_Password.py",
    label="Forgot Password?"
)

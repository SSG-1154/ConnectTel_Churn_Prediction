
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
    page_title="Register | ConnectTel",
    page_icon="📝",
    layout="centered"
)

st.title("📝 Create Your Account")
st.write("Join ConnectTel Customer Churn Prediction Platform.")


# Registration form
with st.form("register_form"):
    full_name = st.text_input(
        "Full Name",
        placeholder="Enter your full name"
    )

    email = st.text_input(
        "Email Address",
        placeholder="Enter your email"
    )

    password = st.text_input(
        "Password",
        type="password",
        placeholder="Create a password"
    )

    confirm_password = st.text_input(
        "Confirm Password",
        type="password",
        placeholder="Re-enter your password"
    )

    register_button = st.form_submit_button(
        "Create Account",
        use_container_width=True
    )


# Registration authentication
if register_button:
    if not full_name or not email or not password or not confirm_password:
        st.warning("Please fill in all fields.")

    elif len(password) < 8:
        st.warning("Password must contain at least 8 characters.")

    elif password != confirm_password:
        st.error("Passwords do not match.")

    else:
        try:
            response = requests.post(
                f"{API_URL}/auth/register",
                json={
                    "full_name": full_name,
                    "email": email,
                    "password": password
                },
                timeout=30
            )

            if response.status_code == 200:
                st.success("Account created successfully!")
                st.info("Please go to Login page to continue.")

            else:
                try:
                    error = response.json().get(
                        "detail",
                        "Registration failed."
                    )
                except ValueError:
                    error = "Registration failed."

                st.error(error)

        except requests.exceptions.RequestException:
            st.error(
                "Cannot connect to backend. Please try again."
            )


# Navigation
st.divider()

st.write("Already have an account?")

st.page_link(
    "pages/1_Login.py",
    label="Go to Login"
)

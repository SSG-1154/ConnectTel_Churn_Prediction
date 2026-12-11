
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Change Password | ConnectTel",
    page_icon="🔑",
    layout="centered"
)

st.title("🔑 Change Password")

st.write(
    "Enter your registered email and create a new password."
)

with st.form("change_password_form"):

    email = st.text_input(
        "Registered Email",
        placeholder="Enter your registered email"
    )

    new_password = st.text_input(
        "New Password",
        type="password"
    )

    confirm_password = st.text_input(
        "Confirm New Password",
        type="password"
    )

    submit = st.form_submit_button(
        "Change Password",
        use_container_width=True
    )


if submit:

    if not email or not new_password or not confirm_password:
        st.warning("Please fill in all fields.")

    elif len(new_password) < 8:
        st.warning(
            "Password must contain at least 8 characters."
        )

    elif new_password != confirm_password:
        st.error("Passwords do not match.")

    else:

        try:
            response = requests.post(
                f"{API_URL}/auth/reset-password",
                json={
                    "email": email,
                    "new_password": new_password
                },
                timeout=10
            )

            if response.status_code == 200:

                st.success(
                    "Password changed successfully! Please login."
                )

            else:
                st.error(
                    response.json().get(
                        "detail",
                        "Unable to change password."
                    )
                )

        except requests.exceptions.RequestException:
            st.error(
                "Cannot connect to FastAPI server."
            )


st.divider()

st.page_link(
    "pages/1_Login.py",
    label="← Back to Login"
)

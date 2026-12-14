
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
    page_title="Delete Account | ConnectTel",
    page_icon="🗑️",
    layout="centered"
)

st.title("🗑️ Delete Account")

st.warning(
    "Account deletion is permanent. Your account information "
    "will be removed and this action cannot be undone."
)

# Check login
if "access_token" not in st.session_state or not st.session_state.access_token:
    st.error("Please login first.")
    st.page_link("pages/1_Login.py", label="Go to Login")
    st.stop()

st.write("Logged in as:")
st.write(st.session_state.get("user_email", "User"))

st.divider()

confirm = st.checkbox(
    "I understand that deleting my account is permanent."
)

if st.button(
    "Permanently Delete My Account",
    type="primary",
    use_container_width=True
):

    if not confirm:
        st.warning("Please confirm before deleting your account.")

    else:
        token = st.session_state["access_token"]

        try:
            response = requests.delete(
                f"{API_URL}/auth/delete-account",
                headers={
                    "Authorization": f"Bearer {token}"
                },
                timeout=30
            )

            if response.status_code == 200:
                st.session_state.pop("access_token", None)
                st.session_state.pop("user_email", None)

                st.success("Your account has been deleted.")
                st.switch_page("streamlit_app.py")

            else:
                try:
                    error = response.json().get(
                        "detail",
                        "Unable to delete account."
                    )
                except ValueError:
                    error = "Unable to delete account."

                st.error(error)

        except requests.exceptions.RequestException:
            st.error(
                "Cannot connect to backend. Please try again."
            )


st.divider()

st.page_link(
    "pages/1_Login.py",
    label="← Back to Login"
)

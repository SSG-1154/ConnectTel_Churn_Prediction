
import smtplib
from email.message import EmailMessage

from app.config import (
    EMAIL_ADDRESS,
    EMAIL_PASSWORD,
    SMTP_SERVER,
    SMTP_PORT
)


def send_otp_email(receiver_email: str, otp: str):
    if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
        raise ValueError("Email configuration is missing.")

    message = EmailMessage()
    message["Subject"] = "ConnectTel - Password Reset OTP"
    message["From"] = EMAIL_ADDRESS
    message["To"] = receiver_email

    message.set_content(
        f"""
Hello,

Your ConnectTel password reset OTP is:

{otp}

This OTP is valid for 5 minutes.

If you did not request this, please ignore this email.

ConnectTel Team
"""
    )

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.send_message(message)

    return True

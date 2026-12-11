import secrets
import hashlib
import hmac

from app.config import SECRET_KEY


def generate_otp():
    return str(secrets.randbelow(900000) + 100000)


def hash_otp(otp: str) -> str:
    return hmac.new(
        SECRET_KEY.encode(),
        otp.encode(),
        hashlib.sha256
    ).hexdigest()


def verify_otp(otp: str, stored_hash: str) -> bool:
    return hmac.compare_digest(
        hash_otp(otp),
        stored_hash
    )
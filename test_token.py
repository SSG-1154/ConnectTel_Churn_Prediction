
from jose import jwt
from app.token import create_access_token
from app.config import SECRET_KEY, ALGORITHM

data = {
    "sub": "test@example.com"
}

token = create_access_token(data)

print("JWT Token Generated Successfully!")
print("Token:", token)

decoded = jwt.decode(
    token,
    SECRET_KEY,
    algorithms=[ALGORITHM]
)

print("Decoded Token:", decoded)
print("Email:", decoded["sub"])


from app.auth import hash_password, verify_password

password = "TestPassword123"

hashed = hash_password(password)

print("Original Password:", password)
print("Hashed Password:", hashed)
print("Password Verification:", verify_password(password, hashed))
print("Wrong Password Check:", verify_password("WrongPassword", hashed))

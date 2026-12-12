
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt, JWTError

from database.db import get_db
from database.models import User, PasswordResetOTP

from app.auth import hash_password, verify_password
from app.schemas import (
    UserRegister,
    UserLogin,
    ResetPasswordRequest
)
from app.token import create_access_token
from app.config import SECRET_KEY, ALGORITHM


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


# ---------------- CURRENT USER AUTHENTICATION ----------------

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    credentials_exception = HTTPException(
        status_code=401,
        detail="Please login first",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        email = payload.get("sub")

        if not email:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:
        raise credentials_exception

    return user


# ---------------- REGISTER API ----------------

@router.post("/register")
def register(
    user_data: UserRegister,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    if len(user_data.password) < 8:
        raise HTTPException(
            status_code=400,
            detail="Password must contain at least 8 characters"
        )

    new_user = User(
        full_name=user_data.full_name,
        email=user_data.email,
        hashed_password=hash_password(
            user_data.password
        )
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Registration failed"
        )

    return {
        "message": "Registration successful",
        "email": new_user.email
    }


# ---------------- LOGIN API ----------------

@router.post("/login")
def login(
    user_data: UserLogin,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if not user or not verify_password(
        user_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token({
        "sub": user.email
    })

    return {
        "message": "Login successful",
        "access_token": access_token,
        "token_type": "bearer"
    }


# ---------------- DELETE ACCOUNT API ----------------

@router.delete("/delete-account")
def delete_account(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:
        db.query(PasswordResetOTP).filter(
            PasswordResetOTP.email == current_user.email
        ).delete(synchronize_session=False)

        db.delete(current_user)
        db.commit()

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Account deletion failed"
        )

    return {
        "message": "Account deleted successfully."
    }


# ---------------- FORGOT PASSWORD API ----------------

@router.post("/forgot-password")
def forgot_password(
    request: ResetPasswordRequest,
    db: Session = Depends(get_db)
):
    raise HTTPException(
        status_code=503,
        detail="Password reset is temporarily unavailable."
    )


# ---------------- RESET PASSWORD API ----------------

@router.post("/reset-password")
def reset_password(
    request: ResetPasswordRequest,
    db: Session = Depends(get_db)
):
    raise HTTPException(
        status_code=503,
        detail="Password reset is temporarily unavailable."
    )

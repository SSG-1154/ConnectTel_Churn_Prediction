
from fastapi import FastAPI

from database.db import engine, Base
from database import models
from app.auth_routes import router as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ConnectTel Customer Churn Prediction API",
    description="Customer churn prediction and authentication API",
    version="1.0.0"
)

app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to ConnectTel API",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}

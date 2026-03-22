from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import joblib
import os

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(BASE_DIR, "model", "model.pkl")
model = joblib.load(model_path)

class CustomerData(BaseModel):
    age: int
    gender: int
    income: int
    city: int
    visit_count: int
    time_on_site: int
    pages_viewed: int
    cart_items: int
    previous_purchases: int
    favorite_category: int
    device: int
    is_weekend: int

@app.get("/hello")
def hello():
    return {"msg": "hello from API"}

@app.post("/predict")
def predict(data: CustomerData):
    input_data = np.array([[ 
        data.age, data.gender, data.income, data.city,
        data.visit_count, data.time_on_site, data.pages_viewed,
        data.cart_items, data.previous_purchases,
        data.favorite_category, data.device, data.is_weekend
    ]])

    proba = model.predict_proba(input_data)[0][1]
    prediction = 1 if proba > 0.5 else 0

    if proba > 0.7:
        action = "Recommend premium products"
    elif proba > 0.4:
        action = "Recommend normal products"
    else:
        action = "Send discount coupon"

    return {
        "prediction": prediction,
        "probability": float(proba),
        "action": action
    }
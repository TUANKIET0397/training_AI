from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import text
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import joblib
import os
from typing import List

from backend.database import SessionLocal, engine
from backend.models import Base, Prediction
from backend.schemas import CustomerData, PredictionResponse
from backend.crud import save_prediction

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database
Base.metadata.create_all(bind=engine)

def ensure_predictions_schema():
    with engine.connect() as conn:
        result = conn.execute(text("PRAGMA table_info(predictions)"))
        cols = {row[1] for row in result}

        missing_cols = []
        if "user_id" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN user_id INTEGER")
        if "age" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN age INTEGER")
        if "gender" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN gender INTEGER")
        if "income" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN income INTEGER")
        if "city" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN city INTEGER")
        if "visit_count" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN visit_count INTEGER")
        if "time_on_site" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN time_on_site INTEGER")
        if "pages_viewed" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN pages_viewed INTEGER")
        if "cart_items" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN cart_items INTEGER")
        if "previous_purchases" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN previous_purchases INTEGER")
        if "favorite_category" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN favorite_category INTEGER")
        if "device" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN device INTEGER")
        if "is_weekend" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN is_weekend INTEGER")
        if "probability" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN probability FLOAT")
        if "prediction" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN prediction INTEGER")
        if "action" not in cols:
            missing_cols.append("ALTER TABLE predictions ADD COLUMN action VARCHAR")

        for stmt in missing_cols:
            conn.execute(text(stmt))
        if missing_cols:
            conn.commit()



# Global model variable
model = None

# Load model when server start
@app.on_event("startup")
def load_model():
    global model
    ensure_predictions_schema()
    base_dir = os.path.dirname(__file__)
    model_path = os.path.abspath(os.path.join(base_dir, "..", "model", "model.pkl"))
    if not os.path.exists(model_path):
        raise RuntimeError(f"Model file not found at: {model_path}")
    model = joblib.load(model_path)
    print("Model loaded successfully!")

# Dependency database
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/hello")
def hello():
    print("hello endpoint hit")
    return {"msg": "Hello from FastAPI (new version) 123"}

@app.get("/delete-all")
def delete_all(db: Session = Depends(get_db)):
    db.query(Prediction).delete()
    db.commit()
    return {"msg": "All data deleted"}

@app.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    total = db.query(Prediction).count()
    high = db.query(Prediction).filter(Prediction.prediction == 1).count()
    low = db.query(Prediction).filter(Prediction.prediction == 0).count()

    return {
        "total_predictions": total,
        "high_purchase": high,
        "low_purchase": low
    }
@app.post("/predict")
def predict(data: CustomerData, db: Session = Depends(get_db)):
    if model is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model is not loaded",
        )

    # Lấy lịch sử user
    last_record = (
        db.query(Prediction)
        .filter(Prediction.user_id == data.user_id)
        .order_by(Prediction.id.desc())
        .first()
    )

    # Nếu user đã tồn tại → cộng dồn hành vi
    if last_record:
        data.visit_count += last_record.visit_count
        data.time_on_site += last_record.time_on_site
        data.pages_viewed += last_record.pages_viewed
        data.cart_items += last_record.cart_items

    input_data = np.array([[ 
        data.age, data.gender, data.income, data.city,
        data.visit_count, data.time_on_site, data.pages_viewed,
        data.cart_items, data.previous_purchases,
        data.favorite_category, data.device, data.is_weekend
    ]])

    try:
        proba = model.predict_proba(input_data)[0][1]
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Prediction failed: {exc}",
        )

    prediction = 1 if proba > 0.5 else 0

    if proba > 0.7:
        action = "Recommend premium products"
    elif proba > 0.4:
        action = "Recommend normal products"
    else:
        action = "Send discount coupon"

    save_prediction(db, data, proba, prediction, action)

    return {
        "prediction": prediction,
        "probability": float(proba),
        "action": action,
        "total_visit": data.visit_count,
        "total_time": data.time_on_site
    }

@app.get("/history/{user_id}", response_model=List[PredictionResponse])
def get_history(user_id: int, db: Session = Depends(get_db)):
    return db.query(Prediction).filter(Prediction.user_id == user_id).all()

@app.get("/predictions", response_model=List[PredictionResponse])
def list_predictions(
    limit: int = 50,
    user_id: int | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(Prediction)
    if user_id is not None:
        query = query.filter(Prediction.user_id == user_id)

    return query.order_by(Prediction.id.desc()).limit(limit).all()
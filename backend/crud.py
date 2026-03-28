from sqlalchemy.orm import Session
from backend.models import Prediction

def save_prediction(db: Session, data, probability, prediction, action):
    db_prediction = Prediction(
        user_id=data.user_id,
        age=data.age,
        gender=data.gender,
        income=data.income,
        city=data.city,
        visit_count=data.visit_count,
        time_on_site=data.time_on_site,
        pages_viewed=data.pages_viewed,
        cart_items=data.cart_items,
        previous_purchases=data.previous_purchases,
        favorite_category=data.favorite_category,
        device=data.device,
        is_weekend=data.is_weekend,
        probability=probability,
        prediction=prediction,
        action=action
    )
    db.add(db_prediction)
    db.commit()
    db.refresh(db_prediction)
    return db_prediction
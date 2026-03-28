from sqlalchemy import Column, Integer, Float, String, ForeignKey
from sqlalchemy.orm import relationship
from backend.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)

class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))

    age = Column(Integer)
    gender = Column(Integer)
    income = Column(Integer)
    city = Column(Integer)
    visit_count = Column(Integer)
    time_on_site = Column(Integer)
    pages_viewed = Column(Integer)
    cart_items = Column(Integer)
    previous_purchases = Column(Integer)
    favorite_category = Column(Integer)
    device = Column(Integer)
    is_weekend = Column(Integer)

    probability = Column(Float)
    prediction = Column(Integer)
    action = Column(String)

    user = relationship("User")
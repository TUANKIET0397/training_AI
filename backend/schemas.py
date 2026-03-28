from pydantic import BaseModel, ConfigDict

class CustomerData(BaseModel):
    user_id: int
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

class PredictionResponse(BaseModel):
    id: int
    user_id: int
    probability: float
    prediction: int
    action: str

    model_config = ConfigDict(from_attributes=True)
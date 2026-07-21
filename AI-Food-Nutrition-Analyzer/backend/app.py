from fastapi import FastAPI
from pydantic import BaseModel

from matching import find_food
from nutrition import get_nutrition

app = FastAPI(title="AI Food Nutrition Analyzer")


class FoodRequest(BaseModel):
    food: str
    quantity: float


@app.get("/")
def home():
    return {"message": "AI Food Nutrition Analyzer API is Running"}


@app.post("/analyze")
def analyze_food(data: FoodRequest):

    matched_food = find_food(data.food)

    if not matched_food:
        return {"error": "Food not found"}

    result = get_nutrition(matched_food, data.quantity)

    return result
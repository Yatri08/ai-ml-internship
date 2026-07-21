from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from matching import find_food
from nutrition import get_nutrition

app = FastAPI(title="AI Food Nutrition Analyzer")

# Allow React frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:5175",
        "http://localhost:5176",
        "http://localhost:5177",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class FoodRequest(BaseModel):
    food: str
    quantity: float


@app.get("/")
def home():
    return {
        "message": "AI Food Nutrition Analyzer API is Running"
    }


@app.post("/analyze")
def analyze_food(data: FoodRequest):
    matched_food = find_food(data.food)

    if not matched_food:
        return {
            "error": "Food not found"
        }

    result = get_nutrition(matched_food, data.quantity)
    return result
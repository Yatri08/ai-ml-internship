import pandas as pd

foods = pd.read_csv("foods.csv")


def get_nutrition(food_name, quantity):
    row = foods[foods["food"] == food_name]

    if row.empty:
        return None

    row = row.iloc[0]

    factor = quantity / 100

    return {
        "food": food_name,
        "quantity": quantity,
        "calories": round(row["calories"] * factor, 2),
        "protein": round(row["protein"] * factor, 2),
        "carbs": round(row["carbs"] * factor, 2),
        "fat": round(row["fat"] * factor, 2),
    }
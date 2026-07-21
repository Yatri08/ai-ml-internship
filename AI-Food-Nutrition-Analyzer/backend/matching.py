from rapidfuzz import process
import pandas as pd

foods = pd.read_csv("foods.csv")

food_list = foods["food"].tolist()


def find_food(user_input):
    match = process.extractOne(user_input, food_list)

    if match:
        return match[0]

    return None
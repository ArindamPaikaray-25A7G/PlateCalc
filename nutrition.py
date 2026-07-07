from dotenv import load_dotenv
import os
import requests

# Load environment variables from .env
load_dotenv()

# Read API key from .env
API_KEY = os.getenv("USDA_API_KEY")


def get_nutrition(food_name):

    url = "https://api.nal.usda.gov/fdc/v1/foods/search"

    params = {
        "query": food_name,
        "api_key": API_KEY
    }

    response = requests.get(url, params=params)

    data = response.json()

    if "foods" not in data or len(data["foods"]) == 0:
        return None

    food = data["foods"][0]

    nutrition = {
        "name": food["description"],
        "calories": 0,
        "protein": 0,
        "fat": 0,
        "carbs": 0
    }

    for nutrient in food.get("foodNutrients", []):

        nutrient_name = nutrient.get("nutrientName", "")
        value = nutrient.get("value", 0)

        if nutrient_name == "Energy":
            nutrition["calories"] = value

        elif nutrient_name == "Protein":
            nutrition["protein"] = value

        elif nutrient_name == "Total lipid (fat)":
            nutrition["fat"] = value

        elif nutrient_name == "Carbohydrate, by difference":
            nutrition["carbs"] = value

    return nutrition
import requests

from config import NUTRITION_API_KEY, NUTRITION_URL

FIELDS = ("calories", "protein_g", "fat_total_g", "carbohydrates_total_g")

NUTRIENT_MAP = {
    "calories": ({1008, 2047, 2048}, {"208", "957", "958"}),
    "protein_g": ({1003}, {"203"}),
    "fat_total_g": ({1004}, {"204"}),
    "carbohydrates_total_g": ({1005}, {"205"}),
}

# Approximate reference values per 100 g: (calories, protein, fat, carbs)
REFERENCE = {
    "spinach": (23, 2.9, 0.4, 3.6), "broccoli": (34, 2.8, 0.4, 6.6),
    "carrot": (41, 0.9, 0.2, 9.6), "tomato": (18, 0.9, 0.2, 3.9),
    "cucumber": (15, 0.7, 0.1, 3.6), "potato": (77, 2.0, 0.1, 17.5),
    "onion": (40, 1.1, 0.1, 9.3), "cauliflower": (25, 1.9, 0.3, 5.0),
    "apple": (52, 0.3, 0.2, 13.8), "banana": (89, 1.1, 0.3, 22.8),
    "orange": (47, 0.9, 0.1, 11.8), "mango": (60, 0.8, 0.4, 15.0),
    "grapes": (69, 0.7, 0.2, 18.1), "papaya": (43, 0.5, 0.3, 10.8),
    "pineapple": (50, 0.5, 0.1, 13.1), "watermelon": (30, 0.6, 0.2, 7.6),
    "chicken breast": (165, 31.0, 3.6, 0.0), "egg": (143, 12.6, 9.5, 0.7),
    "salmon": (208, 20.0, 13.0, 0.0), "mutton": (294, 25.0, 21.0, 0.0),
    "shrimp": (99, 24.0, 0.3, 0.2), "tuna": (132, 28.0, 1.3, 0.0),
    "turkey breast": (135, 30.0, 1.0, 0.0), "crab": (97, 19.0, 1.5, 0.0),
    "lentils": (116, 9.0, 0.4, 20.0), "chickpeas": (164, 8.9, 2.6, 27.4),
    "kidney beans": (127, 8.7, 0.5, 22.8), "tofu": (76, 8.0, 4.8, 1.9),
    "greek yogurt": (59, 10.0, 0.4, 3.6), "brown rice": (123, 2.7, 1.0, 25.6),
    "oats": (389, 16.9, 6.9, 66.3), "paneer": (296, 18.0, 22.0, 3.4),
    "almonds": (579, 21.0, 50.0, 22.0), "cashews": (553, 18.0, 44.0, 30.0),
    "walnuts": (654, 15.0, 65.0, 14.0), "pistachios": (560, 20.0, 45.0, 28.0),
    "raisins": (299, 3.1, 0.5, 79.0), "dates": (282, 2.5, 0.4, 75.0),
    "dried figs": (249, 3.3, 0.9, 64.0), "peanuts": (567, 26.0, 49.0, 16.0),
    "milkshake": (112, 3.9, 3.2, 17.3), "chocolate milkshake": (109, 3.4, 2.9, 17.8),
    "strawberry milkshake": (100, 3.2, 2.5, 16.5), "banana smoothie": (70, 1.2, 0.8, 15.0),
    "protein shake": (80, 12.0, 1.5, 5.0), "mango lassi": (85, 2.5, 2.5, 13.5),
    "orange juice": (45, 0.7, 0.2, 10.4), "coconut water": (19, 0.7, 0.2, 3.7),
}

REFERENCE.update({
    "corn": (86, 3.3, 1.4, 19.0), "sweet corn": (86, 3.3, 1.4, 19.0),
    "cabbage": (25, 1.3, 0.1, 5.8), "peas": (81, 5.4, 0.4, 14.5),
    "bell pepper": (31, 1.0, 0.3, 6.0), "pumpkin": (26, 1.0, 0.1, 6.5),
    "beetroot": (43, 1.6, 0.2, 9.6), "eggplant": (25, 1.0, 0.2, 5.9),
    "okra": (33, 1.9, 0.2, 7.5), "lettuce": (15, 1.4, 0.2, 2.9),
    "mushroom": (22, 3.1, 0.3, 3.3), "garlic": (149, 6.4, 0.5, 33.0),
    "sweet potato": (86, 1.6, 0.1, 20.0),
    "pear": (57, 0.4, 0.1, 15.2), "strawberry": (32, 0.7, 0.3, 7.7),
    "guava": (68, 2.6, 1.0, 14.3), "pomegranate": (83, 1.7, 1.2, 18.7),
    "kiwi": (61, 1.1, 0.5, 14.7), "lemon": (29, 1.1, 0.3, 9.3),
    "coconut": (354, 3.3, 33.5, 15.2),
    "rice": (130, 2.7, 0.3, 28.2), "white rice": (130, 2.7, 0.3, 28.2),
    "bread": (265, 9.0, 3.2, 49.0), "chapati": (297, 9.8, 7.5, 50.0),
    "pasta": (158, 5.8, 0.9, 30.9),
    "milk": (61, 3.2, 3.3, 4.8), "cheese": (402, 25.0, 33.0, 1.3),
    "butter": (717, 0.9, 81.0, 0.1),
    "beef": (250, 26.0, 15.0, 0.0), "pork": (242, 27.0, 14.0, 0.0),
    "pizza": (266, 11.0, 10.0, 33.0), "burger": (295, 17.0, 14.0, 24.0),
    "french fries": (312, 3.4, 15.0, 41.0), "chocolate": (546, 4.9, 31.0, 61.0),
    "ice cream": (207, 3.5, 11.0, 24.0),
})


def _num(value) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def empty_nutrition(food_name: str, grams: float) -> dict:
    data = {"name": food_name, "grams": grams}
    data.update({field: 0.0 for field in FIELDS})
    return data


def _find_reference(food_name: str):
    key = food_name.strip().lower()
    if key in REFERENCE:
        return REFERENCE[key]
    if key.endswith("s") and key[:-1] in REFERENCE:
        return REFERENCE[key[:-1]]
    if len(key) >= 3:
        for ref_name, values in REFERENCE.items():
            if ref_name in key or key in ref_name:
                return values
    return None


def _from_reference(food_name: str, grams: float):
    ref = _find_reference(food_name)
    if not ref:
        return None
    factor = grams / 100.0
    result = {"name": food_name, "grams": grams}
    for field, value in zip(FIELDS, ref):
        result[field] = round(value * factor, 1)
    result["source"] = "Built-in reference values"
    return result


def _parse_food(food: dict) -> dict:
    nutrients = food.get("foodNutrients", [])
    parsed = {}
    for field, (ids, numbers) in NUTRIENT_MAP.items():
        value = 0.0
        for nutrient in nutrients:
            nid = nutrient.get("nutrientId")
            number = str(nutrient.get("nutrientNumber", ""))
            if nid in ids or number in numbers:
                if field == "calories" and str(nutrient.get("unitName", "KCAL")).upper() != "KCAL":
                    continue
                value = _num(nutrient.get("value"))
                if value > 0:
                    break
        parsed[field] = value
    return parsed


def _fetch_api(food_name: str):
    resp = requests.get(
        NUTRITION_URL,
        params={
            "api_key": NUTRITION_API_KEY,
            "query": food_name,
            "dataType": "Foundation,SR Legacy",
            "pageSize": 5,
        },
        timeout=15,
    )
    resp.raise_for_status()
    foods = resp.json().get("foods", [])
    if not foods:
        return None
    return _parse_food(foods[0])


def get_nutrition(food_name: str, grams: float) -> dict:
    item = None
    if NUTRITION_API_KEY:
        try:
            item = _fetch_api(food_name)
        except Exception:
            item = None

    if item and _num(item.get("calories")) > 0:
        factor = grams / 100.0
        result = {"name": food_name, "grams": grams}
        for field in FIELDS:
            result[field] = round(_num(item.get(field)) * factor, 1)
        result["source"] = "USDA FoodData Central"
        return result

    reference = _from_reference(food_name, grams)
    return reference if reference else empty_nutrition(food_name, grams)


def totals(rows: list[dict]) -> dict:
    out = {field: 0.0 for field in FIELDS}
    for row in rows:
        for field in FIELDS:
            out[field] += _num(row.get(field))
    return {field: round(value, 1) for field, value in out.items()}


def api_status():
    if not NUTRITION_API_KEY:
        return False, "No API key found. Add USDA_API_KEY to your .env file."

    try:
        resp = requests.get(
            NUTRITION_URL,
            params={
                "api_key": NUTRITION_API_KEY,
                "query": "banana",
                "dataType": "Foundation,SR Legacy",
                "pageSize": 1,
            },
            timeout=15,
        )
    except Exception as exc:
        return False, f"Could not reach the API: {exc}"

    if resp.status_code in (400, 401, 403):
        return False, "The API rejected this key. Check it for typos."
    if resp.status_code == 429:
        return False, "Rate limit reached. Wait a while and try again."
    if not resp.ok:
        return False, f"API error {resp.status_code}."

    foods = resp.json().get("foods", [])
    if foods and _num(_parse_food(foods[0]).get("calories")) > 0:
        return True, "Connected to USDA FoodData Central. Live nutrition data is available."
    return True, "Connected, but no nutrition data came back for the test food."
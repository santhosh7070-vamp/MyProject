import base64
import os
from io import BytesIO

from PIL import Image

import streamlit as st

FOOD_DIR = "assets/food"

CATEGORIES = {
    "Vegetables": {
        "icon": "🥦",
        "file": "vegetables",
        "image": "https://d2u1z1lopyfwlx.cloudfront.net/thumbnails/6b92b94f-d0dc-5069-999e-7510b2ba8afb/e0768043-f16d-5667-a3cd-c51a212d68ac.jpg",
        "tagline": "Low in calories, rich in fibre, vitamins and minerals.",
        "about": "Vegetables are the edible parts of plants such as leaves, roots, stems and flowers. "
                 "They add volume and fibre to meals without many calories.",
        "benefits": [
            "High in fibre, which supports digestion and keeps you full",
            "Good source of vitamins A, C and K, folate and potassium",
            "Naturally low in fat and calories",
            "Different colours give different plant nutrients",
        ],
        "items": ["spinach", "broccoli", "carrot", "tomato", "cucumber",
                  "potato", "onion", "cauliflower"],
        "tips": [
            "Fill about half your plate with vegetables.",
            "Steam or lightly saute to keep more nutrients than long boiling.",
            "Eat a mix of colours through the week.",
        ],
    },
    "Fruits": {
        "icon": "🍎",
        "file": "fruits",
        "image": "https://st.perplexity.ai/estatic/0b226c450798410ac541646c86ec31afd840e5beab817a5d84fa821e7db61981ec84c3b4a3f072a7a2e1899c9fb06c6e74dfc83f7e1d6e98f5c0417bf907da7f1fb9a86054b3c864f928effe9d7059080510231f9a48507e73d82a2491e8aaf4c4415488e5a1991c3adfca33a446e9ee",
        "tagline": "Naturally sweet, full of vitamins, water and fibre.",
        "about": "Fruits are sweet, juicy foods from flowering plants. "
                 "Whole fruit gives fibre along with natural sugars, which juice mostly removes.",
        "benefits": [
            "Provide vitamin C, potassium and antioxidants",
            "Whole fruit has fibre that slows sugar absorption",
            "Good sweet snack in place of sweets and desserts",
            "Many fruits have high water content for hydration",
        ],
        "items": ["apple", "banana", "orange", "mango", "grapes",
                  "papaya", "pineapple", "watermelon"],
        "tips": [
            "Choose whole fruit over fruit juice.",
            "Pair fruit with nuts or yogurt for a more filling snack.",
            "Fruits like mango and grapes are higher in sugar, so watch portions.",
        ],
    },
    "Non-Veg": {
        "icon": "🍗",
        "file": "non-veg",
        "image": "https://d2u1z1lopyfwlx.cloudfront.net/thumbnails/f9eb8e96-51db-5cdd-8524-551f85ddba12/aea87596-f96d-554b-b6b6-3f49ba6ea7ca.jpg",
        "tagline": "Complete protein plus iron, zinc and vitamin B12.",
        "about": "Non-vegetarian foods include meat, poultry, fish, seafood and eggs. "
                 "They are dense sources of protein, and how you cook them changes the fat content a lot.",
        "benefits": [
            "Complete protein with all essential amino acids",
            "Good source of iron, zinc and vitamin B12",
            "Fatty fish such as salmon provides omega-3 fats",
            "Eggs and lean meat are filling for their calories",
        ],
        "items": ["chicken breast", "egg", "salmon", "mutton",
                  "shrimp", "tuna", "turkey breast", "crab"],
        "tips": [
            "Grilling, baking or steaming adds less fat than deep frying.",
            "Choose lean cuts and remove visible skin and fat.",
            "Keep portions moderate and balance with vegetables.",
        ],
    },
    "Veg": {
        "icon": "🥗",
        "file": "veg",
        "image": "https://d2u1z1lopyfwlx.cloudfront.net/thumbnails/23af616c-6e55-5f68-bd73-fa965348f329/357b6ab9-6a56-5425-b06a-023829db5395.jpg",
        "tagline": "Plant-based meals with grains, pulses, dairy and more.",
        "about": "Vegetarian meals are built from grains, lentils, beans, vegetables and usually dairy. "
                 "Combining pulses with cereals gives a good mix of amino acids.",
        "benefits": [
            "Pulses and dairy give protein without meat",
            "Whole grains add fibre and steady energy",
            "Usually lower in saturated fat",
            "Easy to build balanced thali-style meals",
        ],
        "items": ["lentils", "chickpeas", "kidney beans", "tofu",
                  "greek yogurt", "brown rice", "oats", "paneer"],
        "tips": [
            "Pair dal or beans with rice or roti for complete protein.",
            "Add curd or paneer if you need more protein.",
            "Go easy on added oil and ghee in curries.",
        ],
    },
    "Dry Fruits": {
        "icon": "🥜",
        "file": "dry-fruits",
        "image": "https://d2u1z1lopyfwlx.cloudfront.net/thumbnails/662cb9fc-74a6-58b5-8b59-c7fd19e0368f/a5497250-f266-5339-a1d9-bf9822fcfd3c.jpg",
        "tagline": "Energy-dense nuts and dried fruits full of healthy fats.",
        "about": "Dry fruits include nuts such as almonds and walnuts, and dried fruits such as raisins and dates. "
                 "They pack a lot of calories into a small portion.",
        "benefits": [
            "Nuts provide healthy unsaturated fats and protein",
            "Good source of vitamin E, magnesium and fibre",
            "Convenient, long-lasting snack",
            "Dried fruits give quick natural energy",
        ],
        "items": ["almonds", "cashews", "walnuts", "pistachios",
                  "raisins", "dates", "dried figs", "peanuts"],
        "tips": [
            "A small handful, about 30 g, is a sensible serving.",
            "Choose unsalted and unsweetened versions.",
            "Dried fruit is concentrated in sugar, so keep portions small.",
        ],
    },
    "Shake": {
        "icon": "🥤",
        "file": "shake",
        "image": "https://d2u1z1lopyfwlx.cloudfront.net/thumbnails/181af69d-03ef-5117-b404-dfe218eeb151/c0ae66fe-c9b9-5fad-860f-d68b1dff522e.jpg",
        "tagline": "Blended drinks: from light smoothies to rich milkshakes.",
        "about": "Shakes and smoothies are blended drinks made from milk, yogurt, fruit or protein powder. "
                 "Calories vary widely depending on sugar, ice cream and toppings.",
        "benefits": [
            "Easy way to take in fruit, milk or protein",
            "Protein shakes can help meet daily protein needs",
            "Fruit smoothies give vitamins and fibre when made with whole fruit",
            "Quick option when you are short on time",
        ],
        "items": ["milkshake", "chocolate milkshake", "strawberry milkshake",
                  "banana smoothie", "protein shake", "mango lassi",
                  "orange juice", "coconut water"],
        "tips": [
            "Skip added sugar and ice cream for a lighter shake.",
            "Blend whole fruit instead of using juice.",
            "Liquid calories are easy to over-drink, so watch the glass size.",
        ],
    },
}


@st.cache_data(show_spinner=False, ttl=86400)
def get_image_src(name: str, width: int = 360) -> str:
    info = CATEGORIES[name]

    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        path = os.path.join(FOOD_DIR, info["file"] + ext)
        if not os.path.exists(path):
            continue

        try:
            with Image.open(path) as img:
                img = img.convert("RGB")
                img.thumbnail((width, width))

                buffer = BytesIO()
                img.save(buffer, format="JPEG", quality=72)
                encoded = base64.b64encode(buffer.getvalue()).decode()
                return f"data:image/jpeg;base64,{encoded}"
        except Exception:
            break

    return info["image"]
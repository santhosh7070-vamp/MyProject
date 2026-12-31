import os

from dotenv import load_dotenv

load_dotenv(override=True)

# Nutrition (USDA FoodData Central)
NUTRITION_API_KEY = os.getenv("USDA_API_KEY", "").strip().strip('"').strip("'")
NUTRITION_URL = "https://api.nal.usda.gov/fdc/v1/foods/search"

# Gemini food detection
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip().strip('"').strip("'")
GEMINI_MODEL = "gemini-3.8-flash"

# Local Ollama (chatbot and optional vision fallback)
OLLAMA_URL = "http://localhost:11434/api/generate"
VISION_MODEL = "llava:7b"
CHAT_MODEL = "llama3.2"
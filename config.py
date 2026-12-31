import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

# Load .env for local development only.
load_dotenv(Path(__file__).with_name(".env"))


def _read_secret(name: str, default: str = "") -> str:
    """Read from Streamlit secrets first, then environment variables."""
    try:
        value = st.secrets.get(name)
        if value:
            return str(value).strip()
    except Exception:
        pass
    return str(os.getenv(name, default)).strip()


USDA_API_KEY = _read_secret("USDA_API_KEY")
NUTRITION_API_KEY = USDA_API_KEY
NUTRITION_URL = "https://api.nal.usda.gov/fdc/v1/foods/search"

GEMINI_API_KEY = _read_secret("GEMINI_API_KEY")


def missing_keys() -> list[str]:
    missing = []
    if not USDA_API_KEY:
        missing.append("USDA_API_KEY")
    if not GEMINI_API_KEY:
        missing.append("GEMINI_API_KEY")
    return missing
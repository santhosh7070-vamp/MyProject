import base64
import io
import json
import re

import requests
from PIL import Image

from config import GEMINI_API_KEY

MODEL = "gemini-3.8-flash"
GEMINI_URL = (
    f"https://generativelanguage.googleapis.com/v1beta/models/"
    f"{MODEL}:generateContent"
)

PROMPT = """You are a food recognition assistant.
Look at the image and list every distinct food item you can see.
Return ONLY valid JSON in this exact shape:
{"foods": [{"name": "banana", "grams": 120}]}

Rules:
- Use simple lowercase English food names.
- Estimate the visible portion in grams.
- If no food is visible, return {"foods": []}.
- Do not add explanations, markdown, or extra keys."""


def _encode(image: Image.Image) -> str:
    if image.mode != "RGB":
        image = image.convert("RGB")

    image = image.copy()
    image.thumbnail((512, 512))

    buffer = io.BytesIO()
    image.save(buffer, format="JPEG", quality=70)
    return base64.b64encode(buffer.getvalue()).decode("utf-8")


def _parse(raw: str) -> list:
    if not raw:
        return []

    text = raw.strip()
    text = re.sub(r"^```(?:json)?", "", text, flags=re.IGNORECASE).strip()
    text = re.sub(r"```$", "", text).strip()

    data = None
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                data = json.loads(match.group(0))
            except json.JSONDecodeError:
                data = None

    if data is None:
        return []

    if isinstance(data, dict):
        items = data.get("foods", [])
    elif isinstance(data, list):
        items = data
    else:
        items = []

    foods = []
    for item in items:
        if not isinstance(item, dict):
            continue

        name = str(item.get("name", "")).strip().lower()
        if not name:
            continue

        try:
            grams = int(float(item.get("grams", 100)))
        except (TypeError, ValueError):
            grams = 100

        foods.append(
            {
                "name": name,
                "grams": max(10, min(grams, 2000)),
            }
        )

    return foods


def detect_food(image: Image.Image) -> list:
    if not GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing. Add it to your .env file and restart."
        )

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": PROMPT},
                    {
                        "inline_data": {
                            "mime_type": "image/jpeg",
                            "data": _encode(image),
                        }
                    },
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0,
            "responseMimeType": "application/json",
        },
    }

    resp = requests.post(
        GEMINI_URL,
        headers={"x-goog-api-key": GEMINI_API_KEY},
        json=payload,
        timeout=60,
    )
    resp.raise_for_status()
    data = resp.json()

    raw = ""
    candidates = data.get("candidates") or []
    if candidates:
        parts = candidates[0].get("content", {}).get("parts") or []
        if parts:
            raw = parts[0].get("text", "")

    if not raw:
        raw = data.get("response", "")

    if not raw:
        raise ValueError(f"Gemini returned no result: {data}")

    foods = _parse(raw)

    if not foods:
        raise ValueError(f"No food items parsed. Model said: {raw[:300]}")

    return foods
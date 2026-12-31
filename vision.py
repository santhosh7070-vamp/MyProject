import base64
import json
import os
from io import BytesIO

import requests
from dotenv import load_dotenv
from PIL import Image

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = "gemini-3.5-flash-lite"
GEMINI_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    + GEMINI_MODEL
    + ":generateContent"
)

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

TIMEOUT = (10, 90)
MAX_SIDE = 1280

PROMPT = """You are a food recognition assistant.
Identify the main dish in this image.
Return at most 3 items, ordered by importance.
Reply with only a JSON object in this exact shape:
{"foods": [{"name": "food name", "grams": 100, "confidence": 0.0}]}
Use estimated grams for one visible serving.
Do not add markdown, code fences, or extra text.
If no food is visible, reply with {"foods": []}."""


def _prepare_image(image, max_side: int = MAX_SIDE) -> bytes:
    """Accept a PIL Image, bytes, or a file path and return JPEG bytes."""
    if isinstance(image, Image.Image):
        img = image.convert("RGB").copy()
    elif isinstance(image, (bytes, bytearray)):
        with Image.open(BytesIO(image)) as opened:
            img = opened.convert("RGB")
    elif isinstance(image, str):
        with Image.open(image) as opened:
            img = opened.convert("RGB")
    else:
        raise TypeError("image must be a PIL Image, bytes, or a file path")

    img.thumbnail((max_side, max_side))
    out = BytesIO()
    img.save(out, format="JPEG", quality=85)
    return out.getvalue()


def _extract_text(payload) -> str:
    """Support Gemini candidates and Ollama-style response payloads."""
    if isinstance(payload, str):
        return payload.strip()

    if not isinstance(payload, dict):
        return ""

    candidates = payload.get("candidates") or []
    if candidates:
        parts = candidates[0].get("content", {}).get("parts", [])
        text = "".join(part.get("text", "") for part in parts)
        if text.strip():
            return text.strip()

    for key in ("response", "text", "content", "message"):
        value = payload.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
        if isinstance(value, dict):
            nested = value.get("content") or value.get("text")
            if isinstance(nested, str) and nested.strip():
                return nested.strip()

    return ""


def _parse_foods(text: str) -> list:
    """Parse JSON into a clean list of food dictionaries."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("No food data returned.")

    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`").strip()
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:].strip()

    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        raise ValueError("Could not parse food data as JSON.") from exc

    if isinstance(data, dict):
        items = data.get("foods") or data.get("items")
        if items is None and data.get("name"):
            items = [data]
        items = items or []
    elif isinstance(data, list):
        items = data
    else:
        raise ValueError("Unexpected food data format.")

    foods = []
    for item in items:
        if not isinstance(item, dict):
            continue

        name = str(item.get("name") or item.get("food") or "").strip()
        if not name:
            continue

        try:
            grams = float(item.get("grams", 100))
        except (TypeError, ValueError):
            grams = 100.0

        try:
            confidence = float(item.get("confidence", 0.5))
        except (TypeError, ValueError):
            confidence = 0.5

        foods.append(
            {
                "name": name,
                "grams": grams,
                "confidence": max(0.0, min(1.0, confidence)),
            }
        )

    if not foods:
        raise ValueError("No food items found in the response.")

    return foods


def detect_food(image) -> list:
    """Detect the main food items in an image using Gemini."""
    if not GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY is missing.")

    prepared = _prepare_image(image)
    encoded = base64.b64encode(prepared).decode("utf-8")

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": PROMPT},
                    {
                        "inline_data": {
                            "mime_type": "image/jpeg",
                            "data": encoded,
                        }
                    },
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0.2,
            "maxOutputTokens": 512,
            "thinkingConfig": {"thinkingBudget": 0},
        },
    }

    headers = {
        "x-goog-api-key": GEMINI_API_KEY,
        "Content-Type": "application/json",
    }

    last_error = None

    for _ in range(2):
        try:
            response = requests.post(
                GEMINI_URL,
                headers=headers,
                json=payload,
                timeout=TIMEOUT,
            )
        except requests.Timeout:
            last_error = "Gemini took too long to respond."
            continue
        except requests.ConnectionError:
            raise RuntimeError("Could not reach Gemini.")

        status = getattr(response, "status_code", 200)

        if isinstance(status, int) and status == 400 and "thinkingConfig" in payload["generationConfig"]:
            payload["generationConfig"].pop("thinkingConfig", None)
            continue

        if isinstance(status, int) and status >= 400:
            detail = ""
            try:
                detail = response.text[:300]
            except Exception:
                pass
            raise RuntimeError(f"Gemini returned HTTP {status}. {detail}".strip())

        try:
            data = response.json()
        except ValueError as exc:
            raise ValueError("Gemini returned invalid JSON.") from exc

        text = _extract_text(data)
        return _parse_foods(text)

    raise RuntimeError(last_error or "Gemini request failed.")


def chat_reply(message: str) -> str:
    """Get a short chatbot reply from the local Ollama model."""
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": message,
        "stream": False,
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=(5, 120))
    except requests.Timeout:
        raise RuntimeError("The chatbot took too long to respond.")
    except requests.ConnectionError:
        raise RuntimeError("Could not reach Ollama. Start it with: ollama serve")

    status = getattr(response, "status_code", 200)
    if isinstance(status, int) and status >= 400:
        raise RuntimeError(f"Ollama returned HTTP {status}.")

    text = _extract_text(response.json())
    if not text:
        raise RuntimeError("The chatbot returned an empty reply.")

    return text.strip()
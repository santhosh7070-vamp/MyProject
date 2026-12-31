import json
from unittest.mock import MagicMock, patch

import pytest
from PIL import Image

import vision


def fake_response(text):
    resp = MagicMock()
    resp.raise_for_status.return_value = None
    resp.json.return_value = {"response": text}
    return resp


def make_image():
    return Image.new("RGB", (64, 64), color=(200, 180, 90))


def test_detect_food_returns_items():
    payload = json.dumps({"foods": [{"name": "banana", "grams": 120}]})
    with patch("requests.post", return_value=fake_response(payload)):
        result = vision.detect_food(make_image())
    assert result[0]["name"] == "banana"
    assert result[0]["grams"] == 120


def test_detect_food_raises_on_empty():
    with patch("requests.post", return_value=fake_response("[]")):
        with pytest.raises(ValueError):
            vision.detect_food(make_image())


def test_detect_food_raises_on_bad_json():
    with patch("requests.post", return_value=fake_response("no food here")):
        with pytest.raises(ValueError):
            vision.detect_food(make_image())


def test_detect_food_connection_error():
    with patch("requests.post", side_effect=ConnectionError("Ollama down")):
        with pytest.raises(Exception):
            vision.detect_food(make_image())


def test_chat_reply_returns_text():
    with patch("requests.post", return_value=fake_response("  Eat more veggies.  ")):
        assert vision.chat_reply("Is this healthy?") == "Eat more veggies."
from unittest.mock import MagicMock, patch

import nutrition


def usda_response(calories=89, protein=1.1, fat=0.3, carbs=22.8, empty=False):
    resp = MagicMock()
    resp.raise_for_status.return_value = None
    resp.status_code = 200
    resp.ok = True
    if empty:
        resp.json.return_value = {"foods": []}
    else:
        resp.json.return_value = {
            "foods": [{
                "foodNutrients": [
                    {"nutrientId": 1008, "unitName": "KCAL", "value": calories},
                    {"nutrientId": 1003, "unitName": "G", "value": protein},
                    {"nutrientId": 1004, "unitName": "G", "value": fat},
                    {"nutrientId": 1005, "unitName": "G", "value": carbs},
                ]
            }]
        }
    return resp


def test_returns_scaled_values_from_api():
    with patch("nutrition.NUTRITION_API_KEY", "test-key"), \
         patch("requests.get", return_value=usda_response(calories=100, protein=2, fat=1, carbs=20)):
        result = nutrition.get_nutrition("banana", 200)
    assert result["calories"] == 200
    assert result["protein_g"] == 4
    assert result["fat_total_g"] == 2
    assert result["carbohydrates_total_g"] == 40
    assert result["source"] == "USDA FoodData Central"


def test_energy_in_kilojoules_is_ignored():
    resp = MagicMock()
    resp.raise_for_status.return_value = None
    resp.json.return_value = {
        "foods": [{
            "foodNutrients": [
                {"nutrientId": 1062, "nutrientNumber": "268", "unitName": "KJ", "value": 372},
                {"nutrientId": 2047, "unitName": "KCAL", "value": 89},
                {"nutrientId": 1003, "unitName": "G", "value": 1.1},
            ]
        }]
    }
    with patch("nutrition.NUTRITION_API_KEY", "test-key"), \
         patch("requests.get", return_value=resp):
        result = nutrition.get_nutrition("banana", 100)
    assert result["calories"] == 89


def test_empty_search_falls_back_to_reference():
    with patch("nutrition.NUTRITION_API_KEY", "test-key"), \
         patch("requests.get", return_value=usda_response(empty=True)):
        result = nutrition.get_nutrition("banana", 100)
    assert result["calories"] == 89
    assert result["source"] == "Built-in reference values"


def test_no_key_uses_reference():
    with patch("nutrition.NUTRITION_API_KEY", ""):
        result = nutrition.get_nutrition("apple", 100)
    assert result["calories"] == 52


def test_partial_name_matches_reference():
    with patch("nutrition.NUTRITION_API_KEY", ""):
        result = nutrition.get_nutrition("chicken", 100)
    assert result["protein_g"] == 31.0


def test_corn_is_in_reference():
    with patch("nutrition.NUTRITION_API_KEY", ""):
        result = nutrition.get_nutrition("corn", 100)
    assert result["calories"] == 86


def test_reference_scales_with_grams():
    with patch("nutrition.NUTRITION_API_KEY", ""):
        small = nutrition.get_nutrition("almonds", 50)
        big = nutrition.get_nutrition("almonds", 100)
    assert big["calories"] == small["calories"] * 2


def test_unknown_food_returns_empty():
    with patch("nutrition.NUTRITION_API_KEY", "test-key"), \
         patch("requests.get", return_value=usda_response(empty=True)):
        result = nutrition.get_nutrition("unobtainium", 100)
    assert result == nutrition.empty_nutrition("unobtainium", 100)


def test_api_error_returns_empty_for_unknown_food():
    resp = MagicMock()
    resp.raise_for_status.side_effect = Exception("Forbidden")
    with patch("nutrition.NUTRITION_API_KEY", "test-key"), \
         patch("requests.get", return_value=resp):
        result = nutrition.get_nutrition("unobtainium", 100)
    assert result == nutrition.empty_nutrition("unobtainium", 100)


def test_api_error_falls_back_to_reference_for_known_food():
    resp = MagicMock()
    resp.raise_for_status.side_effect = Exception("Forbidden")
    with patch("nutrition.NUTRITION_API_KEY", "test-key"), \
         patch("requests.get", return_value=resp):
        result = nutrition.get_nutrition("apple", 100)
    assert result["calories"] == 52


def test_empty_nutrition_shape():
    empty = nutrition.empty_nutrition("banana", 100)
    assert empty["calories"] == 0
    assert empty["name"] == "banana"


def test_num_handles_bad_values():
    assert nutrition._num("Only available for premium subscribers.") == 0.0
    assert nutrition._num(None) == 0.0
    assert nutrition._num("12.5") == 12.5
    assert nutrition._num(3) == 3.0


def test_totals_sums_rows():
    rows = [
        {"calories": 100, "protein_g": 5, "fat_total_g": 2, "carbohydrates_total_g": 10},
        {"calories": 50, "protein_g": 2, "fat_total_g": 1, "carbohydrates_total_g": 8},
    ]
    sums = nutrition.totals(rows)
    assert sums["calories"] == 150
    assert sums["protein_g"] == 7


def test_api_status_no_key():
    with patch("nutrition.NUTRITION_API_KEY", ""):
        ok, message = nutrition.api_status()
    assert ok is False
    assert "USDA_API_KEY" in message


def test_api_status_rejected_key():
    resp = MagicMock()
    resp.status_code = 403
    resp.ok = False
    with patch("nutrition.NUTRITION_API_KEY", "bad-key"), \
         patch("requests.get", return_value=resp):
        ok, message = nutrition.api_status()
    assert ok is False
    assert "rejected" in message


def test_api_status_rate_limited():
    resp = MagicMock()
    resp.status_code = 429
    resp.ok = False
    with patch("nutrition.NUTRITION_API_KEY", "test-key"), \
         patch("requests.get", return_value=resp):
        ok, message = nutrition.api_status()
    assert ok is False
    assert "Rate limit" in message


def test_api_status_connected():
    with patch("nutrition.NUTRITION_API_KEY", "test-key"), \
         patch("requests.get", return_value=usda_response()):
        ok, message = nutrition.api_status()
    assert ok is True
    assert "USDA" in message


def test_every_category_item_has_reference_values():
    from food_data import CATEGORIES

    missing = [
        item
        for info in CATEGORIES.values()
        for item in info["items"]
        if item not in nutrition.REFERENCE
    ]
    assert missing == []
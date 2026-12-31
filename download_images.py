import os

import requests

from food_data import CATEGORIES, FOOD_DIR

os.makedirs(FOOD_DIR, exist_ok=True)

for name, info in CATEGORIES.items():
    path = os.path.join(FOOD_DIR, info["file"] + ".jpg")
    if os.path.exists(path):
        print(f"skip {name}")
        continue

    try:
        resp = requests.get(info["image"], timeout=20)
        resp.raise_for_status()
        with open(path, "wb") as handle:
            handle.write(resp.content)
        print(f"saved {name}: {len(resp.content) // 1024} KB")
    except Exception as exc:
        print(f"failed {name}: {exc}")
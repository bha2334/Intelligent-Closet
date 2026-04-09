import json
import os

FILE_PATH = "app/outputs/closet.json"


def load_closet():
    if not os.path.exists(FILE_PATH):
        return {"upperwear": [], "bottomwear": []}

    with open(FILE_PATH, "r") as f:
        return json.load(f)


def save_closet(data):
    os.makedirs("app/outputs", exist_ok=True)
    with open(FILE_PATH, "w") as f:
        json.dump(data, f, indent=2)


def add_item(item):
    data = load_closet()

    category = item.get("category")

    if category not in data:
        data[category] = []

    data[category].append({
        "color": item.get("color"),
        "pattern": item.get("pattern"),
        "type": item.get("type")
    })

    save_closet(data)
import json
import os

FILE_PATH = "app/outputs/closet.json"


def load_closet():
    if not os.path.exists(FILE_PATH):
        return {"upperwear": [], "bottomwear": []}

    with open(FILE_PATH, "r") as f:
        return json.load(f)


# 🎨 Color compatibility
COLOR_MATCH = {
    "navy blue": ["white", "beige", "gray"],
    "black": ["white", "gray", "beige", "blue"],
    "red": ["black", "white", "blue"],
    "brick red": ["black", "white", "beige"],
    "olive": ["beige", "black", "white"],
}


def score_outfit(upper, bottom):
    score = 0

    # 🎨 Color score
    if bottom["color"] in COLOR_MATCH.get(upper["color"], []):
        score += 5

    # 🧵 Pattern rule
    if upper["pattern"] != "solid" and bottom["pattern"] == "solid":
        score += 3
    elif upper["pattern"] == "solid":
        score += 2

    # 👗 Type compatibility
    if upper["type"] in ["shirt", "t-shirt", "top"] and bottom["type"] in ["jeans", "pants", "skirt"]:
        score += 3

    return score


def generate_outfits():
    data = load_closet()

    uppers = data.get("upperwear", [])
    bottoms = data.get("bottomwear", [])

    outfits = []

    for upper in uppers:
        for bottom in bottoms:
            score = score_outfit(upper, bottom)

            outfits.append({
                "upper": upper,
                "bottom": bottom,
                "score": score
            })

    # 🔥 Sort best first
    outfits.sort(key=lambda x: x["score"], reverse=True)

    return outfits[:3]  # top 3
import numpy as np

# Basic color dictionary (expand later)
COLOR_MAP = {
    "black": [0, 0, 0],
    "white": [255, 255, 255],
    "red": [255, 0, 0],
    "green": [0, 128, 0],
    "blue": [0, 0, 255],
    "navy blue": [0, 0, 128],
    "sky blue": [135, 206, 235],
    "yellow": [255, 255, 0],
    "orange": [255, 165, 0],
    "purple": [128, 0, 128],
    "pink": [255, 192, 203],
    "brown": [165, 42, 42],
    "gray": [128, 128, 128],
    "beige": [245, 245, 220],
    "olive": [128, 128, 0],
}

def closest_color(rgb):
    min_dist = float("inf")
    closest_name = "unknown"

    for name, value in COLOR_MAP.items():
        dist = np.linalg.norm(np.array(rgb) - np.array(value))
        if dist < min_dist:
            min_dist = dist
            closest_name = name

    return closest_name
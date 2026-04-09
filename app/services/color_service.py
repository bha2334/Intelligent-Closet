import numpy as np
from sklearn.cluster import KMeans
from app.utils.color_names import closest_color
from app.models.color_model import predict_color

def extract_colors_from_pixels(pixels):
    # Remove very dark pixels
    pixels = pixels[np.mean(pixels, axis=1) > 40]

    if len(pixels) == 0:
        return {"error": "No valid pixels"}

    kmeans = KMeans(n_clusters=3)
    kmeans.fit(pixels)

    centers = kmeans.cluster_centers_
    labels = kmeans.labels_

    counts = np.bincount(labels)
    total = counts.sum()

    result = []
    for i, color in enumerate(centers):
        name = predict_color(color)

        result.append({
             "color": color.tolist(),
            "name": name,
            "percentage": float(counts[i] / total)
        })

    dominant_color = centers[np.argmax(counts)]
    dominant_name = predict_color(dominant_color)

    return {
        "dominant_color": dominant_color.tolist(),
        "dominant_name": dominant_name,
        "palette": result
    }
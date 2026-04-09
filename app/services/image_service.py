import numpy as np
import cv2

from app.services.color_service import extract_colors_from_pixels
from app.models.segmentation import get_clothing_mask
from app.models.pattern_model import predict_pattern
from app.models.type_model import predict_type
from app.services.storage_service import add_item


async def process_image(file):
    try:
        # 🔹 Step 1: Read image
        data = await file.read()
        nparr = np.frombuffer(data, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        if img is None:
            return {"error": "Invalid image"}

        # Convert BGR → RGB
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        # 🔹 Step 2: Segmentation
        mask = get_clothing_mask(img)

        # 🔹 Step 3: Extract cloth pixels safely
        if mask is not None and mask.shape[:2] == img.shape[:2]:
            cloth_pixels = img[mask > 0]
        else:
            cloth_pixels = img.reshape(-1, 3)

        # Fallback if too few pixels
        if cloth_pixels is None or len(cloth_pixels) < 100:
            cloth_pixels = img.reshape(-1, 3)

        # 🔹 Step 4: Color extraction
        color_result = extract_colors_from_pixels(cloth_pixels)

        # 🔹 Step 5: Crop center for pattern + type
        h, w, _ = img.shape
        crop = img[h//4:3*h//4, w//4:3*w//4]

        cloth_region = img.copy()
        cloth_region[mask == 0] = 0

        pattern_result = predict_pattern(cloth_region)
        type_result = predict_type(cloth_region)

        # 🔹 Step 6: Clean color output
        dominant_color = color_result.get("dominant_color", [0, 0, 0])
        rgb = [int(round(x)) for x in dominant_color]

        color_name = str(color_result.get("dominant_name"))

        # 🔹 Step 7: Final response object
        response_data = {
            "color": {
                "name": color_name,
                "rgb": rgb
            },
            "pattern": pattern_result.get("pattern"),
            "pattern_confidence": pattern_result.get("confidence"),
            "type": type_result.get("type"),
            "category": type_result.get("category"),
            "type_confidence": type_result.get("confidence")
        }

        # 🔥 Step 8: Save to closet.json (single file)
        add_item({
            "color": color_name,
            "pattern": pattern_result.get("pattern"),
            "type": type_result.get("type"),
            "category": type_result.get("category")
        })

        # 🔹 Step 9: Return response
        return response_data

    except Exception as e:
        return {"error": str(e)}
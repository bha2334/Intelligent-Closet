import torch
from PIL import Image
import torchvision.transforms as T
from transformers import CLIPProcessor, CLIPModel

model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")

LABELS = [
    "shirt",
    "t-shirt",
    "top",
    "dress",
    "jacket",
    "jeans",
    "pants",
    "shorts",
    "skirt"
]

def predict_type(image_np):
    image = Image.fromarray(image_np)

    inputs = processor(
        text=LABELS,
        images=image,
        return_tensors="pt",
        padding=True
    )

    outputs = model(**inputs)
    probs = outputs.logits_per_image.softmax(dim=1)

    idx = probs.argmax().item()
    label = LABELS[idx]

    # category mapping
    if label in ["shirt", "t-shirt", "top", "jacket"]:
        category = "upperwear"
    else:
        category = "bottomwear"

    return {
        "type": label,
        "category": category,
        "confidence": float(probs[0][idx])
    }
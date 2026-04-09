import torch
import torchvision.transforms as T
from torchvision import models
from PIL import Image
import numpy as np

# Pattern labels (edit later based on dataset)
PATTERNS = [
    "solid",
    "striped",
    "checked",
    "floral",
    "graphic",
    "sequined"
]

# Load pretrained model
model = models.resnet18(pretrained=True)

# Replace last layer
model.fc = torch.nn.Linear(model.fc.in_features, len(PATTERNS))

# ⚠️ For now: random weights (needs training later)
model.eval()

# Transform
transform = T.Compose([
    T.ToPILImage(),
    T.Resize((224, 224)),
    T.ToTensor(),
])

def predict_pattern(image_np):
    """
    image_np: numpy image (H, W, 3)
    """
    img = transform(image_np).unsqueeze(0)

    with torch.no_grad():
        output = model(img)
        probs = torch.softmax(output, dim=1)
        idx = torch.argmax(probs).item()

    return {
        "pattern": PATTERNS[idx],
        "confidence": float(probs[0][idx])
    }
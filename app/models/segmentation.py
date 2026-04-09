import torch
import torchvision.transforms as T
from torchvision import models
import numpy as np
import cv2

# Load model once
model = models.segmentation.deeplabv3_resnet101(pretrained=True)
model.eval()

# Preprocess
transform = T.Compose([
    T.ToPILImage(),
    T.Resize(256),
    T.ToTensor(),
    T.Normalize(mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]),
])

def get_clothing_mask(image):
    """
    Returns binary mask for 'person'
    """
    input_tensor = transform(image).unsqueeze(0)

    with torch.no_grad():
        output = model(input_tensor)["out"][0]

    # Get predicted class per pixel
    labels = output.argmax(0).byte().cpu().numpy()

    # COCO class 15 = person
    mask = (labels == 15).astype(np.uint8)

    # Resize back to original size
    mask = cv2.resize(mask, (image.shape[1], image.shape[0]))

    return mask
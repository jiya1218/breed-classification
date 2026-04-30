import cv2
import numpy as np


def crop_dogs(image, boxes, target_size=(224, 224)):
    """
    Crop detected dogs from image and resize them for CNN input.

    Args:
        image (np.ndarray): Original image (OpenCV format)
        boxes (list): List of bounding boxes (x1, y1, x2, y2)
        target_size (tuple): Size expected by CNN (default 224x224)

    Returns:
        cropped_images (list): List of resized dog images (np.ndarray)
    """

    cropped_images = []

    img_h, img_w = image.shape[:2]

    for (x1, y1, x2, y2) in boxes:
        # Safety clamp (very important)
        x1 = max(0, x1)
        y1 = max(0, y1)
        x2 = min(img_w, x2)
        y2 = min(img_h, y2)

        if x2 <= x1 or y2 <= y1:
            continue  # skip invalid boxes

        dog_crop = image[y1:y2, x1:x2]

        # Resize to CNN input size
        dog_crop = cv2.resize(dog_crop, target_size)

        cropped_images.append(dog_crop)

    return cropped_images
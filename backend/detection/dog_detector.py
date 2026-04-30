import cv2
import os
from ultralytics import YOLO

# Load YOLO model
yolo_model = YOLO("yolov8s.pt")

DOG_CLASS_ID = 16
COW_CLASS_ID = 19


def detect_dogs(image_path, conf_threshold=0.25):

    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Failed to read image")

    results = yolo_model(image, conf=conf_threshold)

    boxes = []
    classes = []

    for result in results:

        if result.boxes is None:
            continue

        for box in result.boxes:

            class_id = int(box.cls[0])

            if class_id == DOG_CLASS_ID or class_id == COW_CLASS_ID:

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                boxes.append((x1, y1, x2, y2))

                if class_id == DOG_CLASS_ID:
                    classes.append("dog")
                else:
                    classes.append("cow")

    return image, boxes, classes
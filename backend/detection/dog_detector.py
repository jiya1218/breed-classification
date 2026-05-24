import cv2
import os
from ultralytics import YOLO

# Load YOLO model
yolo_model = YOLO("yolov8s.pt")

DOG_CLASS_ID = 16
COW_CLASS_ID = 19
PERSON_CLASS_ID = 0
CAT_CLASS_ID = 15
HORSE_CLASS_ID = 17
SHEEP_CLASS_ID = 18


def detect_dogs(image_path, conf_threshold=0.2):

    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Failed to read image")

    results = yolo_model(image, conf=conf_threshold)

    boxes = []
    classes = []
    human_detected = False
    
    all_found_classes = []

    for result in results:

        if result.boxes is None:
            continue

        for box in result.boxes:

            class_id = int(box.cls[0])
            conf = float(box.conf[0])
            label = yolo_model.names[class_id]
            all_found_classes.append(f"{label} ({conf:.2f})")
            
            if class_id == PERSON_CLASS_ID:
                human_detected = True

            if class_id == DOG_CLASS_ID or class_id == COW_CLASS_ID or class_id == CAT_CLASS_ID or class_id == HORSE_CLASS_ID or class_id == SHEEP_CLASS_ID:

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                boxes.append((x1, y1, x2, y2))

                if class_id == DOG_CLASS_ID:
                    classes.append("dog")
                elif class_id == COW_CLASS_ID:
                    classes.append("cattle")
                elif class_id == CAT_CLASS_ID:
                    classes.append("cat")
                elif class_id == HORSE_CLASS_ID:
                    classes.append("horse")
                elif class_id == SHEEP_CLASS_ID:
                    classes.append("sheep")
                    
    print(f"YOLO Raw Detections: {', '.join(all_found_classes)}")

    return image, boxes, classes, human_detected

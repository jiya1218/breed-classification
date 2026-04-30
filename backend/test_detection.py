import cv2
import os
from detection.dog_detector import detect_dogs

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(BASE_DIR, "uploads", "test.jpg")

image, boxes = detect_dogs(IMAGE_PATH)

print(f"Dogs detected: {len(boxes)}")

for i, (x1, y1, x2, y2) in enumerate(boxes, start=1):
    print(f"Dog {i}: Box -> ({x1}, {y1}), ({x2}, {y2})")

    # Draw bounding box
    cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
    cv2.putText(
        image,
        f"Dog {i}",
        (x1, y1 - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 0),
        2
    )

cv2.imshow("Dog Detection Test", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
import os
from detection.dog_detector import detect_dogs
from dog_cropper import crop_dogs
from dog_classifier import predict_breed


# -------- Image path --------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(BASE_DIR, "uploads", "test.jpg")


def run_pipeline(image_path):
    # Step 1: Detect dogs
    image, boxes = detect_dogs(image_path)

    if not boxes:
        print("No dogs detected.")
        return

    print(f"Total dogs detected: {len(boxes)}")

    # Step 2: Crop dogs
    cropped_dogs = crop_dogs(image, boxes)

    # Step 3: Classify each dog
    for i, dog_img in enumerate(cropped_dogs, start=1):
        breed, confidence = predict_breed(dog_img)
        print(f"Dog {i}: {breed} ({confidence}%)")


if __name__ == "__main__":
    run_pipeline(IMAGE_PATH)
import os
import json
import numpy as np
import tensorflow as tf


# -------------------------------------------------
# Resolve base directory (backend/)
# -------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# -------------------------------------------------
# Paths to model and label map (ABSOLUTE, SAFE)
# -------------------------------------------------
MODEL_PATH = os.path.join(BASE_DIR, "model", "best_model_combined.keras")
LABEL_MAP_PATH = os.path.join(BASE_DIR, "label_map.json")


# -------------------------------------------------
# Load trained CNN model
# -------------------------------------------------
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model not found at: {MODEL_PATH}")

model = tf.keras.models.load_model(MODEL_PATH)


# -------------------------------------------------
# Load label map
# -------------------------------------------------
if not os.path.exists(LABEL_MAP_PATH):
    raise FileNotFoundError(f"Label map not found at: {LABEL_MAP_PATH}")

with open(LABEL_MAP_PATH, "r") as f:
    label_map = json.load(f)

# label_map format assumed:
# { "Husky": 0, "Beagle": 1, ... }

# -------------------------------------------------
# Build index → breed mapping safely
# -------------------------------------------------
if all(k.isdigit() for k in label_map.keys()):
    # Case: { "0": "Husky", "1": "Beagle" }
    idx_to_breed = {int(k): v for k, v in label_map.items()}
else:
    # Case: { "Husky": 0, "Beagle": 1 }
    idx_to_breed = {int(v): k for k, v in label_map.items()}


# -------------------------------------------------
# Image preprocessing (MUST match training)
# -------------------------------------------------
def preprocess_image(image):
    """
    Preprocess cropped dog image for CNN.

    Args:
        image (np.ndarray): 224x224 image (BGR, OpenCV)

    Returns:
        np.ndarray: preprocessed image with batch dimension
    """
    # BGR -> RGB
    image = image[:, :, ::-1]

    # Normalize to [0, 1]
    image = image.astype("float32") / 255.0

    # Add batch dimension
    image = np.expand_dims(image, axis=0)

    return image


# -------------------------------------------------
# Predict breed + confidence
# -------------------------------------------------
def predict_breed(image):
    """
    Predict dog breed and confidence.

    Args:
        image (np.ndarray): Cropped dog image (224x224)

    Returns:
        tuple: (breed_name, confidence_percentage)
    """
    processed = preprocess_image(image)

    preds = model.predict(processed, verbose=0)[0]

    idx = int(np.argmax(preds))
    confidence = float(preds[idx]) * 100.0

    breed = idx_to_breed.get(idx, "Unknown")

    return breed, round(confidence, 2)
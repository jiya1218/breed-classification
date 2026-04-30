import os
import json
import numpy as np
import tensorflow as tf


# -------------------------------------------------
# Resolve base directory (backend/)
# -------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# -------------------------------------------------
# Paths
# -------------------------------------------------
MODEL_PATH = os.path.join(BASE_DIR, "model", "best_model_cattle.keras")
LABEL_MAP_PATH = os.path.join(BASE_DIR, "label_map_cattle.json")


# -------------------------------------------------
# Load cattle model
# -------------------------------------------------
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Cattle model not found at: {MODEL_PATH}")

cattle_model = tf.keras.models.load_model(MODEL_PATH)


# -------------------------------------------------
# Load cattle label map
# -------------------------------------------------
if not os.path.exists(LABEL_MAP_PATH):
    raise FileNotFoundError(f"Cattle label map not found at: {LABEL_MAP_PATH}")

with open(LABEL_MAP_PATH, "r") as f:
    label_map = json.load(f)


# -------------------------------------------------
# Convert label map safely
# -------------------------------------------------
if all(k.isdigit() for k in label_map.keys()):
    idx_to_breed = {int(k): v for k, v in label_map.items()}
else:
    idx_to_breed = {int(v): k for k, v in label_map.items()}


# -------------------------------------------------
# Image preprocessing
# -------------------------------------------------
def preprocess_image(image):
    """
    Prepare cattle image for CNN
    """

    # BGR → RGB
    image = image[:, :, ::-1]

    # normalize
    image = image.astype("float32") / 255.0

    # add batch
    image = np.expand_dims(image, axis=0)

    return image


# -------------------------------------------------
# Predict cattle breed
# -------------------------------------------------
def predict_cattle_breed(image):
    """
    Predict cattle breed

    Returns:
        breed_name, confidence
    """

    processed = preprocess_image(image)

    preds = cattle_model.predict(processed, verbose=0)[0]

    idx = int(np.argmax(preds))
    confidence = float(preds[idx]) * 100.0

    breed = idx_to_breed.get(idx, "Unknown")

    return breed, round(confidence, 2)
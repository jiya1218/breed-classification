import os
import io
import json
import base64
import numpy as np
import tensorflow as tf
from PIL import Image
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import cv2

from detection.dog_detector import detect_dogs
from dog_cropper import crop_dogs
from dog_classifier import predict_breed
from cattle_classifier import predict_cattle_breed


# =====================================================
# CONFIG
# =====================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(os.path.dirname(BASE_DIR), "frontend")

MODEL_PATH = os.path.join(BASE_DIR, "model", "best_model_combined.keras")
LABEL_MAP_PATH = os.path.join(BASE_DIR, "label_map.json")

CATTLE_MODEL_PATH = os.path.join(BASE_DIR, "model", "best_model_cattle.keras")
CATTLE_LABEL_MAP_PATH = os.path.join(BASE_DIR, "label_map_cattle.json")


# =====================================================
# LOAD DOG MODEL (FOR GRADCAM + SINGLE PREDICTION)
# =====================================================
print("Loading dog model...")
model = tf.keras.models.load_model(MODEL_PATH)
print("Dog model loaded.")


with open(LABEL_MAP_PATH, "r", encoding="utf-8") as f:
    label_map = json.load(f)

id2label = {int(k): v for k, v in label_map.items()}


# =====================================================
# LOAD CATTLE MODEL
# =====================================================
print("Loading cattle model...")
cattle_model = tf.keras.models.load_model(CATTLE_MODEL_PATH)
print("Cattle model loaded.")

with open(CATTLE_LABEL_MAP_PATH, "r", encoding="utf-8") as f:
    cattle_label_map = json.load(f)

cattle_id2label = {int(k): v for k, v in cattle_label_map.items()}


# =====================================================
# CREATE APP
# =====================================================
app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})


# =====================================================
# SALIENCY FUNCTION
# =====================================================
def compute_saliency(model, img_tensor):

    img_tensor = tf.convert_to_tensor(img_tensor, dtype=tf.float32)

    if img_tensor.ndim == 3:
        img_tensor = tf.expand_dims(img_tensor, 0)

    with tf.GradientTape() as tape:
        tape.watch(img_tensor)
        preds = model(img_tensor, training=False)
        pred_id = int(tf.argmax(preds[0]))
        loss = preds[0, pred_id]

    grads = tape.gradient(loss, img_tensor)

    grads = grads[0].numpy()
    sal = np.max(np.abs(grads), axis=-1)

    sal = sal - sal.min()
    sal = sal / (sal.max() + 1e-8)

    sal = cv2.GaussianBlur(sal, (11, 11), 0)

    sal_255 = (sal * 255).astype("uint8")
    heatmap = cv2.applyColorMap(sal_255, cv2.COLORMAP_JET)

    img_uint8 = (img_tensor[0].numpy() * 255).astype("uint8")
    img_bgr = cv2.cvtColor(img_uint8, cv2.COLOR_RGB2BGR)

    overlay = cv2.addWeighted(img_bgr, 0.6, heatmap, 0.4, 0)
    overlay_rgb = cv2.cvtColor(overlay, cv2.COLOR_BGR2RGB)

    pil_img = Image.fromarray(overlay_rgb)
    buff = io.BytesIO()
    pil_img.save(buff, format="JPEG")

    b64 = base64.b64encode(buff.getvalue()).decode("utf-8")

    return b64, pred_id, float(preds[0][pred_id].numpy())


# =====================================================
# SALIENCY FUNCTION WITH MODEL PARAMETER
# =====================================================
def compute_saliency_with_model(model_to_use, img_tensor, id2label_map):
    """
    Compute saliency map for any model.
    Returns: (base64_heatmap, breed_name, confidence)
    """
    try:
        img_tensor = tf.convert_to_tensor(img_tensor, dtype=tf.float32)

        if img_tensor.ndim == 3:
            img_tensor = tf.expand_dims(img_tensor, 0)

        with tf.GradientTape() as tape:
            tape.watch(img_tensor)
            preds = model_to_use(img_tensor, training=False)
            pred_id = int(tf.argmax(preds[0]))
            loss = preds[0, pred_id]

        grads = tape.gradient(loss, img_tensor)

        grads = grads[0].numpy()
        sal = np.max(np.abs(grads), axis=-1)

        sal = sal - sal.min()
        sal = sal / (sal.max() + 1e-8)

        sal = cv2.GaussianBlur(sal, (11, 11), 0)

        sal_255 = (sal * 255).astype("uint8")
        heatmap = cv2.applyColorMap(sal_255, cv2.COLORMAP_JET)

        img_uint8 = (img_tensor[0].numpy() * 255).astype("uint8")
        img_bgr = cv2.cvtColor(img_uint8, cv2.COLOR_RGB2BGR)

        overlay = cv2.addWeighted(img_bgr, 0.6, heatmap, 0.4, 0)
        overlay_rgb = cv2.cvtColor(overlay, cv2.COLOR_BGR2RGB)

        pil_img = Image.fromarray(overlay_rgb)
        buff = io.BytesIO()
        pil_img.save(buff, format="JPEG")

        b64 = base64.b64encode(buff.getvalue()).decode("utf-8")
        
        breed_name = id2label_map.get(pred_id, f"Class {pred_id}")
        confidence = float(preds[0][pred_id].numpy())

        return b64, breed_name, confidence
    except Exception as e:
        print(f"Error computing saliency: {str(e)}")
        return None, None, None


# =====================================================
# HOME + SERVE FRONTEND
# =====================================================
@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/<path:filename>")
def serve_static(filename):
    return send_from_directory(FRONTEND_DIR, filename)


# =====================================================
# SINGLE IMAGE PREDICT (GRADCAM)
# =====================================================
@app.route("/predict", methods=["POST"])
def predict():

    try:
        print("Received request at /predict")
        if "image" not in request.files:
            print("Error: No image in request files")
            return jsonify({"error": "No image provided"}), 400

        img_file = request.files["image"]
        img_bytes = img_file.read()
        
        upload_dir = os.path.join(BASE_DIR, "uploads")
        os.makedirs(upload_dir, exist_ok=True)
        img_path = os.path.join(upload_dir, img_file.filename)
        with open(img_path, "wb") as f:
            f.write(img_bytes)

        # Use detector for validation
        image, boxes, classes, human_detected = detect_dogs(img_path)
        
        if human_detected:
            return jsonify({"error": "Invalid Image: Human detected in image. Please provide an image with only animals."}), 400
            
        if not boxes:
            return jsonify({"error": "Invalid Image: No animals detected. Please upload a clear image of a dog or cattle."}), 400

        # Process the first detected animal for the single predict endpoint
        # (Though frontend usually uses predict-multi-with-heatmaps)
        animal_type = classes[0]
        crop = crop_dogs(image, [boxes[0]])[0]
        
        crop_rgb = cv2.cvtColor(crop, cv2.COLOR_BGR2RGB)
        crop_pil = Image.fromarray(crop_rgb)
        crop_resized = crop_pil.resize((224, 224))
        crop_array = np.array(crop_resized) / 255.0

        if animal_type == "dog":
            b64_overlay, pred_id, confidence = compute_saliency(model, crop_array)
            breed_name = id2label.get(pred_id, f"Class {pred_id}")
        else:
            b64_overlay, breed_name, confidence = compute_saliency_with_model(cattle_model, crop_array, cattle_id2label)

        print(f"Prediction: {breed_name} ({confidence*100:.2f}%)")

        return jsonify({
            "breed": breed_name,
            "confidence": round(confidence * 100, 2),
            "gradcam": b64_overlay
        })

    except Exception as e:
        import traceback
        print("CRITICAL ERROR /predict:")
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500


# =====================================================
# MULTI ANIMAL PREDICTION
# =====================================================
@app.route("/predict-multi", methods=["POST"])
def predict_multi():

    try:
        print("Received request at /predict-multi")
        if "image" not in request.files:
            print("Error: No image in request files")
            return jsonify({"error": "No image provided"}), 400

        img_file = request.files["image"]
        img_bytes = img_file.read()
        
        upload_dir = os.path.join(BASE_DIR, "uploads")
        os.makedirs(upload_dir, exist_ok=True)

        img_path = os.path.join(upload_dir, img_file.filename)
        with open(img_path, "wb") as f:
            f.write(img_bytes)

        # ------------------------------------
        # DETECT ENTITIES
        # ------------------------------------
        try:
            image, boxes, classes, human_detected = detect_dogs(img_path)
            print(f"Detection results - Boxes: {len(boxes)}, Classes: {classes}, Human: {human_detected}")
            
            if human_detected:
                return jsonify({"error": "Invalid Image: Human presence detected. Please provide an image containing only animals."}), 400
            
            if not boxes:
                return jsonify({"error": "Invalid Image: No animals detected. Please upload a clear image of a dog or cattle."}), 400

        except Exception as e:
            print("Detection Error (YOLO):", str(e))
            return jsonify({"error": f"Detection error: {str(e)}"}), 400

        # ------------------------------------
        # CROP ANIMALS
        # ------------------------------------
        cropped = crop_dogs(image, boxes)
        print(f"Crops created: {len(cropped)}")

        results = []

        # ------------------------------------
        # CLASSIFY EACH ANIMAL
        # ------------------------------------
        for idx, crop in enumerate(cropped):
            animal_type = classes[idx]
            print(f"Classifying crop {idx+1} as {animal_type}...")

            try:
                if animal_type == "dog":
                    breed, confidence = predict_breed(crop)
                elif animal_type == "cattle":
                    breed, confidence = predict_cattle_breed(crop)
                else:
                    return jsonify({"error": f"Invalid Image: Detected a {animal_type}. BreedVision currently only supports Dogs and Cattle."}), 400
                
                print(f"Result {idx+1}: {breed} ({confidence}%)")
                results.append({
                    "dog_id": idx + 1,
                    "animal": animal_type,
                    "breed": breed,
                    "confidence": confidence
                })
            except Exception as inner_e:
                print(f"Classification error on crop {idx+1}: {str(inner_e)}")

        print(f"Returning {len(results)} results")
        return jsonify({
            "dogs_detected": len(results),
            "results": results
        })

    except Exception as e:
        import traceback
        print("CRITICAL ERROR /predict-multi:")
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500


# =====================================================
# MULTI ANIMAL PREDICTION WITH HEATMAPS
# =====================================================
@app.route("/predict-multi-with-heatmaps", methods=["POST"])
def predict_multi_with_heatmaps():

    try:
        print("Received request at /predict-multi-with-heatmaps")
        if "image" not in request.files:
            print("Error: No image in request files")
            return jsonify({"error": "No image provided"}), 400

        img_file = request.files["image"]
        img_bytes = img_file.read()
        
        upload_dir = os.path.join(BASE_DIR, "uploads")
        os.makedirs(upload_dir, exist_ok=True)

        img_path = os.path.join(upload_dir, img_file.filename)
        with open(img_path, "wb") as f:
            f.write(img_bytes)

        # ------------------------------------
        # DETECT ENTITIES
        # ------------------------------------
        try:
            image, boxes, classes, human_detected = detect_dogs(img_path)
            print(f"Detection results - Boxes: {len(boxes)}, Classes: {classes}, Human: {human_detected}")

            if human_detected:
                return jsonify({"error": "Invalid Image: Human presence detected. Please provide an image containing only animals."}), 400

            if not boxes:
                return jsonify({"error": "Invalid Image: No animals detected. Please upload a clear image of a dog or cattle."}), 400

        except Exception as e:
            print("Detection Error (YOLO):", str(e))
            return jsonify({"error": f"Detection error: {str(e)}"}), 400

        # ------------------------------------
        # CROP ANIMALS
        # ------------------------------------
        cropped = crop_dogs(image, boxes)
        print(f"Crops created: {len(cropped)}")

        results = []

        # ------------------------------------
        # CLASSIFY EACH ANIMAL + GENERATE HEATMAP
        # ------------------------------------
        for idx, crop in enumerate(cropped):
            animal_type = classes[idx]
            print(f"Processing crop {idx+1} as {animal_type}...")

            try:
                # Prepare crop for heatmap (resize to 224x224 for model input)
                crop_rgb = cv2.cvtColor(crop, cv2.COLOR_BGR2RGB)
                crop_pil = Image.fromarray(crop_rgb)
                crop_resized = crop_pil.resize((224, 224))
                crop_array = np.array(crop_resized) / 255.0

                # Get prediction and heatmap based on animal type
                if animal_type == "dog":
                    breed, confidence = predict_breed(crop)
                    heatmap_b64, _, _ = compute_saliency_with_model(model, crop_array, id2label)
                elif animal_type == "cattle":
                    breed, confidence = predict_cattle_breed(crop)
                    heatmap_b64, _, _ = compute_saliency_with_model(cattle_model, crop_array, cattle_id2label)
                else:
                    return jsonify({"error": f"Invalid Image: Detected a {animal_type}. Our AI is currently specialized for Dogs and Cattle only."}), 400
                
                # Encode raw crop as base64
                buff_crop = io.BytesIO()
                crop_pil.save(buff_crop, format="JPEG")
                crop_b64 = base64.b64encode(buff_crop.getvalue()).decode("utf-8")

                print(f"Result {idx+1}: {breed} ({confidence}%)")
                results.append({
                    "animal_id": idx + 1,
                    "animal": animal_type,
                    "breed": breed,
                    "confidence": confidence,
                    "crop": crop_b64,
                    "heatmap": heatmap_b64 if heatmap_b64 else None
                })
            except Exception as inner_e:
                print(f"Classification/heatmap error on crop {idx+1}: {str(inner_e)}")
                import traceback
                traceback.print_exc()

        print(f"Returning {len(results)} results with heatmaps")
        return jsonify({
            "animals_detected": len(results),
            "results": results
        })

    except Exception as e:
        import traceback
        print("CRITICAL ERROR /predict-multi-with-heatmaps:")
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500


# =====================================================
# START SERVER
# =====================================================
if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000, debug=True)
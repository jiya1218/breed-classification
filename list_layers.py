import tensorflow as tf
import json,sys,traceback

MODEL_PATH = r"C:\Users\jiyap\OneDrive\Desktop\breed-classification-app\backend\model\best_model_phase2.keras"

print("Loading model from:", MODEL_PATH)
try:
    model = tf.keras.models.load_model(MODEL_PATH)
except Exception as e:
    print("ERROR loading model:", e)
    traceback.print_exc()
    sys.exit(1)

print("\n===== TOP-LEVEL MODEL LAYERS (index, name, class) =====\n")
for i,layer in enumerate(model.layers):
    print(i, "|", layer.name, "|", layer.__class__.__name__)

# Try to locate common MobileNetV2 base layer names
possible_names = ["mobilenetv2_1.00_224", "mobilenetv2", "MobilenetV2", "base_model", "base"]
found = None
for n in possible_names:
    try:
        base = model.get_layer(n)
        found = n
        break
    except Exception:
        continue

if found:
    print(f"\nFound base layer by name: {found}\nListing its sub-layers (index, name, class):\n")
    for i,layer in enumerate(base.layers):
        print(i, "|", layer.name, "|", layer.__class__.__name__)
else:
    print("\nNo obvious MobileNet base found by common names.")
    print("Attempting to print sub-layers of each top-level layer (to find nested models)...\n")
    for i,layer in enumerate(model.layers):
        if hasattr(layer, "layers"):
            print(f"\n-- Sub-layers inside top-layer index {i} name '{layer.name}':")
            for j,sub in enumerate(layer.layers[-10:]):  # show last 10 of any nested model (concise)
                print("   ", j, "|", sub.name, "|", sub.__class__.__name__)

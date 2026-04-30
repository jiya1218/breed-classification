# generate_label_map.py
import os
import json

# ---------- EDIT THESE PATHS IF YOURS ARE DIFFERENT ----------
images_dir = r"C:\Users\jiyap\OneDrive\Desktop\AI-Breed Classification\datasets\Oxford_Pets\images"
out_dataset_json = r"C:\Users\jiyap\OneDrive\Desktop\AI-Breed Classification\datasets\Oxford_Pets\label_map.json"
backend_json = r"C:\Users\jiyap\OneDrive\Desktop\breed-classification-app\backend\label_map.json"
# ------------------------------------------------------------

def build_label_map(img_root):
    folders = sorted([d for d in os.listdir(img_root) if os.path.isdir(os.path.join(img_root, d))])
    mapping = {i: folders[i] for i in range(len(folders))}
    return mapping

def write_json(mapping, path):
    # write keys as strings so any loader is safe
    safe = {str(k): v for k, v in mapping.items()}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(safe, f, indent=2, ensure_ascii=False)
    print("Wrote:", path)

if __name__ == "__main__":
    if not os.path.isdir(images_dir):
        raise SystemExit(f"ERROR: images_dir not found: {images_dir}")
    mapping = build_label_map(images_dir)
    print("Found", len(mapping), "breed folders. Example:", list(mapping.items())[:6])
    write_json(mapping, out_dataset_json)
    write_json(mapping, backend_json)
    print("Done. label_map.json written to dataset and backend.")

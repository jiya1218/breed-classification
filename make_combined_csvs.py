# make_combined_csvs.py
import os, csv, json, random
from pathlib import Path

# ------------- CONFIG - edit these paths if yours are different -------------
PROJECT_ROOT = r"C:\Users\jiyap\OneDrive\Desktop\breed-classification-app"   # project root where you'll run this
DATA_ROOT_OXFORD = r"C:\Users\jiyap\OneDrive\Desktop\AI-Breed Classification\datasets\Oxford_Pets\images"
DATA_ROOT_OTHER = r"C:\Users\jiyap\OneDrive\Desktop\AI-Breed Classification\datasets\Other_Datasets\Cattle Breeds"
OUT_DATASET_DIR = r"C:\Users\jiyap\OneDrive\Desktop\AI-Breed Classification\datasets\Combined"  # new combined dataset folder (will be created)
OUT_CSV_DIR = r"C:\Users\jiyap\OneDrive\Desktop\AI-Breed Classification\datasets\Combined"      # where train/val/test CSVs will be written
BACKEND_LABELMAP_PATH = os.path.join(PROJECT_ROOT, "backend", "label_map.json")
# Splits
TRAIN_RATIO, VAL_RATIO, TEST_RATIO = 0.7, 0.2, 0.1
RANDOM_SEED = 42
# ------------- end config ---------------------------------------------------

random.seed(RANDOM_SEED)

def collect_classes_and_images(dir_paths):
    """Return list of (class_name, list_of_image_paths) for each class folder in given dir_paths."""
    classes = {}
    for root in dir_paths:
        if not os.path.exists(root):
            print(f"WARNING: dataset root not found: {root}")
            continue
        for name in sorted(os.listdir(root)):
            class_dir = os.path.join(root, name)
            if not os.path.isdir(class_dir):
                continue
            # Normalize class folder name (no trailing slashes)
            class_key = name.strip()
            # collect images
            imgs = []
            for fname in sorted(os.listdir(class_dir)):
                if fname.lower().endswith((".jpg", ".jpeg", ".png")):
                    imgs.append(os.path.join(class_dir, fname))
            if len(imgs) == 0:
                print(f"NOTE: no images found for class: {class_key} (skipping)")
                continue
            # if same class_key exists from two roots, append images (unlikely but safe)
            classes.setdefault(class_key, []).extend(imgs)
    return classes

def write_csv(rows, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["image_path", "label_id", "label_name"])
        for p, i, nm in rows:
            writer.writerow([p, i, nm])

def main():
    print("Collecting classes and images...")
    classes = collect_classes_and_images([DATA_ROOT_OXFORD, DATA_ROOT_OTHER])
    cls_names = sorted(classes.keys())
    print(f"Found {len(cls_names)} classes. Example: {cls_names[:5]}")

    # create output dataset dir (not strictly required to copy files; we will reference original paths)
    Path(OUT_DATASET_DIR).mkdir(parents=True, exist_ok=True)

    # build class->id
    class_to_id = {name: idx for idx, name in enumerate(cls_names)}
    # build flat image list (path, label_id, label_name)
    all_images = []
    for name in cls_names:
        imgs = classes[name]
        for p in imgs:
            all_images.append((p, class_to_id[name], name))

    print(f"Total images collected: {len(all_images)}")

    # shuffle and split by global ratio
    random.shuffle(all_images)
    n = len(all_images)
    n_train = int(n * TRAIN_RATIO)
    n_val = int(n * VAL_RATIO)
    train_items = all_images[:n_train]
    val_items = all_images[n_train:n_train + n_val]
    test_items = all_images[n_train + n_val:]

    print("Split sizes -> train:", len(train_items), "val:", len(val_items), "test:", len(test_items))

    # write CSVs
    Path(OUT_CSV_DIR).mkdir(parents=True, exist_ok=True)
    write_csv(train_items, os.path.join(OUT_CSV_DIR, "train.csv"))
    write_csv(val_items,   os.path.join(OUT_CSV_DIR, "val.csv"))
    write_csv(test_items,  os.path.join(OUT_CSV_DIR, "test.csv"))

    # write label_map.json both into dataset dir and backend for convenience
    label_map = {v: k for k, v in class_to_id.items()}  # id -> name
    dataset_label_map_path = os.path.join(OUT_CSV_DIR, "label_map.json")
    with open(dataset_label_map_path, "w", encoding="utf-8") as f:
        json.dump(label_map, f, indent=2, ensure_ascii=False)
    with open(BACKEND_LABELMAP_PATH, "w", encoding="utf-8") as f:
        json.dump(label_map, f, indent=2, ensure_ascii=False)

    print("Wrote CSVs and label_map.json:")
    print(" -", os.path.join(OUT_CSV_DIR, "train.csv"))
    print(" -", os.path.join(OUT_CSV_DIR, "val.csv"))
    print(" -", os.path.join(OUT_CSV_DIR, "test.csv"))
    print(" -", dataset_label_map_path)
    print(" -", BACKEND_LABELMAP_PATH)

    print("\nDone. Next: update training to use these CSV paths (or rerun training / fine-tune).")

if __name__ == "__main__":
    main()
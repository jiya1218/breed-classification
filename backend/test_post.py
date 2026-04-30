# test_post.py — place in backend/ and run from backend/
import requests
import json
import os

# change this to an image path on your machine (e.g. a file from frontend folder)
IMAGE_PATH = os.path.abspath(os.path.join("..", "frontend", "example.jpg"))  # change if needed
URL = "http://127.0.0.1:5000/predict"

print("Using image:", IMAGE_PATH)
if not os.path.exists(IMAGE_PATH):
    print("ERROR: image not found at that path. Put a JPG there or change IMAGE_PATH.")
    raise SystemExit(1)

with open(IMAGE_PATH, "rb") as f:
    files = {"image": (os.path.basename(IMAGE_PATH), f, "image/jpeg")}
    print("Sending request to", URL)
    r = requests.post(URL, files=files, timeout=60)

print("STATUS:", r.status_code)
try:
    print("JSON response:", json.dumps(r.json(), indent=2))
except Exception as e:
    print("Non-JSON response body (first 500 chars):")
    print(r.text[:500])

import requests
import os

IMAGE_PATH = os.path.join(os.path.dirname(__file__), "test.jpg")
URL = "http://127.0.0.1:5000/predict-multi"

print("Sending image:", IMAGE_PATH)

with open(IMAGE_PATH, "rb") as f:
    files = {"image": f}
    response = requests.post(URL, files=files)

print("STATUS:", response.status_code)
print("RESPONSE:", response.text)
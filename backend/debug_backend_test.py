import requests

print("Starting backend test...")

url = "http://127.0.0.1:5000/predict-multi"

with open("test.jpg", "rb") as f:
    files = {"image": f}
    r = requests.post(url, files=files)

print("Status code:", r.status_code)
print("Response text:")
print(r.text)
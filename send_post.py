import requests, json, sys

path = r"C:\Users\jiyap\OneDrive\Desktop\AI-Breed Classification\datasets\Oxford_Pets\images\n02086240-Shih-Tzu\n02086240_9.jpg"
url = "http://127.0.0.1:5000/predict"

print("Sending:", path, "->", url)
try:
    with open(path, "rb") as f:
        r = requests.post(url, files={"image": f}, timeout=120)
    print("STATUS:", r.status_code)
    try:
        print("JSON RESPONSE:")
        print(json.dumps(r.json(), indent=2))
    except Exception:
        print("RAW RESPONSE:")
        print(r.text[:2000])
except Exception as e:
    print("REQUEST FAILED:", e)
    sys.exit(1)

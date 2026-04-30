import requests
import json

# Test with the test image
with open('backend/uploads/dog cat.webp', 'rb') as f:
    print("Sending request to /predict-multi-with-heatmaps...")
    r = requests.post('http://localhost:5000/predict-multi-with-heatmaps', files={'image': f})
    print(f"Status Code: {r.status_code}")
    
    if r.status_code == 200:
        data = r.json()
        # Check response structure
        print(f"Keys in response: {list(data.keys())}")
        print(f"Animals detected: {data.get('animals_detected')}")
        if data.get('results'):
            for i, result in enumerate(data['results']):
                print(f"\nResult {i+1}:")
                print(f"  - Keys: {list(result.keys())}")
                print(f"  - Breed: {result.get('breed')}")
                print(f"  - Has heatmap: {'heatmap' in result}")
    else:
        print(f"Error response:\n{r.text}")

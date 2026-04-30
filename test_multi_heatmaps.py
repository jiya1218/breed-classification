import requests
import os

# Test the /predict-multi-with-heatmaps endpoint
image_path = 'backend/uploads/golden_retriever_and_alaskan_husky.avif'

if os.path.exists(image_path):
    print(f'Testing with image: {image_path}')
    with open(image_path, 'rb') as f:
        files = {'image': f}
        response = requests.post('http://localhost:5000/predict-multi-with-heatmaps', files=files)
    
    if response.status_code == 200:
        data = response.json()
        print(f'Success! Animals detected: {data.get("animals_detected", 0)}')
        results = data.get('results', [])
        for i, result in enumerate(results):
            print(f'  Animal {i+1}: {result.get("breed")} ({result.get("animal")})')
            print(f'    Confidence: {result.get("confidence")}%')
            print(f'    Has heatmap: {bool(result.get("heatmap"))}')
    else:
        print(f'Error: {response.status_code}')
        print(response.text)
else:
    print(f'Image not found at {image_path}')

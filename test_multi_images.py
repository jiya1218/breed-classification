import requests
import os

# Test with multiple images
test_images = [
    'backend/uploads/golden_retriever_and_alaskan_husky.avif',
    'backend/uploads/dog cat.jpg',
    'backend/uploads/dog cat.webp',
    'backend/uploads/husky_vs_german.webp',
]

for image_path in test_images:
    if os.path.exists(image_path):
        print(f'\n=== Testing with: {image_path} ===')
        with open(image_path, 'rb') as f:
            files = {'image': f}
            response = requests.post('http://localhost:5000/predict-multi-with-heatmaps', files=files)
        
        if response.status_code == 200:
            data = response.json()
            print(f'Animals detected: {data.get("animals_detected", 0)}')
            results = data.get('results', [])
            for i, result in enumerate(results):
                print(f'  {i+1}. {result.get("breed")} ({result.get("animal")}) - {result.get("confidence")}%')
        else:
            print(f'Error: {response.status_code}')
    else:
        print(f'Not found: {image_path}')

import csv
import os

csv_path = r'c:\one drive folder\Desktop\final_year_project\breed-classification-app\batch_results.csv'

correct = 0
total = 0

with open(csv_path, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        path = row['relative_path']
        predicted = row['breed']
        
        # True label is the directory name
        true_label = os.path.dirname(path)
        
        # Clean up true label if it's like "n02085620-Chihuahua"
        # and predicted is like "n02085620-Chihuahua"
        if true_label == predicted:
            correct += 1
        total += 1

if total > 0:
    accuracy = (correct / total) * 100
    print(f"Total: {total}")
    print(f"Correct: {correct}")
    print(f"Accuracy: {accuracy:.2f}%")
else:
    print("No data found in CSV.")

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
        
        # Path might be n02085620-Chihuahua\n02085620_10074.jpg
        # or n02085620-Chihuahua/n02085620_10074.jpg
        true_label = path.replace('\\', '/').split('/')[0]
        
        # Predicted might have a prefix like "n02085620-"
        if true_label.lower() in predicted.lower() or predicted.lower() in true_label.lower():
            correct += 1
        total += 1

if total > 0:
    accuracy = (correct / total) * 100
    print(f"Total processed: {total}")
    print(f"Matches found: {correct}")
    print(f"Calculated Accuracy: {accuracy:.2f}%")
else:
    print("No data found in CSV.")

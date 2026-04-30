import os, requests, csv, sys
# ---- EDIT: dataset root (your Oxford_Pets images folder) ----
DATA_ROOT = r'C:\one drive folder\Desktop\AI-Breed Classification\datasets\Oxford_Pets\images'
# -------------------------------------------------------------
OUT_CSV = 'batch_results.csv'
URL = 'http://127.0.0.1:5000/predict'
SAMPLE_LIMIT = 200   # how many images to test (change if you want more)

# gather image files recursively (keeps relative path for CSV readability)
img_files = []
for root, _, files in os.walk(DATA_ROOT):
    for f in files:
        if f.lower().endswith(('.jpg','.jpeg','.png')):
            img_files.append(os.path.join(root, f))

if not img_files:
    print('No images found under', DATA_ROOT)
    sys.exit(1)

img_files = sorted(img_files)[:SAMPLE_LIMIT]
print('Found', len(img_files), 'images (using first', SAMPLE_LIMIT, ')')

rows = []
count = 0
for path in img_files:
    count += 1
    rel = os.path.relpath(path, DATA_ROOT)
    try:
        with open(path, 'rb') as fh:
            r = requests.post(URL, files={'image': fh}, timeout=30)
        if r.status_code != 200:
            print(f'ERR {r.status_code} for {rel} ->', r.text.replace('\\n',' ')[:200])
            rows.append([rel, 'ERROR', r.status_code, r.text.replace('\\n',' ')[:200]])
            continue
        j = r.json()
        breed = j.get('breed')
        conf = j.get('confidence')
        rows.append([rel, breed, conf])
        if count <= 5:
            print(f'{count}. {rel} -> {breed} ({conf})')
        elif count == 6:
            print('...')
    except Exception as e:
        print('EXC for', rel, str(e))
        rows.append([rel, 'EXCEPTION', str(e)])

with open(OUT_CSV, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['relative_path','breed','confidence_or_error'])
    w.writerows(rows)

print('Wrote', OUT_CSV, 'with', len(rows), 'rows')

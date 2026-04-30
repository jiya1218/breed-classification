import requests, base64, json
f = r'C:\one drive folder\Pictures\oppo f19\IMG_20230416_205318_0885.jpg'
r = requests.post('http://127.0.0.1:5000/predict', files={'image': open(f, 'rb')})
print('STATUS:', r.status_code)
data = r.json()
print('BREED:', data.get('breed'), 'CONF:', data.get('confidence'))
b64 = data.get('gradcam')
if b64:
    with open('gradcam_out.jpg','wb') as out:
        out.write(base64.b64decode(b64))
    print('Saved gradcam_out.jpg')
else:
    print('No gradcam returned')

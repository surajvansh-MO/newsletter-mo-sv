import os
import urllib.request
import urllib.parse
import json
import base64

res_dir = r'c:\Users\Admin\Desktop\newsletter\newsletter29dec2026\resources_folder'
files = [
    'Group 1562105631 (1).png',
    'Frame 2147225314.png',
    'iphone_otp.png',
    'calendar_icon.png',
    'map-pin-line (1) 1.png',
    'threat_report.png',
]

urls = {}
for fname in files:
    fpath = os.path.join(res_dir, fname)
    if not os.path.exists(fpath):
        print(f'File not found: {fname}')
        continue
    with open(fpath, 'rb') as f:
        b64 = base64.b64encode(f.read()).decode('utf-8')

    data = urllib.parse.urlencode({
        'key': '6d207e02198a847aa98d0a2a901485a5',
        'action': 'upload',
        'source': b64,
        'format': 'json'
    }).encode('utf-8')

    req = urllib.request.Request(
        'https://freeimage.host/api/1/upload',
        data=data,
        headers={'User-Agent': 'Mozilla/5.0'}
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            res = json.loads(resp.read().decode('utf-8'))
            img_url = res['image']['url']
            urls[fname] = img_url
            print(f'{fname} -> {img_url}')
    except Exception as e:
        print(f'Error uploading {fname}: {e}')

out_json = r'c:\Users\Admin\Desktop\newsletter\newsletter29dec2026\uploaded_urls.json'
with open(out_json, 'w') as f:
    json.dump(urls, f, indent=2)

print(f'Done! Successfully uploaded {len(urls)} assets.')


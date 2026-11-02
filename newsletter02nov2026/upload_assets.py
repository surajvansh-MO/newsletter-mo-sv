import os
import urllib.request
import urllib.parse
import json
import base64

res_dir = r'c:\Users\Admin\Desktop\newsletter\newsletter02nov2026\resources_folder'
files = [
    'miniorange_logo_top.png',
    'Frame 1618873300 video icon.png',
    'Frame 1618873297 book icon.png',
    'arrow-right-s-line 1.png',
    'Line 1501.png',
    'close cta bg.png',
    'Line 1517 cta line.png',
    'Icon cta arrow.png',
    'MoLogo footer.png',
    'App icon website footer.png',
    'App linked in icon footer.png',
    'App fb icon footer.png'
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

out_json = r'c:\Users\Admin\Desktop\newsletter\newsletter02nov2026\uploaded_urls.json'
with open(out_json, 'w') as f:
    json.dump(urls, f, indent=2)

print(f'Done! Successfully uploaded {len(urls)} assets.')

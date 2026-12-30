import os
import urllib.request
import urllib.parse
import json
import base64

res_dir = r'c:\Users\Admin\Desktop\newsletter\newsletter30dec2026\resources_folder'
files = [
    'logo_top.png',
    'Image.jpg',
    'Image (The miniOrange mark linked to three panels_ identity checks, privacy consent and AI agent permissions).jpg',
    'Image (A person’s name, phone and email kept hidden, with their consent recorded).jpg',
    'Image (AI Discovery list with two approved AI tools and one blocked, with sensitive data masked).jpg',
    'Image (An AI agent allowed to read and write, asked for approval before deleting, with every action logged).jpg',
    'Group 1562105632.jpg',
    'identityshield_emblem.png',
    'Image (73).png',
    'Container.png',
    'Group 1562105632 (2).jpg',
    'laurel_left.png',
    'laurel_right.png',
    'Image (Preview of the miniOrange newsletter on LinkedIn).jpg',
    'Image (The miniOrange community gathered in an auditorium).jpg',
    'logo_footer.png'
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
        with urllib.request.urlopen(req, timeout=45) as resp:
            res = json.loads(resp.read().decode('utf-8'))
            img_url = res['image']['url']
            urls[fname] = img_url
            print(f'{fname} -> {img_url}')
    except Exception as e:
        print(f'Error uploading {fname}: {e}')

out_json = r'c:\Users\Admin\Desktop\newsletter\newsletter30dec2026\uploaded_urls.json'
with open(out_json, 'w', encoding='utf-8') as f:
    json.dump(urls, f, indent=2)

print(f'Done! Successfully uploaded {len(urls)} assets.')


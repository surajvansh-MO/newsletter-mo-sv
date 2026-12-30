import subprocess
import os
import shutil
import tempfile

edge = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
html = os.path.abspath(r'newsletter30dec2026\index.html')

sizes = [
    ('desktop', '800,5200'),
    ('mobile_375', '375,7200')
]

for mode, size in sizes:
    temp_dir = tempfile.mkdtemp()
    temp_ss = os.path.join(temp_dir, 'ss.png')
    cmd = [
        edge,
        '--headless=new',
        f'--user-data-dir={temp_dir}',
        f'--window-size={size}',
        f'--screenshot={temp_ss}',
        f'file:///{html}'
    ]
    subprocess.run(cmd, capture_output=True)
    out_file = os.path.join(r'newsletter30dec2026', f'rendered_{mode}.png')
    if os.path.exists(temp_ss):
        shutil.copy(temp_ss, out_file)
        print(f'Saved {out_file}')
    else:
        print(f'Failed to save {out_file}')
    shutil.rmtree(temp_dir, ignore_errors=True)

print('Render test complete!')


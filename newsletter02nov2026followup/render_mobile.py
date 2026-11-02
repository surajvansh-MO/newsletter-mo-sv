import subprocess
import os
import shutil
import tempfile

edge = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
html_path = os.path.abspath(r'newsletter02nov2026followup\index.html').replace('\\', '/')

wrapper_html = f"""<!DOCTYPE html>
<html>
<head><meta name="viewport" content="width=device-width, initial-scale=1.0"></head>
<body style="margin:0; padding:20px; background:#e0e0e0; display:flex; justify-content:center;">
  <iframe src="file:///{html_path}" style="width:375px; height:1500px; border:1px solid #ccc; background:#fff; box-shadow:0 8px 30px rgba(0,0,0,0.15); border-radius:12px;"></iframe>
</body>
</html>"""

temp_dir = tempfile.mkdtemp()
temp_wrapper = os.path.join(temp_dir, 'wrapper.html')
temp_ss = os.path.join(temp_dir, 'mobile_iframe.png')

with open(temp_wrapper, 'w', encoding='utf-8') as f:
    f.write(wrapper_html)

cmd = [
    edge,
    '--headless=new',
    f'--user-data-dir={temp_dir}',
    '--window-size=600,1650',
    f'--screenshot={temp_ss}',
    f'file:///{temp_wrapper}'
]
subprocess.run(cmd, capture_output=True)

out_file = os.path.join(r'newsletter02nov2026followup', 'rendered_mobile_375_framed.png')
if os.path.exists(temp_ss):
    shutil.copy(temp_ss, out_file)
    print(f'Saved {out_file}')
else:
    print('Failed')
shutil.rmtree(temp_dir, ignore_errors=True)

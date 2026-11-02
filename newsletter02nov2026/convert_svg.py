import subprocess
import os
import tempfile
import shutil

edge = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'

def svg_to_png(svg_path, png_path, size=256):
    abs_svg = os.path.abspath(svg_path).replace('\\', '/')
    html = f'''<!DOCTYPE html>
<html>
<head><style>html, body {{ margin:0; padding:0; background:transparent; overflow:hidden; }}</style></head>
<body>
<img src="file:///{abs_svg}" width="{size}" height="{size}" style="display:block;" />
</body>
</html>'''
    temp_dir = tempfile.mkdtemp()
    temp_html = os.path.join(temp_dir, 'icon.html')
    temp_ss = os.path.join(temp_dir, 'ss.png')
    with open(temp_html, 'w', encoding='utf-8') as f:
        f.write(html)
    cmd = [
        edge,
        '--headless=new',
        f'--user-data-dir={temp_dir}',
        f'--window-size={size},{size}',
        '--default-background-color=00000000',
        f'--screenshot={temp_ss}',
        f'file:///{temp_html}'
    ]
    subprocess.run(cmd, capture_output=True)
    if os.path.exists(temp_ss):
        shutil.copy(temp_ss, png_path)
        print('Saved', png_path)
    else:
        print('Failed to save', png_path)
    shutil.rmtree(temp_dir, ignore_errors=True)

svg_to_png('newsletter02nov2026/resources_folder/Webinar.svg', 'newsletter02nov2026/resources_folder/webinar_icon.png', 256)
svg_to_png('newsletter02nov2026/resources_folder/resource.svg', 'newsletter02nov2026/resources_folder/resource_icon.png', 256)

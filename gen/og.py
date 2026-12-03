"""og.py: 학교 저장소마다 링크 미리보기 그림(og.jpg, 1200x630)과 탭 아이콘(favicon.svg)을 만든다.
python3 gen/og.py <학교 폴더>...   (Playwright로 gen/og-shot.js를 돌린다. 끝나면 sync.py가 index.html에 meta를 넣는다)"""
import json, os, subprocess, sys, html
from PIL import Image
W = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
for a in sys.argv[1:]:
    d = os.path.abspath(a); out = f'/tmp/og-{os.path.basename(d)}'
    os.makedirs(out, exist_ok=True)
    r = subprocess.run(['node', 'tests/run.js', f'{W}/gen/og-shot.js', out], cwd=d, capture_output=True, text=True, timeout=400)
    if 'PASS' not in r.stdout: print('FAIL', d, r.stdout[-300:], r.stderr[-300:]); continue
    Image.open(f'{out}/og.png').convert('RGB').save(f'{d}/og.jpg', quality=80, optimize=True, progressive=True)
    info = json.load(open(f'{out}/school.json'))
    c = info.get('colors') or {}; main = c.get('main', '#1d3557'); acc = c.get('accent', '#ffd166')
    label = html.escape((info.get('short') or ['', 'RPG'])[1][:4])
    fs = 30 if len(label) <= 2 else 22 if len(label) == 3 else 17
    open(f'{d}/favicon.svg', 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{main}"/>'
        f'<rect x="8" y="48" width="48" height="5" rx="2.5" fill="{acc}"/>'
        f'<text x="32" y="{36 + fs // 3 - 4}" font-family="system-ui,Arial,sans-serif" font-size="{fs}" font-weight="800" fill="#fff" text-anchor="middle">{label}</text></svg>\n')
    print('og', os.path.basename(d), os.path.getsize(f'{d}/og.jpg') // 1024, 'KB')

"""pwa.py: 학교 저장소마다 홈 화면 앱(PWA) 파일을 만든다: manifest.webmanifest, icon-192.png, icon-512.png, icon-maskable.png.
python3 gen/pwa.py <학교 폴더>...   (favicon.svg가 있어야 한다. 없으면 먼저 gen/og.py. 끝나면 sync.py가 index.html에 link를 넣는다)
서비스 워커 sw.js는 엔진 파일이라 sync.py가 옮기고 campus-mobile.js가 등록한다."""
import json, os, re, subprocess, sys
W = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
for a in sys.argv[1:]:
    d = os.path.abspath(a)
    if not os.path.exists(f'{d}/favicon.svg'): print('skip (favicon.svg 없음)', d); continue
    r = subprocess.run(['node', f'{W}/gen/pwa-icons.js', d], capture_output=True, text=True, timeout=120)
    if r.returncode: print('FAIL', d, r.stderr[-300:]); continue
    bg = r.stdout.strip().splitlines()[-1]
    h = open(f'{d}/index.html').read()
    title = re.search(r'<title>(.*?)</title>', h).group(1)
    desc = (re.search(r'<meta name="description" content="([^"]*)"', h) or [None, ''])[1]
    m = {
        'name': title, 'short_name': title.replace(' RPG', '')[:12] + ' RPG' if len(title) > 12 else title,
        'description': desc, 'lang': 'ko', 'start_url': './', 'scope': './', 'id': './',
        'display': 'fullscreen', 'display_override': ['fullscreen', 'standalone'], 'orientation': 'any',
        'background_color': bg, 'theme_color': bg,
        'icons': [{'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
                  {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
                  {'src': 'icon-maskable.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}],
        'categories': ['games', 'education'],
    }
    open(f'{d}/manifest.webmanifest', 'w').write(json.dumps(m, ensure_ascii=False, indent=1) + '\n')
    print('pwa', os.path.basename(d), bg, title)

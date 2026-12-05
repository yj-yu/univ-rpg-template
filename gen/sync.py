"""sync.py: 학교 저장소를 이 템플릿의 공용 엔진과 똑같이 맞춘다. 학교마다 남는 것은 데이터뿐이다.
  school.js, content/*.json, campus.json, campus-traffic.js(선택), tools/site.json(지도 설정, 학교마다 다른 이름 규칙과 바다도 여기), 문서, 그리고 학교 전용 모듈(<id>-*.js, food.js 같은 것)
여러 번 돌려도 같다. 사용: python3 gen/sync.py <저장소 폴더>...   (--dry 는 바꿀 것만 보여 준다)

옛 구조(campus-gta.js / <id>-gta.js + <id>-traffic.js)를 쓰던 저장소는 이렇게 옮긴다.
  - <id>-traffic.js, school-traffic.js -> campus-traffic.js (차도 고리 데이터, 이름만 바꿈)
  - gta 파일 안 셔틀 정류장 STOPS와 셔틀 고리 이름 -> school.js 끝의 SCHOOL.shuttle
  - gta 파일은 지운다(길 판정, 셔틀, 혼자 하기 K.net은 공용 school-routes.js가 한다)
"""
import os, re, shutil, subprocess, sys

W = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DRY = '--dry' in sys.argv
# 학교마다 다른 파일(엔진이 아님)
SCHOOL_FILES = {'school.js', 'campus-traffic.js', 'campus.json', 'index.html'}
SKIP_DIRS = {'.git', 'gen', 'skills', 'docs', 'content', 'tools', 'node_modules', '.wrangler', 'models', 'logos', 'screenshots', '__pycache__'}
ENGINE_EXTRA = ['content/vehicles/distance.json', 'tools/fetch_osm.py', 'tools/build_campus.py', 'tools/apply_names.py']


def engine_files():
    out = []
    for root, dirs, files in os.walk(W):
        rel = os.path.relpath(root, W)
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if f.endswith('.pyc'): continue
            p = os.path.normpath(os.path.join(rel, f))
            if rel == '.' and (f in SCHOOL_FILES or f.endswith('.md')): continue
            if rel == '.' and not re.search(r'\.(js|css)$', f): continue
            out.append(p)
    # 검사 워크플로는 템플릿에서만 돌도록 if가 걸려 있다(학교에서는 건너뜀). 학교 사본도 같은 판으로 맞춘다.
    out += ['.github/workflows/pages.yml', '.github/workflows/vehicle-entry.yml', '.github/workflows/character-rig.yml', '.gitignore'] + ENGINE_EXTRA
    return sorted(set(out))


def git(d, *a):
    if DRY: print('   git', *a); return
    subprocess.run(['git', '-C', d, *a], check=True, stdout=subprocess.DEVNULL)


def move_gta(d):
    """옛 gta 파일에서 셔틀 데이터를 school.js로 옮기고 지운다. 바다 같은 학교 전용 코드가 있으면 <id>-sea.js로 남긴다."""
    sid = os.path.basename(d).replace('-rpg', '')
    gtas = [f for f in os.listdir(d) if re.fullmatch(r'([a-z]+-)?gta\.js', f) and f != 'gta.js' or f in ('campus-gta.js', 'school-gta.js')]
    trs = [f for f in os.listdir(d) if re.fullmatch(r'[a-z]+-traffic\.js', f) and f != 'campus-traffic.js']
    for t in trs:
        print('  rename', t, '-> campus-traffic.js')
        git(d, 'mv', '-f', t, 'campus-traffic.js')
    for g in gtas:
        src = open(f'{d}/{g}').read()
        school = open(f'{d}/school.js').read()
        m = re.search(r'const STOPS = (\[\s*\n[\s\S]*?\n\s*\]);', src)
        loop = 'east'
        lm = re.search(r'makeRoute\("olev",\s*\w+,\s*(?:window\.CampusTraffic|CT)\.(\w+)', src)
        if lm: loop = lm.group(1)
        if re.search(r'CT\.shuttle \|\||CampusTraffic\.shuttle \|\|', src): loop = 'shuttle'
        if 'SH.loop' in src or 'shuttleStops' in src or 'CampusTraffic.stops' in src:
            m = None  # 이미 데이터로 되어 있다
        if m and 'SCHOOL.shuttle' not in school:
            add = ('\n/* 교내 셔틀(공용 school-routes.js): loop는 campus-traffic.js 의 고리 이름, stops는 [id, 한국어, English, 건물 이름, 건물이 없을 때 [x, z], 길에서 물러설 거리] */\n'
                   f'window.SCHOOL.shuttle = Object.assign({{ loop: "{loop}", stops: {m.group(1)} }}, window.SCHOOL.shuttle || {{}});\n')
            print('  school.js += SCHOOL.shuttle (loop', loop + ')')
            if not DRY: open(f'{d}/school.js', 'a').write(add)
        elif loop != 'east' and 'SCHOOL.shuttle' not in school and 'shuttleStops' not in school:
            if not DRY: open(f'{d}/school.js', 'a').write(f'\nwindow.SCHOOL.shuttle = Object.assign({{ loop: "{loop}" }}, window.SCHOOL.shuttle || {{}});\n')
        # 학교 전용 장면 코드(바다, 실습선)는 따로 남긴다
        if 'buildShips' in src:
            local = cut_local(src)
            out = f'{sid}-sea.js' if not os.path.exists(f'{d}/{sid}-sea.js') else f'{sid}-water.js'  # 이미 있는 학교 파일(해양대 배, 낚시)은 덮지 않는다
            print(f'  keep sea code ->', out)
            if not DRY: open(f'{d}/{out}', 'w').write(local)
        print('  remove', g)
        git(d, 'rm', '-q', '-f', g)


def cut_local(src):
    """mmu-gta.js 처럼 바다를 그리는 파일에서 길 판정과 셔틀 부분을 빼고 바다, 배 코드만 남긴다."""
    s = re.sub(r'\n    // 길 선분 격자[\s\S]*?\n    \};\n', '\n', src, count=1)
    s = re.sub(r'\n  /\*[^\n]*셔틀[\s\S]*?\n  \};\n', '\n', s, count=1)
    s = s.replace('K.onBuilt(function () {', 'K.onBuilt(function () { // 길 판정과 셔틀은 공용 school-routes.js', 1)
    return '/* 학교 전용: 바다 수면, 실습선, 부두(옛 gta 연결부에서 떼어 냄). 길 판정과 셔틀은 공용 school-routes.js */\n' + s


def build_index(d, tmpl):
    h = open(f'{d}/index.html').read()
    out = tmpl
    for pat in [r'<title>.*?</title>', r'<meta name="description"[^>]*>', r'<div class="lt">.*?</div>']:
        m = re.search(pat, h)
        if m: out = re.sub(pat, lambda _: m.group(0), out, count=1)
    eng = set(re.findall(r'<script src="([^"]+)"', tmpl))
    # 템플릿에 있는 파일인데 템플릿 index에 없으면 늦게 받는 엔진 파일(campus-funlazy.js LIST)이다. 학교 index에서 빼야 두 번 읽지 않는다
    extra = [s for s in re.findall(r'<script src="([^"]+)"', h) if s not in eng and not re.search(r'(gta|traffic)\.js$', s) and not os.path.exists(f'{W}/{s}')]
    sid = os.path.basename(d).replace('-rpg', '')
    # 옛 gta에서 떼어 낸 바다 판정 파일(길, 물 판정을 바꿈)은 player.js 앞. 원래 index에 있던 학교 파일은 원래 자리(뒤)에 둔다
    before_player = lambda f: f in h and h.index(f'"{f}"') < h.index('"player.js"')
    early = [f for f in (f'{sid}-sea.js', f'{sid}-water.js') if os.path.exists(f'{d}/{f}') and (f not in extra or before_player(f))]
    pre = '<script src="campus-traffic.js"></script>\n' if os.path.exists(f'{d}/campus-traffic.js') else ''
    out = out.replace('<script src="school-routes.js"></script>', pre + '<script src="school-routes.js"></script>' + ''.join(f'\n<script src="{s}"></script>' for s in early), 1)
    late = [s for s in extra if s not in early]
    if late: out = out.replace('<script src="main.js"></script>', ''.join(f'<script src="{s}"></script>\n' for s in late) + '<script src="main.js"></script>', 1)
    # 학교 자체 학식 모듈이 있으면 공용 학식은 뺀다
    if os.path.exists(f'{d}/food.js'): out = out.replace('<script src="campus-food.js"></script>\n', '')
    return add_meta(d, out)


PAGES_NAME = {'uos-rpg': 'UOS-rpg'}  # GitHub 저장소 이름이 대문자인 곳


def add_meta(d, out):
    """탭 아이콘(favicon.svg)과 링크 미리보기(og.jpg, gen/og.py가 만든다) meta를 description 다음에 넣는다."""
    head = []
    if os.path.exists(f'{d}/favicon.svg'): head.append('<link rel="icon" href="favicon.svg" type="image/svg+xml">')
    if os.path.exists(f'{d}/og.jpg'):
        name = os.path.basename(d); url = f'https://yj-yu.github.io/{PAGES_NAME.get(name, name)}/'
        t = re.search(r'<title>(.*?)</title>', out); m = re.search(r'<meta name="description" content="([^"]*)"', out)
        head += ['<meta property="og:type" content="website">', f'<meta property="og:url" content="{url}">',
                 f'<meta property="og:title" content="{t.group(1) if t else ""}">', f'<meta property="og:description" content="{m.group(1) if m else ""}">',
                 f'<meta property="og:image" content="{url}og.jpg">', '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">',
                 '<meta name="twitter:card" content="summary_large_image">']
    if os.path.exists(f'{d}/manifest.webmanifest'):  # 홈 화면 앱(gen/pwa.py)
        import json
        theme = json.load(open(f'{d}/manifest.webmanifest')).get('theme_color', '#1d3557')
        head += ['<link rel="manifest" href="manifest.webmanifest">', f'<meta name="theme-color" content="{theme}">',
                 '<link rel="apple-touch-icon" href="icon-192.png">', '<meta name="mobile-web-app-capable" content="yes">',
                 '<meta name="apple-mobile-web-app-capable" content="yes">', '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">']
    if not head: return out
    m = re.search(r'<meta name="description"[^>]*>\n', out) or re.search(r'</title>\n', out)
    return out[:m.end()] + '\n'.join(head) + '\n' + out[m.end():]


def sync(d):
    print('##', d)
    move_gta(d)
    for f in engine_files():
        if f == 'campus-food.js' and os.path.exists(f'{d}/food.js'): continue  # 학교 자체 학식 모듈
        s, t = f'{W}/{f}', f'{d}/{f}'
        if os.path.exists(t) and open(s, 'rb').read() == open(t, 'rb').read(): continue
        print('  copy', f)
        if not DRY: os.makedirs(os.path.dirname(t) or '.', exist_ok=True); shutil.copy(s, t)
    idx = build_index(d, open(f'{W}/index.html').read())
    if idx != open(f'{d}/index.html').read():
        print('  index.html')
        if not DRY: open(f'{d}/index.html', 'w').write(idx)


for a in [x for x in sys.argv[1:] if not x.startswith('--')]:
    sync(os.path.abspath(a))

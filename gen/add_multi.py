"""KAIST 방식 멀티플레이를 KAIST 엔진을 옮긴 학교 저장소에 넣는다(여러 번 돌려도 같다).
쓰는 법: python3 add_multi.py <원본 엔진 폴더> <학교 저장소 폴더>...
원본 폴더의 net.js, campus-session.js, multiplayer-menu.js, server/, tests/mptest.js를 복사하고
index.html(멀티 단추, 창, 스크립트), ui.css, config.js, pages.yml을 고친다."""
import os, re, shutil, sys
SRC = sys.argv[1]
src_idx = open(f'{SRC}/index.html').read()
dialog = src_idx[src_idx.index('<dialog id="multiplayer">'):src_idx.index('</dialog>') + len('</dialog>')]
css = open(f'{SRC}/ui.css').read()
css_mp = css[css.index('/* 멀티플레이 창(KAIST) */'):]
STEP = open(f'{SRC}/.github/workflows/pages.yml').read()
step = STEP[STEP.index('      - name: Point the game at the multiplayer server'):STEP.index('      - name: Stamp file versions')]
for d in sys.argv[2:]:
    for f in ['net.js', 'campus-session.js', 'multiplayer-menu.js', 'tests/mptest.js']:
        shutil.copy(f'{SRC}/{f}', f'{d}/{f}')
    shutil.rmtree(f'{d}/server', ignore_errors=True)
    shutil.copytree(f'{SRC}/server', f'{d}/server', ignore=shutil.ignore_patterns('node_modules', '.wrangler'))
    h = open(f'{d}/index.html').read()
    if 'id="b-multi"' not in h:
        h = h.replace('<div id="menu">', '<div id="menu"><button id="b-multi" type="button">멀티</button>', 1)
    if '<dialog id="multiplayer">' not in h:
        h = h.replace('<div id="overwork"', dialog + '\n<div id="overwork"', 1) if '<div id="overwork"' in h else h.replace('<script src="three.min.js">', dialog + '\n<script src="three.min.js">', 1)
    if 'src="net.js"' not in h:
        h = h.replace('<script src="shuttle-job.js"></script>', '<script src="shuttle-job.js"></script>\n<script src="net.js"></script>\n<script src="campus-session.js"></script>\n<script src="multiplayer-menu.js"></script>', 1)
    assert 'src="net.js"' in h and 'id="b-multi"' in h and 'id="multiplayer"' in h, d
    open(f'{d}/index.html', 'w').write(h)
    c = open(f'{d}/ui.css').read()
    if '#multiplayer{' not in c: open(f'{d}/ui.css', 'w').write(c.rstrip('\n') + '\n' + css_mp)
    cfg = open(f'{d}/config.js').read()
    if 'UNIV_SERVER' not in cfg:
        open(f'{d}/config.js', 'w').write(cfg.rstrip('\n') + '\n/* 멀티플레이 서버: 여러 학교가 함께 쓰는 univ-world(univ-rpg-template의 server/). Actions 변수 UNIV_SERVER로 바꿀 수 있다. */\nwindow.UNIV_SERVER = window.UNIV_SERVER || "wss://univ-world.youngjae4yu.workers.dev/ws";\n')
    p = f'{d}/.github/workflows/pages.yml'
    y = open(p).read()
    if 'UNIV_SERVER' not in y and '      - name: Stamp file versions' in y:
        y = y.replace('      - name: Stamp file versions', step + '      - name: Stamp file versions', 1)
    y = re.sub(r'run: rm -rf \.github tests tools docs data(?! gen server)', 'run: rm -rf .github tests tools docs data gen server', y)
    open(p, 'w').write(y)
    print('multi', d)

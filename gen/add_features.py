"""add_features.py: 공용 생활 기능(소리, 학식, 고양이와 비둘기, 오늘의 도전, 사진, 가로등)을 다른 저장소에 붙인다.
여러 번 돌려도 같다. index.html은 통째로 바꾸지 않고 main.js 앞에 script 줄만 더한다. 사용: python3 add_features.py <저장소>..."""
import os, re, shutil, sys
W = os.environ.get('WORK', os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))  # 템플릿 저장소 자체가 원본
MODS = ['campus-audio.js', 'campus-food.js', 'campus-critters.js', 'campus-daily.js', 'campus-photo.js', 'campus-lamps.js', 'campus-talk.js', 'campus-encounters.js', 'campus-travel.js', 'campus-chat.js']
CSS_MARK = '/* 오늘의 도전, 사진첩 */'
css = open(f'{W}/ui.css').read(); css_block = css[css.index(CSS_MARK):]
for d in sys.argv[1:]:
    mods = [m for m in MODS if not (m == 'campus-food.js' and os.path.exists(f'{d}/food.js'))]  # 학교 자체 학식 모듈이 있으면 그것을 쓴다
    for f in mods + ['tests/featurestest.js', 'tests/talktest.js', 'tests/traveltest.js', 'tests/chattest.js', 'server/chat.js', 'server/chat.test.js', 'server/worker.js', 'server/index.js', 'server/wrangler.toml', 'server/package.json']: shutil.copy(f'{W}/{f}', f'{d}/{f}')
    ui = open(f'{d}/ui.js').read()
    if 'K.emit("card"' not in ui:
        old = '$("card").hidden = false; $("c-close").onclick = closeCard;\n  }'
        assert old in ui, d + ': ui.js openCard not found'
        ui = ui.replace(old, '$("card").hidden = false; $("c-close").onclick = closeCard;\n    K.emit("card", { B, res, row: $("card").querySelector(".row") });\n  }', 1)
        open(f'{d}/ui.js', 'w').write(ui)
    c = open(f'{d}/ui.css').read()
    c = c[:c.index(CSS_MARK)] if CSS_MARK in c else c.rstrip('\n') + '\n'
    open(f'{d}/ui.css', 'w').write(c + css_block)
    h = open(f'{d}/index.html').read()
    lines = ''.join(f'<script src="{m}"></script>\n' for m in mods if f'src="{m}"' not in h)
    if lines:
        assert '<script src="main.js"></script>' in h, d + ': main.js script line not found'
        h = h.replace('<script src="main.js"></script>', lines + '<script src="main.js"></script>', 1)
        open(f'{d}/index.html', 'w').write(h)
    print('features', d)

import os
BASE = os.environ.get("SCHOOLS_DIR", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))  # 학교 저장소들이 모인 폴더
import os, shutil, sys
W=os.path.join(BASE, 'univ-rpg-template')
FILES=['player.js','combat.js','vehicles.js','wanted.js','shuttle-job.js','campus-olev-model.js','school-routes.js','world.js','ui.css','tests/gtatest.js','tests/mptest.js','net.js','campus-session.js','multiplayer-menu.js','config.js','.github/workflows/pages.yml','main.js','campus-clock.js','gwanak-panels.js','campus-events.js','gwanak-ui-adapter.js','gwanak-menus.css','gwanak-hud.css','gwanak-quest-tracker.css','gwanak-theme.css','ui.js','campus-audio.js','campus-food.js','campus-critters.js','campus-daily.js','campus-photo.js','campus-shots.js','tests/shotstest.js','campus-lamps.js','tests/featurestest.js','campus-perf.js','campus-mind.js','campus-talk.js','vendor/anthropic-sdk.js','tests/mindtest.js','campus-landmarks.js','tests/landmarktest.js']
src_idx=open(f'{W}/index.html').read()
def idx_for(d):
    h=open(f'{d}/index.html').read()
    # 학교마다 다른 줄(제목, 설명, 로딩 글씨)만 남기고 나머지는 work 판을 쓴다
    out=src_idx
    import re
    for pat in [r'<title>.*?</title>', r'<meta name="description"[^>]*>', r'<div class="lt">.*?</div>']:
        m=re.search(pat,h); out=re.sub(pat,lambda _:m.group(0),out,count=1)
    return out
for d in [os.path.join(BASE, a) for a in sys.argv[1:]]:
    for f in FILES: shutil.copy(f'{W}/{f}', f'{d}/{f}')
    if os.path.exists(f'{d}/gta.js'): os.remove(f'{d}/gta.js')
    shutil.rmtree(f'{d}/server', ignore_errors=True); shutil.copytree(f'{W}/server', f'{d}/server', ignore=shutil.ignore_patterns('node_modules', '.wrangler'))
    t=idx_for(d); open(f'{d}/index.html','w').write(t)
    print('ported', d)

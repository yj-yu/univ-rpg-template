import os
BASE = os.environ.get("SCHOOLS_DIR", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))  # 학교 저장소들이 모인 폴더
import json, os, shutil, sys, subprocess
sys.path.insert(0, os.path.dirname(__file__)); from sites import S, KINDS
for k, c in S.items():
    d = f'{BASE}/{k}'
    if not os.path.exists(d): shutil.copytree(os.path.join(BASE, 'univ-rpg-template'), d)
    W, Sx, E, N = c['bb']; pw, ph = 0.004, 0.0035
    bbox = [round(W - pw, 4), round(Sx - ph, 4), round(E + pw, 4), round(N + ph, 4)]
    nx = max(3, round((bbox[2]-bbox[0]) / 0.008)); ny = max(3, round((bbox[3]-bbox[1]) / 0.007))
    site = {'name': c['name'], 'name_en': c['en'], 'origin': [round((W+E)/2, 4), round((Sx+N)/2, 4)], 'bbox': bbox, 'tiles': [nx, ny],
            'campus_relation': c.get('rel'), 'campus_way': c.get('way'), 'kinds': KINDS, 'overrides': {}}
    json.dump(site, open(f'{d}/tools/site.json', 'w'), ensure_ascii=False, indent=1)
    print(k, bbox, nx, ny)

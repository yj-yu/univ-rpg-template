#!/usr/bin/env python3
"""content/lore.json 학교 개성 키(fortune, cheer, calendar) 검사: 영어, 가운뎃점, 달 범위. python3 gen/check_lore.py <학교 폴더들>"""
import json, sys, os
bad = 0
def chk(d, where, o, keys):
    global bad
    for k in keys:
        v = o.get(k)
        if isinstance(v, str) and '·' in v: print(d, where, '가운뎃점'); bad += 1
    e = o.get('en')
    if e is None: print(d, where, 'en 없음'); bad += 1; return
    for k in keys:
        if o.get(k) and not (e if isinstance(e, str) and k in ('t', 'n') else (e.get(k) if isinstance(e, dict) else None)):
            print(d, where, k, 'en 없음'); bad += 1
        ev = e if isinstance(e, str) else (e.get(k) if isinstance(e, dict) else '')
        if isinstance(ev, str) and '·' in ev: print(d, where, '영어 가운뎃점'); bad += 1
for d in sys.argv[1:]:
    p = os.path.join(d, 'content/lore.json')
    if not os.path.exists(p): print(d, 'lore.json 없음'); continue
    j = json.load(open(p))
    f = j.get('fortune') or {}
    for i, o in enumerate(f.get('lines', [])): chk(d, f'fortune.lines[{i}]', o, ['t'])
    for i, o in enumerate(f.get('items', [])):
        chk(d, f'fortune.items[{i}]', o, ['n'])
        if not o.get('i'): print(d, f'fortune.items[{i}] 이모지 i 없음'); bad += 1
    c = j.get('cheer')
    if c:
        chk(d, 'cheer', c, ['n', 'd'])
        for i, o in enumerate(c.get('calls', [])): chk(d, f'cheer.calls[{i}]', o, ['t'])
    for i, o in enumerate(j.get('calendar', [])):
        chk(d, f'calendar[{i}]', o, ['n', 'd'])
        ms = o.get('m') if isinstance(o.get('m'), list) else [o.get('m')]
        if not ms or not all(isinstance(m, int) and 1 <= m <= 12 for m in ms): print(d, f'calendar[{i}] 달 m 이상', o.get('m')); bad += 1
    print(f"  {os.path.basename(d.rstrip('/'))} 운세 {len(f.get('lines', []))}줄 물건 {len(f.get('items', []))} 응원 {'있음' if c else '없음'} 행사 {len(j.get('calendar', []))}")
print('문제', bad); sys.exit(1 if bad else 0)

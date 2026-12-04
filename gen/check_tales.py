"""check_tales.py: 학교 저장소의 content/tales.json 이 지도(campus.json, content/roles.json 명소)에서 자리를 찾는지, 영어가 다 있는지, 가운뎃점이 없는지 본다.
사용: python3 gen/check_tales.py <학교 폴더>...   campus-tales.js 의 place()와 같은 순서(near, area, poi, spot, c, any)로 찾는다."""
import json, re, sys, os

def check(d):
    p = f'{d}/content/tales.json'
    if not os.path.exists(p): print(d, 'tales.json 없음'); return 1
    try: T = json.load(open(p))
    except Exception as e: print(d, 'JSON 오류', e); return 1
    C = json.load(open(f'{d}/campus.json'))
    spots = {}
    try: spots = {s['id']: s for s in json.load(open(f'{d}/content/roles.json'))['spots']}
    except Exception: pass
    bad = 0
    def rx(s):
        try: return re.compile(s)
        except re.error: return None
    def place(at):
        if not at: return None
        if at.get('near'):
            r = rx(at['near'])
            if r:
                bs = [b for b in C['b'] if (b.get('n') and r.search(b['n'])) or (b.get('en') and r.search(b['en']))]
                if bs: ins = [b for b in bs if b.get('in')]; return ('near', (ins or bs)[0]['n'])
        if at.get('area'):
            r = rx(at['area'])
            if r:
                a = next((a for a in C['a'] if a.get('n') and r.search(a['n'])), None)
                if a: return ('area', a['n'])
        if at.get('poi'):
            r = rx(at['poi'])
            if r:
                q = next((q for q in C['poi'] if q.get('n') and r.search(q['n'])), None)
                if q: return ('poi', q['n'])
        if at.get('spot') and at['spot'] in spots: return ('spot', at['spot'])
        if isinstance(at.get('c'), list): return ('c', at['c'])
        for a in at.get('any') or []:
            x = place(a)
            if x: return x
        return None
    txt = json.dumps(T, ensure_ascii=False)
    for m in re.finditer('·', txt): print(d, '가운뎃점', txt[max(0, m.start()-20):m.start()+20]); bad += 1
    ids = set()
    for t in T.get('trails', []):
        if t.get('id') in ids: print(d, '겹친 id', t.get('id')); bad += 1
        ids.add(t.get('id'))
        if not isinstance(t.get('en'), dict) or not t['en'].get('n') or not t['en'].get('intro'): print(d, t.get('id'), '길 en(n, intro) 없음'); bad += 1
        ok = 0
        for i, s in enumerate(t.get('steps', [])):
            if not s.get('en') or not s['en'].get('t') or not s['en'].get('n'): print(d, t['id'], i, '단계 en 없음'); bad += 1
            r = place(s.get('at'))
            if r: ok += 1
            else: print(d, t['id'], i, s.get('n'), '자리 못 찾음', s.get('at'))
        if ok < 3: print(d, t['id'], '찾은 장소가 셋보다 적음', ok); bad += 1
        q = t.get('quiz')
        if q:
            if not (isinstance(q.get('o'), list) and 0 <= q.get('a', -1) < len(q['o'])): print(d, t['id'], '퀴즈 정답 번호'); bad += 1
            if not (q.get('en') and q['en'].get('q') and len(q['en'].get('o', [])) == len(q['o'])): print(d, t['id'], '퀴즈 en'); bad += 1
        print(f"  {d} {t['id']}: 장소 {ok}/{len(t.get('steps', []))}")
    fo = 0
    for f in T.get('finds', []):
        if f.get('id') in ids: print(d, '겹친 id', f.get('id')); bad += 1
        ids.add(f.get('id'))
        if not f.get('en') or not f['en'].get('n') or not f['en'].get('d'): print(d, f.get('id'), '명물 en 없음'); bad += 1
        if f.get('h') and not (f.get('en') or {}).get('h'): print(d, f.get('id'), '명물 단서 h의 en 없음'); bad += 1
        if place(f.get('at')): fo += 1
        else: print(d, f.get('id'), '명물 자리 못 찾음', f.get('at'))
    print(f"  {d} 명물 {fo}/{len(T.get('finds', []))}")
    fids = {f.get('id') for f in T.get('finds', [])}; tids = {t.get('id') for t in T.get('trails', [])}
    fk = 0
    for f in T.get('folks', []):
        e = f.get('en') or {}
        if not f.get('lines') or len(e.get('lines', [])) != len(f['lines']) or not e.get('n') or (f.get('role') and not e.get('role')): print(d, f.get('id'), '이야기 사람 en(n, role, lines 같은 수) 없음'); bad += 1
        if f.get('after'):
            a = f['after'] if isinstance(f['after'], list) else [f['after']]; ea = e.get('after'); ea = ea if isinstance(ea, list) else [ea] if ea else []
            if len(ea) != len(a): print(d, f.get('id'), '뒷얘기 after의 en(같은 수) 없음'); bad += 1
            if not f.get('trail'): print(d, f.get('id'), 'after는 trail이 있어야 나옴'); bad += 1
        if f.get('trail') and f['trail'] not in tids: print(d, f.get('id'), '없는 trail', f['trail']); bad += 1
        if f.get('find') and f['find'] not in fids: print(d, f.get('id'), '없는 find', f['find']); bad += 1
        if place(f.get('at')): fk += 1
        else: print(d, f.get('id'), '이야기 사람 자리 못 찾음', f.get('at'))
    cl = T.get('clubs')
    if cl is not None:
        if not isinstance(cl, list) or len(cl) > 6: print(d, 'clubs는 6개까지 배열'); bad += 1
        else:
            for i, c in enumerate(cl):
                if c and (not c.get('n') or not (c.get('en') or {}).get('n') or (c.get('d') and not c['en'].get('d'))): print(d, 'clubs', i, 'n, en 없음'); bad += 1
            print(f"  {d} 동아리 {sum(1 for c in cl if c)}/6")
    if T.get('folks'): print(f"  {d} 이야기 사람 {fk}/{len(T['folks'])}")
    if fo < 6: print(d, '찾은 명물이 여섯보다 적음'); bad += 1
    return bad

if __name__ == '__main__':
    n = sum(check(a.rstrip('/')) for a in sys.argv[1:])
    print('문제', n); sys.exit(1 if n else 0)

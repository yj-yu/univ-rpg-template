"""학교마다 건물 자료에서 둘러보기 퀘스트를 더 만든다(이미 있는 kind, id는 건너뜀). 사용: addquests.py <저장소>... [--dry]"""
import json, re, sys, os
DRY = '--dry' in sys.argv
KIND = [  # kind, id, 한국어 틀, English 틀, 최대 목표, xp 단위
 ('lab', 'labs', '연구동 {n}곳 들여다보기', 'Peek into {n} research buildings', 4, 30),
 ('club', 'clubs', '동아리방과 체육 시설 {n}곳', '{n} club rooms and sports spots', 4, 25),
 ('dorm', 'dorms', '기숙사 {n}곳 산책', 'Stroll past {n} dorms', 4, 25),
 ('library', 'libs', '도서관 {n}곳 모두 들르기', 'Stop by all {n} libraries', 4, 40),
 ('admin', 'office', '본부와 행정 건물 {n}곳', '{n} admin buildings', 3, 30),
 ('food', 'meals', '밥 먹는 곳 {n}곳 찾기', 'Find {n} places to eat', 3, 30),
]
NAME = [  # id, 정규식, 한국어, English
 ('engr', r'공학|공대|IT|정보|전자|기계|컴퓨터', '공학 계열 건물 {n}곳', '{n} engineering buildings'),
 ('sci', r'자연과학|과학관|생명|화학|물리', '자연과학 건물 {n}곳', '{n} natural science buildings'),
 ('arts', r'예술|음악|미술|디자인|체육관', '예술, 체육 건물 {n}곳', '{n} arts and sports buildings'),
 ('hum', r'인문|사회과학|경영|경상|법', '인문, 사회 계열 건물 {n}곳', '{n} humanities and social science buildings'),
 ('edu', r'사범|교육', '사범, 교육 건물 {n}곳', '{n} education buildings'),
 ('agri', r'농업|농생명|수산|해양|산림|동물|수의', '농생명, 바다 계열 건물 {n}곳', '{n} agriculture and ocean science buildings'),
]
def run(d):
    s = open(f'{d}/school.js').read()
    m = re.search(r'"quests": (\[)', s)
    if not m: print(d, 'no quests'); return
    i = m.start(1); depth = 0
    for j in range(i, len(s)):
        if s[j] == '[': depth += 1
        elif s[j] == ']':
            depth -= 1
            if depth == 0: break
    Q = json.loads(s[i:j+1])
    c = json.load(open(f'{d}/campus.json'))
    B = [b for b in (c.get('buildings') or c.get('b')) if b.get('in') and (b.get('n') or b.get('d'))]
    have_kind = {q.get('kind') for q in Q}; ids = {q['id'] for q in Q}
    add = []
    for k, qid, ko, en, mx, xp in KIND:
        n = sum(1 for b in B if b.get('k') == k)
        if k in have_kind or qid in ids or n < 2: continue
        g = min(n, mx); add.append({'id': qid, 't': [ko.format(n=g), en.format(n=g)], 'kind': k, 'goal': g, 'xp': g * xp})
    for qid, rx, ko, en in NAME:
        if qid in ids or 'q' + qid in ids: continue
        hits = [b for b in B if re.search(rx, b.get('n') or '')]
        # 이미 있는 rx 퀘스트와 많이 겹치면 건너뜀
        if len(hits) < 3: continue
        dup = False
        for q in Q:
            if q.get('rx'):
                try: ov = sum(1 for b in hits if re.search(q['rx'], b.get('n') or ''))
                except re.error: ov = 0
                if ov >= len(hits) * 0.5: dup = True
        if dup: continue
        g = min(len(hits), 5); add.append({'id': 'q' + qid, 't': [ko.format(n=g), en.format(n=g)], 'rx': rx, 'goal': g, 'xp': g * 25})
    room = max(0, 11 - len(Q))
    add = add[:room]
    print(d, len(Q), '+', len(add), [a['t'][0] for a in add])
    if DRY or not add: return
    Q += add
    out = json.dumps(Q, ensure_ascii=False, indent=1).replace('\n', '\n ')
    s = s[:i] + out + s[j+1:]
    open(f'{d}/school.js', 'w').write(s)
for d in sys.argv[1:]:
    if d != '--dry': run(d)

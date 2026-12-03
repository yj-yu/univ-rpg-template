import os
BASE = os.environ.get("SCHOOLS_DIR", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))  # 학교 저장소들이 모인 폴더
import json, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import S, ORDER
from sites import S as SITES
UOS_FACTS = json.load(open(os.path.join(BASE, 'uos-rpg', 'content', 'facts.json')))

def cen(p): return [sum(q[0] for q in p) / len(p), sum(q[1] for q in p) / len(p)]
def nearest_on(poly, pt):
    best = None
    for i in range(len(poly) - 1):
        a, b = poly[i], poly[i + 1]; dx, dz = b[0] - a[0], b[1] - a[1]; L = dx * dx + dz * dz or 1
        t = max(0, min(1, ((pt[0] - a[0]) * dx + (pt[1] - a[1]) * dz) / L)); q = [a[0] + t * dx, a[1] + t * dz]
        d = math.hypot(q[0] - pt[0], q[1] - pt[1])
        if best is None or d < best[0]: best = (d, q)
    return best[1]
def inside(poly, x, z):
    c = False
    for i in range(len(poly)):
        a, b = poly[i], poly[i - 1]
        if (a[1] > z) != (b[1] > z) and x < (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) + a[0]: c = not c
    return c
def bat(D, x, z):
    for b in D['b']:
        p = b['p']
        if abs(b['c'][0] - x) < 120 and abs(b['c'][1] - z) < 120 and inside(p, x, z): return b
    return None

def build(k):
    C = S[k]; site = SITES[k]; d = f'{BASE}/{k}'
    D = json.load(open(f'{d}/campus.json'))
    poly = max(D['campus'], key=len); cc = cen(poly)
    if C.get('gate_from'):
        g = nearest_on(poly, C['gate_from'])
        v = [cc[0] - g[0], cc[1] - g[1]]; L = math.hypot(*v); v = [v[0] / L, v[1] / L]
        gin = C.get('gate_in', 25); gate = [g[0] + v[0] * gin, g[1] + v[1] * gin]
    else:
        gate = list(C['start_near']); v = [cc[0] - gate[0], cc[1] - gate[1]]; L = math.hypot(*v) or 1; v = [v[0] / L, v[1] / L]
    start = [gate[0] + v[0] * 8, gate[1] + v[1] * 8]
    for _ in range(40):
        if not bat(D, *start): break
        start = [start[0] + v[1] * 4, start[1] - v[0] * 4]
    gate = [round(gate[0]), round(gate[1])]; start = [round(start[0]), round(start[1])]
    yaw = round(math.atan2(v[0], v[1]), 3)
    names = {b['n'] for b in D['b'] if b['n']}
    # spots
    spots = []
    for s in C['spots']:
        s = dict(s)
        if s['id'] == 'gate': s['c'] = gate
        if 'near_xy' in s: s['c'] = list(s.pop('near_xy'))
        s.setdefault('c', [0, 0])
        if s.get('area') and not any(a.get('n') == s['area'] for a in D['a']):
            print(k, 'WARN area missing', s['area'])
        if s.get('near') and s['near'] not in names: print(k, 'WARN near missing', s['near'])
        spots.append(s)
    sid = {s['id'] for s in spots}
    # roles
    def stepsfor(lst, lines):
        out = []
        for it, (t, say) in zip(lst, lines):
            if it in sid: st = {'spot': it}
            else:
                if it not in names: print(k, 'WARN building missing', it)
                st = {'b': it}
            st['t'] = t[0]; st['say'] = say[0]; st['en'] = {'t': t[1], 'say': say[1]}
            out.append(st)
        return out
    R = C['roles']; sn = {s['id']: s for s in spots}
    def nm(it):
        if it in sn: return (sn[it]['n'], sn[it]['en']['n'])
        b = next((b for b in D['b'] if b['n'] == it), None)
        return (it, (b and b.get('en')) or it)
    def go(it, ko, en):  # 건물은 (E), 명소는 다가가기
        a, b = nm(it); e = '' if it in sid else '(E)'; e2 = '' if it in sid else ' (E)'
        return (ko.format(a) + e, en.format(b) + e2)
    f = R['fresh']; g = R['grad']; s_ = R['staff']; short = C['short']
    fresh_lines = [
        (go(f[0], '{}에서 출발하기', 'Start at the {}'), ('입학 첫 주. 오늘은 지도 앱 없이 걸어 보기로 한다.', 'First week of school. Today you try walking without a map app.')),
        (go(f[1], '{}에서 학생증 받기', 'Pick up your student ID at {}'), ('창구 앞 줄이 길다. 직원분이 하나하나 웃으며 사진을 확인해 준다.', 'The line is long. The staff check each photo with a smile.')),
        (go(f[2], '{} 열람실 구경', 'See the reading room at {}'), ('조용한 열람실. 시험 기간에는 빈자리 찾기도 퀘스트라고 선배가 말했다.', 'A quiet reading room. A senior said finding a seat at exam time is its own quest.')),
        (go(f[3], '{}에서 잠깐 쉬기', 'Take a break at the {}'), ('벤치에 앉아 받은 동아리 전단을 한 장씩 넘겨 본다.', 'On a bench you flip through the club flyers you collected.')),
        (go(f[4], '{}에서 첫 학식', 'First cafeteria meal near {}'), ('식판을 들고 자리를 찾는다. 이제 조금 이 학교 사람이 된 기분이다.', 'Tray in hand, you look for a seat. You feel a little more like you belong here.')),
    ]
    grad_lines = [
        (go(g[0], '{} 연구실 출근', 'Head to the lab at {}'), ('밤새 돌린 실험 결과가 나왔다. 그래프가 생각보다 예쁘다.', 'The overnight run finished. The graph looks better than expected.')),
        (go(g[1], '{}에서 참고문헌 찾기', 'Find references at {}'), ('찾던 논문이 서가 맨 아래 칸에 있다. 오늘 운이 좋다.', 'The paper you needed is on the bottom shelf. Lucky day.')),
        (go(g[2], '{}에서 장비 예약 확인', 'Check the equipment booking at {}'), ('예약 시간표 옆에 누군가 "오늘도 화이팅"이라고 적어 두었다.', 'Someone wrote "you got this" next to the booking sheet.')),
        (go(g[3], '{}에서 늦은 점심', 'Late lunch at {}'), ('식판을 들고 앉으니 오늘 처음으로 휴대폰을 내려놓는다.', 'Tray in hand, you put your phone down for the first time today.')),
        (go(g[4], '{}에서 머리 식히기', 'Clear your head at the {}'), ('바람을 쐬니 막혔던 문제의 실마리가 하나 떠오른다.', 'Some fresh air, and a lead on the stuck problem comes to you.')),
    ]
    staff_lines = [
        (go(s_[0], '{}에서 행사 준비 회의', 'Event prep meeting at {}'), ('좌석 배치, 안내판, 비 올 때 동선까지. 회의록이 세 장째다.', 'Seating, signs, even a rain plan. The minutes are on page three.')),
        (go(s_[1], '{} 안내판 확인', 'Check the signs at the {}'), ('방문객이 헤매지 않게 화살표 방향을 하나 고쳐 단다.', 'You fix one arrow so visitors won\'t get lost.')),
        (go(s_[2], '{} 음향과 조명 점검', 'Check sound and lights at {}'), ('마이크 테스트, 하나 둘. 무대 뒤 스태프들과 눈인사를 나눈다.', 'Mic check, one, two. You nod to the crew backstage.')),
        (go(s_[3], '{}에서 손님 맞이', 'Welcome guests at {}'), ('행사는 별일 없이 끝났다. 별일 없게 만드는 게 가장 큰 일이었다.', 'The event ended without a hitch. Making it hitch-free was the real job.')),
    ]
    L = R['local']
    roles = [
        dict(id='fresh', icon='🎒', n='새내기', d=f'입학 첫 주. {short[0]} 캠퍼스를 익힌다.', color='#1a5fb4', xp=150, en=dict(n='Freshman', d=f'Your first week. Learn the {short[1]} campus.'), steps=stepsfor(f, fresh_lines)),
        dict(id='grad', icon='🔬', n='대학원생', d='논문 마감 주간. 연구실과 도서관 사이를 오간다.', color='#5b3f8c', xp=180, en=dict(n='Grad Student', d='Thesis deadline week. Back and forth between lab and library.'), steps=stepsfor(g, grad_lines)),
        dict(id='staff', icon='🗂️', n='교직원', d='행사 날. 보이지 않는 곳에서 학교가 굴러가게 만든다.', color='#2f6f4f', xp=160, en=dict(n='University Staff', d='Event day. You keep the school running from behind the scenes.'), steps=stepsfor(s_, staff_lines)),
        dict(id=L['id'], icon=L['icon'], n=L['n'][0], d=L['d'][0], color='#c0562b', xp=150, en=dict(n=L['n'][1], d=L['d'][1]),
             steps=stepsfor([x[0] for x in L['steps']], [((x[1][0] + ('' if x[0] in sid or x[1][0].endswith('(E)') else '(E)'), x[1][1] + ('' if x[0] in sid or x[1][1].endswith('(E)') else ' (E)')), x[2]) for x in L['steps']])),
    ]
    rj = {'note': '역할별 이야기 길과 명소. 사실은 facts.json 과 같은 출처(docs/CONTENT.md), 나머지 장면은 지어낸 이야기. 실존 인물 이름 금지.', 'spots': spots, 'roles': roles}
    json.dump(rj, open(f'{d}/content/roles.json', 'w'), ensure_ascii=False, indent=1)
    fj = {'note': '공개 자료로 확인한 사실만. 실존 인물 이름 금지. 출처는 docs/CONTENT.md 에 적는다. 각 항목에 en 을 같이 둔다.',
          'facts': [{'t': a, 'en': b} for a, b in C['facts']], 'kind': UOS_FACTS['kind']}
    json.dump(fj, open(f'{d}/content/facts.json', 'w'), ensure_ascii=False, indent=1)
    # quests: 이름이 실제로 맞는지 확인
    inn = [b for b in D['b'] if b['in'] and b['n']]
    for q in C['quests']:
        cnt = sum(1 for b in inn if b['k'] == q['kind']) if q.get('kind') else sum(1 for b in inn if re.search(q['rx'], b['n']))
        if cnt < q['goal']: print(k, 'WARN quest short', q['id'], cnt, '<', q['goal'])
    test_b = next((it for it in f if it not in sid), None)
    school = dict(id=k, short=C['short'], full=C['full'], campus=C['campus'], start=start, yaw=yaw, titles=C['titles'], quests=C['quests'], testBuilding=test_b)
    js = ('/* school.js: 이 저장소의 학교 설정. 엔진 파일(world, player, rpg, ui, roles, main, i18n)은 모든 지거국 *-rpg 저장소가 같고,\n'
          '   학교마다 다른 것은 이 파일, content/*.json, tools/site.json, campus.json 뿐이다.\n'
          '   start: 정문 안쪽 시작 자리(site.json origin 기준 미터, x 동쪽 z 남쪽), yaw: 바라보는 쪽.\n'
          '   quests: {id, t:[한국어, English], rx(건물 이름 정규식) 또는 kind, goal, xp} */\n'
          'window.SCHOOL = ' + json.dumps(school, ensure_ascii=False, indent=1) + ';\n'
          f'document.documentElement.style.setProperty("--c1", "{C["colors"][0]}");\n'
          f'document.documentElement.style.setProperty("--c2", "{C["colors"][1]}");\n')
    open(f'{d}/school.js', 'w').write(js)
    # index.html
    h = open(f'{d}/index.html').read()
    h = h.replace('<title>시립대 RPG</title>', f'<title>{C["short"][0]} RPG</title>')
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{C["full"][0]} {C["campus"][0]}를 걸어 다니는 3D 캠퍼스 RPG (비공식 팬 프로젝트)">', h)
    h = h.replace('<div class="lt">시립대 RPG</div>', f'<div class="lt">{C["short"][0]} RPG</div>')
    if 'school.js' not in h: h = h.replace('<script src="config.js"></script>', '<script src="config.js"></script>\n<script src="school.js"></script>')
    assert 'school.js' in h and '시립대' not in h, k
    open(f'{d}/index.html', 'w').write(h)
    return dict(start=start, gate=gate, yaw=yaw, inb=sum(b['in'] for b in D['b']), nb=len(D['b']), named=len(inn))

if __name__ == '__main__':
    for k in (sys.argv[1:] or ORDER): print(k, build(k))

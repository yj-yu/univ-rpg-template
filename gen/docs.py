import os
BASE = os.environ.get("SCHOOLS_DIR", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))  # 학교 저장소들이 모인 폴더
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import S, ORDER
from sites import S as SITES
B = BASE
REPO = {k: f'{k}-rpg' for k in ORDER}
SIBS = '관악 RPG(yj-yu/gwanak-rpg), KAIST RPG(yj-yu/kaist-rpg), 시립대 RPG(yj-yu/UOS-rpg)'
ALL = ', '.join(REPO[k] for k in ORDER)
WIKI = {'pnu': '부산대학교', 'kyungpook': '경북대학교', 'chonnam': '전남대학교', 'jbnu': '전북대학교', 'chungnam': '충남대학교', 'kangwon': '강원대학교', 'gnu': '경상국립대학교', 'cbnu': '충북대학교', 'jejunu': '제주대학교'}
for k in ORDER:
    C = S[k]; d = f'{B}/{k}'; site = json.load(open(f'{d}/tools/site.json')); sch = open(f'{d}/school.js').read()
    J = json.load(open(f'{d}/campus.json')); rj = json.load(open(f'{d}/content/roles.json'))
    nb = len(J['b']); inb = sum(b['in'] for b in J['b'])
    sh, full, camp = C['short'], C['full'], C['campus']
    url = f'https://yj-yu.github.io/{REPO[k]}/'
    roles_ko = ', '.join(r['n'] for r in rj['roles']); roles_en = ', '.join(r['en']['n'].lower() for r in rj['roles'])
    spots_ko = ', '.join(s['n'] for s in rj['spots'])
    open(f'{d}/README.md', 'w').write(f'''# {sh[0]} RPG

{full[0]} {camp[0]}를 걸어 다니는 3D 캠퍼스 RPG입니다. {roles_ko} 가운데 하나를 골라 캠퍼스를 돌고, 건물과 명소를 찾아 경험치를 모으며 칭호를 올려 보세요.

An open-world 3D RPG on the {full[1]} {camp[1]}. Pick a role ({roles_en}), walk its route, discover buildings and landmarks, and level up. (English: add `?lang=en`)

- 플레이: {url}
- 조작: WASD 또는 화살표로 걷기, Shift 달리기, 마우스 끌기로 시점, 건물 가까이에서 E. 휴대폰은 왼쪽 막대와 화면 끌기.
- ⇄ 단추로 역할을 바꿀 수 있습니다. 미니맵의 노란 별이 다음 목적지입니다.
- 길에 다니는 차에 가까이 가서 E로 타세요(사람이 몰던 차면 끌어내고 탑니다). W/S 가속과 후진, A/D 핸들, Space 브레이크. F는 주먹. 사람을 때리거나 차를 빼앗으면 수배 별이 붙고 순찰차가 쫓아옵니다.
- 세단, 택시, 스포츠카, 오토바이, 경찰차까지 차가 여러 가지예요. 셔틀 정류장에서 E를 누르면 교내 셔틀 운전 알바도 할 수 있어요.
- 오른쪽 위 **멀티**를 누르고 친구와 같은 방 코드를 넣으면 같은 캠퍼스에서 함께 놀 수 있어요(방마다 16명).
- 그래픽이 무거우면 주소 끝에 `?gfx=low`.

비공식 팬 프로젝트입니다. {full[0]}와 관련이 없습니다.
Unofficial fan project, not affiliated with {full[1]}.

지도: © OpenStreetMap contributors (ODbL 1.0). 고도: Mapzen Terrain Tiles on AWS.
''')
    cl = open(f'{d}/CLAUDE.md').read()
    cl = cl.replace('# 시립대 RPG 작업 규칙', f'# {sh[0]} RPG 작업 규칙')
    cl = re.sub(r'관악 RPG\(yj-yu/gwanak-rpg\), KAIST RPG\(yj-yu/kaist-rpg\)와 같은 방법으로 만드는 서울시립대학교 전농동 캠퍼스 3D RPG\. 먼저 `HANDOFF.md`를 읽는다\.',
        f'{SIBS}와 같은 방법으로 만드는 {full[0]} {camp[0]} 3D RPG. 지방거점국립대 9곳({ALL})이 같은 엔진을 쓴다. 먼저 `HANDOFF.md`를 읽는다.', cl)
    if '- 엔진 파일(' not in cl: cl = cl.replace('## 구조\n', '## 구조\n- 엔진 파일(`world.js`, `player.js`, `rpg.js`, `ui.js`, `roles.js`, `main.js`, `i18n.js`, `ui.css`, `tests/`)은 지거국 9개 저장소가 똑같다. 학교마다 다른 것은 `school.js`, `content/*.json`, `tools/site.json`, `campus.json`, 문서뿐이다. 엔진을 고치면 학교 이름을 넣지 말고 `window.SCHOOL`에서 읽게 하고, 다른 저장소에도 같은 변경을 옮긴다.\n')
    assert '전농' not in cl, k
    open(f'{d}/CLAUDE.md', 'w').write(cl)
    q = '\n'.join(f'  - {x["t"][0]}' for x in C['quests'])
    open(f'{d}/HANDOFF.md', 'w').write(f'''# HANDOFF: {sh[0]} RPG

{full[0]} {camp[0]} 3D 오픈월드 RPG. {SIBS}와 같은 방법(OSM + 고도 타일 → campus.json → three.js)으로 2026-12-03에 시작했다. 지방거점국립대 9곳을 한꺼번에 만들면서 시립대 RPG 첫 뼈대를 학교 설정만 갈아 끼우는 공용 엔진으로 바꿨다. 지금은 뼈대와 초기 콘텐츠 단계.

## 지금 상태
- 공개 주소: {url} (main push → `.github/workflows/pages.yml` 배포. 저장소 Settings → Pages → Source가 GitHub Actions여야 한다)
- three.js r160 UMD(`three.min.js`), 빌드 도구 없음, 모듈은 `<script>`로 붙는 순수 JS. 전역 이름은 KAIST, 시립대 판과 같은 `window.KRPG`(그래픽 고리 호환).
- 지도: 건물 {nb}채(캠퍼스 안 {inb}), 지형 고도 161x161, 바닥 그림(OSM 면, 길), 나무.
- 게임: 걷기/달리기/충돌, 3인칭 카메라, 휴대폰 막대, 건물 카드(E), 경험치와 레벨, 칭호 9단계, 탐험 퀘스트, 학교 이야기 {len(C["facts"])}개, 역할 4개({roles_ko})와 역할별 이야기 길, 명소({spots_ko}), 미니맵 목적지 별, GTA식 놀이(차 타기와 운전, 교통, 행인, 주먹, 수배 별, 순찰차), 영어판(`?lang=en`), 품질 단계(`?gfx=low|mid|high`).
- 학교 퀘스트:
{q}

## 공용 엔진
지거국 9개 저장소({ALL})는 엔진 파일이 똑같다.

| 파일 | 학교마다? | 내용 |
| --- | --- | --- |
| `school.js` | 다름 | `window.SCHOOL`: id(저장 키 앞머리), 짧은 이름, 시작 자리, 칭호, 학교 퀘스트(이름 정규식), 색 |
| `content/roles.json` | 다름 | 명소(spots)와 역할 4개의 이야기 길(ko + en). 명소는 `area`(OSM 면 이름), `near`(건물 이름), `peak`(고도 최고점 네모), 아니면 `c` 좌표 |
| `content/facts.json` | 다름 | 학교 이야기(출처 docs/CONTENT.md)와 건물 종류별 짧은 장면 |
| `tools/site.json` | 다름 | 원점 {site["origin"]}, 범위 {site["bbox"]}, 캠퍼스 경계 OSM {"relation " + str(site["campus_relation"]) if site["campus_relation"] else "way " + str(site["campus_way"])}, 건물 종류 정규식 `kinds`, 이름별 손질 `overrides` |
| `campus.json` | 다름 | `python3 tools/fetch_osm.py && python3 tools/build_campus.py` 생성물. 손으로 고치지 않는다 |
| `index.html` | 제목만 다름 | 스크립트 순서: three, config, school, i18n, world, school-routes, player, combat, fleet-*, campus-olev-model, vehicles, wanted, shuttle-job, rpg, ui, roles, main |
| `world.js`, `rpg.js`, `ui.js`, `roles.js`, `main.js`, `i18n.js`, `ui.css`, `tests/` | 같음 | 엔진. 학교 이름을 넣지 않는다. 프레임 고리는 KAIST와 같이 `(dt, end, wallDt)`로 부른다 |
| `player.js`, `combat.js`, `vehicles.js`, `wanted.js`, `shuttle-job.js`, `campus-olev-model.js` | 같음 | KAIST RPG(yj-yu/kaist-rpg)의 GTA식 놀이를 그대로 가져왔다: 캐릭터, 걷기, 주먹(F), 행인, 차 타기와 끌어내기(E), 운전, 차 30여 종(세단, 택시, 스포츠카, 오토바이, 로버 등), 순찰차와 수배 별, 교내 셔틀과 셔틀 운전 알바. 고친 곳은 시작 자리(SCHOOL.start), 저장 키(SCHOOL.id), 노선(K.schoolRoutes), 셔틀 글씨(학교 이름)뿐. KAIST 쪽이 바뀌면 그대로 다시 복사하고 이 몇 곳만 다시 고친다 |
| `school-routes.js` | 같음 | KAIST 코드가 기대하는 것을 학교 지도로 만들어 준다: `K.roadAt`(길 종류), `K.walkHeightAt`, 물 함수(없음), `K.ROUTE_TYPES`, `K.schoolRoutes`(campus.json 차길 그래프에서 찾은 고리 8개, 가장 긴 것이 셔틀), `K.createShuttleRoute`(정류장 8곳, 가까운 건물 이름), 도움말 줄 |
| `fleet-*.js`, `content/vehicles/distance.json` | 같음 | 차 모양과 먼 거리 실루엣. KAIST에서 그대로 |
| `loading.js`, `campus-clock.js`, `campus-events.js`, `gwanak-panels.js`, `gwanak-ui-adapter.js`, `gwanak-*.css` | 같음 | KAIST RPG의 화면을 그대로: 로딩 화면(학교 공통 농담과 꿀팁), 게임 시계(10초에 1분, 아침 저녁 하늘과 빛), 시간대별 캠퍼스 이벤트(식당, 실험실, 도서관), 아래 행동 줄, 학생 수첩 메뉴(캐릭터, 퀘스트, 캠퍼스, 함께하기, 설정), 큰 캠퍼스 지도와 건물 찾기, 목표 패널, 끌어 옮기는 패널(F2). 저장 키는 `SCHOOL.id` 앞머리 |
| `net.js`, `campus-session.js`, `multiplayer-menu.js`, `server/` | 같음 | KAIST 멀티플레이를 그대로: 방 코드로 입장(16명), 서로의 캐릭터와 이름표, 방장이 행인과 교통을 돌리고, 차는 탄 사람이 몬다(한 차에 한 운전자), 플레이어끼리 주먹과 체력. 서버는 여러 학교가 함께 쓰는 `univ-world`(Cloudflare Durable Object, 방 하나가 객체 하나) 하나이고 방 코드 앞에 `SCHOOL.id`가 붙어 학교끼리 섞이지 않는다. 주소는 `config.js`의 `UNIV_SERVER`(Actions 변수 `UNIV_SERVER`로 바꿀 수 있음). 서버 원본은 yj-yu/univ-rpg-template의 `server/`, 여기 `server/`는 같은 사본으로 `npm start --prefix server`로 내 컴퓨터에서 같이 놀 때 쓴다. 시험: `node tests/mptest.js` |

## 지도 메모
- OSM 층수 정보가 거의 없어 대부분 기본값 4층. 확실한 것만 `site.json`의 `overrides`에 넣고 `python3 tools/build_campus.py`.
- 시작 자리는 OSM 정문 버스정류장에서 가장 가까운 캠퍼스 경계 안쪽으로 잡았다(정문 정보가 없는 학교는 대표 장소 앞).

## 다음 할 일
1. 그래픽: 대표 건물 전용 모델, 정문, 연못 물, 하늘과 해 위치
2. 식당 메뉴, 셔틀, 수업 시간표(공개 자료만)
3. 멀티 서버 univ-world를 Cloudflare에 올리기(템플릿 server/ README). 관악 RPG의 NPC, PWA, 첫 화면 용량 검사 옮기기
4. 역할별 두 번째 이야기(시험 기간, 축제, 졸업식), 학교 이야기 더 모으기
''')
    g = open(f'{d}/docs/GRAPHICS.md').read()
    lo, la = site['origin']
    g = g.replace('origin(127.0588E, 37.5838N)', f'origin({lo}E, {la}N)').replace('(lon - 127.0588)', f'(lon - {lo})').replace('cos(37.5838°)', f'cos({la}°)').replace('(lat - 37.5838)', f'(lat - {la})').replace('b.n === "경농관"', 'b.n === "중앙도서관"')
    assert '127.0588' not in g and '경농관' not in g
    open(f'{d}/docs/GRAPHICS.md', 'w').write(g)
    open(f'{d}/docs/CONTENT.md', 'w').write(f'''# 콘텐츠 출처

`content/facts.json`의 학교 이야기와 `content/roles.json`의 사실 부분은 아래 공개 자료로 확인했다. 역할별 장면(연구실, 행사, 첫 학식 등)은 지어낸 이야기다. 실존 인물 이름은 쓰지 않는다.

| 내용 | 출처 |
| --- | --- |
| 설립 연도, 연혁, 상징, 캠퍼스 구성 | 한국어 위키백과 「{WIKI[k]}」 https://ko.wikipedia.org/wiki/{WIKI[k]} (2026-12-03 확인) |
| 건물, 연못, 공원, 운동장, 정문 정류장 이름과 위치 | OpenStreetMap(지도 이름) |

학교 공식 연혁 페이지로 한 번 더 대조하면 좋다. 틀린 것을 찾으면 facts.json과 이 표를 같이 고친다.
''')
    print(k, 'docs ok')

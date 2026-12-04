# 대학 캠퍼스 RPG 템플릿 (univ-rpg-template)

실제 캠퍼스 지도(OpenStreetMap)와 지형 고도로 학교를 세우고, 그 위를 걸어 다니며 건물을 찾고 퀘스트를 깨는 3D 캠퍼스 RPG 템플릿입니다. 차 타기, 운전, 주먹, 수배, 순찰차, 교내 셔틀 운전 알바 같은 GTA식 놀이는 KAIST RPG(yj-yu/kaist-rpg)에서 그대로 가져왔습니다. 빌드 도구 없이 three.js와 순수 JS `<script>`만 씁니다.

이 저장소에 들어 있는 학교는 예시로 넣은 경북대 대구캠퍼스입니다. 같은 엔진을 쓰는 학교: 경북대, 부산대, 전남대, 전북대, 충남대, 강원대, 경상국립대, 충북대, 제주대(yj-yu/*-rpg).

## 도시와 마을 만들기 / Build a city or neighborhood

에타버스는 대학뿐 아니라 실제 마을과 도시를 같은 엔진으로 연결하는 오픈월드 프로젝트입니다. 새 세계를 만들거나 기존 세계를 이식할 때 [도시 제작 스킬](skills/add-city-rpg/SKILL.md), [실제 공간 재현 스킬](skills/real-world-reconstruction/SKILL.md), [에이전트 지침](AGENTS.md)을 먼저 읽으세요.

- [용암동 설정 예제](examples/city-world.json): 실제 공개 지역 좌표와 기능 정책을 담은 확장 규격입니다.
- `python3 tools/validate_world.py examples/city-world.json`으로 설정을 검사할 수 있습니다.
- 도시 기능 플래그와 school.js 호환 어댑터의 연결은 개발 중입니다. 설정 파일만으로 도시가 자동 생성되는 것은 아닙니다.
- 공용 엔진 개선은 템플릿에 기여하고, 지역별 지도와 콘텐츠는 각 세계에 유지합니다. [통합 허브](https://yj-yu.github.io/univ-rpg/)와 기존 여권 및 여행 규격을 사용합니다.
- 새로운 세계를 배포하기 전에 자료 이용 조건, 실제 플레이, 모바일 성능과 지역별 안전 정책을 확인합니다.

Cities and neighborhoods share the campus engine. The example manifest and validation tool are available now; runtime feature gating and automated city generation are not yet implemented. Read the linked agent skills before contributing.

## 새 학교 더하기

1. GitHub에서 **Use this template**으로 `<학교>-rpg` 저장소를 만든다(Public).
2. Settings → Pages → Source를 **GitHub Actions**로 둔다. 이후 `main`에 push하면 `.github/workflows/pages.yml`이 배포한다.
3. 학교마다 다른 파일은 다섯 개뿐이다. 나머지 엔진 파일은 손대지 않는다.

| 파일 | 할 일 |
| --- | --- |
| `tools/site.json` | 캠퍼스 원점(경도, 위도), 범위(bbox), 캠퍼스 경계 OSM way 또는 relation 번호 |
| `campus.json` | `python3 tools/fetch_osm.py && python3 tools/build_campus.py`로 다시 만든다. 손으로 고치지 않는다 |
| `school.js` | `window.SCHOOL`: id(저장 키), 짧은 이름 [한, 영], 정식 이름, 캠퍼스 이름, 시작 자리, 바라보는 방향, 칭호, 학교 퀘스트, 색 |
| `content/roles.json` | 명소와 역할 4개의 이야기(한국어와 영어) |
| `content/facts.json` | 학교 이야기(공개 자료로 확인한 것만, 출처는 docs/CONTENT.md)와 건물 종류별 장면 |
| `content/lore.json` | 걷는 사람 대사, 건물 근처 대사, 달마다 바뀌는 학교 행사(한국어와 영어) |

4. `index.html`의 `<title>`, 설명, 로딩 글씨를 학교 이름으로 바꾼다.
   그다음 `python3 gen/og.py <학교 폴더>`(링크 그림, 탭 아이콘), `python3 gen/pwa.py <학교 폴더>`(홈 화면 앱 아이콘과 manifest), `python3 gen/sync.py <학교 폴더>`(index.html에 link를 넣는다).
5. 확인: `node tests/run.js tests/boot.js /tmp/out`(데스크톱과 휴대폰 부팅), `node tests/run.js tests/gtatest.js /tmp/out`(차가 생기고, 타고, 달리는지), `node tests/run.js tests/mobiletest.js /tmp/out`(휴대폰 세로, 가로 배치).

차 노선과 셔틀 정류장은 `school-routes.js`가 `campus.json`의 차길에서 고리를 찾아 자동으로 만든다. 학교마다 따로 그릴 필요가 없다.

## KAIST에서 가져온 화면

로딩 화면, 게임 시계(아침 저녁 하늘과 빛, 속도 조절), 시간대별 캠퍼스 이벤트, 아래 행동 줄, 학생 수첩 메뉴(캐릭터, 퀘스트, 캠퍼스, 함께하기, 설정), 큰 캠퍼스 지도와 건물 찾기, 목표 패널, 끌어 옮기는 패널(F2)이 들어 있다(`loading.js`, `campus-clock.js`, `campus-events.js`, `gwanak-panels.js`, `gwanak-ui-adapter.js`, `gwanak-*.css`). 학교 이름과 저장 키는 `school.js`에서 읽는다.

## 멀티플레이

시작할 때 **👥 함께하기**를 누르면 그 캠퍼스 광장 방에 바로 들어간다(`campus-play.js`, 세션마다 한 번 묻고 고른 것을 기억). 아래 **🌐 함께** 단추에는 지금 방과 사람 수가 보이고, 누르면 "광장에 들어가기", "친구끼리 방 만들기"(새 방, 초대 링크 복사), 접어 둔 "방 코드로 들어가기"가 있다. 시험 `node tests/playtest.js`.

🙌 창의 **📝 쪽지**(N)로 서 있는 자리에 한 줄 쪽지를 붙이면 그 캠퍼스에 오는 사람들이 24시간 동안 읽고 ❤️나 💬 한 줄 답글을 달 수 있다(하루 3장). **🏃 술래잡기**는 같은 방 사람들과 90초 동안, 술래가 가까이 가기만 하면 잡힌다. 술래가 10m 안에 오면 심장 소리가 들리고, 끝나면 누가 몇 초 술래였는지 나온다. **🚩 깃발 경주**는 근처 건물 앞에 깃발을 꽂고 방 사람들과 2분 안에 먼저 닿기를 겨룬다. 화살표가 깃발 쪽을 가리키고, 건물마다 내 최고 기록이 남는다. **🎈 풍선 모으기**는 근처에 뜬 풍선 6개를 방 사람들과 3분 안에 같이 터뜨리는 협동 놀이(혼자도 된다). 다 터뜨리면 남은 시간 안에 풍선이 더 많은 다음 단계가 떠서 3단계까지 간다. 쪽지, 술래, 깃발, 풍선은 미니맵에도 보인다. **💎 보물 숨기기**는 선 자리에 보물을 숨기면 방 사람들이 2분 동안 뜨겁고 차가운 느낌만으로 찾는 놀이(숨긴 사람은 누가 얼마나 가까이 왔는지 보며 조마조마하게 기다린다). **🔔 OX 골든벨**은 내가 학교 상식 다섯 문제를 내면 방 사람들이 문제마다 15초 안에 내 왼쪽 O 동그라미나 오른쪽 X 동그라미로 뛰어가 답하고, 틀리면 탈락해서 끝까지 남은 사람을 가리는 놀이(남은 사람이 모두 틀리면 그 문제는 다 같이 부활). **🔤 끝말잇기**는 방 사람 누구나 차례 없이 끝 글자로 이어 말하고(두음법칙도 된다), 20초 동안 아무도 못 이으면 다 같이 몇 개 이었는지 남는다. **🗳 어디로 갈까**는 근처 건물 세 곳을 두고 방 사람들과 20초 동안 투표해서, 뽑힌 곳에 📍가 찍히면 그리로 모이는 놀이(다 모이면 축하가 뜬다). 방 놀이가 끝나면 **🔁 한 판 더** 단추로 바로 다음 판을 열 수 있다. 같은 방 사람과 **👣 나란히 200m를 걸으면** 같이 걷기 보너스도 있고, 500m와 1km까지 이어 걸으면 함께 지나온 건물이 남는다. 가까이 있는 사람들과 5초 안에 같은 감정표현을 하면 **합동**이 된다. 합동이 되면 다음 감정표현이 나오고, 7초 안에 다 같이 따라 하면 5연속까지 이어진다. 같은 방 사람은 🙌 창 사람 줄의 **👫**로 코드 없이 바로 친구 신청을 할 수 있고, **✊**로 가위바위보도 걸 수 있다(같은 사람과는 3판 2선승). 20m 안에 있으면 **⚾**로 공을 던져 캐치볼을 하고(공이 오면 🧤 잡기나 C), 몇 번 이어지는지 함께 센다(셋 이상이면 모두 한 번씩 잡을 때마다 한 바퀴). 방에 있을 때 👫 친구 줄의 **📨 부르기**를 누르면 접속 중인 친구에게 "내 방으로 와요" 카드가 뜨고, 친구는 한 번에 들어온다.

KAIST RPG의 멀티플레이를 그대로 옮겼다(`net.js`, `campus-session.js`, `multiplayer-menu.js`). 방 코드를 넣으면 같은 방 사람(16명까지)이 서로 보이고, 차를 나눠 타고(한 차에 한 운전자), 주먹으로 겨룬다. 방장 브라우저가 행인과 교통을 돌린다.

서버는 모든 학교가 함께 쓰는 하나다: `server/`(Cloudflare Worker `univ-world`, 방 하나가 Durable Object 하나). 게임은 방 코드 앞에 `SCHOOL.id`를 붙여 보내므로 학교끼리 섞이지 않는다. 올리는 법은 [server/README.md](server/README.md). 주소는 `config.js`의 `UNIV_SERVER`. 확인: `node tests/mptest.js`(로컬 서버를 띄워 두 브라우저가 서로 보이는지).

## 여러 학교를 한꺼번에 (gen/)

`gen/`에는 9개 학교를 한 번에 만들 때 쓴 스크립트가 있다. 학교 저장소들을 한 폴더에 나란히 두고(`SCHOOLS_DIR`, 기본은 이 저장소의 상위 폴더) 쓴다.

- `sites.py`: 학교별 캠퍼스 경계 OSM 번호와 범위
- `mk.py`: 템플릿을 복사하고 `tools/site.json`을 쓴다
- `content.py`: 학교별 이야기, 명소, 역할, 퀘스트, 칭호, 색
- `assemble.py`: 정문 자리와 시작 방향을 계산하고 `school.js`, `roles.json`, `facts.json`, 제목을 쓴다
- `docs.py`: 각 학교의 README, CLAUDE.md, HANDOFF, docs를 쓴다
- `add_multi.py`: KAIST 엔진을 따로 옮긴 학교 저장소(국립대 20곳 등)에 멀티플레이만 넣는다. `python3 gen/add_multi.py . ../ut-rpg ...`
- `sync.py`: 학교 저장소를 이 템플릿의 공용 엔진과 똑같이 맞춘다(엔진 파일 복사, index.html 다시 짜기, 옛 gta 연결부를 데이터로 옮기기). 엔진을 고친 뒤 `python3 gen/sync.py ../kyungpook-rpg ../pnu-rpg ...`. 학교에 남는 것은 school.js, content/, campus.json, campus-traffic.js(선택), tools/site.json, 문서, 학교 전용 모듈뿐이다.

## 지켜야 할 것
- 공개 자료만 쓴다. 로그인해야 보이는 게시판은 긁지 않는다. 실존 인물 이름, 교수 실명은 넣지 않는다.
- 거리뷰나 지도 서비스 3D 화면을 텍스처로 쓰지 않는다.
- 새 화면 문구는 영어도 같이(`I18N.L("한국어","English")`, 데이터는 `en`).
- 웃음은 상황과 제도를 향하고, 사람을 깎아내리지 않는다.
- 휴대폰 30fps 이상. 큰 모델과 텍스처는 가까이 갈 때 받는다.

지도: © OpenStreetMap contributors (ODbL). 비공식 팬 프로젝트입니다.

## 생활 기능

소리(파일 없이 Web Audio, 🔊로 끄기), 식당 카드의 학식 버프(체력 회복, 잠깐 빨리 걷기, 하루 세 끼), 캠퍼스 고양이와 비둘기(고양이 옆에서 E로 쓰다듬기), 날마다 바뀌는 오늘의 도전 3개(🎯), 사진 모드(P, 사진첩 Shift+P), 밤에 켜지는 큰길 가로등, 지나가는 사람과 대화하고 심부름 받기, 돌발 사건(잃어버린 지갑, 버스킹, 소나기)이 들어 있다(`campus-talk.js`, `campus-encounters.js`, `campus-audio.js`, `campus-food.js`, `campus-critters.js`, `campus-daily.js`, `campus-photo.js`, `campus-lamps.js`). 모두 `school.js`와 `campus.json`만 읽으므로 학교마다 고칠 것이 없다. 이미 만든 저장소에는 `python3 gen/add_features.py <저장소 폴더>`로 붙이고 `python3 gen/docs_features.py <저장소 폴더>`로 문서 줄을 더한다.

새 학교를 한 번에 만드는 절차는 `skills/add-campus-rpg/SKILL.md`에 있다.

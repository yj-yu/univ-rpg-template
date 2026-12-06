# HANDOFF 지난 절

지난 기록 보관(2026-12-06 정리). 다음 작업에 필요한 것만 본문 문서에 남겼다.

## 상징물과 로딩 화면
- `mascot.js`: `SCHOOL.mascot`(kind, name, about, 색, cast)을 읽어 상징물을 낮은 폴리곤 도형으로 만들어 캠퍼스에 풀어 놓는다(캐릭터마다 InstancedMesh 하나). 다가가면 인사하고 처음 만날 때 경험치, 모두 만나면 보너스.
- `loading.js`: 학교 색(`SCHOOL.colors`), 이름, 상징물 3D 미리 보기, `content/facts.json` 상식과 꿀팁. API `window.KaistLoading`. 2026-12-06부터 `finish(enter, begin)`은 세계를 로딩 화면 뒤에서 먼저 돌리고(begin), 같은 출처 fetch와 THREE 기본 LoadingManager가 다 끝나고 `K.fxlazy`, `K.funlazy`, `K.avatar` 준비가 끝나 0.8초 조용하면 연다. 6초가 넘으면 '바로 시작' 단추, 데스크톱 30초, 휴대폰 40초면 그냥 연다. 기다리는 동안 키 입력은 게임에 가지 않는다.
- 학교별 값은 `school.js` 끝의 `school-mascot` 블록. kind 목록은 mascot.js 머리말. 공식 마스코트가 없는 학교는 이름에 "(게임 창작)"을 붙인다.

## 휴대폰 성능과 살아 있는 사람(2026-12-03)
- `campus-perf.js`: 휴대폰이나 `?gfx=low`면 도는 차를 220m 안에서만 그린다(`K.trafficRange`, vehicles.js `displayTraffic`가 읽음). 차와 사람 수는 줄이지 않는다. 멀티플레이(campus-session.js)가 번호로 맞추므로 모든 기기에서 같아야 한다. 걷는 사람은 InstancedMesh라 그리기 호출이 거의 늘지 않는다. 노는 동안 3초마다 rAF로 fps를 재서 목표(휴대폰 30, 그 밖 45)보다 낮으면 해상도, 그림자, 차 범위 순으로 한 단계씩 내리고 넉넉하면 되돌린다. `?perf=off` 끄기, `?perf=full` 휴대폰도 처음 범위 그대로, 자동 테스트에서는 런타임 조절을 쉰다(`?perf=auto`로 강제). `K.perf.calls()`로 그리기 호출 수.
- `campus-avatarbake.js`(2026-12-05): 부품식 캐릭터는 재질마다 따로 그려 한 사람이 22~38번 그렸다. 내 캐릭터, 보행자, 다른 사람을 다 입힌 뒤 무늬 없는 단색 재질을 꼭짓점 색 하나로 합친 SkinnedMesh 하나로 굽는다(뼈는 원래 것, (뼈, bone inverse) 쌍마다 한 칸). 원래 부품은 `layers.set(30)`으로만 감추고 `visible`은 건드리지 않는다. campus-avatar.js가 0.4초마다 `K.avatarBake.check(inst)`를 부르고 부품, 재질, 껍질 서명이 바뀌면 다시 굽는다. `release`가 `unbake`. 경북대 휴대폰 첫 화면 120 → 78번(먼 사람 InstancedMesh 바꿈 뒤). `?bake=off`로 끈다. 검사 `tests/avatarbaketest.js`.
- 영어 화면 검사 `tests/entest.js`(2026-12-05): `?lang=en`으로 첫 화면, 놀거리 창 전부, 메뉴 창을 열고 보이는 한글을 찾는다. 언어 단추만 예외.
- `campus-mind.js`: 관악 RPG `npc-mind.js`를 학교 공용으로 줄여 옮긴 것. 걷는 사람(번호와 SCHOOL.id로 이름, 말투, 취미, 고민 고정)이 호감 4단계, 기분, 기억, 대화 기록을 갖는다. 날마다 학교 건물 이름으로 소문 3개(+레벨 5 이상이면 플레이어 소문). 카드 단추: 요즘 어때요, 들은 소문, 직접 말하기, ⚙️ AI 대화 설정. campus-talk.js의 `K.emit("talk", {offer, person})`에 붙는다(부탁 카드는 그대로).
- Claude 대화는 선택: 플레이어가 자기 API 키를 넣는다(localStorage `campus.claudeKey`, 같은 github.io라 다른 학교 판과 공유, 관악판 `gwanak.claudeKey`도 읽음). SDK `vendor/anthropic-sdk.js`(관악판과 같은 번들)는 키가 있을 때 처음 말할 때만 받는다. 기본 모델 claude-opus-5-5, effort low, JSON 스키마 출력, Opus는 `fallbacks:"default"`. 키가 없거나 실패하면 미리 쓴 대답. 저장소 어디에도 키를 넣지 않는다.
- 테스트 `tests/mindtest.js`.

## 캠퍼스 랜드마크
- `campus-landmarks.js` + `SCHOOL.landmarks`: 정문, 시계탑, 석탑, 조형물 등 대표 랜드마크를 실제 OSM 자리에. 자세한 것은 `docs/LANDMARKS.md`.

## 엔진 하나로 합치기(2026-12-03)
- 그동안 엔진이 두 갈래였다: 지거국 9곳과 템플릿(school-routes.js, 관악식 메뉴) / 국립대, 과기원 20곳과 시립대(학교마다 <id>-gta.js, KAIST식 HP와 수배 화면). 이제 31곳 모두 이 템플릿 엔진 하나를 쓴다.
- 합친 것: KAIST 판 ui.js(HP, 차 내구도, 수배 별, 셔틀 노선도, 조작법 표), 관악식 메뉴와 패널, KAIST 프레임 박자(dt, end, wallDt), 카메라가 건물 벽을 뚫지 않게 당기기, 건물 수가 적은 캠퍼스의 발견 퀘스트 목표 줄이기.
- 학교마다 다른 셔틀, 차길은 데이터다. `campus-traffic.js`(window.CampusTraffic, 손으로 고른 차도 고리, 선택)와 `school.js`의 `SCHOOL.shuttle = { loop, stops, name }`. 둘 다 없으면 school-routes.js가 campus.json 차길 그래프에서 캠퍼스 건물에 가까운 고리를 골라 셔틀 노선과 정류장을 만든다(캠퍼스 밖 상가, 교회 이름은 정류장이 되지 않는다).
- campus.json에 바다 격자(`sea`, "0/1" 글자열)가 있으면 school-routes.js가 K.waterAt을 만든다(해양대). 실습선처럼 학교에만 있는 장면은 `<id>-sea.js` 같은 학교 파일로 둔다.
- 동기화: `python3 gen/sync.py ../*-rpg` (gwanak, kaist 제외). 학교 전용 스크립트(kmou-sea.js, mmu-sea.js, 시립대 food.js, npc.js, landmarks.js)는 index.html에 그대로 남긴다.
- 템플릿 저장소 자체는 Pages로 배포하지 않는다(pages.yml이 템플릿에서는 건너뛴다).

## 지도 도구 하나로(2026-12-03)
- `tools/build_campus.py`, `tools/apply_names.py`, `tools/fetch_osm.py`도 엔진처럼 sync.py로 옮긴다. 학교마다 달랐던 규칙은 `tools/site.json` 키로 켠다.
  - `ref_rx`, `ref_fmt`: 이름 뒤 건물 번호(인천대 "07호관" 같은 틀). `ref_prefix`: 이름 앞 번호(순천대, 한밭대, GIST). `ko`, `ko_by_en`, `prefer_ko`, `en_from_name`: 영어 이름만 있는 OSM(GIST).
  - `sea: true` 해안선 왼쪽이 땅(해양대, campus.json sea는 0/1 문자열), `sea: {floor}` 해안선 오른쪽이 바다(목포해양대).
  - `campus_poly`, `campus_ways_extra`, `area_buildings`, `as_buildings`, `overrides`(이름 또는 way id), `overrides_osm`.
- 열 곳에서 옛 스크립트와 새 스크립트를 같은 OSM으로 돌려 campus.json이 똑같이 나오는 것을 확인했다.

## 링크 미리보기와 탭 아이콘(2026-12-03)
- `python3 gen/og.py <학교 폴더>`: `gen/og-shot.js`로 시작 자리 화면(1200x630, 화면 단추 숨김, 학교 색 띠)을 찍어 `og.jpg`, 학교 색과 영어 약칭으로 `favicon.svg`를 만든다. 학교 파일이다(엔진 아님).
- `gen/sync.py`가 index.html을 만들 때 두 파일이 있으면 아이콘 link와 og, twitter meta를 description 다음에 넣는다. 주소는 `https://yj-yu.github.io/<저장소>/`(대문자 저장소는 PAGES_NAME).
- 시작 자리나 그래픽이 크게 바뀌면 og.py를 다시 돌린다.

## 같은 방 사람들과 어울리기(2026-12-03)
- `campus-social.js`: V 또는 🙌 단추로 감정표현 8가지(숫자 1~8). 내 머리 위에 뜨고 같은 방 사람에게도 보인다. 📍 여기로 모여: 내 자리에 빛기둥(60초), 방 사람에게 알림, 남의 기둥 8m 안에 닿으면 15 XP(하루 5번). 부른 사람 화면에는 10m 안에 온 방 사람마다 "N/M" 알림, 다 오면 단체 사진 권하기(`K.social.came`). 방 사람 목록에서 찾아가기: 그 사람에게 초록 빛기둥, 화면 위에 남은 거리. 같은 학교, 같은 방의 채팅은 그 사람 머리 위 말풍선(campus-chat.js가 `K.emit("chatMsg", m)`). 방에 다른 사람이 있을 때 첫 감정표현 10 XP(한 번).
- 서버 `room.js`의 `{t:"social", kind:"emote", e:0~15}`와 `{kind:"ping", x, z}`를 같은 방에만 돌린다. 0.7초에 한 번, ping은 8초에 한 번, 자리(pose)가 있어야 한다. 클라이언트는 `K.net.social(m)`, 받으면 `K.emit("netSocial", m)`.
- 서버 `GET /presence`(CORS 열림, 15초 캐시): `{n, schools, week:{id, visits, total}}`. 채팅에 붙은 사람 수와 이번 주 방문 수(ChatHub DO의 SQLite `visit` 표, 4주 보관, 여권 id가 캠퍼스마다 한 번, 접속 주소마다 한 주 30번). campus-chat.js가 채팅 접속 때 `pid`(여권 id)를 보낸다. 허브 카드, 지도, 이번 주 축제가 읽는다. 순위는 두지 않는다(사용자 결정).
- 테스트 `node tests/socialtest.js`(로컬 서버를 띄워 두 브라우저), `npm test --prefix server`.
## 휴대폰 화면과 홈 화면 앱(2026-12-03)
- `campus-mobile.js`, `campus-mobile.css`: 손가락 기기면 body에 `mb-touch`, 가로로 낮은 화면은 `mb-land`, 세로는 `mb-port`. 데스크톱(마우스)은 그대로.
  - 아래 행동 줄은 메뉴, 지도, 퀘스트, 채팅(없으면 역할)과 ⋯ 만 남긴다. 나머지 단추는 ⋯ 판(`#mb-sheet`)으로 옮긴다(id, 배지, 클릭 동작 그대로). 뒤늦게 붙는 단추(K.addButton)도 따라 옮긴다. 원래 `#hx-more`(설정)는 줄에 숨겨 두고(다른 모듈의 insertBefore 기준) 판에 '설정'을 따로 단다. 판에는 전체 화면, 앱으로 설치(beforeinstallprompt), iPhone 홈 화면 추가 안내.
  - 가로: 줄은 아이콘만, 막대와 E, 주먹은 아래 모서리(주먹은 E 왼쪽), 오른쪽 지도 판은 날짜와 시계 조절을 숨겨 짧게. 세로: 알림을 위 판들 아래로. 긴 카드의 아래 단추는 sticky.
  - 새 화면 판을 넣을 때는 `tests/mobiletest.js`(세로 390x844, 360x640, 가로 844x390에서 줄이 화면 안, 조작 단추가 판과 안 겹침, ⋯ 판 열고 닫기, 데스크톱 그대로)로 확인.
- 떠다니는 막대: 왼쪽 아래 넓은 자리(`#mb-stickzone`, 다른 판 밑)를 누르면 막대가 손가락 밑으로 와서 바로 걷는다. player.js 막대 처리는 그대로, 같은 pointerId로 pointerdown을 막대에 넘긴다. 카드나 ⋯ 판이 열려 있으면 안 움직인다. E, 주먹 단추에 짧은 진동(navigator.vibrate).
- 처음 휴대폰 사용자(univ.coach.v1 없음): 긴 조작법 카드(ui.js help, `K.coachFirst`면 자동으로 안 띄움) 대신 화면 위 말풍선 안내(`#mb-coach`, 막대 자리, E와 주먹, ⋯, 둘러보기). 몇 걸음 걸으면 저절로 닫힌다. ⋯ 판의 '손가락 안내', '조작법'으로 다시 본다. 자동 테스트에서는 예전처럼 카드.
- 홈 화면 앱(PWA): `python3 gen/pwa.py <학교 폴더>`가 favicon.svg로 `icon-192.png`, `icon-512.png`, `icon-maskable.png`와 `manifest.webmanifest`(전체 화면, 학교 색)를 만든다(학교 파일). sync.py가 index.html에 manifest, theme-color, apple-touch-icon을 넣는다.
- `sw.js`(엔진): campus-mobile.js가 첫 화면 4초 뒤 등록(https, 자동 테스트 아님, `?sw=off`면 등록 해제). pages.yml이 붙인 `?v=<커밋>` 주소는 캐시 먼저(다시 올 때 campus.json, 스크립트를 내려받지 않음), 그 밖은 네트워크 먼저. 새 v가 오면 옛 v를 지운다. 다른 출처(서버, 날씨)는 건드리지 않는다.
- 글자판: 입력 중에는 세로, 가로 배치를 바꾸지 않고(안드로이드는 글자판이 창 높이를 줄인다), 글자판 높이를 `--mb-kb`로 둬 채팅 창을 그 위로 올린다. 손가락 기기에서 `showModal()`이 첫 입력칸에 자동으로 주는 초점은 거둔다(큰 지도 검색칸에서 글자판이 튀어나오던 것). 채팅 창도 열 때 초점을 주지 않는다. 입력칸 글자는 16px(iOS 확대 막기).
- 가로 휴대폰은 너비가 761px을 넘어 데스크톱 규칙(카드 높이 100vh - 118px 등)을 받는다. campus-mobile.css에서 `body.mb-land`로 덮는다.
- 소리(campus-audio.js)는 다른 앱이나 탭으로 가면 멈추고 돌아오면 다시 켠다.
- 첫 화면: 먼 차 실루엣 `content/vehicles/distance.json`(130KB gzip)은 세계가 선 뒤 쉬는 틈에 받는다(fleet-adapter.js).
- 이번 주 다 같이(🙌 창 맨 위): 서버 /presence의 모든 캠퍼스 방문 합계와 다음 단계(50, 100, 200, 300, 500, 1000...). 새 단계를 넘길 때마다 30 XP(주마다, 저장 `<id>.social` together). 순위 없음.
- 친구(`campus-friends.js`, 🙌 창 아래): 친구 코드는 여권 id. 코드나 초대 링크(`?friend=코드&fname=이름`)로 더하면 채팅 서버가 `{t:"friends", pids}`(40개, 2초에 한 번)를 받고 `{t:"where", list:[[pid,이름,학교,방]]}`로 친구가 지금 어디 있는지 알려 준다(친구가 움직이면 다시). 같은 캠퍼스면 그 방에 들어가고, 다른 캠퍼스면 그 캠퍼스의 같은 방으로 여행. 목록 localStorage `univ.friends`, 숨기기 `univ.friends.hide`(채팅 접속 `hide=1`, `hello {hide}`). 코드를 아는 사람만 위치를 본다.
- 꾸미기 소품 멀티: 서버 `{t:"look", look:[id 최대 3]}`(0.5초에 한 번)을 players()의 `look`으로 싣는다. 클라이언트는 `K.net.look(K.style.worn())`(style 이벤트와 접속 때), 남의 것은 campus-social.js가 0.5초마다 `peer.pose.look`을 보고 `K.style.make(id)`를 그 사람 몸통에 붙인다.

## 자연(2026-12-03, campus-nature.js)
- world.js 기본 나무를 바꾸고 둘레를 채운다: 나무 8종(참나무, 느티, 은행, 벚, 단풍, 목련, 소나무, 메타세쿼이아), 캠퍼스 길 가로수, 건물 둘레 화단(회양목, 철쭉, 개나리), 꽃 무더기, 바위, 플레이어 둘레 잔디 포기, 연못 물 셰이더(땅을 조금 파서 물가), 지도 밖 먼 산 세 겹(바다 쪽은 낮춘다), 땅 잔디 얼룩.
- 계절은 게임 날짜(campus-clock.js) 달을 따른다. 🌸 단추로 봄, 여름, 가을, 겨울, 자동을 돌린다(저장 `<id>.season.v1`), `?season=spring` 등. `?nature=off` 끄기.
- index.html 에서 campus-wind.js 보다 앞이어야 한다(K.trees.leaf 를 바람 모듈이 흔든다). 잔디, 덤불, 침엽수는 같은 바람 세기(K.wind.strength), 눈 쌓임(K.weather.snow)을 따른다.
- 땅 재질 onBeforeCompile 은 앞 고리를 부르고 이어 붙인다(구름 그림자, 눈과 같이 쓴다). 그리기 호출 +9 정도, 휴대폰(low)은 개수와 잔디 반경을 줄인다. 테스트 `tests/naturetest.js`.
- 친구 쪽지(✉️, campus-friends.js): ChatHub `{t:"dm", to, text}`. 받는 사람이 보낸 사람을 친구로 둔 경우에만, 지금 접속한 곳으로만 간다(저장 안 함, 채팅과 같은 속도 제한). 보낸 쪽은 `{t:"dmSent", ok}`. 이번 접속 동안의 쪽지만 `K.friends.dms`에.
- 하이파이브(방 사람 목록, 4m 안): room.js `social kind:"five", to` 받는 사람에게만. 6초 안에 서로 청하면 성공, 10 XP 하루 5번.
- 바로 들어가기(campus-play.js): 지도가 다 그려지고 #loading이 걷히면 "👥 함께하기 / 🚶 혼자 하기"(세션마다 한 번, `sessionStorage univ.play.asked`, 고른 것은 `univ.online` auto/off로 campus-chat 자동 접속과 같은 값). 함께하기 = `K.play.joinPlaza()`(plaza 방, 서버 주소 안 물음). /presence로 이 캠퍼스 접속자 수. webdriver, ?room, ?autojoin, ?server=off, ?play=off면 안 묻고 시험은 ?play=ask. multiplayer-menu.js는 광장, 친구끼리 새 방(f-xxxxx, 들어가면 초대 링크 복사), 접은 방 코드, 🌐 #hx-online에 방과 사람 수. 방 이름 표시 `K.play.roomLabel`(plaza=광장).
- 손님 맞이: `look` 메시지에 `home`(여권에 가장 먼저 찍힌 학교 id, `K.travel.home()`)을 실어 state에 `home`으로 나간다. 다른 학교가 고향인 사람이 방에 들어오면 알림, 30초 안에 15m 안에서 👋를 띄우면 15 XP 하루 3번. 학교 이름은 `K.travel.schoolName(id)`(허브 games.json, 부팅 4초 뒤 받음).
- 다 같이 응원: 같은 방에서 나 포함 셋 이상이 4초 안에 같은 감정표현을 띄우면 함께 터짐, 20 XP 하루 3번(8초 간격). 클라이언트만으로 판단.
- 단체 사진(📸, campus-social.js): room.js `social kind:"photo"`(15초에 한 번) → 60m 안 사람들 화면에 3초 세기, 40m 안 사람 머리 위 🎉, 각자 `K.photo.shoot()`로 사진첩에 한 장. 둘 이상 함께면 20 XP(하루 3번).
- 채팅 숨기기와 신고: 말마다 보낸 사람 열쇠 `k`(여권 id나 접속 주소를 서버 소금과 섞은 해시, 원래 값은 드러나지 않음). 채팅에서 이름을 누르면 🔇 숨기기(localStorage `univ.chat.muted`, 모든 캠퍼스 공유, 200명)와 🚩 신고. 서로 다른 주소 셋이 10분 안에 신고하면 그 사람(여권 열쇠와 주소 열쇠 둘 다) 30분 말 막기, 기록에서 지우고 `{t:"hide", k}`. 신고는 5초에 한 번.
- 채팅 마음: 말마다 ♡ 단추. `{t:"heart", id}` → 모두에게 `{t:"heart", id, n}`(기록 말에도 `h`), 말한 사람에게 `{t:"hearted"}`(알림, `chatHearted` 이벤트). 한 말에 여권 열쇠와 주소 열쇠마다 한 번, 0.7초에 한 번, 자기 말 안 됨.
- 캠퍼스 쪽지(campus-notes.js, 2026-12-04): 🙌 창 📝 또는 N으로 서 있는 자리에 60자 한 줄. 채팅 소켓으로 `{t:"note", x, z, text}`, 접속하면 그 캠퍼스 쪽지 `{t:"notes"}`, 새 것 `{t:"noteNew"}`(내 것이면 `mine`). 하루 3장(여권 열쇠, 주소 열쇠 각각), 10초 간격, 24시간, 캠퍼스마다 최근 60장, ❤️ `noteLike` 한 번, 쓴 사람만 `noteDel`, `noteReport` 서로 다른 주소 셋이면 지움. 저장은 ChatHub SQLite `note` 표(worker.js SqlNotes), 로컬은 메모리. 그리기는 InstancedMesh 둘(기둥, 종이 카메라 쪽 보기), 60m 안만, 3m 안이면 아래 카드. campus-chat.js가 모르는 메시지는 `chatHub` 이벤트로 넘긴다. 시험 `node tests/notestest.js`.
- 술래잡기(campus-tag.js): 🙌 창 🏃. room.js social `tagStart`(걸어서, 방에 2명 이상, 30초에 한 번 시작) → 90초, 시작한 사람이 술래. 술래 화면이 2.4m 안 사람에게 `tagHit`를 보내면 서버가 2.8m 안인지, 둘 다 걸어 다니는지, 방금 술래였던 사람(3초)이 아닌지 보고 `{kind:"tag", it, from, left}`. 늦게 들어온 사람은 welcome 뒤 지금 술래를 받는다. 술래가 나가면 남은 사람에게. 살아남기 12XP 하루 3번, 잡기 3XP 하루 10번(`<학교>.tag`). 깊이(클라이언트만): 술래가 아닐 때 막대에 술래까지 거리, 10m 안이면 주황 `.near`와 심장 소리, 4m 안까지 왔다 15m 밖으로 빠지면 "아슬아슬". tag 알림마다 누가 몇 초 술래였는지 세어(`K.tag.hold`) 끝날 때 채팅 줄, 제일 덜 술래였던 사람에게 🏅 알림. 시험 `node tests/tagtest.js`.
- 깃발 경주(campus-dash.js): 🙌 창 🚩. 부른 사람 화면이 120~320m 떨어진 이름 있는 건물 앞 자리를 골라 room.js social `dash {x,z,label}`(30초에 한 번, 2명 이상, 2분). 6m 안이면 `dashDone`, 서버가 pose로 8m 안인지 보고 순서대로 `dashRank {n}`. 늦게 온 사람은 welcome 뒤 `late`로 깃발을 받는다. 1등 30, 2등 20, 3등 10, 그 뒤 5XP(하루 5판, `<학교>.dash`). `dashRank`에 출발부터 걸린 `ms`(메시지 키 `t`와 겹치지 않게). 막대 앞에 카메라 기준 화살표, 건물 이름별 내 최고 기록 `<학교>.dashBest`, 끝 줄에 등수와 기록. 시험 `node tests/dashtest.js`.
- 미니맵 고리 `K.miniHooks.push((g, pos, k, R) => ...)`(ui.js drawMini): 쪽지(노란 네모), 술래(빨간 동그라미), 깃발(빨간 세모, 멀면 테두리) 표시에 쓴다.
- 보물 숨기기(campus-hide.js 💎, 방 놀이. 혼자 하는 campus-treasure.js, campus-hideseek.js와 다름): room.js social `hideStart`(방에 2명 이상, 걸어서, 한 사람 1분에 한 번)면 서버가 숨긴 사람의 지금 자리를 기억하고 `{kind:"hide", start, by, name, left:120000}`. 찾는 사람은 1초마다 `sniff`, 서버가 본인에게만 `{kind:"sniff", lvl:0~4}`(120, 60, 30, 12m 경계), 3m 안이면 모두에게 `{kind:"hide", found, name, byName}`. 남은 1분부터는 sniff 답에 `dir`(찾는 사람에서 보물 쪽 atan2(dx, dz))이 붙고, 칩에 카메라 기준 화살표가 뜬다. 자리는 화면에 안 그린다. 찾은 사람 15XP, 지킨 사람 10XP(하루 3번씩). 숨긴 사람 칩은 시작 때 내 자리(G.at)에서 가장 가까운 방 사람과 거리(8m 빨강, 20m 주황), 찾으면 걸린 시간. 시험 `node tests/hidetest.js`.
- 다 같이 OX(campus-ox.js ⭕, 방 놀이. 혼자 푸는 campus-quiz.js와 다름): 출제자가 content/facts.json에서 한 문장(반은 숫자를 바꾼 틀린 문장)을 골라 room.js social `oxStart {q, real, ok}`(방에 2명 이상, 걸어서, 한 사람 45초에 한 번). 서버는 답을 숨긴 채 `{kind:"ox", start, q, x, z, left:15000}`, 출제자 왼쪽 7m가 O, 오른쪽 7m가 X(반지름 5m). `tick`에서 15초가 지나면 선 자리로 채점해 `{kind:"ox", done, ok, real, right, wrong, ids}`. 출제자는 빠진다. 맞힌 사람 10XP(하루 3번). 동그라미와 글자는 처음 쓸 때 만든다. 25m 넘게 떨어진 사람에게는 문제 상자에 ⚡ 바로 합류(두 동그라미 사이로 옮김) 단추. 🙌 창 단추는 골든벨(`series:true`): 다섯 문제, 동그라미는 첫 문제 자리(`oxSet`), 2~4번째 문제에서 살아 있던 사람이 다 틀리면 패자 부활(`revive`, 탈락 없음) 그대로, 출제자만 45초 간격 없이 20초 안에 다음 문제(출제자 화면이 결과 4초 뒤 자동으로 같은 문장 빼고 낸다). 첫 문제 맞힌 사람이 살고, 그 뒤 틀리거나 동그라미 밖이면 탈락. 결과에 `round, of, alive, aliveIds, final`. 끝까지 남은 사람 20XP(하루 3번). 출제자가 20초 안에 안 내면 `tick`이 `seriesEnd`. 시험 `node tests/oxtest.js`, server/room.test.js.
- 가위바위보(campus-rps.js ✊, 🙌 창 사람 줄 단추): room.js social `rps {to, c}`(0 바위, 1 가위, 2 보). 먼저 낸 사람의 손은 서버 `p.rps`에만 두고 상대에게 `{kind:"rps", ask, id, name}`. 상대가 20초 안에 그 사람에게 내면 둘에게만 `{kind:"rps", done, a, b}`. 새로 걸기는 한 사람 3초에 한 번. 비기면 양쪽에 바로 다시 고르기 카드. 이긴 사람 5XP(하루 3번). 클라이언트만으로 같은 상대와 3판 2선승(3분 안에 이으면 점수 유지, 승부가 나면 양쪽에 다음 판 카드, 2선승 5XP 하루 3번, `K.rps.score(id)`). 시험 `node tests/rpstest.js`, server/room.test.js.
- 끝말잇기(campus-wordchain.js 🔤, 방 놀이): room.js social `wcStart {w}`(방에 2명 이상, 한 사람 1분에 한 번)로 첫 낱말, `wcSay {w}`(한 사람 0.8초에 한 번)는 차례 없이 누구나. 서버 `wcWord`가 한글 2~8자나 영어 3~14자만 받고, `wcHeads`가 끝 글자와 두음법칙(ㄹ→ㄴ,ㅇ, ㄴ→ㅇ)을 본다. 이미 나온 낱말이나 안 맞는 글자는 본인에게만 `wcNo {why}`. 20초(이은 개수마다 0.5초씩 줄어 10초까지) 동안 아무도 못 이으면 `tick`이 `{kind:"wc", done, n, by, ids}`. 화면은 내 최고 기록과 새 기록, 10개마다 응원. 사전 검사는 없다. 이은 사람 8XP(하루 3번). 입력 칸은 미니맵 아래(휴대폰은 300px). 시험 `node tests/wordchaintest.js`, server/room.test.js.
- 어디로 갈까 투표(campus-poll.js 🗳, 방 놀이): 여는 사람이 60~400m 안 이름 있는 건물 세 곳(K.openSpot 자리)을 골라 room.js social `pollStart {opts:[{n,en,x,z}]}`(방에 2명 이상, 한 사람 1분에 한 번). `vote {i}`는 한 사람 한 표, 바꿀 수 있고 0.5초 간격. 표가 바뀔 때마다 `{kind:"poll", counts}`, 20초 뒤 `tick`이 `{done, counts, win, opts}`(같으면 제비뽑기). 결과는 campus-social.js의 ping 표시를 그대로 띄우고(`K.emit("netSocial",{kind:"ping",id:"poll"})`), 3분 안에 15m 안에 오면 8XP(하루 3번). 내가 닿은 뒤 방 사람이 20m 안에 늘 때마다 "N/M명", 모두 오면 축하와 6XP(하루 3번, `full`). 시험 `node tests/polltest.js`, server/room.test.js.
- 같이 걷기(campus-walktogether.js 👣, 서버 일 없음): 1초마다 내 이동과 방 사람들 위치(`K.net.peers` position)를 보고, 8m 안에서 둘 다 초속 0.6~9m로 움직이면 그 사람과 걸은 거리를 쌓는다. 30m에서 알림 한 번, 200m에 10XP(하루 3번)와 채팅 시스템 줄. 차를 타면 안 센다. 이어서 500m, 1km 이정표(1km 5XP), 걸을 때 30m 안 가장 가까운 이름 있는 건물을 모아 이정표 줄에 "지나옴", 사람 이름별 누적 `pairs`. 시험 `node tests/walktogethertest.js`.
- 캐치볼(campus-catchball.js ⚾, 🙌 창 사람 줄 단추, 20m 안 사람만): room.js social `throw {to}`는 공이 없거나 내가 들고 있을 때만, 둘 다 걸어서 20m 안, 한 사람 1초에 한 번. `{kind:"ball", throw, fx,fz,tx,tz}`로 모두가 1초짜리 포물선을 그린다. 받는 사람이 던진 뒤 0.9~2.6초 사이에 `catch`(🧤 단추나 C)면 `{caught, combo}`, 아니면 `tick`이 `{drop, combo, score, ids}`. 잡을 때마다 `score += 1 + floor(던진 거리/5)`(서버가 두 사람 자리로 잰다), 15m 넘으면 장거리 알림. 사람 줄 단추에 거리 표시. 든 채로 30초 지나도 끝. 5번 넘게 잇거나 12점 넘으면 함께한 사람 8XP(하루 3번), 내 최고 점수 기록. 셋 이상이면 한 연속 안에서 방 사람 모두가 한 번씩 잡을 때마다 "한 바퀴"(클라이언트만, `K.catchball.laps`). 시험 `node tests/catchballtest.js`(스크린샷이 느려 잡은 뒤에 찍는다), server/room.test.js.
- 🙌 창 정리(campus-roomgames.js): 위 줄(.cs-row)에는 처음 두 단추(📍 모이기, 📸 단체 사진), 📝 쪽지, ✕만 남기고 나머지 방 놀이 단추를 "🎲 같이 놀기" 접는 칸(.cs-games)으로 옮긴다. 나중에 넣는 단추도 MutationObserver가 옮긴다. 위 줄에 남길 단추는 `dataset.keep="1"`. 펼침은 `<id>.roomgames`에 기억. 시험 `node tests/roomgamestest.js`(데스크톱, 휴대폰).
- 한 판 더(campus-again.js, 서버 일 없음): 0.5초마다 술래잡기, 깃발 경주, 풍선, 보물 숨기기, OX 골든벨(`on || set`), 끝말잇기의 on 값을 보다가 꺼지면 1.5초 뒤 "🔁 한 판 더?" 카드(12초). 누르면 그 모듈의 `start()`. 같은 놀이가 30초 안에 다시 열리면 이어진 판으로 세어 채팅 시스템 줄에 "N판째". 시험 `node tests/againtest.js`.
- 합동 감정표현(campus-chorus.js): 8m 안 사람들이 5초 안에 같은 감정표현이면 둘은 짝꿍 알림, 셋 이상은 합동 소리와 8XP(하루 3번), `K.chat.sys` 한 줄. 서버 변경 없음, campus-social.js가 내 감정표현 때 `emoteSent`를 낸다. 잇기: 합동마다 다음 감정표현 `(e + 1 + k) % 6`(모두 같은 규칙), 7초 안에 같이 하면 30초 쉼 없이 k+1, 5연속 15XP(하루 한 번), 하루 최고 `chain`. `K.chorus.chain`. 시험 `node tests/chorustest.js`(브라우저 셋).
- 채팅에서 내 이름(mp-name 또는 여권 이름, 2글자 이상)이 들어간 남의 말은 `.cc-at`로 강조하고, 창이 닫혀 있으면 10초에 한 번 알림. 이름을 누르면 나오는 메뉴에 ↩ 답하기(입력칸에 `@이름 `).
- 같은 방 친구 신청(campus-friends.js 👫): 🙌 창 사람 줄 단추(`K.peerActions.push((row, id, peer) => ...)` 고리, campus-social.js renderList). room.js social `friendAsk {to, pid}`(한 사람 8초에 한 번)를 상대 한 명에게만, 받은 쪽이 좋아요를 누르면 `friendOk {to, pid}`로 자기 코드를 돌려줘 서로 `univ.friends`에 더한다. 이미 친구면 저절로 friendOk.
- 풍선 모으기(campus-balloon.js 🎈, 협동): room.js social `balloons {pts}`(4~8개, 부른 사람 150m 안, 한 사람 1분에 한 번, 3분), `pop {i}`(서버가 자리 5m 안 확인). 모두에게 `{kind:"balloons", pts, popped, left, start|pop|done|late, by}`. 다 터지면 모두 15XP(하루 3번), 누가 몇 개는 `K.chat.sys`로만. 3단계: 다 터지면(남은 시간 20초 넘을 때) `more:true`, 띄운 사람만 10초 안에 `balloons {pts, wave:true}`로 다음 단계(같은 마감, 누가 몇 개는 쌓임). 클라이언트는 2.5초 뒤 6+단계 개를 자동으로 부르고, 13초 안 오면 끝. XP는 마지막 단계에서만. 그리기 InstancedMesh 둘(공, 줄). 혼자도 된다. 시험 `node tests/balloontest.js`, 서버 room.test.js.
- 쪽지 답글(campus-notes.js 💬): `{t:"noteReply", id, text}` 40자, 쪽지마다 5개, 한 사람 8초 간격, 하루 10개(여권 열쇠, 주소 열쇠). 모두에게 `{t:"noteReplied", id, re}`, 쪽지 주인에게 `noteRepliedMine`. 답글 신고 `{t:"noteReport", id, re:번호}` 셋이면 그 답글만 지움(쓴 사람이 누르면 바로). 저장은 note 표 `re` 열(JSON, ALTER TABLE로 더함). 쪽지 카드와 쓰기 창은 #hud 안이라 `pointer-events:auto`를 줘야 휴대폰에서 눌린다.
- 친구 방 초대(📨 부르기, campus-friends.js): 내가 방에 있고 친구가 접속 중이면 친구 줄에 버튼. `{t:"dm", inv:1}`이면 서버가 보낸 사람의 지금 방을 `inv`로 붙인다(클라이언트가 방 이름을 못 꾸민다). 받는 쪽은 `#cf-invite` 카드(같이 놀기, 나중에, 30초), 보내기는 30초에 한 번. 방 놀이가 끝나면 `K.chat.sys(글)`로 채팅 창에 내 화면에만 결과 한 줄.
- 채팅 빠른 말(.cc-quick): 휴대폰에서 글자 없이 다섯 마디. 쪽지가 있는 캠퍼스에 들어오면 한 번 "쪽지 N장" 알림.
- /presence에 `plaza`(캠퍼스별 광장 방 인원, 친구끼리 방은 안 셈). 허브 카드에 "👥 광장에 N명, 같이 들어가기"(`?room=plaza&autojoin=1`).
- 서버를 다른 저장소 화면으로 시험: `STATIC_ROOT=<폴더> node server/index.js`(KAIST 소셜 시험이 쓴다).

## 갈래 줄: 모든 학교 같은 화면 틀(2026-12-04, campus-dock.js/.css)
- 서울대 관악 RPG 화면을 기준으로 아래 행동 줄을 큰 갈래로만 둔다: 메뉴, 지도, 퀘스트, 🎮 놀거리, 👥 함께, 🎒 내 생활, ⚙️ 설정. 데스크톱과 휴대폰이 같은 7칸이다.
- 갈래를 누르면 판이 뜬다(데스크톱은 단추 위, 휴대폰은 아래 판). `K.addButton`으로 붙는 기능 단추는 줄에 붙자마자 자기 갈래 판으로 옮겨진다. 단추 그대로 옮기므로 배지, 숨김, 아이콘 바뀜이 그대로 살고, 판 안 배지가 있으면 갈래 단추에 점이 뜬다.
- 갈래 표는 campus-dock.js의 MAP. 표에 없는 새 기능은 놀거리로 간다. 다른 갈래로 보내려면 `K.dock.assign(id, "together")`.
- 놀거리 판은 놀거리 창(campus-funmenu.js, K.fun)의 탭을 바로 여는 칸과 '오늘 할 거리'(배지 있는 놀이, 즐겨찾기)를 보여 준다.
- 판에 칸 더하기: `K.dock.section("settings", 제목, (grid, mk) => grid.append(mk(id, 아이콘, 이름, fn)))`. 휴대폰 칸(배터리, 전체 화면, 앱 설치)은 campus-mobile.js가 이걸로 설정 갈래에 넣는다(예전 ⋯ 판 대신).
- 학교마다 다르게(school.js, 선택): `SCHOOL.ui = { pin: ["fishing"], cats: {id: 갈래}, accent: "school" }`. pin은 학교 대표 기능 둘까지 줄에 바로 꺼내 둔다(K.addButton 단추나 K.fun 항목 id). accent "school"이면 강조색이 학교 색. 학교 색(SCHOOL.colors.main)은 상태판과 줄, 판 위 테두리에, 상징물(SCHOOL.mascot.emoji)은 상태판 머리에 저절로 쓰인다.
- 학교 개성(2026-12-04 "각각 개성을 잘 살릴 수 있도록"): campus-dock.js SIGNATURE 표가 학교마다 그 학교다운 놀이 한두 개를 줄에 바로 꺼낸다(해양대 낚시와 요트, 한체대 달리기와 농구, 제주대 연날리기, 과기원은 실험실 전선 잇기나 로봇청소기 등). 판 머리에 학교 이름표, 판 배경과 줄 강조는 학교 색, 판 아래에 상징물 한마디(SCHOOL.mascot.lines), 내 생활 갈래 맨 앞 "우리 학교"(이야기 길, 상징물 만난 수, 다른 학교 여행). 바꾸려면 school.js SCHOOL.ui.pin.
- 시험 tests/docktest.js(데스크톱, 휴대폰), tests/mobiletest.js도 갈래 줄 기준으로 바꿈.

## Starter car access regression
A deterministic vacant starter car tries safe mapped road verges near SCHOOL.start; checks footprint, door clearance and slope. Existing network slot retained; empty vehicles no longer require NPC extraction space. Added keyboard E and touch QA against actual Kyungpook map, pending test. No claim that all other campus fleets are verified. Preserve explicit school-specific placements if valid.

Initial Kyungpook real input regression 47372421120: vacant starter placement 9.18 m from spawn and vehicle prompt succeeded, actual E boarding failed. New candidate prioritizes a nearby vacant starter over the shuttle desk and captures input/transition diagnostics; first-visit help is dismissed after its timer in QA. Retest before copying to campuses; exact original failure cause not yet confirmed.

Second actual input regression 47372997585 delivered E (act count 1), but no boarding transition. New candidate validates the actual starter model door arc, nearby fleet, stance and exit after all cars spawn; routes E for the vacant starter through the shared input adapter even if UI handlers fail. Records explicit path/door/pull checks and browser console diagnostics. No collision or multiplayer claim bypass. Pending regression.

2026-12-05 vehicle entry follow-up: run 47373689309 confirmed actual desktop E delivery and a clear approach/door/pull path, followed by successful boarding (the test reached the exit assertion), but stationary E exit failed; mobile was not reached. The precise exit failure cause is not yet established. Candidate prioritizes active non-shuttle vehicle actions over shuttle-desk/other act handlers in player.js and ui.js, adds collision- and height-checked lateral landing alternatives and immediate player-mesh synchronization in vehicles.js, and records exit outcomes. tests/starter-entry.js now exercises both input modes independently, records exit delivery, focus, modal, combat, speed and landing state, and asserts the final foot position is not blocked or occupied. Source revision 6e501f3c03d75a1845812868c835566eee3a8e00; original vehicles/player/ui blobs 37f7d3da578e0e75eb6bfa3c78612bb14d1f8cd4, 82ede2bea747a096ea6b161b0bd883983f89bef3, 8aef51cc2258ac660f8cd1316194bb18c508f585. Syntax checked before commit. Existing regression workflow only; no university rollout unless keyboard and touch both pass, then verify exact receiving blobs and per-campus behavior. Save keys, school data, map and network slots unchanged.

## Shared character rig v2
Fixed below-hip rotation pivot, added connected pelvis, ankle counterrotation and analytical stance/swing knee IK. Retained public rig API and movement/collision, adapted existing seated and landing choreography. JS syntax parsed in tool runtime. New numerical regression workflow pending; browser/vehicle/crowd QA and rollout are not yet confirmed. CC0 retargeting candidates documented in docs/CHARACTER-RIG.md; no external model import claimed.

Rig numerical check: corrected torso yaw compensation sign. Evaluated the actual factory with vendored Three.js r160 in JS tool runtime; {"poses":975,"waist":1.1443916996305594e-16,"knee":1.1102230246251565e-16,"hip":0.10762032085561499,"minY":0.048663101604277836,"three":"160"}. Joint transforms pass tolerance. Full browser playtest not performed by this check.

## RIG-003 continuous trousers candidate
First prototype rejected (max stretch 7.09, max edge .283m). Reworked crotch ring and skin weights; actual Three.js deformation test {"poses":975,"vertices":614,"triangles":1224,"nonManifoldEdges":0,"maxStretch":2.592393547073475,"normalStretch":2.064941335393638,"maxEdge":0.16899999976158142,"maxDetails":{"a":[2.669730059226327e-17,0.7250000238418579,-0.12700000405311584],"b":[0,0.7042945027351379,-0.12267258018255234],"len":0.05483664288636858,"rest":0.021152900549483728,"pose":"seat 12"},"maxLenDetails":{"a":[0.16899999976158142,0.875,6.7967896513446e-18],"b":[0,0.875,0],"len":0.16899999976158142,"rest":0.16899999976158142,"pose":"gait false 0 0"},"instancedHasSkin":false}. Existing rig API and crowd instancing preserved. Browser visual and real device checks still required; no all-campus rollout. See ACTIVE-WORK.md.


# HANDOFF: 경북대 RPG

경북대학교 대구캠퍼스 3D 오픈월드 RPG. 관악 RPG(yj-yu/gwanak-rpg), KAIST RPG(yj-yu/kaist-rpg), 시립대 RPG(yj-yu/UOS-rpg)와 같은 방법(OSM + 고도 타일 → campus.json → three.js)으로 2026-12-03에 시작했다. 지방거점국립대 9곳을 한꺼번에 만들면서 시립대 RPG 첫 뼈대를 학교 설정만 갈아 끼우는 공용 엔진으로 바꿨다. 지금은 뼈대와 초기 콘텐츠 단계.

## 지금 상태
- 공개 주소: https://yj-yu.github.io/kyungpook-rpg/ (main push → `.github/workflows/pages.yml` 배포. 저장소 Settings → Pages → Source가 GitHub Actions여야 한다)
- three.js r160 UMD(`three.min.js`), 빌드 도구 없음, 모듈은 `<script>`로 붙는 순수 JS. 전역 이름은 KAIST, 시립대 판과 같은 `window.KRPG`(그래픽 고리 호환).
- 지도: 건물 3107채(캠퍼스 안 94), 지형 고도 161x161, 바닥 그림(OSM 면, 길), 나무.
- 게임: 걷기/달리기/충돌, 3인칭 카메라, 휴대폰 막대, 건물 카드(E), 경험치와 레벨, 칭호 9단계, 탐험 퀘스트, 학교 이야기 5개, 역할 4개(새내기, 대학원생, 교직원, 일청담 산책객)와 역할별 이야기 길, 명소(정문, 일청담, 대운동장, KNU 센트럴파크), 미니맵 목적지 별, GTA식 놀이(차 타기와 운전, 교통, 행인, 주먹, 수배 별, 순찰차), 영어판(`?lang=en`), 품질 단계(`?gfx=low|mid|high`).
- 학교 퀘스트:
  - 중앙도서관 찾아가기
  - IT 1호관부터 IT 4호관까지
  - 공대 호관 다섯 곳
  - 인문대학, 사회과학대학, 경상대학, 법과대학 들러 보기
  - 생활관 세 곳 둘러보기

## 공용 엔진
지거국 9개 저장소(kyungpook-rpg, pnu-rpg, chonnam-rpg, jbnu-rpg, chungnam-rpg, kangwon-rpg, gnu-rpg, cbnu-rpg, jejunu-rpg)는 엔진 파일이 똑같다.

| 파일 | 학교마다? | 내용 |
| --- | --- | --- |
| `school.js` | 다름 | `window.SCHOOL`: id(저장 키 앞머리), 짧은 이름, 시작 자리, 칭호, 학교 퀘스트(이름 정규식), 색 |
| `content/roles.json` | 다름 | 명소(spots)와 역할 4개의 이야기 길(ko + en). 명소는 `area`(OSM 면 이름), `near`(건물 이름), `peak`(고도 최고점 네모), 아니면 `c` 좌표 |
| `content/facts.json` | 다름 | 학교 이야기(출처 docs/CONTENT.md)와 건물 종류별 짧은 장면 |
| `content/lore.json` | 다름 | 걷는 사람 대사 `talk`[{t,en}], 건물 근처 대사 `near`[{rx,t,en}], 달별 행사 `seasons`[{id,months,icon,t,en,hint,hintEn,rx 또는 kind,xp,say,sayEn}]. 학교 운세 `fortune`{lines[{t,en}],items[{i,n,en}]}, 응원단 `cheer`{n,d,calls[{t,en}],en}(실제 응원단만, 응원가 가사 금지). 검사 `python3 gen/check_lore.py <학교들>`. `campus-lore.js`, `campus-season.js`가 읽는다. 행사 이름과 달은 출처가 있을 때만, 없으면 "축제 주간"처럼 이름 없이. 검사 `tests/loretest.js` |
| `tools/site.json` | 다름 | 원점 [128.6104, 35.8905], 범위 [128.5999, 35.8815, 128.6208, 35.8994], 캠퍼스 경계 OSM way 224705986, 건물 종류 정규식 `kinds`, 이름별 손질 `overrides` |
| `campus.json` | 다름 | `python3 tools/fetch_osm.py && python3 tools/build_campus.py` 생성물. 손으로 고치지 않는다 |
| `index.html` | 제목만 다름 | 스크립트 순서: three, config, school, i18n, world, school-routes, player, combat, fleet-*, campus-olev-model, vehicles, wanted, shuttle-job, rpg, ui, roles, main |
| `world.js`, `rpg.js`, `ui.js`, `roles.js`, `main.js`, `i18n.js`, `ui.css`, `tests/` | 같음 | 엔진. 학교 이름을 넣지 않는다. 프레임 고리는 KAIST와 같이 `(dt, end, wallDt)`로 부른다 |
| `player.js`, `combat.js`, `vehicles.js`, `wanted.js`, `shuttle-job.js`, `campus-olev-model.js` | 같음 | KAIST RPG(yj-yu/kaist-rpg)의 GTA식 놀이를 그대로 가져왔다: 캐릭터, 걷기, 주먹(F), 행인, 차 타기와 끌어내기(E), 운전, 차 30여 종(세단, 택시, 스포츠카, 오토바이, 로버 등), 순찰차와 수배 별, 교내 셔틀과 셔틀 운전 알바. 고친 곳은 시작 자리(SCHOOL.start), 저장 키(SCHOOL.id), 노선(K.schoolRoutes), 셔틀 글씨(학교 이름)뿐. KAIST 쪽이 바뀌면 그대로 다시 복사하고 이 몇 곳만 다시 고친다 |
| `school-routes.js` | 같음 | KAIST 코드가 기대하는 것을 학교 지도로 만들어 준다: `K.roadAt`(길 종류), `K.walkHeightAt`, 물 함수(없음), `K.ROUTE_TYPES`, `K.schoolRoutes`(campus.json 차길 그래프에서 찾은 고리 8개, 가장 긴 것이 셔틀), `K.createShuttleRoute`(정류장 8곳, 가까운 건물 이름), 도움말 줄 |
| `campus-audio.js`, `campus-food.js`, `campus-critters.js`, `campus-daily.js`, `campus-photo.js`, `campus-lamps.js` | 같음 | 생활 기능. 파일 없는 Web Audio 소리(🔊), 식당 카드의 학식 버프(K.speedMul, 체력 회복, 하루 세 끼), 고양이와 비둘기(InstancedMesh, E로 쓰다듬기), 오늘의 도전 3개(🎯, K.clock.day마다), 사진(P, 사진첩 Shift+P, 📷), 큰길 가로등(InstancedMesh 2개, 밤에 발광). ui.js가 카드를 열 때 `K.emit("card", {B, res, row})`를 내서 카드에 단추를 단다. 저장 키는 `SCHOOL.id + ".food"` 처럼 학교별. 테스트 `tests/featurestest.js`, 다른 저장소에는 `gen/add_features.py` |
| `campus-talk.js`, `campus-encounters.js` | 같음 | 걷는 사람(K.combat.pedestrians)에게 E로 말 걸기, 가끔 심부름 부탁(K.errand: 목적지 빛기둥, 남은 거리와 시간). 돌발 사건(K.encounters.spawn: 잃어버린 지갑, 버스킹, 소나기)이 몇 분마다, 자동 테스트에서는 꺼짐. 걷는 사람이 붙을 건물은 school-routes.js가 `window.CampusPeople`로 정한다(학교 파일에 있으면 그것). 테스트 `tests/talktest.js` |
| `campus-travel.js` | 같음 | 캠퍼스 여권과 여행. 허브(yj-yu/univ-rpg)의 passport.js(localStorage `univ.passport.v1`, 같은 출처라 모든 게임이 공유)를 불러 쓰고, 못 불러오면 같은 형식의 대체판. 시작 때 stamp(SCHOOL.id), 학교 XP를 Passport.xp로. 🧭 창은 허브 games.json의 캠퍼스를 가나다 순으로 보여 주고 Passport.travel로 이동(멀티 방에 있으면 ?room=&autojoin=1). ?from=으로 오면 환영과 첫 방문 30 XP. 멀티 이름과 여권 이름을 서로 채운다. SCHOOL.id는 games.json id와 같아야 한다. 테스트 `tests/traveltest.js` |
| `campus-chat.js`, `server/chat.js` | 같음 | 쉬운 온라인과 전체 채팅. 시작 2.5초 뒤 이 학교 광장 방(plaza)에 여권 이름으로 자동 접속(localStorage `univ.online`=off면 안 함, 자동 테스트에서도 안 함). 같은 서버 `/ws?chat=1`(Cloudflare ChatHub DO 하나, 로컬은 index.js)로 모든 캠퍼스 한 채널, 최근 80개 기록, 200자, 1.5초에 한 번. 탭: 전체, 우리 학교, 우리 방. T 키, 💬. 테스트 `node tests/chattest.js`, `node --test server/chat.test.js` |
| `campus-shots.js`, `server/photos.js` | 같음 | 사진 올리기와 갤러리. P로 찍으면(`K.emit("photo", {full})`) 아래 띠에 올리기, 저장. 올리기는 긴 변 1280px JPEG 600KB 아래로 줄여 같은 서버의 `POST /photos`(학교 id, 여권 이름, 장소, 한 줄 설명)로 보낸다. 🖼 또는 G로 갤러리(우리 학교, 모든 캠퍼스), 크게 보기, 내 사진 지우기, 신고. 지우기 토큰은 localStorage `univ.myphotos`(모든 캠퍼스와 허브가 공유). 서버는 PhotoWall Durable Object 하나(SQLite, R2 필요 없음): 접속 주소 해시마다 30초에 한 장, 하루 15장, 전체 하루 1500장, 최근 3000장만 보관, 서로 다른 주소 3곳이 신고하면 숨김. 관리자 지우기는 Cloudflare 변수 `PHOTO_ADMIN`(비밀값, 저장소에 쓰지 않음)을 `POST /photos/<id>/delete {key}`로. POST는 yj-yu.github.io와 localhost에서만. 허브 `gallery.html`과 첫 화면 띠가 같은 API를 본다. 테스트 `node --test server/photos.test.js`, `tests/shotstest.js`(로컬 서버 필요). 다른 저장소에는 `gen/add_shots.py` |
| `campus-coins.js`, `campus-race.js`, `campus-achieve.js` | 같음 | 놀이(2026-12-03). 코인: 게임 날짜마다 자리가 바뀌는 코인 12개(지나가면 줍기, 9초 안에 이어 먹으면 콤보 최대 x5), 학교마다 고정된 황금 배지 5개(70m 안이면 반짝임 알림). InstancedMesh 하나. `K.openSpot(B, rnd, r0, r1)`로 건물 밖 빈 땅을 고른다. 달리기(🏁): 날마다 건물 여섯 곳 고리 코스, 걷기와 차 기록 따로, 금은동 기준은 코스 길이에서. 업적(🏆): 31개(숨은 것 6개), 오른쪽 아래 알림, 실제 날짜 연속 출석 보상. 저장 키 `<id>.coins`, `<id>.race`, `<id>.achieve`. 테스트 `tests/funtest.js` |
| `campus-style.js`, `campus-hideseek.js` | 같음 | 놀이 둘째 묶음(2026-12-03). 꾸미기(👕): 업적, 레벨, 달리기 메달로 여는 소품 14개(모자, 안경, 목걸이)를 `K.player.mesh.userData.torso`에 붙인다. 내 화면에서만 보인다(멀티 아바타에는 아직 안 실림). 숨은 고양이: 게임 날짜마다 한 마리, 150m 안이면 발자국 알림, 옆에서 E, 학교마다 도감 12마리. 저장 `<id>.style`, `<id>.hideseek` |
| `campus-rush.js` | 같음 | 야식 배달 러시(2026-12-03). 식당 건물 카드(식당이 없는 캠퍼스는 동아리, 행정 건물)에 단추. 90초에서 시작, 주황 빛기둥 건물에 닿으면 배달, 거리만큼 시간 추가, 연속 보너스. 달리기, 심부름과 동시에 못 한다. 저장 `<id>.rush`. 업적 🏆 카드 위에 모은 것 한 줄(황금 배지, 숨은 고양이, 메달, 배달 최고) |
| `campus-weekly.js` | 같음 | 이번 주 도전과 보상 상자(2026-12-03). 실제 날짜 주(월요일 시작)마다 큰 목표 셋(코인, 메달, 숨은 고양이, 배달, 걷기 등), 하나에 150 XP, 셋 다 깨면 상자. 레벨업마다 상자 하나. 상자: XP 꾸러미, 코인 자석 2분(`K.coins.magnet(sec)`), 황금 배지 나침반, 숨은 고양이 나침반. 🎯 창(#daily) 아래에 붙는다(campus-daily가 다시 그리면 MutationObserver로 다시 붙임). 저장 `<id>.weekly` |
| `campus-photohunt.js` | 같음 | 사진 찾기(🔍, 2026-12-03). 게임 날짜마다 건물 22~42m 앞 한 자리를 고르고, 문제를 열 때 한 번만 320x200 렌더 타깃에 그려 JPEG로 보여 준다(감마 보정, 플레이어 숨김). 14m 안에서 카메라가 50도 안쪽으로 같은 쪽을 보면 성공 100 XP. 하루 한 번 다른 사진, 150m 넘게 멀면 건물 힌트. 저장 `<id>.photohunt` |
| `campus-treasure.js`, `campus-carstyle.js` | 같음 | 여섯째 묶음(2026-12-03). 깜짝 보물: 노는 동안 6~9분마다 150~350m 밖에 상자, 2분 안에 가면 120 XP와 보상 상자. 위쪽 칩이 카메라 기준 화살표, 자동 테스트와 `?treasure=off`에서는 저절로 안 나온다. 차 꾸미기: 업적으로 차 밑 네온 4색, 안테나 학교 깃발, 초보운전 스티커. 내가 탄 차에만 붙이고 내리면 뗀다. 👕 창이 `K.emit("stylecard", {card})`를 내면 "내 차" 줄을 붙인다. 저장 `<id>.treasure`, `<id>.carstyle` |
| `campus-gacha.js` | 굿즈 뽑기: 주운 코인 8개로 학교 굿즈 20종 뽑기(흔함/드묾/아주 드묾/전설), 식당 카드 단추. K.gacha |
| `campus-fishing.js` | 물가 낚시: 연못(K.nature.inPond)이나 바다(K.waterAt) 옆에서 찌 던지기, 챔질, 초록 칸 맞춰 당기기. 연못 13종, 바다 8종, 쓰레기 3종, 잡고 놓아주기. 물 없는 캠퍼스는 단추 없음. K.fishing |
| `campus-buddy.js` | 같이 다니는 고양이: 숨은 고양이 찾기에서 만난 고양이를 👕 창에서 골라 데리고 다님, E로 쓰다듬기, 하루 400m 같이 걸으면 코인 3개(K.gacha.give). K.buddy |
| `campus-quiz.js` | 캠퍼스 OX 퀴즈: content/facts.json으로 하루 5문제, 틀린 문장은 숫자 하나를 바꿔(월, 일, 역사 사건 표기는 건드리지 않음) 만든다. 도서관 카드. K.quiz |
| `campus-bingo.js` | 이번 주 캠퍼스 빙고: 실제 주마다 3x3 판(가운데 덤), 다른 모듈 이벤트로 칸 채움, 줄마다 80 XP, 다 채우면 보상 상자. K.bingo |
| `campus-band.js` | 동아리방 합주: 동아리 건물 카드에서 30초 4줄 리듬 놀이(D F J K, 휴대폰은 톡), 날마다 곡이 바뀜, 캔버스 하나. K.band |
| `campus-snowroll.js` | 눈사람 만들기: 눈 쌓인 날(weather.snow > .3) H나 ⛄ 단추로 눈덩이를 굴려 몸통과 머리를 쌓는다. 크기만큼 XP, 이번 접속 동안 남음. K.snowroll |
| `campus-soccer.js` | 운동장 공차기: OSM 네모 운동장(긴 변 40m 이상) 70m 안에 공과 골대 둘, 몸으로 차서 골. 하루 10골까지 XP. K.soccer |
| `campus-fireworks.js` | 불꽃놀이: 🎆 단추, 하루 한 발 공짜 그다음 코인 3개, 카메라 앞 36m에 쏘아 올림. Points 하나에 불꽃 넷까지. K.fireworks |
| `campus-kite.js` | 연날리기: 🪁 단추, 학교 색 방패연, 바람(K.wind)과 바람 안고 걷기로 높이 오름, 건물에 걸리면 떨어짐, 30m에 XP. K.kite |
| `campus-riddle.js` | 수수께끼 보물 지도: 실제 주마다 건물 종류를 빗댄 수수께끼 넷, 답 건물 12m 안에 가면 다음(지도를 펴 본 뒤에만), 힌트는 방위와 거리. 다 풀면 250 XP, 코인 5, 보상 상자. K.riddle |
| `campus-advent.js` | 12월 어드벤트 달력: 12월 1~25일(또는 ?advent=on) 시작 자리 가까이 트리(원뿔 셋, 별, 전구 InstancedMesh, 120m 밖 숨김). 트리 7m 안에서 E나 🎮 놀거리로 25칸 달력, 오늘까지의 칸을 열면 XP와 코인, 다섯 칸이면 숨은 업적 advent5와 산타 모자. K.advent |
| `campus-vending.js` | 자판기 음료: campus-street.js의 K.streetVend 자리 2.5m 안에서 E, 코인 1~2개로 음료 여섯 가지(K.speedMul 빨리 걷기, 체력, XP), 7%로 한 캔 더, 하루 8캔. 여섯 가지 다 마시면 업적 vend6. 자판기가 없으면 아무것도 안 함. K.vending |
| `campus-paperplane.js` | 종이비행기: Y 키나 🎮 놀거리로 카메라가 보는 쪽으로 던진다. 활공(phugoid) 물리와 바람(K.wind), 건물에 부딪히면 떨어짐. 하루 최고 거리, 40m 넘기면 하루 한 번 XP, 100m 업적 plane100. 빙고에 종이비행기, 자판기 칸 추가. K.paperplane (P는 사진 키라 Y, campus-plane.js는 하늘 비행기) |
| `campus-cattreat.js` | 고양이 간식: 같이 다니는 고양이(campus-buddy.js)가 옆에 있을 때 🎮 놀거리에서 코인 2개로 간식, 고양이마다 하루 두 번 하트 +1(최대 10). 하트 3, 6, 10에 작은 선물(10종 진열), 머리 위 하트 스프라이트. 업적 catheart. K.cattreat |
| `campus-arcade.js` | 폰 속 미니게임 셔틀 꼬리잡기(스네이크): 🎮 놀거리, 14x18 격자 캔버스 창, 방향키나 WASD(게임 중 가로챔), 휴대폰 스와이프. 점수 x3 XP(한 판 60까지), 업적 arcade20, 빙고 칸. K.arcade |
| `campus-plogging.js` | 캠퍼스 줍깅: 실제 날짜마다 건물 둘레에 쓰레기 12개(InstancedMesh 하나), 지나가면 줍고 6개까지 든다. 자판기 창(K.emit("vendcard"))의 ♻️ 단추로 종이, 플라스틱, 캔, 일반 분리수거, 맞으면 XP, 3개 넘게 다 맞히면 코인 2. 업적 plog50, 빙고 칸. K.plogging |
| `campus-sugang.js` | 수강신청 미니게임: 09:59:55 시계, 10시에 접속 대기 순번, 과목표 8개 가운데 🛒 다섯 과목을 자리가 차기 전에 누른다(인기 과목은 3~5초). 지어낸 과목 이름만. 과목당 XP(하루 100까지), 올클이면 코인 3과 업적 sugangall, 빙고 칸. K.sugang |
| `campus-fortune.js` | 오늘의 캠퍼스 운세: 실제 날짜와 학교로 시드(같은 날 같은 캠퍼스는 같은 운세), 별점, 한 줄, 행운의 물건과 숫자, 행운의 건물(쪽지를 편 뒤 12m 안이면 +50 XP, 코인 2). 빙고 칸. K.fortune |
| `campus-fourcut.js` | 캠퍼스 네컷: 카메라를 내 앞(cam.yaw = P.yaw)으로 돌려 감정표현 넷을 3, 2, 1로 찍고(WebGL 캔버스만, 가운데 70% 당김) 학교 색 틀 세로 한 장 JPEG, 내려받기, 미리보기 3장 저장. 하루 첫 장 +30 XP, 빙고 칸. K.fourcut |
| `campus-garden.js` | 캠퍼스 텃밭: 기숙사 옆 빈 땅(K.openSpot)에 네 칸, E나 🎮 놀거리. 코인으로 씨앗(상추 1시간 ~ 호박 24시간, 실제 시간), 물은 칸마다 2시간에 한 번(+15%), 거두면 코인과 XP. 업적 farmer10, 빙고 칸. K.garden (age(i, ms)는 시험용) |
| `campus-collection.js` | 📔 수집 도감: 굿즈, 숨은 고양이, 물고기, 자판기 음료, 텃밭 작물, 고양이 선물, 꾸미기 소품을 각 모듈 K.* 상태에서 읽어 한 창에(없는 놀이는 건너뜀). 전체 25, 50, 75, 100%를 처음 넘기면 XP와 코인. 놀거리 키우기 탭. K.collection |
| `campus-idcard.js` | 캠퍼스 학생증: 카메라를 잠깐 앞으로 돌려 얼굴을 찍고 학교 색 학생증 JPEG(여권 이름, 레벨과 칭호, 건물, 업적, 도감 %, 최고 기록, 바코드 무늬). 내려받기, 처음 +20 XP. K.idcard |
| `campus-slidepuzzle.js` | 풍경 밀기 퍼즐: 지금 보이는 WebGL 화면을 정사각형으로 찍어 3x3 또는 4x4로 섞고(빈칸 무작위 이동이라 늘 풀림) 밀어서 맞춘다. 최고 수, 하루 첫 완성 XP(30, 80). 놀거리 미니게임 탭. K.slidepuzzle |
| `campus-hoops.js` | 농구 골대: 시작 자리 가까운 빈 땅(건물, 길, 물 피함)에 골대 하나. 9m 안에서 🏀 단추나 U 키로 힘 막대, 다시 눌러 슛. 거리별 알맞은 속도(ideal)에 힘 0.5가 딱 맞고, 공이 림을 위에서 아래로 지나면 골. 하루 10골까지 XP, 연속 골 기록(업적 hoops5, 빙고 hoop). 그리기 호출 5번, 120m 밖 숨김. K.hoops |
| `campus-memory.js` | 학식 짝맞추기: 4x4 카드(학식, 간식 8쌍) 기억력 놀이. 하루 첫 완성 XP(적게 뒤집을수록 더, 20~80), 최고 기록 갱신 때 코인 1개, 업적 memory10, 빙고 memory. DOM만 쓴다. K.memory |
| `campus-2048.js` | 학점 쌓기: 2048식 4x4 퍼즐, 칸 이름이 출석부터 기말, B, A, A+, 장학금, 졸업. 창이 열려 있을 때 화살표, WASD 캡처, 휴대폰은 판 위 밀기. 하루 한 번 점수 XP(최대 80), 처음 A+면 코인 3개, 업적 aplus, 빙고 g2048. K.g2048 |
| `campus-timecapsule.js` | 타임캡슐: 놀거리에서 쪽지(80자)를 지금 자리에 묻고 7일(실제 날짜) 뒤 그 자리에서 E로 연다. 최대 5개, 은빛 캡슐 InstancedMesh 하나(80m 밖 숨김). 열면 지난 날수만큼 XP(최대 150)와 코인 2개, 업적 capsule1. 쪽지는 이 기기 localStorage에만. K.capsule |
| `campus-cook.js` | 학식 배식 알바: 45초 동안 줄 선 손님(최대 3명) 주문대로 반찬 2~3개를 식판에 담는다(단추나 1~6 키, 순서 상관없음, 틀리면 식판 비움). 기다림 막대, 연속 보너스. 하루 첫 판 XP(최대 80), 10그릇이면 코인 2개, 업적 cook10, 빙고 cook. start({fast})는 시험용. K.cook |
| `campus-detector.js` | 금속 탐지기: 실제 날짜마다 빈 땅 5곳(K.openSpot)에 옛 물건이 묻힌다. 놀거리에서 켜면 40m 안 가장 가까운 신호까지 막대와 삐 소리가 빨라지고 1.6m 안에서 E나 ⛏로 판다. 물건 14종(무게로 드묾), 도감 칸, 업적 relic8, 빙고 dig, 다 파면 코인 2개. 흙더미 메시 하나. K.detector |
| `campus-jumprope.js` | 줄넘기: 놀거리에서 시작하면 학교 색 줄(선 하나)이 캐릭터를 감싸고 돈다. 줄이 발밑을 지날 때 player.js 점프 중이어야 한다(스페이스, 휴대폰 🦘 단추가 스페이스 키 이벤트를 보냄). 넘을 때마다 1.5%씩 빨라짐(최소 0.72초). 하루 첫 판 XP(최대 80), 업적 rope30, 빙고 rope. K.jumprope |
| `campus-clubfair.js` | 동아리 박람회: 시작 자리 가까운 빈 땅(골대, 트리, 텃밭에서 12m 떨어진 곳)에 천막 여섯 동. 천막 앞 E로 동아리 소개, 도장(+15 XP), 체험 단추(밴드, 농구, 네컷, 학점 쌓기, 퀴즈, 배식). 도장 판은 주마다 새로, 여섯 개면 XP 120과 코인 3개(업적 clubs6, 빙고 club). InstancedMesh 넷, 150m 밖 숨김. K.clubfair |
| `campus-marble.js` | 캠퍼스 마블: 이 캠퍼스 이름 있는 건물 16곳으로 날마다 같은 보드판(학교마다 다름). 하루 주사위 10번, 칸마다 일 12종(장학금, 휴강 한 칸 더, 우산 깜빡 한 번 쉼, 알람 두 칸 뒤로, 셔틀 네 칸 앞 등), 출발 지나면 코인 1개, 다 굴리면 별 수로 XP(최대 100). 업적 marble16, 빙고 marble. DOM만. K.marble |
| `campus-spotdiff.js` | 다른 그림 찾기: 지금 화면을 300x210 두 장으로 찍고 아래 그림에만 다섯 군데를 canvas 합성 모드로 바꾼다(색, 뒤집기, 지우기, 옮겨 붙이기, 어둡게, 밝게. 필터 안 씀). 다섯 번 틀리면 끝, 남은 곳 점선. 하루 첫 판 XP(60, 틀린 만큼 감소), 업적 eagleeye, 빙고 spotdiff. K.spotdiff |
| `campus-typing.js` | 과제 마감 타자: 60초 동안 캠퍼스 생활 문장 15개 중 하나씩 그대로 쳐서 낸다(영어판은 영어 문장). 한글 조합 중엔 판정 안 하고 compositionend 뒤 비교, 틀리면 빨간 테두리. 분당 글자 최고 기록, 하루 첫 판 XP(최대 80), 업적 typist, 빙고 typing. K.typing |
| `campus-bubbles.js` | 비눗방울: 30초 동안 내 둘레(2~8m)에 방울이 바람을 타고 떠다닌다. 몸으로 부딪혀 터뜨리고 금빛 방울(3점)은 점프해야 닿는다(P.pos.y에 점프 높이 포함). 하루 첫 판 XP(최대 70), 업적 bubble30, 빙고 bubbles. InstancedMesh 하나(최대 24, Phong 반투명). K.bubbles |
| `campus-loginbonus.js` | 출석 선물판: 실제 날짜 하루 한 번 일곱 칸 선물판의 다음 칸을 저절로 받는다(연속 아니어도 됨, 4초 뒤 토스트, webdriver에서는 자동 안 받음). 코인과 XP 번갈아, 일곱째 칸 코인 6과 XP 200, 완주 횟수(업적 gift7). 놀거리 오늘 탭. K.loginbonus |
| `campus-raceghost.js` | 달리기 유령: campus-race.js는 고치지 않고 K.race.active(run.t, run.mode)와 "race" 이벤트만 본다. 달리는 동안 0.2초마다 자리를 적고, 최고 기록이면 오늘 날짜:방식 키로 저장. 다시 달리면 반투명 캡슐이 그 길을 run.t에 맞춰 따라가고 위에 앞섬, 뒤짐 초를 보여 준다. 오늘 것만 남김. K.raceghost |
| `campus-postcard.js` | 캠퍼스 엽서: 지금 화면을 3:2로 찍어 960x640 엽서(흰 테두리, 학교 이름, 60m 안 가장 가까운 건물 이름, 학교 색 날짜 소인, 내가 쓴 한 줄 40자)를 만들고 내려받기. 하루 첫 장 XP 25, 서로 다른 건물 수(업적 postcard5), 빙고 postcard. 기기 밖으로 보내지 않음. K.postcard |
| `campus-cheer.js` | 응원 따라하기: 응원단장이 보여 주는 동작(📣 🙌 👏 💃) 순서를 기억해 누르기, 화살표, WASD로 따라 한다. 맞힐 때마다 하나씩 늘고 빨라짐. 최고 단계, 하루 첫 판 XP(최대 80), 5단계에서 🎉 감정표현. 업적 cheer8, 빙고 cheer. 창이 열린 동안만 화살표를 잡음. K.cheer |
| `campus-whack.js` | 알림 두더지: 3x3 칸에 튀어나오는 시험 기간 알림(알람, 공지, 과제 마감, 단톡, 메일)을 30초 동안 눌러 끈다. ☕ 쉬는 시간, 🍀 장학금 소식은 누르면 -5. 콤보로 점수 늘어남. 하루 첫 판 XP(최대 70), 40점 넘으면 하루 코인 1. 업적 whack50, 빙고 whack. K.whack |
| `campus-stack.js` | 전공책 쌓기: 좌우로 오가는 책을 눌러(스페이스) 떨어뜨려 쌓는 탑 쌓기. 삐져나온 부분은 잘리고, 딱 맞추면 완벽 콤보(3번째부터 폭 회복). 높이가 점수, 하루 첫 판 XP(최대 60), 20층이면 하루 코인 1. 캔버스 2D 하나. 창이 열린 동안만 스페이스를 잡음. 업적 stack25, 빙고 stack. K.stack |
| `campus-guess.js` | 어디서 찍었게?: 캠퍼스 안 건물 근처 빈 땅에서 임시 카메라로 풍경을 한 번 찍어 보여 주고, 건물 윤곽 2D 지도에서 그 자리를 눌러 맞힌다. 다섯 판, 판마다 1000*exp(-거리/120). 정답과 내 자리를 선으로 보여 줌. 하루 첫 판 XP(최대 90), 4000점 넘으면 하루 코인 2. 업적 guess4k, 빙고 guess, 추천 놀이 POOL. K.guess |
| `campus-omok.js` | 동아리방 오목: 11x11 판에서 컴퓨터 선배와 오목(흑 먼저, 금수 없음). 선배는 빈칸마다 공격, 수비 점수(열린 4, 3, 2)를 매겨 고른다. 쉬움은 가끔 수비를 덜 봄. 하루 첫 승 XP(쉬움 30, 보통 80), 보통 첫 승 코인 2. 업적 omok5, 빙고 omok, 추천 놀이 POOL. K.omok |
| `campus-dodge.js` | 운동장 피구: 시작 자리 둘레 18m 원 밖에서 30초 동안 공이 날아온다. 낮은 공은 점프, 높은 공은 비켜서 피하고 세 번 맞으면 끝. 원 밖으로 나가면 멈춤. 공 InstancedMesh 하나, 원 Line 하나. 칩 #dodge-chip(widgettest W에 있음). 하루 첫 판 XP(최대 70), 25점이면 하루 코인 1. 업적 dodge30, 빙고 dodge, 추천 놀이 POOL. K.dodge |
| `campus-flap.js` | 비둘기 날갯짓: 눌러서(스페이스) 날갯짓하며 가로등 사이 틈을 지나는 캔버스 2D 놀이. 🍞 2점, 하늘색은 K.clock.hour. 하루 첫 판 XP(최대 60), 15점이면 하루 코인 1. 창이 열린 동안만 스페이스를 잡음. 업적 flap20, 빙고 flap, 추천 놀이 POOL. K.flap |
| 12/4 놀이 심화 메모 | 새 놀이 대신 있는 놀이를 깊게(사용자 12/4 "추가보다는 개선"). 알림 두더지 몰입(10콤보, 3초 x2), 막판 5초 x2, 📚 두 번 누르기, 판 끝 정확도. 타자는 친 만큼 초록, 한 번에 맞힌 문장 +2초, 한 판 안 문장 안 겹침(G.used). 비둘기는 점수 따라 틈 좁힘(p.gap), 10점부터 흔들리는 표지판(p.mv), 10점마다 알림. 벽돌깨기는 판 모양 4가지 순환(SHAPE), 막대 닿기 전 연쇄 보너스(G.chain). 쌓기와 달리기에 지난 최고 선과 깃발. 학점 쌓기 재수강(undo 2번), 잔디밭 세 단계와 숫자 칸 한꺼번에 열기, 응원 따라하기 한 번 더 보기(G.retry), 초성 퀴즈 힌트 없는 연속 보너스, 밀기 퍼즐 제자리 테두리와 번호(st.nums), 어디서 찍었게 판별 평가와 끝난 뒤 전체 지도. 오목 어려움(한 수 더 보기)은 시험해 보니 보통보다 세지 않아 넣지 않았다. |
| `campus-sweeper.js` | 비 온 뒤 잔디밭: 9x9 지뢰찾기(물웅덩이 이슬비 7, 소나기 10, 장대비 15; 메달과 state.best는 소나기, 단계별은 state.bestBy). 깃발 수가 맞는 숫자 칸을 다시 누르면 둘레를 연다(G.chords). 첫 칸과 둘레는 언제나 안전. 깃발은 모드 단추, 길게 누르기, 오른쪽 클릭. 하루 첫 성공 XP 70, 최고 시간. 업적 sweeper5, 빙고 sweeper, 추천 놀이 POOL. K.sweeper |
| `campus-reflex.js` | 종소리 반응: 빨강에서 1.2~3.8초 뒤 초록으로 바뀌면 누르기(스페이스), 다섯 번 평균 ms. 먼저 누르면 그 회 다시. 하루 첫 판 XP(15~60, 빠를수록), 평균 250ms 안이면 하루 코인 1. 업적 reflex250, 빙고 reflex, 추천 POOL, 기록장 DEF. K.reflex |
| `campus-bricks.js` | 과제 벽돌깨기: 7x5 할 일 벽돌(과제, 퀴즈, 보고서, 발표, 점수 다름) 벽돌깨기. 공 셋, ☕ 떨어지면 9초 막대 넓어짐, 다 깨면 다음 판(맨 윗줄 두 번 맞아야). 끌기, 화살표, A, D, 스페이스 발사. 충돌은 작은 걸음으로 나눔. 하루 첫 판 XP(최대 70), 300점이면 하루 코인 1. 업적 bricks500, 빙고 bricks, 추천 POOL, 기록장 DEF. K.bricks |
| `campus-timetable.js` | 시간표 블록: 10x18 떨어지는 블록 줄 지우기(일곱 모양, 7개 가방 섞기, 그림자, 다음 블록). 화살표, WASD, 스페이스, 휴대폰 단추. 10줄마다 빨라짐. 하루 첫 판 XP(최대 80), 2000점이면 하루 코인 1. 늦게 받기 LIST. 업적 tetris4(누적 100줄), 빙고, 추천 POOL, 기록장 DEF. K.timetable |
| `campus-golf.js` | 잔디 퍼팅: 내 자리에서 시작하는 세 홀(15~35m, 건물과 물 피한 빈 땅). 띠 #golf-ui(◀ ▶ 겨냥, ⛳ 두 번 힘, Q, E, U, Enter). 공은 땅 기울기, 마찰, 벽 튕김, 물에 빠지면 +1타. 흰 금이 알맞은 힘(거리/45m). 멈추면 내가 공 자리로. 기준 9타, 하루 첫 완주 XP 60, 기준 안이면 하루 코인 1. 업적 golfpar, 빙고, 추천 POOL, 기록장 DEF. K.golf |
| `campus-pingpong.js` | 탁구 동아리: 위에서 본 탁구대, 컴퓨터 친구와 7점 먼저. 라켓 끌기, ←→, A, D. 가장자리 맞으면 비스듬히, 랠리 길면 빨라짐. 보통은 친구가 일부러 비스듬히 받아친다(시뮬 기준 쉬움 9/10, 보통 1/10 승). 하루 첫 승 XP(30, 70), 보통 첫 승 코인 1. 늦게 받기 LIST. 업적 pingpong5, 빙고, 추천 POOL, 기록장 DEF. K.pingpong |
| `campus-wordsearch.js` | 건물 이름 낱말 찾기: 9x9 글자판에 캠퍼스 건물 이름 여섯 개(가로, 세로, 대각선). 한국어판은 학교 이름 앞머리 뺀 한글 이름, 영어판은 영어 이름 낱말(4~9자). 첫 글자, 끝 글자 차례로 누르기. 하루 첫 완성 XP 50, 최고 시간. 늦게 받기 LIST, 빙고, 추천 POOL, 기록장 DEF와 메달. K.wordsearch |
| `campus-match3.js` | 매점 셋 맞추기: 7x7 간식 바꿔 셋 이상 잇기(매치3). 줄 안 생기면 되돌림, 연쇄는 점수 배로, 둘 곳 없으면 섞기. 20번, 누르기 두 번이나 밀기. 하루 첫 판 XP(최대 70), 1000점이면 하루 코인 1. 늦게 받기 LIST, 빙고, 추천 POOL, 기록장과 메달. K.match3 |
| `campus-nonogram.js` | 네모 그림 맞추기(노노그램): 8x8, 그림 여덟 가지(고양이, 하트, 나무, 커피, 책, 우산, 본관, 공)를 날마다 돌림. 칠하기와 ✕ 모드(오른쪽 클릭도 ✕). 가로, 세로 숫자가 다 맞으면 완성(답이 여럿이어도 인정), 맞은 줄 숫자는 초록. 하루 첫 완성 XP 50. 늦게 받기 LIST, 빙고, 추천 POOL, 기록장(맞춘 그림 수)과 메달. K.nonogram |
| `campus-sokoban.js` | 강의실 책상 밀기(소코반): 📦 책상을 밀어 ✕ 자리에 맞추는 직접 만든 퍼즐 여섯 판(모두 너비 우선 탐색으로 풀이 확인). 화살표, WASD, 밀기(스와이프), 단추, ↶ 되돌리기(Z), ⟲ 처음부터. 판 처음 깰 때 XP(20 + 판 x 10), 판마다 최소 걸음. 늦게 받기 LIST, 빙고, 추천 POOL, 기록장(깬 판 수)과 메달, 업적 sokoban6. K.sokoban |
| `campus-lightsout.js` | 강의실 불 끄기(라이츠아웃): 5x5 창, 누르면 그 방과 이웃 방 불이 바뀜. 다 꺼진 판에서 몰래 눌러 섞어 늘 풀림(쉬움 4, 보통 7, 어려움 10). 💡 도움말 판마다 3번. 하루 첫 성공 XP 40(어려움 +20). 늦게 받기 LIST, 빙고, 추천 POOL, 기록장(성공 수)과 메달, 업적 lights10. K.lightsout |
| `campus-hanoi.js` | 도서관 책탑 옮기기(하노이 탑): 카트 세 칸, 3, 4, 5권. 칸을 눌러 들고 내려놓기, 1 2 3 키, Z 되돌리기. 최소 수 2^n-1이면 깔끔하게(perf). K.hanoi {start, pick, undo, solve}, 업적 hanoi5(5권 31번), 빙고, 기록 perf. funmenu 퍼즐 탭. |
| `campus-reversi.js` | 동아리방 리버시: 8x8, 나는 흑. 선배 AI 쉬움(많이 뒤집기), 보통(자리 점수), 어려움(두 수 앞). 넘김 처리, 하루 첫 승 XP, 어려움 첫 승 코인 1. start({lv, fast})의 fast는 시험용(선배가 바로 둠). 업적 reversi10, 빙고, 기록 승. 퍼즐 탭. |
| `campus-peg.js` | 바둑알 뛰어넘기(페그 솔리테어): 세모 15칸(맨 위 빈칸, 여섯 방향), 십자 33칸(가운데, 네 방향). 둘 다 한 알 풀이가 있음(DFS로 확인). 빈 칸만 눌러도 길이 하나면 뛴다. Z 되돌리기. K.peg {start, tap, jump, moves, undo}, 업적 peg1, 빙고, 기록 최소 남은 알(적을수록 좋음). 퍼즐 탭. |
| `campus-dots.js` | 점 잇기 땅따먹기(닷츠 앤 박스): 선배 AI 쉬움 3x3(칸을 가끔 놓침), 보통 4x4(세 번째 선 피함), 어려움 5x5(어쩔 수 없을 때 가장 적게 내줌). 조심스러운 시뮬 상대 승률 89, 50, 11%. start({lv, fast}) fast는 시험용. 업적 dots10, 빙고, 기록 승. 퍼즐 탭. |
| `campus-watersort.js` | 카페 알바 음료 나누기(물 정렬 퍼즐): 4층 컵, 4, 6, 8가지 음료 + 빈 컵 둘. 섞은 판을 DFS 풀이기(solve)로 확인해 풀리는 것만 내고 G.sol에 풀이. 💡는 지금 상태에서 다시 풀어 한 수. Z 되돌리기. K.watersort {start, tap, pour, undo, hint, solve}, 업적 watersort5(어려움), 빙고, 기록 번. 퍼즐 탭. |
| `campus-wordle.js` | 캠퍼스 낱말 맞히기(자모 워들): 한국어는 학교 낱말 53개를 자모 여섯 칸으로(겹자음, 겹모음, ㅐ ㅔ는 나눔, jamo()), 영어 화면은 5글자 낱말 35개. 여섯 번. 오늘의 낱말은 날짜로 정해져 모두 같음(XP 40, 세 번 안 코인 1, 연속 streak), 연습은 아무 낱말. 두벌식 키 자리(Shift로 쌍자음), 화면 자판. K.wordle {start({daily, word}), type, back, enter, judge}, 업적 wordle3(연속), 빙고, 기록 맞힌 수. 오늘 탭. |
| `campus-cardgolf.js` | 동아리방 카드 골프(골프 솔리테어): 5장씩 7줄, 더미 16장(+버림 1). 맨 아래 카드가 버림 맨 위와 숫자 하나 차이면 옮김(A K 안 이어짐). 점수 = 남은 카드(다 치우면 -남은 더미), 낮을수록 좋음. 욕심쟁이 봇 중앙값 6, 다 치움 3%. 3장 이하 코인. K.cardgolf {start({seed}), play(col), draw(), playable(), score()}, 업적 cardgolf0, 빙고, 기록 최저점. 퍼즐 탭. |
| `campus-connect4.js` | 사물함 사목(커넥트 포): 7x6, 나는 🎒, 선배 🧳. 선배는 이기는 수와 막는 수를 먼저 보고, 쉬움은 나머지 무작위, 보통 2수, 어려움 5수 알파베타(가운데 선호, 줄 점수). 어려움 한 수 10ms 안. start({lv, fast}), drop(col), win(b). 업적 connect4h(어려움 승), 빙고, 기록 승. 퍼즐 탭. |
| `campus-sudoku.js` | 가방 정리 스도쿠: 6x6(2x3 상자), 물건 여섯 가지(📚 ✏️ ☕ 🎧 💻 📐). 기본 정답을 섞고 답이 하나인 것만 남기며 칸을 비움(쉬움 14, 보통 20, 어려움 24). 겹치면 빨강, 숫자 키 1~6과 화살표. 하루 첫 완성 XP 50(어려움 +20). 늦게 받기 LIST, 빙고, 추천 POOL, 기록장(최고 초)과 메달, 업적 sudoku10. K.sudoku |
| `campus-clubroom.js` | 동아리방 키우기(방치형): 📣 눌러 🔥 열정, 살림 여섯 가지(의자, 기타, 소파, 빔 프로젝터, 야식 냉장고, 트로피)로 초당 열정, 메가폰은 누를 때 두 배. 값은 살 때마다 15% 오름. 시간 차로 계산해 창을 닫아도 쌓임(최대 8시간), 프레임 계산 없음(창 열렸을 때만 0.5초 갱신). 합계 천, 만, 십만, 백만에 XP(뒤 둘은 코인). 늦게 받기 LIST, 키우기 탭, 빙고(살림 5개), 추천 POOL, 기록장과 메달, 업적 trophy1. K.clubroom |
| `campus-frisbee.js` | 잔디 원반 던지기: 내 둘레 8~28m 빈 땅에 과녁 다섯, ◀ ▶(Q, E) 겨냥, 🥏(U, Enter) 두 번으로 힘. 포물선과 바람 휨, 한가운데(0.8m) 3점, 고리(1.8m) 1점, 여덟 번. 건물에 닿으면 떨어짐. 하루 첫 판 XP(최대 60), 12점이면 코인 1. 띠 #disc-ui(휴대폰 자리는 모듈 CSS). 늦게 받기 LIST, 빙고, 추천 POOL, 기록장과 메달, 업적 frisbee12. K.frisbee |
| `campus-robovac.js` | 탈출한 로봇청소기: 60초 동안 도망치는 청소기를 1.6m까지 쫓아가 잡기. 평소 5, 도망 11, 5m 안 1초 급가속 16 뒤 2.5초 쉼(m/s, 걷기 7.5 뛰기 14). 건물과 물 앞에서 방향을 튼다. 칩 #robo-chip(widgettest W). K.robovac {start, stop, bot}, 업적 robovac7, 빙고, 기록 최고 대수. 바깥 탭. |
| `campus-numball.js` | 강의실 번호 맞히기(숫자야구): 서로 다른 세 자리(첫 자리 1~9), S와 B, 열 번. 숫자 단추와 키보드. 하루 첫 성공 XP(최대 70), 다섯 번 안이면 코인 1. 늦게 받기 LIST, 빙고, 추천 POOL, 기록장(최소 시도)과 메달, 업적 numball10. K.numball |
| `campus-wires.js` | 실험실 전선 잇기(파이프 퍼즐): 가운데 ⚡에서 무작위 나무 길을 만들고 칸마다 돌려 섞음(늘 풀림), 눌러 90도씩 돌려 모든 칸에 전기. 끝 칸은 💡. 4x4, 5x5, 6x6. 캔버스 하나. 하루 첫 완성 XP 50(어려움 +20). 늦게 받기 LIST, 빙고, 추천 POOL, 기록장(최고 초)과 메달, 업적 wires10. K.wires |
| `campus-crossing.js` | 등굣길 건너기(한 칸씩 뛰기): 잔디(나무, 🍙 +5), 찻길, 자전거길이 무작위로 이어짐, 갈수록 빨라짐, 꾸물대면 화면이 밀어냄. 누르기(앞), 밀기, 화살표, WASD, 단추. 하루 첫 판 XP(최대 60), 40점이면 코인 1. 늦게 받기 LIST, 빙고, 추천 POOL, 기록장과 메달, 업적 crossing50. K.crossing |
| `campus-climb.js` | 공학관 계단 오르기(밟고 튀어 오르기): 발판 보통, 움직이는 것, 부서지는 종이, ☕ 큰 점프. 좌우 이어짐, 40px = 1층, 높을수록 간격 넓어짐. ◀ ▶, A D, 화면 왼쪽 오른쪽 누르기. 하루 첫 판 XP(최대 60), 60층이면 코인 1. 늦게 받기 LIST, 빙고, 추천 POOL, 기록장과 메달, 업적 climb50. K.climb |
| `campus-runner.js` | 지각 직전 등교 달리기(옆으로 달리는 러너): 누르면 점프, 오래 누르면 높이. 🚧, 웅덩이, 🚲(빠름), 🐦(머리 높이, 뛰면 부딪힘), ☕ +20m. 속도 230에서 560px/s까지. 12px = 1m. 단순 봇 중앙값 845m. 캔버스 하나. K.runner {start({manual, seed}), jump(on), step(ms)}, 업적 runner800, 빙고, 기록 최고 m. |
| `campus-bowling.js` | 기숙사 복도 페트병 볼링: 위에서 본 복도, 누르기 두 번(자리, 각도). 공(질량 6)과 병(1)은 원끼리 2D 충돌(반발 .85), 병은 마찰로 멈춤, 4px 넘게 밀리면 쓰러짐. 5프레임, 점수 = 병 + 스트라이크 10 + 스페어 5(최대 100). 무작위 굴림 평균 56. K.bowling {start({manual}), press, roll(x, ang), step}, 업적 bowling10(스트라이크 누적), 빙고, 기록 최고점. |
| `campus-oddcolor.js` | 다른 색 의자 찾기: 40초, 의자 하나만 밝기가 다름(HSL, 차이 22에서 맞힐 때마다 줄어 최소 4), 줄은 2x2에서 8x8까지 3개마다 늘어남, 틀리면 3초. K.oddcolor {start({seed, manual}), pick(i), tick(s)}, 업적 oddcolor30, 빙고, 기록 최고 개수. |
| `campus-balloonwar.js` | 축제 물풍선 대전(배틀십): 7x7 운동장에 숨은 천막 4, 3, 2, 2칸을 선배와 번갈아 물풍선으로 적시기. 선배 AI 쉬움(무작위), 보통(맞힌 칸 둘레), 어려움(체크무늬 찾기, 줄 따라가기). 첫 풍선 전 🔄 다시 세우기. K.balloonwar {start({lv, seed, fast}), shoot(i), reroll()}, 퍼즐 탭, 업적 balloonwarh, 빙고, 기록 승수. |
| `campus-linkup.js` | 깃발 길 잇기(플로 퍼즐): 같은 색 깃발 둘을 끌어 길로 잇고 모든 칸을 채움. 판은 격자 전체를 지나는 길을 백바이트로 섞고 3칸 이상 토막으로 잘라 만들어 늘 풀림(5x5 5쌍, 6x6 6쌍, 7x7 8쌍). 다른 길을 가로지르면 그 길이 끊김, 힌트 2번. K.linkup {start({lv, seed}), down(i), enter(i), up(), hint(), solve()}, 퍼즐 탭, 업적 linkup7, 빙고, 기록 판 수. |
| `campus-mancala.js` | 콩알 만칼라(칼라 규칙): 구멍 여섯씩 콩 4알, 뿌리기, 내 곳간에 끝나면 한 번 더, 빈 내 구멍이면 맞은편까지 가져오기. 선배 AI 쉬움(한 번 더 수 챙김), 보통(3수), 어려움(7수 알파베타, 3수 AI에 약 2:1 우세). K.mancala {start({lv, fast}), sow(i), moves(b, p)}, 퍼즐 탭, 업적 mancalah, 빙고, 기록 승수. |
| `campus-darts.js` | 축제 다트 부스: 세로 조준선, 가로 조준선을 차례로 눌러 멈춰 던짐(손떨림 조금), 보통 다트판 점수(트리플, 더블, 불), 3라운드 9발, 라운드마다 빨라짐. 200점 이상 하루 코인. K.darts {start({manual, seed}), tap(), step(ms), score(dx, dy), throwAt(dx, dy)}, 업적 darts250, 빙고, 기록 최고점. |
| `campus-skyline.js` | 캠퍼스 스카이라인(빌딩 퍼즐): 줄마다 1~N층 하나씩, 바깥 숫자는 보이는 건물 수. 라틴 방진에서 단서를 계산하고 답이 하나로 남는 동안 지움(풀이기 확인, 4x4 단서 7개쯤, 5x5 최소). 칸 고르고 숫자, 키보드와 화살표. K.skyline {start({lv, seed}), sel(i), put(v), solve(), clues(g, N)}, 퍼즐 탭, 업적 skyline5, 빙고, 기록 판 수. |
| `campus-catch.js` | 축제 간식 받기: 쟁반을 끌어(방향키, A/D) 떨어지는 🍢 1, 🍡 2, 🧋 3점 받기, 📄 과제 종이는 하트 -1(하트 3), ⏰는 3초 느리게, 갈수록 빨라짐. 60점 이상 하루 코인. K.snackcatch {start({manual, seed}), step(ms), move(x), drop(kind, x)}, 업적 snack80, 빙고, 기록 최고점. |
| `campus-icepath.js` | 언 연못 미끄럼 퍼즐: 밀면 바위나 가장자리까지 미끄러짐, 🍵 칸에 딱 멈추면 성공. 바위 17%를 놓고 멈출 자리를 너비 우선 탐색해 가장 먼 자리를 목표로(7x7 4수, 8x8 6수, 9x9 8수 이상). 최소 수면 ⭐⭐⭐. 밀기, 방향키, 단추, 무르기. K.icepath {start({lv, seed}), slide(dx, dy), undo(), reset()}, 퍼즐 탭, 업적 icepar10, 빙고, 기록 최소 수 판. |
| `campus-yacht.js` | 요트 주사위(혼자): 주사위 다섯 개, 한 턴 세 번 굴리기(눌러서 고정), 12칸 점수표(1~6, 63 이상 보너스 35, 초이스, 포카드, 풀하우스, 스몰 15, 라지 30, 요트 50). 200점 이상 하루 코인. K.yacht {start({seed}), roll(), hold(i), pick(cat), score(dice, cat)}, 업적 yacht1, 빙고, 기록 최고점. |
| `campus-funlevels.js` | 단계 있는 카드 놀이 16개의 단계 기억(마지막 고른 단계로 열림), 이긴 단계 단추에 ✓, 처음 이기면 다음 단계를 ✨로 권하고 다음에 열 때 그 단계로, 맨 윗단계 처음 이기면 XP 50. 놀이는 start에서 K.funlv.get(id, 기본)만 부르고 이김은 각 놀이 이벤트로 안다(GAMES 표). 단계 단추 상자는 class가 -lv로 끝나야 한다. funlazy LIST 맨 앞. campus-records.js도 놀이 창 제목 아래에 다음 메달 목표 줄(.rc-goal)을 단다. |
| `campus-deadline.js` | 마감 막기(세로 쏘기): 연필 저절로 발사, 📄 📚(두 번) ⏰(빠름) 과제, 바닥에 닿으면 ❤️ 하나, ☕ 세 갈래 6초, 🍀 회복. 끌기, 화살표, A D. 하루 첫 판 XP(최대 60), 300점이면 코인 1. 늦게 받기 LIST, 빙고, 추천 POOL, 기록장과 메달, 업적 deadline1k. K.deadline |
| `campus-maze.js` | 지하 강의동 탈출(미로): 무작위 미로(고리 몇 개), 손전등 반경만 보이고 지나간 곳은 흐리게 남음. 🔑 셋 모아 🚪, 🔋는 40걸음 동안 넓게. 9, 13, 17칸. 하루 첫 탈출 XP 50(어려움 +20). 늦게 받기 LIST, 빙고, 추천 POOL, 기록장(최고 초)과 메달, 업적 maze10. K.maze |
| `campus-chosung.js` | 초성 퀴즈: 우리 학교 건물 이름(K.buildings, 안에 들어갈 수 있는 것) 셋까지와 캠퍼스 낱말 28개 중에서 다섯 문제, 영어판은 첫 글자와 빈칸. 문제마다 40초, 💡 글자 하나 열기(-8점). 하루 첫 판 XP(최대 60), 다 맞히면 코인 1. 늦게 받기 LIST, 빙고, 추천 POOL, 기록장과 메달, 업적 chosung5. K.chosung |
| `campus-tiles.js` | 사물함 정리(셋 모으기 패): 겹친 패 중 위가 빈 패만 눌러 일곱 칸으로, 같은 것 셋이면 사라짐, 칸이 차면 끝. 놓은 순서를 거꾸로 셋씩 짝지어 늘 풀림. ↶, 🔀 한 번씩. 6, 8, 10가지 x 6장. 하루 첫 성공 XP 50(어려움 +20). 늦게 받기 LIST, 빙고, 추천 POOL, 기록장과 메달, 업적 tiles10. K.tiles |
| `campus-todaypuzzle.js` | 🧠 오늘의 퍼즐(오늘 탭): 날짜 씨앗으로 모두 같은 판인 스도쿠, 전선, 미로, 불 끄기, 숫자야구 다섯. 이 창에서 연 판(모듈 game 객체가 같을 때)을 풀면 XP 15, 다섯 다면 XP 40과 코인 1. 순위 없음. 늦게 받기 LIST 맨 뒤(다섯 모듈 뒤), 빙고. K.todaypuzzle |
| `campus-funlazy.js` | 카드 미니게임 늦게 받기: memory, 2048, cook, spotdiff, typing, cheer, whack, stack, guess, omok, flap, sweeper, reflex, bricks는 index.html에 없고 이 파일의 LIST로 세계가 선 뒤 쉬는 틈에 붙인다(첫 화면 내려받기 줄이기). 붙인 뒤 K.onBuilt는 바로 실행으로 바뀐다. 새 카드 놀이도 LIST에. 테스트는 K.funlazy.done을 기다린다. K.funlazy |
| `campus-records.js` | 내 기록장: 미니게임 20가지의 내 최고 기록을 한 창에(다른 사람과 비교 없음). 칸을 누르면 그 놀이를 연다. 기록 있는 놀이 10, 20개에 한 번씩 XP. 새 미니게임은 DEF에 [놀거리 id, 모듈, 값, 단위]를, MEDAL에 [동, 은, 금, 낮을수록?] 기준을 더한다. 메달은 처음 딸 때 XP(10, 25, 60), 15초마다 확인해 한 번에 묶어 알림. 업적 gold5. K.records |
| `campus-picks.js` | 오늘의 추천 놀이: 날짜로 미니게임 셋을 골라(모두 같은 셋) 놀거리 '오늘' 탭에. 각 모듈 이벤트(hoop, memory, g2048, cook, rope, spotdiff, typing, bubbles, cheer, whack, stack, slide, band, arcade, sugang)로 세고, 셋 다 하면 하루 한 번 XP 60, 코인 2. 새 미니게임은 POOL에 [이벤트, 놀거리 id]를 더한다. 업적 picks7. K.picks |
| `campus-funmenu.js` | 🎮 놀거리 창: 놀이 모듈 단추(달리기, 사진 찾기, 빙고, 불꽃, 연, 보물 지도, 낚시, 뽑기, 퀴즈, 합주)를 아래 단추 줄 대신 한 창에 모음. 새 놀이는 K.fun.add({id, icon, t, d, fn, badge}). campus-coins.js 앞에 읽는다 2026-12-04: 이름, 설명으로 찾는 칸(영어도), 🎲 뭐 하지?(보이는 것 중 아무거나 하나 열기). 퍼즐 탭: funmenu PUZ 목록에 든 id는 cat과 상관없이 퍼즐 탭(새 퍼즐은 PUZ에 넣고 funtest funPuz 숫자를 올린다). 즐겨찾기: 칸 오른쪽 ☆(K.fun.toggleFav), 저장 "<학교id>.funfav", ★ 탭은 하나라도 있을 때만, 전체 탭에서 맨 앞. |
| `fleet-*.js`, `content/vehicles/distance.json` | 같음 | 차 모양과 먼 거리 실루엣. KAIST에서 그대로 |

## 지도 메모
- OSM 층수 정보가 거의 없어 대부분 기본값 4층. 확실한 것만 `site.json`의 `overrides`에 넣고 `python3 tools/build_campus.py`.
- 시작 자리는 OSM 정문 버스정류장에서 가장 가까운 캠퍼스 경계 안쪽으로 잡았다(정문 정보가 없는 학교는 대표 장소 앞).

## 다음 할 일
1. 그래픽: 대표 건물 전용 모델, 정문, 연못 물, 하늘과 해 위치
2. 식당 메뉴, 셔틀, 수업 시간표(공개 자료만)
3. 관악 RPG의 NPC, 멀티플레이(server/, net.js), PWA, 첫 화면 용량 검사 옮기기
4. 역할별 두 번째 이야기(시험 기간, 축제, 졸업식), 학교 이야기 더 모으기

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

## 첫 입장 흐름(2026-12-06)
- 로딩 화면이 에셋을 다 받을 때까지 머무는 동안 첫 선택을 그 안에서 받는다. `KaistLoading.ask(el)`로 넣고 `release(el)`로 뺀다. 여러 개면 하나씩(시작 고르기 campus-play.js → 역할 roles.js). 고를 것이 남아 있으면 다 받아도 닫지 않고 '준비 끝! 골라서 들어가요'.
- 로딩 화면 아래 조작 키 칩(데스크톱 WASD, Shift, Space, E, F, T / 손가락 기기 막대, 끌기, E). 3.5초 넘게 본 데스크톱 첫 방문자는 들어간 뒤 긴 조작법 카드 대신 알림 하나(`KaistLoading.taught`).
- main.js가 들어갈 때 `K.entered = true`, `K.emit("entered")`. ui.js 알림(K.toast)은 그 전에는 모았다가 들어간 뒤 0.45초 간격으로, 같은 글은 하나만, 8개 넘으면 보통 알림부터 버린다.
- 자동 시험(webdriver)에서는 역할 고르기를 로딩 안에 넣지 않는다(예전처럼 들어간 뒤 카드). 확인용 스크립트는 navigator.webdriver를 false로 덮어 쓴다.

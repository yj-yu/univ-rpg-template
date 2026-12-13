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
31곳 학교 저장소의 엔진(.js, .css, tests/, server/)은 이 템플릿과 같고 `python3 gen/sync.py <학교 폴더들>`로 옮긴다. 파일별 설명표는 `docs/ENGINE-FILES.md`(필요한 파일 이름으로 grep).

## 지도 메모
- OSM 층수 정보가 거의 없어 대부분 기본값 4층. 확실한 것만 `site.json`의 `overrides`에 넣고 `python3 tools/build_campus.py`.
- 시작 자리는 OSM 정문 버스정류장에서 가장 가까운 캠퍼스 경계 안쪽으로 잡았다(정문 정보가 없는 학교는 대표 장소 앞).

## 다음 할 일
1. 그래픽: 대표 건물 전용 모델, 정문, 연못 물, 하늘과 해 위치
2. 식당 메뉴, 셔틀, 수업 시간표(공개 자료만)
3. 관악 RPG의 NPC, 멀티플레이(server/, net.js), PWA, 첫 화면 용량 검사 옮기기
4. 역할별 두 번째 이야기(시험 기간, 축제, 졸업식), 학교 이야기 더 모으기

## 첫 입장 흐름(2026-12-06)
- 로딩 화면이 에셋을 다 받을 때까지 머무는 동안 첫 선택을 그 안에서 받는다. `KaistLoading.ask(el)`로 넣고 `release(el)`로 뺀다. 여러 개면 하나씩(시작 고르기 campus-play.js → 역할 roles.js). 고를 것이 남아 있으면 다 받아도 닫지 않고 '준비 끝! 골라서 들어가요'.
- 로딩 화면 아래 조작 키 칩(데스크톱 WASD, Shift, Space, E, F, T / 손가락 기기 막대, 끌기, E). 3.5초 넘게 본 데스크톱 첫 방문자는 들어간 뒤 긴 조작법 카드 대신 알림 하나(`KaistLoading.taught`).
- main.js가 들어갈 때 `K.entered = true`, `K.emit("entered")`. ui.js 알림(K.toast)은 그 전에는 모았다가 들어간 뒤 0.45초 간격으로, 같은 글은 하나만, 8개 넘으면 보통 알림부터 버린다.
- 자동 시험(webdriver)에서는 역할 고르기를 로딩 안에 넣지 않는다(예전처럼 들어간 뒤 카드). 확인용 스크립트는 navigator.webdriver를 false로 덮어 쓴다.

## 보관한 절
`docs/archive/HANDOFF-2026-12.md`에 옮긴 절(필요할 때만 그 절을 찾아 읽는다): 상징물과 로딩 화면, 휴대폰 성능과 살아 있는 사람(2026-12-03), 캠퍼스 랜드마크, 엔진 하나로 합치기(2026-12-03), 지도 도구 하나로(2026-12-03), 링크 미리보기와 탭 아이콘(2026-12-03), 같은 방 사람들과 어울리기(2026-12-03), 휴대폰 화면과 홈 화면 앱(2026-12-03), 자연(2026-12-03, campus-nature.js), 갈래 줄: 모든 학교 같은 화면 틀(2026-12-04, campus-dock.js/.css), Starter car access regression, Shared character rig v2, RIG-003 continuous trousers candidate.

## 2026-12-10 RIG-005 캐릭터 자산 버전 후보
- 기준 main ebe5c5513cbad1e96a87f860c010ea0bc07203c0, KAIST와 MMU의 Pages는 script v를 붙이나 실제 manifest/GLB URL은 그 값을 잃는 것을 확인. 원본과 동일한 URL 식을 Node 22에서 재현(버전 있는 manifest 단언 실패). 수정 URL 식 128개 비교 통과, 전체 수정 JS V8 문법 통과. 실제 소스를 추출하는 신규 tests/avatar-cache.cjs 및 원본 전용 rig CI 단계 추가. 동일 자산 디렉터리만 script v를 전달하고 외부/디렉터리 밖/명시적 v/무버전 개발 요청 보존.
- 실제 사용자 기기에서 발생한 구형 모델 원인은 미확정. 학교별 코드/지도/저장/멀티/GLB 및 fallback 정책은 그대로. 이번 회차 템플릿 후보만; 로컬 전체 브라우저/실제 캐시 및 고의 실패 후 재시도 미실행. 원본 rig CI 성공 확인 뒤 MMU에 소규모 이식하고 실제 PC/mobile 요청 및 모델 부착, fallback 회복 검증. KAIST 전담 변경과 조율 후 적용, WORLD 별도 호환 검증. 테스트 우회/force push 없음.

## 2026-12-10 RIG-005 수동 초기 로딩 복구 후보
- KAIST 02b53b30의 초기 manifest 재시도 UX를 공용 원본에 호환 이식. manifest 또는 첫 GLB 실패 시 꾸미기 재요청으로 원래 저장 외형을 재시도하고, 로딩 중 중복 요청/자동 팝업 재시도를 차단한다. 기존 학교별 start/preset 및 저장 규격 보존. V8에서 실제 초기 함수 및 wear의 모의 HTTP/GLB 실패-복구 검사와 변경 JS 구문 검사 통과 후 원본만 반영. 기존 URL 검사는 변경하지 않았으며 이번 로컬 V8에는 URL 전역이 없어 재실행하지 못했다. 실제 PC/mobile 브라우저 및 배포는 별도 검증 전 미완료. 자동 네트워크 재시도/학교 일괄 반영 없음.
- 추가 안전 보완: 정상 manifest 뒤 저장 GLB가 계속 실패하면 한 번의 수동 재시도 뒤에도 꾸미기 창에서 다른 부품을 선택할 수 있도록 하고, 초기 저장 외형을 취소 기준으로 보존. 영구 실패/대체 부품 복구까지 V8 모의 회귀 검사 44개 통과. 학교 적용은 실제 브라우저 검증 전 보류.

## 2026-12-12 RIG-006 보행 접지와 시선 / Foot contact and attention

- 기준 62dc879. KAIST 70a30139의 보폭 및 앉기와 KoreaWorld f67a6b78의 시선 규칙을 이식했다. 독립 발 트랙의 기준점은 변형 전 뼈대에서 구하고 지형 보정은 플레이어에게만 적용한다. 지역 퀘스트와 저장 형식은 유지했다.
- Adapted the shared GLB clips and conversation logic to the standalone campus renderer. The KoreaWorld crowd shader uses different assets, so the campus NPCs keep their own outfits, routes and existing character pool.
- 실제 남녀 모델 30/60/120 Hz, 3,360프레임, 보정 시 최대 발목 연결 오차 0.027 mm. 착석 7,200건, 시선, 목례, 대화 복귀, 캐시, 기본 리그 검사 통과. 발목 오차는 지면 미끄러짐과 별도로 측정했다.
- Local WebGL loaded the campus. The full boot test timed out taking the desktop screenshot on a shared software renderer. Verify sustained multiplayer motion and long sessions on physical touch devices.

## 2026-12-13 KoreaWorld 모션 공용화 / Shared motion controller

- Source: `yj-yu/koreaworld-rpg@04c13156ff0faea3ea36a3091f818b8f36478954:public/avatar/avatar-motion.js` (MIT; license attribution retained). Template main merge `2966fe3b43b5d1dc4457f6d3e9b3d36375e12060`, PR #1. Existing male/female Quaternius CC0 animation GLBs match the upstream SHA; no asset replacement.
- `campus-avatar.js` adds donor procedural motion as a visual-only layer for local player and nearby characters, keeping campus locomotion, ground/seat correction, wardrobe, collision, network formats and distant crowd LOD. `player.js` exposes vertical velocity without changing physics. Restore additive poses/props before subsequent mixer samples and pooling. No remote jump protocol or campus swimming state added.
- `tests/koreaworld-motion.cjs`: 15,126 sampled frames on actual male/female GLB animation rigs, finite transforms and ankle socket continuity checked, plus root/pooled cleanup. This is not proof of zero foot sliding or mesh clipping. Shared rig CI 49049366768 and 49049445910 passed, vehicle entry CI 49049445868 passed.
- Main rollout verified for 30 campuses: UOS, pnu, kyungpook, chonnam, jbnu, chungnam, kangwon, gnu, cbnu, jejunu, seoultech, pknu, inu, kmou, kongju, changwon, kumoh, hanbat, gknu, kunsan, mokpo, sunchon, ut, hknu, mmu, knue, knsu, gist, dgist, unist. Checked matching existing engine/assets, atomic commits, expected head, no force push. MMU's camera change preserved. At checkpoint 16 Pages successes, 14 queued; per-school browser QA pending/in progress. Do not claim physical mobile or final visual QA complete.
- Remaining independent adapters: gwanak-rpg, kaist-rpg, postech-rpg, uw-rpg. Preserve their existing gameplay/graphics and test separately before main. Confirm actual browser QA and performance before expanding full avatar appearance changes. Merged branch `avatar/koreaworld-motion-20261213` cleanup requires branch-delete access (not exposed in this connector).

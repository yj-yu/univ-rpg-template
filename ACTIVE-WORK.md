# ACTIVE WORK

- RIG-006 (2026-12-12) 공용 보행, 발목, 시선 회귀 통과. 실제 휴대폰과 멀티플레이 장시간 검증은 남음.
- RIG-006 shared motion checks passed. Physical mobile and multiplayer soak testing remains open. See HANDOFF.md.

- RIG-003 P0, verify: 보행 및 달리기 중 골반과 허벅지가 분리돼 보이는 사용자 재보고.
- 기준 fa4242244adff4ca2b2bf2e354613672dbf64bfa. 기존 관절 중심 수치 검사는 외관을 보장하지 않음.
- 후보: 플레이어/멀티 캐릭터의 닫힌 스킨 바지, 기존 관절 재사용, cadence 완화. 군중 인스턴싱 유지.
- 실제 Three.js 수치: {"poses":975,"vertices":614,"triangles":1224,"nonManifoldEdges":0,"maxStretch":2.592393547073475,"normalStretch":2.064941335393638,"maxEdge":0.16899999976158142,"maxDetails":{"a":[2.669730059226327e-17,0.7250000238418579,-0.12700000405311584],"b":[0,0.7042945027351379,-0.12267258018255234],"len":0.05483664288636858,"rest":0.021152900549483728,"pose":"seat 12"},"maxLenDetails":{"a":[0.16899999976158142,0.875,6.7967896513446e-18],"b":[0,0.875,0],"len":0.16899999976158142,"rest":0.16899999976158142,"pose":"gait false 0 0"},"instancedHasSkin":false}.
- 다음: 실제 PC/모바일 보행·달리기·점프·승하차 장면과 GPU/멀티 회귀 검증. WORLD 구형 리그 호환 이식. 아직 전체 배포하지 않음.
- 보호: 학교별 지도/저장/멀티 규격. 기존 정상 공개판 유지.
- 공용 운영 https://github.com/yj-yu/univ-rpg/blob/main/docs/CONTEXT-CHECKPOINTS.md 및 WORK-QUEUE.md. 상세 검증 기록은 HANDOFF/Git.

- 최신 P0: KAIST 포함 전체 캐릭터 개선. 특정 담당 영역 제한 해제. 기존 후보와 외부 스켈레탈 모델/모션을 실제 화면 및 성능 기준으로 비교한다.

## RIG-005 / RIG-004 P0 — 2026-12-05, 검증 대기 / verify
- 대학 원본 기준 main 76a64e1478ff6ff5841afef76bee5f3576f62705; 허브 games.json 34개(공용 30, 별도 4), KAIST 원본 main 25dcc875233b6e20c8f3180c88c7ab72ab26b7f8. 두 repo 열린 PR 조회 0. 변경 범위: 이번 회차는 체크포인트만, 엔진/에셋/학교 데이터/저장/배포 변경 없음.
- KAIST Pages 47488619917 build 145575975221의 실제 browser smoke 로그 PASS tests/avatar-browser.js, deploy 145576775561 성공. 마지막 확인 성공 공개 SHA 25dcc875233b6e20c8f3180c88c7ab72ab26b7f8. Chromium W/Shift 걷기/달리기, 모바일 터치, 여성 헤어와 색, 잘못된 부품 슬롯의 encode/decode 및 손상 저장 복구, 근거리 NPC 확인. 서버 off, 실제 두 클라이언트/점프/승하차/주행/모바일 FPS 미검증. 캡처 artifact 15919508088 등록 확인, 이번 회차 이미지 직접 열람 미실시. 대학 원본 최근 Pages 47484828965 build/deploy skipped(성공 배포로 계산하지 않음).
- 공용 차량 기존 실제 경북대 지도 회귀 47388220443 job 145234216309 로그: E 및 터치 승하차 PASS, 하차 blocked=false, occupied=false. 정차 검사이며 최신 리깅 조합이나 주행 검사 아님.
- 이식 사전검토: KAIST campus-avatar.js blob 5149721e79c0ba65f95aec6aa0b48b423fe1bd8a는 figure 숨김, propAnchor, K.avatarCrowd를 사용. 대학 combat.js 46eb4ca2e66a1bd374f01ad6dd432ebb293c2010에는 원본의 avatarCrowd 인스턴스 숨김 분기가 없어 NPC 이중 표시 위험. 대학 campus-style.js는 기존 torso 아래 소품을 붙이고 재적용하므로 figure 숨김 시 기존 업적 소품이 가려질 위험. 기존 학교별 style 저장 및 look 규격을 보존한 최소 연결부 필요. 새 GLB 렌더 모듈 단독 복사 금지.
- 다음 한 가지: KAIST 원본 담당 회차에서 실제 새 캐릭터의 E/터치 승하차와 점프 회귀를 확인(동시 수정 피함). 이후 동일 donor SHA의 에셋/모듈과 최소 군중/소품 어댑터를 대학 원본에서 브라우저 검증하고 경북대 소규모 적용. 모바일 성능과 두 클라이언트 외형은 전체 전파 전 별도 게이트. 미검증 전파 없음.
- 증거: https://github.com/yj-yu/kaist-rpg/actions/runs/47488619917 , https://github.com/yj-yu/univ-rpg-template/actions/runs/47388220443

## RIG-005 / RIG-004 — 2026-12-05 다음 호환 패치 / verify
- 기준 대학 원본 a32c61bf8c494c99e55e0a4ad91cec19ad2d61ff, KAIST 8c9e09c1aacee5e77fdde231311005413adcdfac. 허브 34개, 대학 원본 열린 PR 0. 병행 커밋 98d50f0/a53ae6e에서 모듈형 캐릭터, 군중 숨김 및 소품 연결이 이미 들어옴. GLB/manifest/라이선스/로더 blob 90개 모두 원본과 동일.
- KAIST Pages 47493668137 실제 avatar-browser.js PASS(분수 DPR, 높이 변경 포함), build/deploy 성공. 마지막 확인 공개 SHA 8c9e09c1aacee5e77fdde231311005413adcdfac. 캡처 15921602806 존재, 직접 열람 미실시. 대학 수치 CI 47491514808: 관절/스킨 각 975 자세, nonManifoldEdges=0, stretch=2.59239. 대학 Pages 47494242842 skipped.
- 기존 대학 미리보기에서 DPR 1.25/1.5 연속 8프레임 버퍼 재할당, DPR 1/1.75/2 높이만 변경 시 갱신 누락을 실제 분기와 모의 렌더러로 재현. KAIST의 통과판과 동일한 CSS 폭/높이 비교 분기 및 기존 브라우저 회귀를 선택 이식. 5 DPR 25개 단언, 두 JS 문법 검사 통과(커넥터 JS 실행). 변경 SHA는 이 문서와 함께 저장한 Git 커밋 참조. 대학 자체 브라우저 미실행, 학교 공개판 미변경.
- 보호: 기존 학교별 저장/지도/차량/멀티/입력, 정상 공개판 및 병행 변경. CI 설정 미변경. 새 세션 초기화 확인 없음.
- 다음: 실제 대학 표본 브라우저로 새 리그와 DPR 회귀, 이후 승하차/점프/두 클라이언트/실기기 성능 확인 전 일괄 전파 금지. https://github.com/yj-yu/kaist-rpg/actions/runs/47493668137

## RIG-005 / QA-001 P0 — 2026-12-05, verify
- 기준 main b14b6c573552477b8a0557643a73f63a068ebbfe, 원본 avatar blob c2f2e7020a8f5b564f016e433d4352ce5bc433ab, KAIST e202b8a548e94070b8d464e0ab18db475abc1951의 avatar/test blob 동일. 변경 SHA는 이 체크포인트와 함께 기록된 커밋 참조. 허브 34개, 템플릿 및 경북대 열린 PR 0.
- 실제 KAIST Pages 47504441027: avatar browser/build/deploy 성공, desktop/mobile wardrobe persisted와 PASS 로그 확인. 47499035985 실패는 신발 테스트 locator timeout, 이후 수정판 성공. 경북대 cbaff2e0de2731b3d9976a604ab70b818c356397 Pages 47502831812 성공이나 브라우저 단계 없음. 차량/player/UI/combat blob은 템플릿과 동일, avatar는 이전 72812fcf. 템플릿 47504597100 build/deploy skipped. 공용 기존 E/터치 정차 승하차 47388220443 실제 단계 성공, 새 캐릭터 주행/점프와 별개.
- 결함: native dialog close 이벤트가 지연되는 동안 취소 직후 다시 열면 새 세션의 draft/카메라/소품 복원 상태가 이전 이벤트에 의해 덮어써짐. 로컬 Chromium Playwright의 실제 dialog와 원본/수정 콜백, 모의 비동기 캐릭터 로드/카메라/소품으로 원본 실패(취소 외형 잔존, 카메라 거리 6 대신 원래 9 복원 실패), 수정 통과(두 번 취소 후 외형/소품/카메라 원복)를 확인. 변경 JS 두 파일 구문 검사 통과. 기존 avatar-browser에 실제 게임 즉시 취소/재열기 회귀 추가, 아직 전체 게임 실행 안 됨(GitHub DNS 제한).
- 변경 범위는 템플릿 후보와 기존 테스트만. 학교별 저장키/지도/차량/멀티/에셋/워크플로/스케줄 보존, 대학 및 KAIST 공개판 변경 없음. 신규 브라우저/실기기/FPS/두 클라이언트/점프 및 승하차 검증 전 추가 전파 금지. 다음 한 가지: 기존 실제 게임 브라우저에서 이 회귀를 검증하고 통과한 동일 모듈만 표본 대학 적용. 새 세션 초기화 확인 없음.

## RIG-005 / QA-001 P0 — 2026-12-05, verify
- 기준 대학 main c407981e64115bb8680a4e790575a7c96f63123e, KAIST 7196022ebb0166e6c935f2d0cc6cbfbab47dffe3; 허브 34개, 템플릿/경북대 열린 PR 0. KAIST Pages 47509051599 실제 avatar-browser.js PASS 및 build/deploy 성공, 마지막 확인 공개 SHA 7196022ebb0166e6c935f2d0cc6cbfbab47dffe3. 경북대 02267a91d1f4a885fa9a06702377866cfdc8b5ab Pages 47506592207 성공이나 실제 브라우저 단계 없음. 템플릿 Pages 47506623421 build/deploy skipped. 기존 공용 정차 E/터치 승하차 47388220443 단계 성공, 주행 및 신규 리그 조합 미검증.
- 미리보기 포인터 경합: 원본 핸들러에서 두 번째 손가락이 회전 소유권을 빼앗고 다른 손가락의 취소로 첫 drag가 해제됨. KAIST에서 실제 브라우저 통과한 포인터 소유권 분기와 캔버스 종료 초기화, 기존 브라우저 테스트의 실제 캔버스 이벤트 검사를 선택 복제. 원본/수정 핸들러 모의 13개 단언 및 두 JS 구문 검사 통과(커넥터 JS 실행). 기존 즉시 취소/재열기 수정 및 테스트 보존. 변경 SHA는 이 문서와 함께 기록한 Git 커밋 참조.
- 보호: 학교별 저장키/지도/차량/멀티/에셋/워크플로/스케줄 및 기존 공개판. 로컬 GitHub DNS 제한으로 템플릿 전체 게임 브라우저 미실행, 캡처 직접 확인/실기기 FPS/두 클라이언트/점프 및 승하차 미검증. 신규 배포 및 대학 전파 없음. 다음 한 가지: 기존 실제 게임 브라우저에서 즉시 재열기와 포인터 회귀를 함께 검증한 뒤 소수 호환 대학에 선택 적용. 새 세션 초기화 확인 없음.

## RIG-005 / QA-001 P0 — 2026-12-05, verify
- 기준 대학 main 5b15e531d8aafb602f9b133c3b92211a8fca3dc5, KAIST 5fef64ab74c72647dfeff1e6f884731fe244f5f4; 허브 games.json 34개, 대학 원본 열린 PR 0. KAIST Pages 47514268115 실제 avatar-browser.js desktop/mobile PASS 로그, build/deploy 성공(마지막 확인 공개 SHA 5fef64ab74c72647dfeff1e6f884731fe244f5f4). 대학 원본 Pages 47511425166 두 job skipped; 경북대 02267a91d1f4a885fa9a06702377866cfdc8b5ab Pages 47506592207 성공, 브라우저 단계 없음. 기존 공용 E/터치 정차 승하차 47388220443 실제 검사 성공, 신규 리그 주행 검증과 별개.
- 결함: 동일 부품 조합 풀 4개 초과 시 일반 Mesh인 교체 헤어까지 skeleton.dispose 호출하여 TypeError. 실제 대학 release 원본에서 KAIST 회귀의 혼합 메시 모형으로 재현. 실제 브라우저 통과 donor와 동일한 optional chaining 한 줄 및 checkAvatarRelease 회귀만 복제. 수정 후 8개 단언 및 두 JS 구문 통과(커넥터 JS 실행); 대학 기존 즉시 재열기/포인터 테스트 보존. 변경 SHA는 본 체크포인트와 같은 Git 커밋 참조.
- 보호: 기존 학교별 지도/저장/차량/멀티/에셋/워크플로/스케줄, 다른 담당 변경 및 정상 공개판. 로컬 GitHub DNS 실패로 전체 대학 브라우저 미실행, 새 캡처 직접 검토/실기기 FPS/두 클라이언트/점프/승하차 미검증. 학교 공개판 변경 및 전파 없음. 다음 한 가지: 표본 대학에서 기존 전체 avatar-browser 실제 검증 후 호환 패치만 적용. 새 세션 초기화 확인 없음.

## RIG-005 / QA-001 P0 — 2026-12-05, verify
- 기준 대학 main e9a3181305895a410a056f313ab282d84f9014b3, KAIST donor b53759ebaa90f76e3274c1df054186a009020cfd; 허브 34개, 대학 원본 열린 PR 0. KAIST Pages 47518948428 실제 Chromium desktop/mobile avatar-browser.js PASS 및 build 성공, deploy 미완료. 마지막 확인 공개 SHA d371ade8bfe488e4ff89e94e9b606151eb4232d6. 대학 원본 Pages 47518669892 build/deploy skipped; 경북대 7c7227f1fa92495ee60fbf20bf9ac89cf2b362c1 Pages 47516868950 성공, 실제 브라우저 단계 없음. 이전 공용 정차 E/터치 승하차 47388220443 실제 로그 PASS, landed/blocked=false/occupied=false, 신규 리그 주행 검증과 별개.
- 결함: wear가 인스턴스 자체를 sameParts에 전달하여 색/얼굴 변경에도 모델과 믹서를 교체한다. donor의 한 줄 수정과 기존 브라우저 검사 내 모델/믹서 동일성 단언 2개만 선택 이식. 실제 원본/수정 wear 및 sameParts 함수 추출, 모의 모델 5개 조건씩 검사: 원본 색/얼굴 실패, 수정 5개 모두 통과(색/얼굴 재사용, 헤어/상의/최초 생성은 교체); 두 JS 구문 통과(커넥터 JS). 템플릿 고유 avatarBake의 재질 시그니처 변경 감지 코드는 보존, 색 갱신과 굽기 실제 화면은 미검증. 변경 SHA는 본 체크포인트와 같은 Git 커밋 참조.
- 보호: 학교별 지도/저장/차량/멀티/에셋/워크플로/스케줄 및 기존 공개판. 로컬 git ls-remote에서 GitHub DNS 실패 재확인, 전체 브라우저/시각 QA/실기기 FPS/두 클라이언트/점프 및 승하차 미검증. 학교별 배포나 전파 없음. 다음 한 가지: 공용 템플릿 실제 게임 브라우저에서 재색칠 및 baked 재질 갱신을 검증하고 호환 표본에만 적용. 새 세션 초기화 확인 없음.

## RIG-005 / QA-001 P0 — 2026-12-05, verify
- 기준 대학 main 140392485daa7a6f3da06dee81f4077dc9f92b06, KAIST donor 80cc54511be0e6bedcc7052d9e793c6971070702; 허브 34개, 대학 원본 열린 PR 0. KAIST Pages 47525011117 실제 Chromium desktop/mobile avatar-browser.js PASS 로그 및 build/deploy 성공(마지막 확인 공개 SHA 80cc54511be0e6bedcc7052d9e793c6971070702). 대학 원본 Pages 47525582904 및 47519814467 build/deploy skipped. 기존 경북대 정차 E/터치 승하차 47388220443 실제 로그 PASS, 하차 landed/blocked=false/occupied=false; 신규 리그 주행과 별개.
- 결함: 보행자용으로 그림자가 꺼진 재사용 인스턴스가 플레이어에게 돌아와도 기존 그림자 상태를 유지하고 외투 셸에는 역할별 그림자 제한이 누락된다. 검증된 donor의 setAvatarShadows, 풀 재사용 분기, 군중 역할 분기 및 기존 브라우저 테스트의 checkPooledShadows만 선택 이식. 실제 원본 풀 분기 실패 재현, 수정 후 60개 단언 및 변경 JS 2개 구문 통과(커넥터 JS, 모의 메시). 대학 고유 avatarBake는 release 시 unbake 후 풀로 반환하고 새 역할 설정 후 굽는 기존 순서 보존; 실제 baked 화면/FPS 미검증. 변경 SHA는 본 체크포인트와 같은 Git 커밋 참조.
- 보호: 학교별 지도/저장/차량/멀티/에셋/워크플로/스케줄, 다른 담당 변경 및 정상 공개판. 로컬 git ls-remote GitHub DNS 실패 재확인으로 전체 게임 브라우저/시각 QA/실기기 FPS/두 클라이언트/점프 및 승하차 미검증. 학교별 전파 없음. 다음 한 가지: 표본 대학의 실제 브라우저에서 풀 재사용 및 baked 그림자 회귀를 확인 후 호환 파일만 적용. 새 세션 초기화 확인 없음.

## RIG-005 / QA-001 P0 — 2026-12-05, verify
- 기준 대학 main 3da7f70658fe6269f051a21e22e291d781e329d1, KAIST donor 05600b270ba4d84b70a7baacda4f8f2229627a7a; 허브 games.json 34개, 대학 원본 열린 PR 0. KAIST Pages 47530291931 실제 Chromium desktop/mobile avatar-browser.js PASS 로그와 build/deploy 성공(마지막 확인 공개 SHA 05600b270ba4d84b70a7baacda4f8f2229627a7a). 대학 원본 Pages 47531182366 build/deploy skipped. 기존 실제 경북대 지도 정차 E/터치 승하차 47388220443 PASS 로그 재확인, 신규 리그 주행과 별개.
- 결함: 부품 조합당 4개 제한만 있어 서로 다른 80개 조합 반환 시 기존 8개 포함 유휴 리그 88개 유지. 검증된 donor의 전체 24개 상한/빈 키 삭제 및 기존 해제 회귀만 선택 이식. 원본 88 != 24 실패, 수정 donor 회귀 15개 단언 통과, 대학 고유 unbake 호출 및 초과 skeleton/mixer 해제 모의 34개 단언 통과. 변경 JS 2개 구문 통과(커넥터 JS 실행). 기존 unbake 순서 보존, 상한은 donor와 동일한 초기값. 변경 SHA는 이 체크포인트와 함께 기록한 Git 커밋 참조.
- 보호: 학교별 지도/저장/차량/멀티/에셋/워크플로/스케줄 및 기존 공개판. 로컬 git ls-remote GitHub DNS 실패로 전체 대학 게임 브라우저, 실제 메모리/FPS, 시각 QA, 두 클라이언트/점프/승하차 미검증. 학교별 전파 없음. 다음 한 가지: 호환 표본 실제 브라우저에서 장시간 외형 변경/군중 리그 재사용 및 메모리 회귀 확인 후 선택 적용. 새 세션 초기화 확인 없음.

## RIG-005 / QA-001 P0 — 2026-12-06, verify
- 기준 대학 main efbe429be0d3494dc93bdcdbd48d3e3845d700e8, KAIST 검증 donor a70777f1585969d93a54b14492ccfb4be0530f47; 허브 games.json 34개, 대학 원본 열린 PR 0. KAIST Pages 47535803223 실제 desktop/mobile avatar-browser.js PASS 로그 및 build/deploy 성공, 마지막 확인 공개 SHA는 donor. 신규 KAIST e31917b의 47541858740 queued. 대학 원본 Pages 47538893056 build/deploy skipped. 기존 경북대 실제 E/터치 정차 승하차 47388220443 PASS, landed/blocked=false/occupied=false, 새 리그 주행과 별개.
- 결함: 머리 묶음 교체 시 직접 생성한 geometry와 과잠 배지 교체 시 개별 material 해제 누락. 동일 소유권 구조 확인 후 donor의 dropOwnedAppearance 및 paint/release 분기와 기존 회귀 선택 이식. 원본 실패 재현(old hairstyle geometry must be released), 수정 후 소유권 20, 기존 풀 15, 그림자 60, 대학 고유 unbake 순서 2, 총 97개 단언 및 두 JS 구문 통과(실제 함수/모의 객체, 커넥터 JS 실행). 공유 도형/재질/텍스처, 유휴 풀 첨부물, 대학 고유 unbake와 재질 훅 유지. 변경 SHA는 이 체크포인트와 같은 Git 커밋 참조.
- 보호: 학교별 지도/저장/차량/멀티/에셋/워크플로/스케줄 및 정상 공개판. 로컬 git ls-remote GitHub DNS 실패 확인, 전체 대학 브라우저/실제 GPU 메모리 및 FPS/시각 QA/두 클라이언트/점프 및 승하차 미검증. 학교별 전파 없음. 다음 한 가지: 호환 표본의 실제 게임에서 새 리그 장시간 꾸미기와 이동/승하차를 검증. 새 세션 초기화 확인 없음.

## RIG-005 / QA-001 P0 — 2026-12-06, verify
- 기준 대학 main f48fe5a6bb4f5f800ec097badce3517934fb2cf8, KAIST 검증 donor 5ea9df2479af17c3bebe9a37715abbca7be09a6d. 허브 games.json 34개, 대학 원본 열린 PR 0. KAIST Pages 47547987809 build/실제 Chromium desktop/mobile avatar-browser.js PASS 로그와 deploy 성공(마지막 확인 공개 SHA donor). 신규 KAIST f08623d Pages 47553054882 queued. 대학 원본 Pages 47551950649 build/deploy skipped(템플릿 전용 조건). 경북대 과거 차량 검사 run 47388220443은 이번 조회 404, 과거 기록만 유지.
- 결함: 프로필 저장 예외에도 옷장을 닫아 성공처럼 표시, 보조 intro 쓰기 예외는 이미 성공한 프로필 저장을 실패 처리, 기존 아바타가 남은 로드 실패는 status만으로 오인. donor의 persist/확인 핸들러/로드 안내 및 기존 테스트의 저장 예외 회귀만 선택 이식. 실제 원본 함수 실패 재현, 수정 후 신규 13개 및 기존 풀/소유권/그림자 포함 108개 모의 단언, JS 2개 구문 통과(커넥터 JS 실행). 저장 실패 시 한영 안내와 재시도, 기존 저장키/외형 규격 유지. 변경 SHA는 이 체크포인트와 함께 기록한 Git 커밋 참조.
- 보호: 학교별 지도/저장/차량/멀티/에셋/워크플로/스케줄, 병행 그래픽 변경 및 정상 공개판. 로컬 GitHub DNS 실패로 전체 대학 게임 브라우저, 실제 시각/FPS, 두 클라이언트/점프/승하차 미검증. 학교별 전파 없음. 다음 한 가지: 호환 표본의 실제 게임에서 저장 실패 후 재시도 및 이동/승하차 검증. 새 세션 초기화 확인 없음.

## RIG-005 / QA-001 P0 — 2026-12-06, verify
- 기준 대학 main 7c29c6000e319dfafe9be7fb04a5190c5a6dab31, KAIST donor f08623dc33b9110115d6638f414cba66ed217c37. 허브 games.json 확인, 대학 원본 열린 PR 0. KAIST donor Pages 47553054882 실제 Chromium desktop/mobile avatar-browser.js PASS 로그 및 build/deploy 성공. 최신 KAIST 6e37990921a7ce8e60eeb008ab9b2e36f4a07e6d Pages 47559341391 실제 browser 단계와 deploy 성공(마지막 확인 공개 SHA). 대학 원본 Pages 47554188810 및 47557849423 build/deploy skipped.
- 원격 차량 탑승자의 일반 NPC 후보 오분류 및 퇴장한 사용자 리그/대기 외형 누수: donor의 후보 분리와 로컬 netPeerRemoved 이벤트 및 회귀 검사 선택 이식. 대학 전용 farReady 상태를 모의 테스트에 추가하고 drawFar의 원격 사용자 별도 경로/기존 avatarBake 및 원거리 최적화 보존. 원본 실패 재현, 수정 후 19개 단언(실제 함수와 모의 객체), 변경 JS 3개 구문 통과(커넥터 JS). 변경 SHA는 이 체크포인트와 함께 기록한 Git 커밋 참조.
- 보호: 학교별 저장키/지도/차량/서버 메시지/에셋/워크플로/스케줄, 병행 그래픽 변경 및 정상 공개판. 로컬 git ls-remote DNS 실패, 공용 전체 브라우저/실제 두 클라이언트/실기기 FPS/주행/점프 미검증. 학교별 전파 없음. 다음 한 가지: 기존 실제 게임 두 클라이언트에서 접속/차량/퇴장과 원거리 렌더 회귀 검증. 새 세션 초기화 확인 없음.

## RIG-005 / QA-001 P0 — 2026-12-06, verify
- 기준 대학 main 3803cec45c018569f612d0ccdd0b139e3d0849b4, KAIST donor 6e37990921a7ce8e60eeb008ab9b2e36f4a07e6d. 허브 games.json 34개, 대학 원본 열린 PR 0. 병행 랄프 작업 큐 변경만 확인 후 최신 main 재검증. KAIST donor Pages 47559341391 실제 desktop/mobile avatar-browser.js PASS 로그 및 build/deploy 성공, 최신 KAIST 9807d99e41687a1806f73a695ecd5ab7667a2739 Pages 47564584410 동일 단계와 실제 로그 성공(마지막 확인 공개 SHA). 이전 대학 원본 Pages 47566060967 build/deploy skipped.
- 외형 비동기 로딩 중 원격 사용자 승차/부품 변경 경합: 검증된 donor의 dress 분기 및 기존 peer lifecycle 확장 회귀만 선택 이식. 완료 직전 접속 객체/차량/가시성/부품 재검사, 같은 부품이면 최신 색상/표정 적용. 원본 실패 재현(a completed load must not dress a seated peer), 수정 후 실제 함수+모의 객체 30개 단언, JS 두 파일 구문 통과(커넥터 JS 실행). farReady 및 기존 원거리 렌더 최적화 유지. 변경 SHA는 이 체크포인트와 함께 기록한 Git 커밋 참조.
- 보호: 학교별 저장/지도/차량/멀티 메시지/에셋/워크플로/스케줄 및 정상 공개판. 로컬 GitHub DNS 실패 재확인. 공용 실제 전체 게임/두 클라이언트/주행/점프/실기기 FPS 및 새 CI 미검증. 학교별 전파 없음. 다음 한 가지: 호환 표본 실제 두 클라이언트 승차/외형 변경/퇴장 회귀 확인. 새 세션 초기화 확인 없음.

## RIG-005 / QA-001 P0 — 2026-12-06, verify
- 기준 대학 main 7e9430dba902121fdd7ca8b468a1c8482ade10a1, 검증 KAIST donor 9807d99e41687a1806f73a695ecd5ab7667a2739; 허브 34개, 템플릿 열린 PR 0. KAIST Pages 47564584410 실제 desktop/mobile avatar-browser.js PASS 로그와 build/deploy 성공(마지막 확인 공개 SHA donor). KAIST 최신 cd4c6ca Pages 47571251223 진행 중. 템플릿 이전 47566353531/47567959003 build/deploy skipped. 기존 경북대 실제 키보드/터치 승하차 47388220443 단계 성공, 신규 리그 주행과 별개.
- 결함: 옷장 render에서 replaceChildren으로 화살표 초점 소실, Enter 이후 Space로 반복 선택 불가. 검증 donor의 초점 캡처/활성 동일 버튼 복원 분기 및 실제 브라우저 회귀만 선택 이식. 로컬 Chromium 최소 dialog에 동일 분기 적용 전 한 번만 활성화 재현, 수정 후 Enter/Space, 역방향, 비활성/제거 버튼 포함 7개 단언 통과. JS 두 파일 구문 통과(커넥터 JS 실행). 전체 옷장 게임 테스트는 donor에서만 실행 확인. 변경 SHA는 본 체크포인트와 함께 기록한 Git 커밋 참조.
- 보호: 학교별 지도/저장/차량/멀티/에셋/워크플로/스케줄과 병행 변경, 정상 공개판. 로컬 git ls-remote GitHub DNS 실패; 공용 전체 브라우저/시각 QA/두 클라이언트/실기기 FPS/점프/주행 미검증. 학교별 전파 없음. 다음 한 가지: 공용 표본 실제 게임에서 옷장 키보드 및 이동/승하차 회귀 확인. 새 세션 초기화 확인 없음.

## RIG-005 / RIG-004 / QA-001 P0 — 2026-12-06, verify
- 기준 대학 main 0bae4488696d2127294d9a4f2f41d003e9f1368a, 목포해양대 d80bd88120026b427c24f6ae1bd8edf1131d467a, KAIST 7570400e3c6e3a86860fa7457a198a9811f0d9fc. 허브 games.json 확인, 대학 원본/목포해양대 열린 PR 0. KAIST 11개 열린 PR은 수정하지 않음.
- 신규 증거: KAIST Pages 47576400865 실제 desktop/mobile avatar-browser.js PASS 로그 및 build/deploy 성공. artifact 15955794473 ZIP을 내려받아 실제 걷기, 달리기, 모바일 이동 캡처 3장 직접 열람: 해당 자세에서 뚜렷한 골반/허벅지 분리 없음. 전체 모션 주기 및 모든 의상/실기기 FPS/두 클라이언트는 미검증. 마지막 확인 성공 KAIST 공개 SHA 위와 같음.
- 목포해양대 Pages 47573661665 build/deploy 성공, 실제 브라우저 단계 없음. 공개 artifact 15955690586 ZIP을 내려받아 로컬에서 압축 해제, campus-avatar, campus-avatarbake, player, combat, net, vehicles, ui 7개 실제 배포 파일의 git hash-object가 해당 학교 및 대학 원본 blob과 모두 동일. node --check 7개, JSON 파싱 6개 통과. 공개 SHA 위와 같음. 템플릿 Pages 47577521538 build/deploy skipped. 이전 경북대 실제 E/터치 정차 승하차 47388220443 PASS 로그 및 하차 landed/blocked=false/occupied=false 확인(신규 리그 주행은 별개).
- 차단: GitHub DNS 제한 외에도 로컬 Chromium에서 localhost 및 127.0.0.1 서빙/오프라인 파일 응답 시 ERR_BLOCKED_BY_ADMINISTRATOR, 실제 부팅/이동/점프/옷장/승하차 검사 시작 불가. 동일 환경 재시도 금지, 아카이브 다운로드는 가능. 다음 한 가지: 허용된 기존 CI/브라우저 환경에서 공개 표본의 실제 이동/옷장 및 승하차 검증. 전체 전파 보류. 새 세션 초기화 확인 없음.
- 변경: 실제 QA 증거 체크포인트만(본 Git 커밋 참조). 게임 코드/지도/저장/에셋/차량/멀티/워크플로/스케줄 및 학교별 정상 공개판 보존.

## QA-001 P1 / RIG-005 P0 — 2026-12-06, verify
- 기준 공용 main 984dcba5b65cc3c726bc2eb771d3dcdd3ff0df36, 목포해양대 be43236d534ca3c5bc2a492f071377429739ea12, KAIST donor 7570400e3c6e3a86860fa7457a198a9811f0d9fc. 허브 34개, 공용/목포해양대 열린 PR 0. KAIST Pages 47576400865 실제 Avatar browser 단계/build/deploy 성공, 목포해양대 47577603736 build/deploy 성공(브라우저 단계 없음), 공용 47583046845 skipped. 이전 경북대 차량 run 47388220443 이번 조회 404. P0 실제 게임 검사 차단은 위 항목과 동일, 동일 환경 재시도 없음.
- 실제 MMU와 공용 rpg.js blob 95e1b63eec835bf8c366988f1d42aabf1231852a에서 퀘스트 완료 이벤트 직후 중단하면 완료 표식만 저장되고 30 XP 유실(20/50), 재방문에도 복구되지 않음. KAIST donor의 awardXP 및 재방문 복구와 기존 회귀를 학교 설정용으로 선택 이식. 원본 실패, 최종 27개 모의 단언 및 JS 두 파일 구문 통과. 같은 변경의 후보를 실제 MMU 지도/학교/사실 데이터로 25건물/12퀘스트/1785 XP, 재로드 및 중단 재개 후 동일 XP 검증(커넥터 JS, 모의 저장소). 학교 저장키/보상/이벤트 순서/확장 원장 유지. 이미 누락된 XP는 추정 지급하지 않음. 변경 SHA는 본 Git 커밋 참조.
- 공용 후보만 변경, 기존 학교 공개판/지도/캐릭터/차량/멀티/워크플로/스케줄 보호. 다음 한 가지: 허용된 실제 브라우저에서 표본 이동/옷장/승하차와 저장 회귀 검증 후 호환 패치 선택 적용. 신규 CI 및 실제 학교 브라우저 미확인. 새 세션 초기화 확인 없음.

## QA-001 P1 / RIG-005 P0 — 2026-12-06, verify
- 기준 대학 원본 182fcffccd7ffcfa2537bd7385d2539aa7f6d411, KAIST donor 09b1a4aa04a557a05d09ecafbd0f88065d086a6f. 허브 games.json 34개, 대학 원본 열린 PR 0. KAIST Pages 47587645389 실제 desktop/mobile avatar-browser.js PASS 로그 및 build/deploy 성공(마지막 확인 공개 SHA donor). 대학 원본 이전 47586913211 및 퀘스트 수정 47583471817 build/deploy skipped. 경북대 기존 실제 정차 E/터치 승하차 47388220443 PASS 로그, 하차 landed/blocked=false/occupied=false 재확인(신규 리그 주행 검증 아님).
- 공용 multiplayer-menu.js 22672a5b7bca50df16dbeaec369800f706ce33c4: 빠른 접속 실패 시 서버/방 입력이 접힌 details 안에 남으며, 외부 net.join 실패 시 이전 방/서버가 표시됨. KAIST의 native invalid, connecting 동기화, error 복구 분기만 복제. 누락 서버 및 잘못된 폼의 새 방 자동 초대 의도도 초기화. 기존 24자 방 코드, 20자 이름, UNIV_SERVER, 저장/네트워크 API 유지. 실제 코드의 모의 DOM 회귀 20개 중 12개 실패 재현, 수정 후 20개 통과 및 두 JS 구문 통과(커넥터 JS 실행). 변경 SHA는 본 Git 커밋 참조.
- 보호: 학교별 지도/저장/차량/캐릭터/멀티 서버 규격/워크플로/스케줄 및 병행 그래픽/작업 큐 커밋. 이전 브라우저 접근 차단 기록에 따라 동일 환경 전체 게임 재시도 없음. 실제 두 클라이언트/네이티브 DOM/모바일 FPS/점프/주행 및 새 CI 미검증. 학교 전파 없음. 다음 한 가지: 허용된 기존 브라우저 환경에서 실제 게임의 이동/옷장/승하차 및 멀티 접속 복구 확인. 새 세션 초기화 확인 없음.

## QA-001 P1 / RIG-005 P0 — 2026-12-06, verify
- 기준 공용 main df46f64a4564f18cf1aec4fc863eadfec791559f, KAIST donor 7e0951b87e65ca1ce56e4fab00ed2f64e61a6383, 목포해양대 a907d5beea89eebe130ebb96b663499f9a33e733. 허브 games.json 34개, 공용 열린 PR 0. KAIST Pages 47592389981 실제 avatar-browser.js PASS 로그 및 build/deploy 성공(마지막 확인 공개 SHA donor). MMU Pages 47592214620 build/deploy 성공(실제 브라우저 단계 없음), 공용 이전 47591720970 build/deploy skipped. 이전 경북대 차량 run 47388220443 이번 조회 404, 과거 기록만 유지.
- 공용 multiplayer-menu.js 0944f6150e2598d6bcb6d9a67d57604442ce0ee3: 친구/여행 등 외부 접속 시 비활성 닉네임 필드가 과거 이름을 표시. KAIST donor의 접속 이름 동기화 방식을 공용 read-only 이름 정책에 맞게 connecting/retrying/online에 적용. net.js의 기존 20자 이름 정규화 및 학교 저장키 유지, error/offline 편집 값 보존. 원본 신규 단언 실패 재현, 실제 메뉴 코드의 모의 DOM 기존 20개 및 신규 6개 총 26개 통과, 두 JS 구문 통과(커넥터 JS 실행). 변경 SHA는 이 체크포인트와 같은 Git 커밋 참조.
- 보호: 학교별 지도/저장키/캐릭터/차량/네트워크 규격/워크플로/스케줄 및 병행 작업. 공용 후보만, 학교 전파 없음. 기존 로컬 브라우저 접근 차단에 따라 동일 환경 재시도 없음. 실제 닉네임 UI/두 클라이언트/실기기 FPS/점프/승하차와 신규 CI는 미검증. 다음 한 가지: 허용된 기존 브라우저 환경의 호환 표본에서 P0 이동/옷장/차량과 접속 복구 회귀 확인. 새 세션 초기화 확인 없음.

## RIG-005 / QA-001 P0 — 2026-12-06, verify
- 기준 공용 main 27a378ca0ae5dc1b1d4093a36478eec363088b32, KAIST donor f7678d39c154fc04e77605557a5a94770968432e; 허브 34개, 공용/MMU 열린 PR 0. 공용 차량 CI 47595076931 실제 경북대 지도/선택 엔진의 정차 키보드 E 및 모바일 터치 승하차 PASS 로그, landed/blocked=false/occupied=false (주행/신규 리그 전체 검증 아님). KAIST Pages 47598113219 실제 desktop/mobile avatar-browser.js PASS 로그 및 build/deploy 성공(마지막 성공 SHA donor). MMU 2db393cd67c48650b38030ce04fe54995cdf584f Pages 47596053145 성공, 차량 47596053237 skipped. 공용 47598807681 build/deploy skipped.
- 내장 HTTP 서버의 avatar-assets 정적 허용 누락으로 manifest와 GLB가 404: 공용/MMU 동일 server/index.js blob 6e4dafd465e84849c037d7ae1296f1f6555e0d48. donor의 좁은 허용 경로 및 GLB MIME만 선택 이식, 기존 PWA/CSS/사진/채팅/WS 경로 보존. 실제 manifest의 GLB 86개 존재 확인, 원본 실패/수정 경로 및 MIME 371개 단언(구문 2개 포함, 커넥터 JS), 실제 로컬 Node HTTP 축소 fixture 16요청 통과(원본 404 3개 포함). 기존 room.test.js에 실제 manifest/모든 GLB HEAD, GET 헤더와 차단 경로 검사 선택 이식. 전체 npm test는 ws 의존성 부재로 미실행. 변경 SHA는 본 체크포인트와 같은 Git 커밋 참조.
- 보호: 학교별 저장/지도/차량/멀티 규격/에셋/워크플로/스케줄 및 병행 변경. 학교 공개판 전파 없음. 실제 전체 서버/게임 브라우저/두 클라이언트/실기기 FPS/점프/주행 미검증; 기존 브라우저 접근 차단 반복 없음. 다음 한 가지: 허용된 실제 서버 npm test 및 표본 게임 이동/옷장/승하차를 검증 후 호환 파일만 공유. 새 세션 초기화 확인 없음.

## RIG-005 / QA-001 P0 — 2026-12-06, verify
- 기준 공용 main a68488f9fd3a16b98275f74f05bb6e5648b53b92, KAIST donor 31075be0fa7a0b86ecc3c4cd09f220210799e253; 허브 games.json 34개, 공용 열린 PR 0. KAIST Pages 47603404119 build의 실제 Avatar syntax and actual browser smoke 성공 및 desktop/mobile PASS 로그 확인, deploy success; 마지막 확인 성공 공개 SHA 31075be0fa7a0b86ecc3c4cd09f220210799e253. MMU 2db393cd67c48650b38030ce04fe54995cdf584f Pages 47596053145 성공(브라우저 단계 없음), 공용 47599369382 build/deploy skipped. 기존 공용 차량 47595076931 실제 경북대 정차 E/터치 승하차 단계 성공, 주행/새 리그 전체 검증 아님.
- 공용 campus-avatar.js 1d8a391e9095d0ff0bd7eb8be113f42d32c7fb25: GLB 로딩 실패 시 400ms 후보 스캔마다 재요청. donor의 개체별 WeakMap 10초 재시도 제한과 성공 시 초기화, 기존 peer lifecycle 회귀만 선택 이식. 실제 원본 함수에서 신규 회귀 실패, 수정 후 41개 모의 단언 및 JS 2개 구문 통과(커넥터 JS 실행). 공용 farReady 및 기존 원거리 렌더 처리, 플레이어 수동 재시도 보존. 변경 SHA는 이 체크포인트와 동일 Git 커밋 참조.
- 보호: 학교별 지도/저장/차량/멀티 규격/에셋/워크플로/스케줄 및 정상 공개판, 병행 랄프 변경. 기존 브라우저 접근 차단 반복 없음. 공용 실제 전체 게임/서버(ws 의존성 없음)/두 클라이언트/실기기 FPS/점프/주행 및 신규 CI 미검증. 학교별 전파 없음. 다음 한 가지: 허용된 기존 실제 브라우저에서 표본 캐릭터와 서버/승하차 회귀 검증. 새 세션 초기화 확인 없음.

## RIG-005 / RIG-004 P0 — 2026-12-06, verify
- 기준 공용 main ab42905fe5c5c19e3620e1e0dd6653154159457d, 검증 KAIST donor 462bdf28bcaf0af5d513145ebbde37197623a56a; 허브 34개, 공용/MMU 열린 PR 0, KAIST 열린 PR 11개 미변경. KAIST Pages 47607940066 실제 avatar-browser.js PASS 로그 및 build/deploy 성공(마지막 정상 SHA donor). MMU 5b37ae491dac88b7c8c60127de708568ff445dcd Pages 47606805441 build/deploy 성공, 실제 브라우저 단계 없음. 공용 47608755876 build/deploy skipped. 기존 경북대 차량 47595076931 실제 E/터치 정차 승하차 PASS 로그, landed/blocked=false/occupied=false; 주행/새 리그 검증 별개.
- 공용 campus-avatar.js 8925e3ab318b8fd5e64d56b5f19f710d384fda4d: GLB 로딩 중 NPC가 운전/삭제되거나 숨겨져도 다음 후보 스캔 전 장착되는 경합. 검증된 donor의 validCandidate 및 로딩 완료/프레임별 검사만 선택 이식, 공용 farReady/원거리 drawFar 및 avatarBake 보존. 원본 실제 함수 신규 회귀 42번째 단언 실패, 수정 60개 모의 단언 및 변경 JS 2개 구문 통과(커넥터 JS 실행). 변경 SHA는 이 체크포인트와 동일 Git 커밋 참조.
- 보호: 학교 지도/저장/차량/에셋/멀티 규격/워크플로/스케줄 및 병행 랄프 작업. 공용 후보만 수정, MMU 추가 전파 없음. 기존 브라우저 접근 차단 반복 없음. 실제 표본 전체 게임/두 클라이언트/주행/점프/실기기 FPS 및 새 CI 미검증. 다음 한 가지: 허용된 기존 브라우저에서 MMU 실제 로딩/옷장/이동/승하차 검사 후 호환 전파. 새 세션 초기화 확인 없음.

## RIG-005 / QA-001 P0 — 2026-12-06, verify
- 기준 main 980ccaad82a6f2fef95b819f02ec83134660be95, KAIST donor 7c7c30600a2aee082c7ac619340b1f3f1d022389, [Pages 47627453793](https://github.com/yj-yu/kaist-rpg/actions/runs/47627453793) Avatar syntax and actual browser smoke 및 deploy 성공. 공용 차량 [47595076931](https://github.com/yj-yu/univ-rpg-template/actions/runs/47595076931) 실제 경북대 E/터치 정차 승하차 단계 성공. 공용 자체 Pages 47628442974 skipped. 열린 PR 0.
- 강원대 main 40140b30 [QA 47626227759](https://github.com/yj-yu/kangwon-rpg/actions/runs/47626227759) 및 [Pages 47626227751](https://github.com/yj-yu/kangwon-rpg/actions/runs/47626227751), 경국대 main 31cb3717 [QA 47626235604](https://github.com/yj-yu/gknu-rpg/actions/runs/47626235604) 및 [Pages 47626235574](https://github.com/yj-yu/gknu-rpg/actions/runs/47626235574): PC/mobile 리깅, 옷장 저장, 실제 E/터치 정차 안전 하차, 서버 37/37 모두 통과 로그 확인. 시작 차량 각각 10.61m/9.94m. 이전 인벤토리 기준 6개 표본 통과(전체 재조회 아님).
- 신규 결함: 최초 자동 옷장이 보행/승차/점프/채팅 및 벽에 막힌 입력 중 강제로 열림. 원본 실제 intro 핸들러 실패(Error: intro must not interrupt hasControlInput), KAIST의 연속 .8초 유휴 게이트, 성공한 수동 열기 기록 및 읽기 전용 입력 getter 선택 이식. 기존 공용 finishWardrobe, far 렌더, 학교별 preset과 저장/차량/물리 보존. 실제 함수 추출 모의 intro 59개 및 입력 23개 단언, JS 3개 구문 통과. 기존 PC/mobile 브라우저 테스트에 입력 활성/해제 조건 추가. 변경 SHA는 본 커밋.
- 보호: 학교별 지도/저장/멀티/캐릭터 에셋, 정상 공개판 및 스케줄/워크플로 유지. 로컬 GitHub DNS 제한 및 기존 브라우저 접근 차단으로 이번 신규 공용 후보 실제 게임 미실행. 경상국립대/공주대 기존 학교 QA workflow는 템플릿 전용이라 학교 실제 검증이 skipped; 신규 workflow 없이 허용된 검증 방법 확보 전 신규 이식 보류. 실제 점프/주행/두 클라이언트/실기기 FPS 미검증. 다음 한 가지: 기존 표본 QA에서 새 intro/입력 후보를 실제 검증 후 호환 확산. 세션 초기화 확인 없음.

## QA-001 / RIG-004 P0 — 2026-12-06, verify
- 기준 main `91c0996f532ea913531c17727ec0aa462933ec23`, 열린 PR 0, 허브 games.json 34개. 부경대 main 3020f4c3 [QA 47637097011](https://github.com/yj-yu/pknu-rpg/actions/runs/47637097011): server 36/37, room.test.js:238의 claim 응답 ok undefined로 실패, 아바타/옷장 skipped, 실제 PC/모바일 E/터치 정차 승하차 PASS(117.88m, landed/blocked=false/occupied=false). [Pages 47637097010](https://github.com/yj-yu/pknu-rpg/actions/runs/47637097010) 성공(마지막 확인 배포 SHA 3020f4c3, QA 실패와 별개). 금오공대 [QA 47637086958](https://github.com/yj-yu/kumoh-rpg/actions/runs/47637086958) 서버/아바타/옷장/승하차 단계 성공, [Pages 47637086851](https://github.com/yj-yu/kumoh-rpg/actions/runs/47637086851) 성공. 공용 기존 실제 경북대 차량 47595076931 성공, 템플릿 Pages 47633972864 skipped.
- 공용/부경대 동일 room.test.js 원본 blob 361110b4: 기존 테스트가 다음 메시지를 무조건 claim 응답으로 해석. 서버는 100ms tick에서 상태 메시지도 전송. 실제 실패 패킷 본문 로그 없음; 원인 후보를 Node EventEmitter로 재현(상태 먼저 도착 시 원래 단언 실패). 전송 전 이벤트 구독 및 claim 종류 필터, 실제 응답의 종류/차량/성공/소유자 전부 엄격 비교. close/abort 포함 7개 모의 시나리오 통과(Node 22), 수정 전체 파일의 import/import.meta 제거 후 JS 구문 검사 통과. 새 회귀도 추가. 변경 blob `6a4e6c390efe587fca27c46e3bac1ed2b185dfc4`, 변경 커밋은 본 파일과 같은 Git commit 참조.
- 보호: 실제 서버/게임 코드, 저장/지도/차량/캐릭터/워크플로/스케줄 무변경. 로컬 ws 의존성 및 GitHub DNS 제약으로 실제 서버 통합/새 브라우저 미실행. 다음 한 가지: 부경대 기존 QA의 서버 38개 및 실제 아바타/차량 결과 확인, 실패면 실제 로그로 재진단. 실기기 FPS, 주행/점프, 실제 두 플레이어 게임 미검증. 신규 검사 전 다른 대학 전파 보류. 새 세션 초기화 주장 없음.

## QA-001 / RIG-004 P0 — 2026-12-06, verify
- 기준 main `14e84deffe09a2bd503f407241f3e43ce715f795`, 열린 PR 0. 서울과기대 donor `9ffaa3a1573c205fe8a8af180e076d13fdfa460b` [QA 47644835262](https://github.com/yj-yu/seoultech-rpg/actions/runs/47644835262) 및 [Pages 47644835275](https://github.com/yj-yu/seoultech-rpg/actions/runs/47644835275) success, 로그 서버 38/38, 실제 PC/mobile avatar/wardrobe 및 E/터치 정차 승하차 PASS. 시립대 동일 SHA 381906cf [재검사 47642041662](https://github.com/yj-yu/UOS-rpg/actions/runs/47642041662) 이전 캡처 timeout 후 재실행에서 실제 전 단계 PASS, 서버 38/38, 시작 차량 9.85m 및 안전 하차 확인, [Pages 47642041649](https://github.com/yj-yu/UOS-rpg/actions/runs/47642041649) success. 간헐적 캡처 지연 원인 미확정. 기존 공용 경북대 차량 [47595076931](https://github.com/yj-yu/univ-rpg-template/actions/runs/47595076931) 실제 단계와 PASS 로그 확인, 공용 Pages 47644483458 skipped.
- 서울과기대에서 실제 통과한 starter-entry.js blob 875802da7bfa3d7a837e35fb846822522f11fddb를 원본에 복제. roles/vehicles/ui/main/tests/run.js SHA 동일, 도착 처리 대기 및 실패 상태 진단만 추가, 기존 모든 assert 및 차량 접근 이후 로직 동일(단계 이름 추가 제외). Function 구문 및 실제 도착 조건 6개 모의 검사 통과. 변경 SHA는 이 파일과 같은 Git 커밋. 신규 공용 CI 미확인; continue-on-error와 별개로 실제 단계/로그 확인 필요.
- 보호: 게임 코드, 지도, 저장, 모델, 기존 워크플로 및 스케줄 무변경. 순천대/UNIST 기존 Pages 성공이나 새 학교 avatar QA 없음; 신규 워크플로 없이 실제 검증 확보 전 이식 보류. 로컬 GitHub DNS 제한 확인, 전체 브라우저, 주행/점프 결합, 실제 두 클라이언트와 실기기 FPS 미검증. 다음 한 가지: 기존 공용 차량 workflow의 새 실제 단계 결과 확인 후 호환 학교만 선택 적용. 새 세션 초기화 주장 없음.

## QA-001 / RIG-005 P0 — 2026-12-06, verify
- 기준 main 7360fd261fc3a1d092ea09e819540216d422ae19, 열린 PR 0, 허브 games.json 34개. 공용 차량 [47650093214](https://github.com/yj-yu/univ-rpg-template/actions/runs/47650093214) 실제 E/터치 정차 승하차 PASS 로그, Pages 47650093234 skipped. UNIST 063c376b [QA 47653224290](https://github.com/yj-yu/unist-rpg/actions/runs/47653224290) 서버 38/38, 실제 PC/mobile avatar/옷장과 E/터치 정차 승하차 PASS, 시작 차량 93.19m, landed/blocked=false/occupied=false. [Pages 47653224255](https://github.com/yj-yu/unist-rpg/actions/runs/47653224255) build/deploy success. KAIST donor 77b3ba84ae70e62b39458727da64e47784229b89 [Pages 47649341998](https://github.com/yj-yu/kaist-rpg/actions/runs/47649341998) 실제 avatar browser smoke 및 deploy success.
- 결함: 옷장 확정 인사 1.6초가 이동/점프/차량/전투 모션을 덮어쓰고, 자동 옷장이 정지 공격/피격 중 열림. 원본 실제 프레임 및 intro 함수에서 두 회귀 실패 재현. KAIST의 playerFrameClip 및 reacting 가드와 전투 swing/hurtTime 읽기 전용 getter만 이식. 공용 렌더/bake 보존. 기존 intro+신규 wave+getter 110개 모의 단언, JS 3개 구문 통과. 변경 SHA는 본 커밋. 기존 브라우저 검사 파일에 실제 함수 회귀 추가.
- 보호: 학교별 지도/저장/물리/서버/에셋/워크플로/스케줄 유지, 신규 학교 전파 없음. 로컬 GitHub DNS 제한으로 전체 실제 브라우저 및 주행/점프/두 클라이언트/실기기 FPS 미검증. 다음 한 가지: 기존 검증 환경에서 새 후보 전체 브라우저 회귀 후 호환 표본만 적용. 기존 체크포인트 이력 보존, 별도 세션 초기화 확인 없음.

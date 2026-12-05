# ACTIVE WORK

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

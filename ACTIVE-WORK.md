# ACTIVE WORK

- RIG-003 P0, verify: 보행 및 달리기 중 골반과 허벅지가 분리돼 보이는 사용자 재보고.
- 기준 fa4242244adff4ca2b2bf2e354613672dbf64bfa. 기존 관절 중심 수치 검사는 외관을 보장하지 않음.
- 후보: 플레이어/멀티 캐릭터의 닫힌 스킨 바지, 기존 관절 재사용, cadence 완화. 군중 인스턴싱 유지.
- 실제 Three.js 수치: {"poses":975,"vertices":614,"triangles":1224,"nonManifoldEdges":0,"maxStretch":2.592393547073475,"normalStretch":2.064941335393638,"maxEdge":0.16899999976158142,"maxDetails":{"a":[2.669730059226327e-17,0.7250000238418579,-0.12700000405311584],"b":[0,0.7042945027351379,-0.12267258018255234],"len":0.05483664288636858,"rest":0.021152900549483728,"pose":"seat 12"},"maxLenDetails":{"a":[0.16899999976158142,0.875,6.7967896513446e-18],"b":[0,0.875,0],"len":0.16899999976158142,"rest":0.16899999976158142,"pose":"gait false 0 0"},"instancedHasSkin":false}.
- 다음: 실제 PC/모바일 보행·달리기·점프·승하차 장면과 GPU/멀티 회귀 검증. WORLD 구형 리그 호환 이식. 아직 전체 배포하지 않음.
- 보호: KAIST 종민 담당 영역, 학교별 지도/저장/멀티 규격. 기존 정상 공개판 유지.
- 공용 운영 https://github.com/yj-yu/univ-rpg/blob/main/docs/CONTEXT-CHECKPOINTS.md 및 WORK-QUEUE.md. 상세 검증 기록은 HANDOFF/Git.

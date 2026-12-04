---
name: "add-campus-rpg"
description: "새 대학 캠퍼스 RPG(*-rpg)를 univ-rpg-template으로 한 번에 만들고 실제 지도, KAIST식 GTA 놀이, 멀티플레이, 허브 등록까지 배포할 때 사용."
---

# 캠퍼스 RPG 하나 추가하기

목표: 학교 하나를 토큰 낭비 없이 한 번에 `yj-yu/<id>-rpg`로 만들어 https://yj-yu.github.io/<id>-rpg/ 에 띄운다. 새로 짜지 말고 복사한다.

## 0. 입력
- 학교 이름(한/영), repo id(겹치는 약자 피하기: 경북대 kyungpook, 강원대 kangwon, 전남대 chonnam, 충남대 chungnam), 메인 캠퍼스 위치, 학교 특색 1~2개.
- 통합된 학교는 새 repo 말고 기존 repo의 캠퍼스로(예: 강릉원주대 → kangwon-rpg).

## 1. 저장소 (막히는 곳 먼저)
- 클라우드 GitHub API는 비공개 repo만 만들고 공개 전환과 Pages 설정은 403. 토큰을 받아도 프록시가 막는다. 묻지 말고 바로 사용자의 브라우저(Chrome)로: New repository → Public → 만든 뒤 Settings → Pages → Source: GitHub Actions.
- 만든 즉시 프로젝트 저장소에 추가(save_to_project 또는 코디네이터 add_repo). 안 하면 add_repo 승인 창에서 멈춘다.

## 2. 코드 복사
- `yj-yu/univ-rpg-template`을 그대로 복사(공용 엔진, school.js, Pages 워크플로, gen/ 스크립트, 멀티플레이 net 모듈).
- KAIST 놀이 파일은 이미 일반화된 판을 복사: ut-rpg / kunsan-rpg의 player.js, vehicles.js, combat, wanted, shuttle-job.js, campus-olev-model.js, ui.js, ui.css, school-gta.js, campus-gta.js. 모두 window.SCHOOL에서 학교 이름, 시작 위치, 저장 키, shuttleStops를 읽는다.
- 학교마다 새로 만드는 것은 school.js 값과 차 순환로 파일(campus-traffic.js) 하나뿐.
- 템플릿 판에서는 school-routes.js가 campus.json 길에서 셔틀, 차 순환로 8개를 자동으로 만든다. 따로 짜지 않아도 된다.
- 생활 기능(campus-audio 소리, campus-food 학식 버프, campus-critters 고양이와 비둘기, campus-daily 오늘의 도전, campus-photo 사진첩, campus-lamps 밤 가로등)도 템플릿에 들어 있다. 기존 저장소에는 `python3 gen/add_features.py <저장소>`로 붙인다.

## 3. 실제 지도
- tools/site.json에 캠퍼스 이름/bbox(바닷가면 "sea" 키로 OSM 해안선 분리) → tools/build_campus.py로 OSM 건물, 길, 고도 생성.
- 건물 이름은 OSM 실제 이름, 영어 이름 함께. 이름 없는 건물은 임시 이름(강의동 12)으로 두고 HANDOFF.md에 적는다. 층수 모르면 기본 4층, 아는 것만 site.json에.
- 시작: 정문 안쪽, 캠퍼스 중심을 보게 yaw 설정.

## 4. 콘텐츠 (gwanak-rpg의 장점)
- 명소 4~6곳, 역할 4개(새내기, 대학원생, 교직원, 학교 특색 역할 1개), 실제 건물로 잇는 역할 이야기 길, 학교 퀘스트와 칭호, 알쓸신잡 6~10줄, 영어판.
- 사실은 공개 자료(위키백과, 한국민족문화대백과, 학교 공식, 기사)만, 출처를 docs/CONTENT.md에. 로그인 게시판 금지, 개인정보와 교수 이름 금지.
- 학교 특색 놀이 하나(예: 해양대 배 타기와 낚시, DGIST 자율주행 로봇).

## 5. 알려진 함정
- 카메라: cam.yaw = yaw + π 를 시작, respawn, 저장 복원 세 곳 모두. (-START_YAW는 π/2일 때만 맞다.)
- 차 노선에 tertiary 큰길이 있으면 makeRoute가 "route is disconnected" → streets 필터에 r.t === "tertiary" 추가. 큰길 포함 시 노선 필터 확인.
- traffic_loops.py는 짧은 고리만 낸다. 셔틀용 큰 고리는 교차점 몇 개 사이 최단 경로를 이어 붙인다.
- 건물이 적으면 "건물 N곳 발견" 퀘스트 목표를 캠퍼스 건물 수에 맞춰 낮춘다.
- tests/gta.js 대기는 30초 waitForFunction.
- 클라우드에서는 github.io가 안 열린다. 배포 확인은 Actions 결과로, 화면은 로컬 부팅 테스트로.

## 6. 검사와 배포 (최소)
- 데스크톱과 휴대폰(영어판) 부팅, 차 뺏어 운전하기 테스트만. main에 push → Pages 워크플로 성공 확인.

## 7. 허브 등록
- yj-yu/univ-rpg의 games.json에 항목 추가(가나다 순 자동 정렬, 지역 구분이나 순위 정렬 없음), 실제 학교 로고 경로와 출처, ko/en 소개 두 줄. 지도 전이면 "wip": true.

## 8. 멀티플레이
- 공용 서버 univ-world 하나를 모든 학교가 쓴다(방 코드 앞에 학교 id). 새 학교는 템플릿 net 모듈만 있으면 추가 설정 없음.

## 9. 기록
- HANDOFF.md에 남은 일, 프로젝트 메모리 national-univ-rpg에 한 줄.
- 사용자는 모든 승인을 미리 줬다. 묻지 말고 끝까지 진행한다.
## 필수 복제 우선 검사 / Copy-first gate
작업 전 저장소의 `docs/COPY-FIRST.md`를 읽는다. 이미 구현된 엔진 및 공용 기능의 원본 SHA, 복제 대상, 지역별 차이와 테스트를 기록한다. 접근 제한이나 구현 누락을 이유로 기존 기능을 새로 작성하지 않고 검증된 호환판과 최소 어댑터를 우선 사용한다.

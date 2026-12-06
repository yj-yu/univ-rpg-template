# 랄프 루프 할 일

위에서부터 고른다. `[ ]` 할 일, `[~] (맡음 HH:MMZ)` 하는 중, `[x]` 끝, `[!]` 막힘(이유는 PROGRESS). 회고 때 순서를 바꾼다.

## 먼저 (점검해서 할 일 만들기)
- [x] T01 표본 부팅 점검: 서로 다른 학교 6곳(kyungpook, kmou, gist, uos, knsu, jejunu)에서 boot.js를 돌려 콘솔 오류, 첫 화면 내려받기 양, `K.perf.calls()` 그리기 호출을 SCHOOLS.md 표로 남기고 고칠 것을 이 파일에 T번호로 추가한다.
- [x] T02 SCHOOLS.md 만들기: 30곳 학교마다 facts 개수, tales 개수, 정문 parts 여부, facades 설정 여부, 랜드마크 수, 최근 Pages 결과를 한 표로(스크립트는 docs/ralph/status.py로 두어 다음 회차가 다시 돌린다). 루프가 일을 고를 때 쓰는 기준표.

## 학교 개성 (학교 저장소, sync 필요 없음)
회고 #4: 콘텐츠 보강(facts, tales)은 4번 중 4번 성공, 정문은 근거 사진이 없어 5번 중 2번 막힘. 정문은 사진 후보를 먼저 찾은 학교만 새 일로 올린다.
- [!] (근거 없음, 위키미디어 공용에 정문 사진 없음) T03 시립대(uos-rpg) 정문을 실제 모양 parts로: 공개 사진(위키미디어, 학교 공식 소개)으로 모양을 확인하고 template gen/gate_parts.py 문법으로 school.js 정문 줄을 바꾼다. 확인 tests/gatetest.js.
- [x] T04 순천대(sunchon-rpg) 정문 parts (T03과 같은 방법). 후보 사진 File:Suncheon National University.JPG(CC BY-SA 3.0, 정문인지 아직 안 봄)
- [x] T05 교통대(ut-rpg) 정문 parts
- [x] T06 목포해양대(mmu-rpg) 정문 parts
- [!] (근거 부분만: 위키미디어 File:Gate Signboard.jpg는 화강암 기둥, 들보, 녹색 세로 현판 가까이 사진뿐이라 기둥 수와 폭을 모름. File:Gate of Creativity.jpg는 테크노파크 쪽 창의문) T07 서울과기대(seoultech-rpg) 정문 parts. 전체 모습 공개 사진을 찾으면 다시
- [x] T08 해양대(kmou-rpg) 이야기 길 보강: tales 19개로 적은 편(가장 적은 곳은 hknu, kyungpook 18). 아치섬, 실습선, 해양 학교다운 이야기와 명물을 공개 자료로 더한다(en 포함). 확인 tests/talestest.js.
- [x] T09 군산대(kunsan-rpg) facts 보강: facts가 가장 적다(20). 학교만의 실제 사실 8개 이상(출처 공개 자료, en 포함).
- [x] T18 한경국립대(hknu-rpg) tales 보강(18개로 가장 적음, 안성 농업과 실습 농장다운 이야기)
- [x] T10 공주대(kongju-rpg) tales 보강(23개, 공주 백제 도시다운 이야기)
- [x] T20 tales 19개 학교(jejunu 첨단과학기술단지 길, knsu 몽촌토성 길 #9 끝, dgist, gist, gnu, hanbat 앞서 끝). 남은 학교 보강은 SCHOOLS.md에서 tales 적은 곳을 다시 골라 새 일로.
- [x] (#14: kyungpook 22→33, gnu 22→33) T11 facts 22개 학교(kyungpook, gnu) 보강(#13에 jejunu 22→32, sunchon 22→32 끝, #12에 knue 22→33, kongju 22→31, #11에 jbnu 22→33, kangwon 22→34 끝), 한 회차에 두 학교까지(21개였던 cbnu, gist, inu, unist와 22개였던 chungnam, dgist는 12-05 끝). 학교마다 10개 안팎, 근거 주소는 커밋 메시지에.

- [x] (#15: hanbat 23→34, knsu 23→33, pnu 23→34) T29 facts 23개 학교(hanbat, knsu, pnu) 보강(#14에 changwon 23→33, chonnam 23→33 끝), 한 회차 두 학교. T11과 같은 방법.
- [x] (#16: uos 24→35, hknu 25→36, mokpo 25→35, pknu 25→36, #15에 kumoh 24→34, ut 24→35 끝) T32 facts 24~25개 학교(uos, hknu, mokpo, pknu) 보강, 한 회차 두 학교. T11과 같은 방법.
- [x] (#18: kmou 26→37, gknu 26→36, #17: mmu 26→36, seoultech 26→36) T34 facts 26개 학교(kmou, gknu) 보강, 한 회차 두 학교. T11과 같은 방법.
- [x] (#18 uos 전농동 이름 길, #16 kyungpook, pnu, #17 unist 바닷물 전지 길, mokpo 일곱 고을 길 끝) T35 tales 18~19개 학교에 이야기 길 하나씩(남은 uos 19), 한 회차 두 학교까지. T20과 같은 방법, 확인 talestest.

- [x] (#23 kunsan 쌀뭍방죽 길, mmu 바다 교통정리 길, sunchon 1962 동천 수해 길, seoultech 공릉동 첫 원자로 길 끝) (#22 knsu 88 선수촌과 둔촌 재건축 길, gnu 새 진주역과 철도문화공원 길, jejunu 밭담 길 끝) (#21 hanbat 계룡산 길, inu 송도 바이오클러스터 길, jbnu 옛 종합경기장 길 끝) (#18 kangwon, cbnu 끝, #19 changwon 사격장 길, chonnam 태봉산 길 끝, #20 chungnam 궁동 유적과 시민천문대 길, dgist 6인치 웨이퍼 길, gist 쌍암 당산나무 길 끝. gnu는 가좌 고분군이 이미 facts, tales에 있고 가호동 새 터미널은 개장 확인 못 해 다른 주제로) T37 tales 20~22개 학교에 이야기 길 하나씩(다음 kunsan, mmu, sunchon, seoultech 22), 한 회차 두 학교까지. T20과 같은 방법, 확인 talestest.
- [x] (#19 네 곳 모두 38개) T38 facts 31~32개 학교(cbnu 31, kongju 31, jejunu 32, gist 32) 보강, 한 회차 두 학교. T11과 같은 방법.
- [x] (#24 unist 언양 불고기 길, kunsan 30→38, sunchon 32→40) (#23 kyungpook 신천 이름 길 끝) T39 tales 4개 학교(unist)에 이야기 길 하나, 그 뒤 facts 30~32개 학교(kunsan 30, sunchon 32) 보강. 한 회차 두 학교까지, T20, T11과 같은 방법. unist 지관서가(2022-09 학술정보관 로비)는 근거가 얇아 다른 주제 권함.

- [x] (#25 kangwon 석사동 옛 부대 터 길 끝) (#24 mokpo 황토밭 양파 길, uos 회기동 회묘 길 끝) T41 tales 20~21개 학교(남은 kangwon 21)에 이야기 길 하나씩, 한 회차 두 학교까지. T20과 같은 방법, 확인 talestest.
- [x] (#26 changwon 33→40, knsu 33→40, unist 33→41 끝) (#25 chungnam 33→42, dgist 33→41, gnu 33→39, inu 33→40 끝) (#24 chonnam 33→41, jbnu 33→41 끝) T40 facts 33개 학교(남은 changwon, knsu, unist. changwon은 민족문화대백과 학교, 박물관 항목을 이미 썼으니 다른 근거로) 보강, 한 회차 두 학교. T11과 같은 방법(민족문화대백과 학교, 박물관 항목부터).

- [x] (#26 knue 33→38 황새 시험 방사, kyungpook 33→39 영어 위키백과) T42 facts 33개 학교(knue, kyungpook) 보강.
- [ ] (#26 pnu 1호선 길 끝) T43 tales 이야기 길 4개 학교(남은 hknu, pknu)에 하나씩, 한 회차 두 학교까지. T20과 같은 방법, 확인 talestest.
- [ ] T44 facts 34개 학교(hanbat, kangwon, kumoh, pnu) 보강, 한 회차 두 학교. T11과 같은 방법.

## 엔진 다듬기 (템플릿, :50 sync)
회고 #8: 랄프 회차는 평균 9분만 쓴다(stats.py). 콘텐츠만 하지 말고 회차 첫 일로 T22나 T17 같은 엔진 일 하나를 30분 크기로 잡아 보자.
- [x] T12 가운뎃점 검사(tests/middottest.js, 30곳 위반 없음. 5·18 같은 사건 표기만 있었다): 템플릿 tests/에 30곳 화면 문구와 content에서 U+00B7을 찾는 검사 스크립트를 두고(고유 이름 예외 목록), 지금 위반을 고친다.
- [x] (12-05 개선 스레드: 첫 화면, 놀거리 90개, 메뉴 창, 30곳 content 모두 영어 있음. 패널 툴팁과 단추 이름만 고치고 tests/entest.js 추가) T13 영어 화면 누락: `?lang=en`으로 부팅해 화면에 남은 한글 문구를 찾아(boot 스크린샷이나 DOM 글자) I18N.L로 고친다. 가장 눈에 띄는 화면부터.
- [x] (12-05 개선 스레드: 원인은 학교가 아니라 캐릭터 부품. campus-avatarbake.js로 한 사람 10~38번 → 1~3번, 경북대 휴대폰 153 → 111) T14 휴대폰 성능: T01 표에서 그리기 호출이 가장 많은 학교(uos, 휴대폰 212회, 다른 곳 150~173)를 `?gfx=low`로 재고 원인 모듈 하나를 줄인다(InstancedMesh, 병합, 거리 LOD).

- [x] T16 첫 화면 무게(12-05 개선 스레드): 창 안 놀이 15개(기록장, 추천 놀이, 뽑기, 운세, 엽서, 퀴즈, 수강신청 등 약 125KB)를 index.html에서 campus-funlazy.js LIST로 옮겼다. sync.py는 템플릿에 있는 파일이 학교 index에만 남아 있으면 빼도록 고쳤다(두 번 읽기 방지). 단추가 있는 놀이(빙고, 수수께끼, 사진 찾기)는 단추 줄 순서 때문에 남겼다.
- [x] (#9: campus-fxlazy.js로 29개 약 145KB를 onBuilt 뒤 쉬는 틈에 받음. sky, weather 본체, nature, puddles, 소리 등 다른 모듈이 기대는 것은 남김) T22 첫 화면 무게 2단계: 작은 생물, 날씨 효과를 늦은 목록으로.
- [x] (#10: 놀거리 창에서만 시작하는 3D 놀이 여섯 종이비행기, 고양이 간식, 줄넘기, 비눗방울, 피구, 퍼팅 약 43KB를 funlazy LIST로. 단추 줄 칸이 있는 놀이 hideseek, rush, treasure, fishing, snowroll, soccer, kite, hoops 등은 남음, 껍데기 단추가 필요해 T25로) T23 첫 화면 무게 3단계: index.html 남은 놀이(campus-hideseek, rush, treasure, fishing, snowroll, soccer, kite, hoops 등 단추로 시작하는 3D 놀이)를 단추 누를 때 받게 할 수 있는지. funmenu 단추 줄이 부팅 때 자기 칸을 넣는 구조라 단추만 먼저 그리고 파일은 누를 때 받는 얇은 껍데기가 필요하다. 30분 넘으면 쪼갠다.
- [x] (#10: 건물은 벽 85k, 지붕 16k 삼각형으로 문제 아님. docs/ralph/tris.js로 재 보니 먼 사람 구운 캐릭터가 42만이라 화면 밖과 먼 거리를 건너뛰게 했다. 남은 큰 몫은 거리 소품 385k, 덤불과 나무줄기 267k, T24) T17 경북대(kyungpook) 건물 3107개로 데스크톱 삼각형이 가장 많다(1.27M). 캠퍼스 밖 동네 건물을 거리 LOD로 덜 그리는지 facades/build 쪽을 확인한다.

- [x] (#11: 데스크톱도 덤불 300m, 꽃 200m, 바위 450m, 줄기 520m 밖과 0.7m 미만 거리 소품 280m 밖을 덜어 0.99M→약 0.89M, 호출 +2. 큰 거리 소품 street-props 181k는 남음, T26) T24 삼각형 2단계: tris.js 순위에서 street-props(-small) 385k, nature-shrubs 138k, nature-trunks 129k(경북대 데스크톱). 거리 소품과 덤불을 거리별로 덜 그리거나(먼 칸 숨기기) 낮은 품질에서 줄인다. 확인 `GFX=low node tests/run.js $PWD/docs/ralph/tris.js /tmp/tr`.
- [x] (#12: 칸 나누기는 시험해 보니 처음 자리에서 대부분 500m 안이라 삼각형 2~4% 줄고 호출 +4라 버렸다. 대신 운동장 공막이 울타리 가로대를 4m 칸마다 따로 두지 않고 끊기지 않은 구간을 한 줄로(비탈은 기울여서) 이어 street-props 181k→157k, 호출 그대로) T26 큰 거리 소품(street-props, 경북대 데스크톱 181k 한 덩어리): 데스크톱은 칸 없이 하나라 900m까지 다 그린다. 600m 칸으로 나눠 먼 칸을 숨길지, 호출 증가(그림자 포함 칸당 2)와 비교해 정한다. tris.js에 QS 환경변수로 쿼리를 더할 수 있다.
- [x] (#12: 껍데기 없이 funlazy LIST로 옮겼다. 이 놀이들은 단추로만 시작하는 게 아니라 늘 도는 세계 놀이(숨은 고양이, 깜짝 보물, 운동장 공)라 첫 화면 뒤 쉬는 틈에 받아도 된다. hideseek, rush, treasure, fishing, snowroll, soccer, kite 약 58KB. 시작 자리에 바로 서는 농구 골대만 남김) T25 단추 줄 3D 놀이(hideseek, rush, treasure, fishing, snowroll, soccer, kite, hoops) 늦게 받기: funmenu 단추 줄에 이름과 아이콘만 먼저 넣고 누르면 파일을 받아 시작하는 얇은 껍데기. 30분 넘으면 쪼갠다.

- [x] T21 정문이 차도 위에 서던 문제(사용자 12-05 요청): campus-gatefit.js가 길 따라 자리를 옮기고 tests/gatefit.js로 30곳 확인(21곳 겹침에서 0곳). 정문 자료를 바꾸면 `node tests/gatefit.js ../<학교>-rpg`로 다시 본다.

- [x] (#13: 화분 덤불 rockS 36면, 에어컨 팬은 원판, 볼라드 띠는 뚜껑 없는 띠, 차와 자전거 바퀴 분할 줄여 street-props-small 153k→126k, 호출 그대로. 남은 큰 틀은 L b0.08,4,0.08 10k 기둥, L b2.5,0.05,0.05 8k 가로대) T27 삼각형 3단계: 울타리 정리 뒤 경북대 데스크톱 순위는 street-props 157k, street-props-small 153k(5칸), street-asphalt 88k, buildings-walls 85k. 작은 소품 153k 안에서 많이 쓰는 틀(#12 계측: 가로대 b4,.05,.05 뒤로는 c.13,.17,9,7 가로등 기둥 6k, 화분 원기둥 c.75,.75,1.3,12 3.6k)을 같은 방법으로 세어 면 수를 줄일 곳을 찾는다. 계측 방법은 LEARNINGS(put에 틀 이름 세기).
- [x] (#13: 막대 값을 200ms마다 4초까지 기다리게, funtest 통과) T28 funtest 깜박임: tests/funtest.js가 4분 30초 걸리고 금속탐지기 막대(dtBar, 400ms 기다림)가 느린 기계에서 0으로 떨어진다. 막대를 기다리는 waitForFunction이나 K.detector 값으로 바꾼다.

- [x] (#14: 캠퍼스 담장 돌 담, 덮개, 가로대 둘을 구간마다 한 줄로, 주차 차 바퀴 안쪽 면과 볼라드 밑면을 빼 경북대 데스크톱 거리 소품 330k→291k, 호출 그대로. 남은 큰 틀: 바퀴 띠 o.33 14k, 운동장 기둥 b.08,4 10k, 볼라드 반사띠 9k, 담장 기둥 b.12,1.35 8k) T30 삼각형 4단계: #13 뒤 남은 큰 틀 L b0.08,4,0.08 기둥 10k, L b2.5,0.05,0.05 가로대 8k(street-props-small, 경북대 데스크톱). 같은 계측으로 면을 줄이거나 이어 붙인다.
- [x] (#15: 차 바퀴 아래 반 띠 cylH, 자전거 바퀴와 거치대 고리 관 단면 3칸, 운동장 기둥과 담장 살 boxO, 변압기 통 윗면 빼기로 248k→230k, 호출 그대로) T31 삼각형 5단계: #14 뒤 남은 큰 틀(경북대 데스크톱) 바퀴 띠 o.33 14k, 운동장 기둥 b.08,4 10k, 볼라드 반사띠 9k, 담장 기둥 b.12,1.35 8k. 같은 계측으로 면을 줄인다.
- [x] (#16: 전봇대, 옥상 환기관, 소화전 몸통 cylO, 담장 기둥과 물탱크 받침 boxB(밑면만 뺌), 물탱크 띠+원판, 문틀 boxO로 274k→265k. 남은 큰 틀: 차 바퀴 반 띠 h.33 7k와 원판 d.33 7k, 운동장 기둥 B.08,4 7k, rockS 5.7k, 볼라드 띠 둘 각 5.5k) T33 삼각형 6단계: #15 뒤 남은 큰 틀(경북대 데스크톱, /tmp ps 계측) 전봇대 c.13,.17,9,7 6k(윗면 안 보임, 7각), 볼라드 몸통과 반사띠 o.11/.115 8각 각 5.5k, 담장 기둥 b.12,1.35 4.2k(밑면 공중이라 안 보임), 화분 c.75,1.3,12 3.6k(밑면 땅). boxO, cylO+disc로 면을 줄이고 차 옆 사진으로 모양 확인.

- [x] (#17: 화분 덤불 20면으로 429.5k→427.0k, 0.6%라 거리 소품 줄이기는 그만둔다) T36 삼각형 7단계: #16 뒤 경북대 데스크톱 남은 큰 틀(차 바퀴 반 띠 h.33 7k와 원판 d.33 7k, 운동장 기둥 B.08,4 7k, rockS 5.7k, 볼라드 몸통과 띠 각 5.5k). 큰 몫이 고르게 퍼져 이득이 줄었으니(6단계 -3.5%) 한 번 더 해 보고 2% 밑이면 거리 소품 줄이기는 그만둔다.

## 루프 자체 개선
- [x] T19 SCHOOLS.md 정문 열 갱신: sunchon, ut, mmu가 이제 parts. status.py 다시 돌릴 때 확인
- [x] T15 (docs/ralph/stats.py, 회고 #8에서 씀) 회차가 걸린 시간과 성공률을 PROGRESS에서 뽑아 보여 주는 docs/ralph/stats.py. 회고 때 쓴다.

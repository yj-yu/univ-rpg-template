# 랄프 루프 진행 기록

새 줄은 맨 위에. `SYNC 대기: gfx-modern.js와 T24(campus-nature.js, campus-street.js). #11에서 tris.js로 재 보니 gfx-modern은 그리기 호출을 바꾸지 않는다(템플릿 ?gfxmod=0 켜고 끄기 모두 데스크톱 124, 휴대폰 102. 지금 경북대 저장소는 141, 121이라 템플릿이 오히려 적다). #10의 늘었다는 숫자는 장면 차이였다. 16:50 sync에 함께 넣는다.

SYNC 대기: gfx-modern.js와 world.js(템플릿 c12d587, 다른 세션). 셰이더 오류는 15:54Z에 고쳐 템플릿 boot 통과했지만 그리기 호출이 경북대 데스크톱 122→146, 휴대폰 75→109로 늘어 #10은 학교에 옮기지 않았다(15:52Z sync에서 뺌). 호출 늘어난 까닭을 보고 옮긴다.

- 16:32Z #11 T24 T11(jbnu, kangwon) push | template, jbnu-rpg, kangwon-rpg | 9분 | 데스크톱에도 먼 덤불, 꽃, 바위, 줄기와 작은 거리 소품 덜어내기를 넣어 경북대 데스크톱 삼각형 0.99M→약 0.89M(호출 +2, boot, nature, street, vcull 통과), 전북대 facts 22→33, 강원대 22→34(민족문화대백과, 영어 위키백과), gfx-modern 호출 증가는 없음을 확인.
- 15:33Z #10 T23 T11(chungnam, dgist) T17 push | template, chungnam-rpg, dgist-rpg | 25분 | 놀거리 창 3D 놀이 여섯(약 43KB)을 첫 화면 뒤로, 충남대와 DGIST facts 22→33(민족문화대백과, 영어 위키백과), 경북대 삼각형을 재 보니 건물이 아니라 먼 사람 구운 캐릭터(한 사람 6천, 67명 42만)라 화면 밖과 먼 거리(360m, 휴대폰 220m)를 건너뛰게 해 boot 삼각형 데스크톱 1.27M→0.99M, 휴대폰 695K→271K. 15:52Z 30곳 sync(다른 세션의 gfx-modern.js는 boot 셰이더 오류라 빼고, 템플릿에서 오류만 고침).
- 14:33Z #9 T22 T20(jejunu, knsu) push, 30곳 sync | template, jejunu-rpg, knsu-rpg, 30곳 | 22분 | 작은 생물, 날씨 효과 29개(약 145KB)를 campus-fxlazy.js로 첫 화면 뒤에 받게 하고(boot와 효과 시험 6개 통과) 14:50 30곳에 sync, 제주대에 첨단과학기술단지 이야기 길(2004 애월 펜션 실험부터 2단지까지), 한체대에 몽촌토성 이야기 길(성내천 해자, 올림픽 발굴)을 더했다. Pages 4곳 성공 확인.
- 13:38Z #8 T11(unist) T20(hanbat) T15 push, 회고 | unist-rpg, hanbat-rpg, template | 7분 | UNIST facts 21→33(슈퍼컴퓨팅센터, 첫 졸업, 배터리센터, 트랙, IBS 세 곳, 반구천 암각화 세계유산과 사연댐 수문), 한밭대에 '한밭이 대전이 되기까지' 이야기 길(1935년 대전부와 학교 이전이 같은 해), 회고용 stats.py. 회고: 랄프 회차 평균 9분, 학교 개성 11/13, 엔진 5/5. 콘텐츠 일은 회차당 두 학교까지로 늘렸다.
- 12:39Z #7 T20(gist, gnu) T11(gist, inu) push | gist-rpg, gnu-rpg, inu-rpg, template | 7분 | GIST에 오룡동 이름과 사이언스밸리 이야기 길, facts 21→32, 경상국립대에 진주샛 초소형 위성 이야기 길(2019 개발 참여, 2027 캠퍼스 지상국), 인천대 facts 21→33. talestest 두 곳 통과, 가운뎃점 없음.
- 12:40Z 개선 스레드 T16 push | template | 25분 | 창 놀이 15개를 첫 화면 뒤에 받게(funlazy LIST) 옮기고 sync.py가 학교 index에 남은 엔진 파일을 빼게 했다. 템플릿 roles.json 영어 단계에 남은 한글 건물 이름 8개도 영어로. funtest, boot 통과.
- 12:08Z 개선 스레드 T13 T14 push | template | 20분 | 영어 화면은 거의 다 되어 있어 패널 툴팁과 도움말 단추 이름만 고치고 영어 화면 검사(tests/entest.js)를 만들었다. 휴대폰 그리기 호출의 큰 몫은 부품식 캐릭터(한 사람 22~38번)라 campus-avatarbake.js로 한 메시로 굽게 했다(153 → 111). sync는 다음 :00.
- 11:58Z 사람 요청 T21 push | template, 30곳 sync, kangwon/inu/pknu/gknu/chungnam 자료 | 25분 | 정문 21곳이 기둥이나 담을 차도에 두고 있어 campus-gatefit.js로 길 따라 옮기게 하고, 엔진이 못 푸는 5곳은 at, fitRange, 한옥 mid를 고쳤다. 루프는 24시간(12-06 11:40Z)으로 늘리고 새 예약 작업을 만들었다.
- 10:38Z #6 T19 push, 종료 | template | 5분 | 마지막 회차라 DEADLINE(10:40Z)까지 남은 시간이 짧아 상태표만 새로 만들었다(순천대, 교통대, 목포해양대 정문 parts 확인). 루프 종료: 여섯 회차 동안 정문 3곳, 이야기 길 4곳, facts 2곳 보강, 가운뎃점 검사 추가. 남은 일은 TASKS.md [ ] 항목(T20, T11, T13, T14, T16, T17, T15).
- 09:38Z #5 T20(dgist) T11(cbnu) T12 push | dgist-rpg, cbnu-rpg, template | 6분 | DGIST에 동네 이름 역사(추량화현, 현효, 940년 현풍, 2018년 읍 승격, 강창 뱃길)를 걷는 이야기 길과 옛 지도 명물, 역사 동아리 학생을 더하고, 충북대 facts를 21개에서 31개로(민족문화대백과), 가운뎃점 검사 tests/middottest.js를 만들었다(30곳 위반 없음). 09:52Z 30곳 sync(꾸미기, apply_names 변경 포함) push, cbnu 부팅 통과.
- 08:40Z #4 T09 T18 T10 push | kunsan-rpg, hknu-rpg, kongju-rpg, template | 8분 | 군산대 facts를 20개에서 30개로(새해림호, 둘러보기 길, 새만금캠퍼스, 무료 통학버스 등, 전북일보와 민족문화대백과), 한경국립대에 학교 이름 바뀐 해를 따라 걷는 이야기 길과 명물 셋, 공주대에 1971년 무령왕릉 발견 이야기 길(국가기록원)을 더했다. 회고: 콘텐츠 4/4 성공, 정문 3/5.
- 07:38Z #3 T04 T05 push, T07 중단 | sunchon-rpg, ut-rpg, template | 6분 | 순천대 정문을 돌덩이 쌓은 기둥 넷과 녹색 세로 이름판으로, 교통대 정문을 교표 돌기둥과 양쪽 돌 들보, 비스듬한 돌 날개로 바꿨다(위키미디어 Suncheon National University.JPG, Knut20140725 165512.jpg, Re20140723 064451.jpg). 서울과기대는 현판 가까이 사진뿐이라 [!].
- 06:38Z #2 T03 중단, T08 T06 push | uos-rpg, kmou-rpg, mmu-rpg, template | 7분 | 시립대 정문은 공개 사진이 없어 [!], 해양대에 방파제 건너 동삼동 이웃 길(장소 셋, 명물 둘, 사람 하나)을 더하고, 목포해양대 정문을 위키미디어 사진대로 돛대 기둥과 곡선 띠 둘로 바꿨다.
- 05:56Z #1 T01 T02 push | univ-rpg-template | 23분 | 학교 6곳 부팅 표본(오류 없음, uos 휴대폰 호출 최다)과 30곳 콘텐츠 상태표(status.py)를 SCHOOLS.md에 남기고 T16 T17 T18을 추가했다.
- 04:45Z #0 준비 | univ-rpg-template | - | 루프 파일(PROMPT, TASKS, PROGRESS, LEARNINGS)과 한 시간 간격 예약 작업(UTC :31, 05:31~10:31 여섯 번)을 만들었다. 끝 2026-12-05T10:40Z.

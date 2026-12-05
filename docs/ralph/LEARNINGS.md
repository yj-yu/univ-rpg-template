# 랄프 루프 배운 것

다음 회차가 시간을 아끼게 하는 짧은 메모. 중복은 회고 때 합친다.

- 저장소들은 `claude/...` 브랜치로 체크아웃되어 있을 수 있다. 작업 전 `git fetch -q origin main && git checkout -q -B main origin/main`.
- 30곳 sync 전에 템플릿을 반드시 최신으로. 뒤처진 템플릿으로 sync하면 다른 스레드 엔진 변경을 되돌린다.
- 로드뷰(카카오)는 눈으로만 참고. 캡처를 저장소나 텍스처에 넣지 않는다. 클라우드 세션에는 브라우저가 없을 수 있으니 공개 사진(위키미디어, 학교 홈페이지 소개)을 먼저 찾는다.
- facts.json 구조는 `{note:[], facts:[], kind:[]}`. tales.json은 학교마다 이야기 길과 명물 목록(검사 tests/talestest.js).
- 정문 parts 문법 원본은 템플릿 gen/gate_parts.py, 엔진은 campus-landmarks.js, 검사 tests/gatetest.js. 관악, KAIST 정문은 건드리지 않는다.
- 학교 Pages는 push마다 배포되므로 한 회차에 같은 학교 저장소에 여러 번 push하지 말고 한 번에 묶는다.
- 점검 도구: `docs/ralph/probe.js`(학교 폴더에서 `node tests/run.js <절대경로>/probe.js /tmp/p`, 두 화면 합쳐 약 40초)와 `docs/ralph/status.py`(30곳 표, 약 1분). 일 고를 때 SCHOOLS.md부터 본다.
- school.js를 node로 읽으려면 document 대용 Proxy가 필요하다(status.py 참고). 한 저장소에 workflow가 여럿이라 Pages 결과는 `actions/workflows/pages.yml/runs`로 본다.
- 정문 모양 근거는 위키미디어 공용 API가 빠르다: `curl -A "<일반 이름>" commons.wikimedia.org/w/api.php?action=query&list=search&srnamespace=6&srsearch=<영문 학교명>`, imageinfo iiurlwidth=800으로 썸네일 받아 Read로 본다. User-Agent 없으면 429. 사진은 저장소에 넣지 않는다.
- tales의 at near는 campus.json `b[].n` 이름으로 찾는다. 캠퍼스 밖 지도 안 건물(박물관, 유적 전시관)도 이야기 길 장소로 쓸 수 있다.
- 위키미디어 사진 받기: thumb.wikimedia.org는 프록시가 막고 원본 upload 주소는 429. thumburl의 호스트만 upload.wikimedia.org로 바꾸면(…/thumb/…/960px-…) 받힌다. API를 10번 넘게 빨리 부르면 빈 응답이 오니 60초 쉬고 다시.
- 정문 사진 찾기는 `generator=search&gsrsearch=<한글 학교명>&prop=imageinfo&iiprop=extmetadata`로 설명(ImageDescription)까지 한 번에 받아 "정문"을 고르면 빠르다(교통대는 영문 검색에 안 걸렸다).
- 정문 parts의 m=1(pair)은 자리만 x를 뒤집고 shape 점은 안 뒤집는다. 비대칭 shape는 `SH(mirror(pts),...)`로 따로 한 벌 더 쓴다.
- facts나 tales 보강 근거는 한국민족문화대백과(encykorea.aks.ac.kr/Article/E…) 학교 항목을 WebFetch하면 연혁, 부속기관, 옛 교화, 자매결연이 한 번에 나온다. 지역 신문(전북일보 jjan.kr 등) 기사 2~3개를 더하면 학교 하나 10분 안에 끝난다. 실명(총장 등)은 빼고 쓴다.
- tales.json을 json.dump로 다시 쓰면 들여쓰기가 바뀌어 diff가 커지지만 시험은 통과한다. 새 장소는 campus.json `b[].n` 이름 목록을 먼저 뽑아 고르면 talestest에서 all 단계가 다 잡힌다.
- 가운뎃점 검사는 `node tests/middottest.js ../*-rpg`(브라우저 없이 1초). kaist, postech, gwanak, wild는 다른 엔진이라 빼고 돌린다.
- 이야기 길에 학교가 있는 동네(읍, 군) 이름 역사를 엮으면 근거가 민족문화대백과 지명 항목 하나로 끝난다(DGIST 현풍읍 E0063452).
- sync.py는 복사만 하고 커밋은 안 한다. 30곳은 `ls -d *-rpg`에서 gwanak, kaist, postech, wild를 뺀 목록. 같이 묶여 가는 다른 스레드 엔진 변경도 함께 sync된다(정상). 마지막 회차(10:31)는 :50 시간대가 마감 뒤라 sync는 그 앞 회차가 기다렸다 한다.
- 정문 자료(at, rot, parts)를 바꾸면 `node tests/gatefit.js ../<학교>-rpg`(1초)로 차도 겹침을 본다. 가운데 분리대 부품(|x|<1.6)은 길 한가운데가 제자리라 검사에서 뺀다. school.js는 vm에 document.documentElement.style 흉내가 있어야 읽힌다.
- tests/에 새 파일을 만들기 전에 같은 이름이 있는지 본다(gatetest.js는 브라우저 사진 시험이 이미 있다).
- 이야기 길 주제는 최근 지역 신문의 학교 연구 소식(위성, 지상국 등)도 좋다. 뉴스 2~3개를 WebFetch로 요약받으면 날짜, 크기, 예산이 바로 나오고, 장소는 campus.json `in:true` 건물에서 고른다(밖 건물은 학교 것인지 모르니 피한다).
- talestest는 `node tests/talestest.js`로는 아무것도 안 나온다. `node tests/run.js tests/talestest.js /tmp/tt`(약 30초). 대전시청 '대전의 유래'(daejeon.go.kr/drh/…menuSeq=1717)처럼 시청 지명 유래 쪽도 근거로 빠르다.
- 학교 facts는 영어 위키백과 학교 항목 Timeline에 날짜 붙은 사실이 많다. 기존 facts와 겹치는지 먼저 목록을 뽑아 본다. 학교 근처 세계유산, 명소 뉴스(korea.kr)도 학교다운 사실이 된다.
- 모듈을 늦게 받을지 볼 때: 파일마다 `K.이름 =`을 뽑아 다른 .js가 그 이름을 쓰는지 grep, `K.on(`, 함수 덮어쓰기, onBuilt/onFrame 말고 다른 고리가 있는지 본다. tests/*test.js는 거의 다 `waitForFunction(... KRPG.이름)`으로 기다려서 늦게 받아도 그대로 통과한다. 학교 묶음은 30곳 = *-rpg에서 gwanak, kaist, postech, wild, army, univ를 뺀 것.
- 이야기 길 근거로 회사 보도자료(kakaocorp.com 등)와 사적 항목(민족문화대백과)이 빠르다. 캠퍼스 밖 장소는 campus.json `poi` 정류장 이름(회사, 기관 이름)이나 `a` 구역 이름(공원, 개울)으로 잡으면 talestest가 바로 찾는다.
- 삼각형, 성능 원인 찾기는 짐작 말고 `docs/ralph/tris.js`(장면을 돌며 메시 이름별 삼각형 순위, 30초)부터. T17은 건물을 의심했지만 실제 큰 몫은 먼 사람 InstancedMesh(frustumCulled=false)였다.
- facts.json은 `json.dumps(d, ensure_ascii=False, indent=1)`로 써야 원래 들여쓰기와 같아 diff가 더한 줄만 나온다.
- 그리기 호출 비교는 boot 숫자(카메라, 사람 수가 매번 달라 ±20)로 하지 말고 tris.js를 같은 조건으로 두 번(`QS="&gfxmod=0" GFX=low node tests/run.js <절대경로>/tris.js /tmp/x`) 돌려 견준다. 학교 저장소와 템플릿 비교도 같은 tris.js로.
- 민족문화대백과 학교 항목 번호는 WebSearch "<학교명> 한국민족문화대백과사전 encykorea"로 나온다(강원대 E0001308). 결과가 병원 항목(E0049444)일 수도 있으니 제목을 확인한다.
- 합친 소품 메시(street-props) 안에서 어떤 틀이 삼각형을 먹는지는 put()에 틀 이름별 삼각형을 window에 세는 줄을 잠깐 넣고 부팅 한 번(30초)이면 나온다. 4m 칸마다 되풀이하는 울타리 가로대처럼 이어 붙일 수 있는 것이 가장 쉬운 몫이었다(#12, 2.4만).
- 데스크톱 한 덩어리 메시를 칸으로 나누는 건 처음 자리에서 대부분 500m 안이라 이득이 2~4%뿐, 호출만 는다. 칸 나누기보다 틀 면 수 줄이기가 낫다.
- tests/funtest.js는 4분 30초 걸린다(timeout 200으로 돌리면 잘린다). 실패하면 결과 JSON을 /tmp에 받아 조건을 `||`로 쪼개 하나씩 `new Function('r', ...)`로 돌리면 어느 줄인지 바로 나온다.
- 얇은 원기둥(두께 .02~.05)을 앞면만 보이는 원판(CircleGeometry, campus-street.js disc)으로, 다른 기둥을 감싸는 띠는 openEnded(cylO)로 바꾸면 모양은 같고 면은 1/4~1/2. 틀별 삼각형은 T_에 k를 붙이고 put에서 window.__PS에 세는 임시 줄과 /tmp 시험 하나로 1분이면 나온다.
- 학교 대학 신문(news.<학교>.ac.kr)의 옛 캠퍼스 기사는 facts 근거로 좋다(제주대 용담, 서귀포 캠퍼스).
- 민족문화대백과에는 학교 항목과 별도로 '<학교> 박물관' 항목(경상국립대 E0069239, 창원대 E0069261, 경북대 자연사박물관 E0069238)이 있다. 소장품 수, 발굴 유적, 대표 유물이 나와 facts 서너 개가 한 번에 생긴다. WebSearch '<학교> 한국민족문화대백과사전 encykorea'로 두 항목이 같이 잡힌다. 검색 결과 번호가 병원 항목(전남대 E0049319)일 수 있으니 제목 확인.
- 거리 소품 틀별 삼각형은 /tmp에 page.evaluate(window.__PS) 시험 하나(약 1분)로 L(큰), S(작은) 합계와 함께 본다. 칸마다 되풀이하는 상자(담장, 울타리)는 구간 잇기, 바닥이나 차 밑에 숨는 면은 cylO+disc가 가장 쉬운 몫.

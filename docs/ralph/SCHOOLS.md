# 학교별 점검표

## 부팅 표본 (T01, 2026-12-05 05:40Z, docs/ralph/probe.js)
학교 저장소에서 `node tests/run.js /home/user/univ-rpg-template/docs/ralph/probe.js /tmp/p`로 다시 잰다. 헤드리스 swiftshader 값이라 절대값보다 학교끼리 비교용. kb는 압축 전 응답 크기 합(Pages는 gzip), 요청 수는 첫 화면 전체.

| 학교 | 건물 | 데스크톱 호출 | 데스크톱 삼각형 | 휴대폰 호출 | 휴대폰 삼각형 | 첫 화면 kb | 요청 | 콘솔 오류 |
|---|---|---|---|---|---|---|---|---|
| kyungpook | 3107 | 157 | 1.27M | 150 | 318k | 4440 | 257 | 없음 |
| kmou | 76 | 208 | 939k | 160 | 284k | 3692 | 259 | 없음 |
| gist | 583 | 178 | 1.18M | 165 | 312k | (재지 않음) | 258 | 없음 |
| uos | 1321 | 232 | 1.42M | 212 | 428k | 4235 | 262 | 없음 |
| knsu | 252 | 200 | 929k | 173 | 289k | (재지 않음) | 258 | 없음 |
| jejunu | 85 | 188 | 836k | 158 | 238k | 4052 | 258 | 없음 |

보인 것: 여섯 곳 모두 오류 없이 뜨고 영어 화면 도움말도 정상. 휴대폰 그리기 호출은 uos가 가장 많다(212, 다른 곳 150~173). 첫 화면이 스크립트 파일 250여 개 따로 요청이고 압축 전 약 4MB(three.min.js 650KB, campus-street.js 120KB, vehicles.js 90KB).

## 콘텐츠와 배포 (T02, 2026-12-06 05:40Z 갱신, `python3 docs/ralph/status.py`로 다시 만든다)
tales는 이야기 길, 명물, 사람 수 합. 정문 arch는 기본 아치(실제 모양 아님), parts는 실제 모양, -는 정문 없음.

| 저장소 | 이름 | facts | tales | 정문 | facades | 랜드마크 | Pages |
|---|---|---|---|---|---|---|---|
| cbnu-rpg | 충북대 | 38 | 23 | parts | O | 7 | success 12-06T02:00 |
| changwon-rpg | 창원대 | 33 | 23 | parts | O | 2 | success 12-06T02:00 |
| chonnam-rpg | 전남대 | 33 | 23 | parts | O | 8 | success 12-06T02:00 |
| chungnam-rpg | 충남대 | 33 | 23 | parts | O | 5 | success 12-06T02:00 |
| dgist-rpg | DGIST | 33 | 23 | parts | O | 2 | success 12-06T02:00 |
| gist-rpg | GIST | 38 | 23 | parts | O | 4 | success 12-06T02:00 |
| gknu-rpg | 경국대 | 36 | 25 | parts | O | 4 | success 12-06T02:00 |
| gnu-rpg | 경상국립대 | 33 | 23 | parts | O | 2 | success 12-06T03:35 |
| hanbat-rpg | 한밭대 | 34 | 23 | parts | O | 5 | success 12-06T02:37 |
| hknu-rpg | 한경국립대 | 36 | 23 | parts | O | 2 | success 12-06T02:01 |
| inu-rpg | 인천대 | 33 | 23 | parts | O | 3 | success 12-06T02:37 |
| jbnu-rpg | 전북대 | 33 | 23 | parts | O | 5 | success 12-06T02:38 |
| jejunu-rpg | 제주대 | 38 | 23 | parts | O | 5 | success 12-06T03:37 |
| kangwon-rpg | 강원대 | 34 | 21 | parts | O | 6 | success 12-06T02:01 |
| kmou-rpg | 해양대 | 37 | 23 | parts | O | 6 | success 12-06T02:01 |
| knsu-rpg | 한체대 | 33 | 23 | parts | O | 3 | success 12-06T03:35 |
| knue-rpg | 교원대 | 33 | 25 | parts | O | 3 | success 12-06T02:01 |
| kongju-rpg | 공주대 | 38 | 26 | parts | O | 2 | success 12-06T02:01 |
| kumoh-rpg | 금오공대 | 34 | 26 | parts | O | 3 | success 12-06T02:01 |
| kunsan-rpg | 군산대 | 38 | 23 | parts | O | 3 | 12-06T05:35 |
| kyungpook-rpg | 경북대 | 33 | 22 | parts | O | 3 | success 12-06T04:42 |
| mmu-rpg | 목포해양대 | 36 | 23 | parts | O | 3 | success 12-06T05:08 |
| mokpo-rpg | 목포대 | 35 | 20 | parts | O | 3 | success 12-06T02:01 |
| pknu-rpg | 부경대 | 36 | 23 | parts | O | 5 | success 12-06T02:01 |
| pnu-rpg | 부산대 | 34 | 22 | parts | O | 3 | success 12-06T02:01 |
| seoultech-rpg | 서울과기대 | 36 | 23 | parts | O | 4 | success 12-06T04:40 |
| sunchon-rpg | 순천대 | 40 | 23 | parts | O | 2 | 12-06T05:36 |
| unist-rpg | UNIST | 33 | 21 | parts | O | 4 | 12-06T05:34 |
| uos-rpg | 시립대 | 35 | 20 | - | O | 1 | success 12-06T02:01 |
| ut-rpg | 교통대 | 35 | 24 | parts | O | 2 | success 12-06T02:01 |

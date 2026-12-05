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

## 콘텐츠와 배포 (T02, 2026-12-05 21:40Z 갱신, `python3 docs/ralph/status.py`로 다시 만든다)
tales는 이야기 길, 명물, 사람 수 합. 정문 arch는 기본 아치(실제 모양 아님), parts는 실제 모양, -는 정문 없음.

| 저장소 | 이름 | facts | tales | 정문 | facades | 랜드마크 | Pages |
|---|---|---|---|---|---|---|---|
| cbnu-rpg | 충북대 | 31 | 22 | parts | O | 2 | success 12-05T20:51 |
| changwon-rpg | 창원대 | 33 | 22 | parts | O | 2 | success 12-05T20:51 |
| chonnam-rpg | 전남대 | 33 | 22 | parts | O | 5 | success 12-05T20:51 |
| chungnam-rpg | 충남대 | 33 | 22 | parts | O | 3 | success 12-05T20:51 |
| dgist-rpg | DGIST | 33 | 22 | parts | O | 2 | success 12-05T20:51 |
| gist-rpg | GIST | 32 | 22 | parts | O | 4 | success 12-05T20:51 |
| gknu-rpg | 경국대 | 26 | 25 | parts | O | 4 | success 12-05T20:51 |
| gnu-rpg | 경상국립대 | 33 | 22 | parts | O | 2 | success 12-05T20:51 |
| hanbat-rpg | 한밭대 | 34 | 22 | parts | O | 5 | success 12-05T20:51 |
| hknu-rpg | 한경국립대 | 36 | 23 | parts | O | 2 | success 12-05T21:37 |
| inu-rpg | 인천대 | 33 | 22 | parts | O | 3 | success 12-05T20:51 |
| jbnu-rpg | 전북대 | 33 | 22 | parts | O | 3 | success 12-05T20:51 |
| jejunu-rpg | 제주대 | 32 | 22 | parts | O | 3 | success 12-05T20:51 |
| kangwon-rpg | 강원대 | 34 | 20 | parts | O | 3 | success 12-05T20:51 |
| kmou-rpg | 해양대 | 26 | 23 | parts | O | 3 | success 12-05T20:52 |
| knsu-rpg | 한체대 | 33 | 22 | parts | O | 3 | success 12-05T20:52 |
| knue-rpg | 교원대 | 33 | 25 | parts | O | 3 | success 12-05T20:52 |
| kongju-rpg | 공주대 | 31 | 26 | parts | O | 2 | success 12-05T20:52 |
| kumoh-rpg | 금오공대 | 34 | 26 | parts | O | 3 | success 12-05T20:52 |
| kunsan-rpg | 군산대 | 30 | 22 | parts | O | 3 | success 12-05T20:52 |
| kyungpook-rpg | 경북대 | 33 | 18 | parts | O | 3 | success 12-05T20:52 |
| mmu-rpg | 목포해양대 | 26 | 22 | parts | O | 3 | success 12-05T20:52 |
| mokpo-rpg | 목포대 | 35 | 19 | parts | O | 3 | 12-05T21:38 |
| pknu-rpg | 부경대 | 36 | 23 | parts | O | 3 | 12-05T21:38 |
| pnu-rpg | 부산대 | 34 | 19 | parts | O | 3 | success 12-05T20:52 |
| seoultech-rpg | 서울과기대 | 26 | 22 | arch | O | 3 | success 12-05T20:52 |
| sunchon-rpg | 순천대 | 32 | 22 | parts | O | 2 | success 12-05T20:52 |
| unist-rpg | UNIST | 33 | 19 | parts | O | 4 | success 12-05T20:52 |
| uos-rpg | 시립대 | 35 | 19 | - | O | 1 | success 12-05T21:37 |
| ut-rpg | 교통대 | 35 | 24 | parts | O | 2 | success 12-05T20:52 |

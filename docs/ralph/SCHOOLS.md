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

## 콘텐츠와 배포 (T02, 2026-12-05 10:36Z 갱신, `python3 docs/ralph/status.py`로 다시 만든다)
tales는 이야기 길, 명물, 사람 수 합. 정문 arch는 기본 아치(실제 모양 아님), parts는 실제 모양, -는 정문 없음.

| 저장소 | 이름 | facts | tales | 정문 | facades | 랜드마크 | Pages |
|---|---|---|---|---|---|---|---|
| cbnu-rpg | 충북대 | 31 | 22 | parts | O | 2 | success 12-05T09:53 |
| changwon-rpg | 창원대 | 23 | 22 | parts | O | 2 | success 12-05T09:53 |
| chonnam-rpg | 전남대 | 23 | 22 | parts | O | 5 | success 12-05T09:53 |
| chungnam-rpg | 충남대 | 22 | 22 | parts | O | 3 | success 12-05T09:53 |
| dgist-rpg | DGIST | 22 | 22 | parts | O | 2 | success 12-05T09:53 |
| gist-rpg | GIST | 21 | 19 | parts | O | 4 | success 12-05T09:53 |
| gknu-rpg | 경국대 | 26 | 25 | parts | O | 4 | success 12-05T09:53 |
| gnu-rpg | 경상국립대 | 22 | 19 | parts | O | 2 | success 12-05T09:53 |
| hanbat-rpg | 한밭대 | 23 | 19 | parts | O | 5 | success 12-05T09:53 |
| hknu-rpg | 한경국립대 | 25 | 23 | parts | O | 2 | success 12-05T09:53 |
| inu-rpg | 인천대 | 21 | 22 | parts | O | 3 | success 12-05T09:53 |
| jbnu-rpg | 전북대 | 22 | 22 | parts | O | 3 | success 12-05T09:53 |
| jejunu-rpg | 제주대 | 22 | 19 | parts | O | 3 | success 12-05T09:53 |
| kangwon-rpg | 강원대 | 22 | 20 | parts | O | 3 | success 12-05T09:53 |
| kmou-rpg | 해양대 | 26 | 23 | parts | O | 3 | success 12-05T09:53 |
| knsu-rpg | 한체대 | 23 | 19 | parts | O | 3 | success 12-05T09:53 |
| knue-rpg | 교원대 | 22 | 25 | parts | O | 3 | success 12-05T09:53 |
| kongju-rpg | 공주대 | 22 | 26 | parts | O | 2 | success 12-05T09:53 |
| kumoh-rpg | 금오공대 | 24 | 26 | parts | O | 3 | success 12-05T09:53 |
| kunsan-rpg | 군산대 | 30 | 22 | parts | O | 3 | success 12-05T09:53 |
| kyungpook-rpg | 경북대 | 22 | 18 | parts | O | 3 | success 12-05T09:53 |
| mmu-rpg | 목포해양대 | 26 | 22 | parts | O | 3 | success 12-05T09:53 |
| mokpo-rpg | 목포대 | 25 | 19 | parts | O | 3 | success 12-05T09:54 |
| pknu-rpg | 부경대 | 25 | 23 | parts | O | 3 | success 12-05T09:54 |
| pnu-rpg | 부산대 | 23 | 19 | parts | O | 3 | success 12-05T09:54 |
| seoultech-rpg | 서울과기대 | 26 | 22 | arch | O | 3 | success 12-05T09:54 |
| sunchon-rpg | 순천대 | 22 | 22 | parts | O | 2 | success 12-05T09:54 |
| unist-rpg | UNIST | 21 | 19 | parts | O | 4 | success 12-05T09:54 |
| uos-rpg | 시립대 | 24 | 19 | - | O | 1 | success 12-05T09:54 |
| ut-rpg | 교통대 | 24 | 24 | parts | O | 2 | success 12-05T09:54 |

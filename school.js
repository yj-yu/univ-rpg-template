/* school.js: 이 저장소의 학교 설정. 엔진 파일(world, player, rpg, ui, roles, main, i18n)은 모든 지거국 *-rpg 저장소가 같고,
   학교마다 다른 것은 이 파일, content/*.json, tools/site.json, campus.json 뿐이다.
   start: 정문 안쪽 시작 자리(site.json origin 기준 미터, x 동쪽 z 남쪽), yaw: 바라보는 쪽.
   quests: {id, t:[한국어, English], rx(건물 이름 정규식) 또는 kind, goal, xp} */
window.SCHOOL = {
 "id": "kyungpook",
 "short": [
  "경북대",
  "KNU"
 ],
 "full": [
  "경북대학교",
  "Kyungpook National University"
 ],
 "campus": [
  "대구캠퍼스",
  "Daegu campus"
 ],
 "start": [
  320,
  581
 ],
 "yaw": -2.567,
 "titles": [
  [
   1,
   "새내기",
   "Freshman"
  ],
  [
   3,
   "산격동 산책러",
   "Sangyeok-dong Stroller"
  ],
  [
   5,
   "캠퍼스 지도 장인",
   "Campus Cartographer"
  ],
  [
   8,
   "일청담 오리 친구",
   "Friend of Ilcheongdam's Ducks"
  ],
  [
   12,
   "중도 단골",
   "Library Regular"
  ],
  [
   16,
   "IT관 야행성",
   "Night Owl of the IT Buildings"
  ],
  [
   20,
   "졸업 프로젝트 생존자",
   "Capstone Survivor"
  ],
  [
   25,
   "복현 언덕 탐험가",
   "Bokhyeon Explorer"
  ],
  [
   30,
   "경대 전설",
   "KNU Legend"
  ]
 ],
 "quests": [
  {
   "id": "lib",
   "t": [
    "중앙도서관 찾아가기",
    "Visit the Central Library"
   ],
   "kind": "library",
   "goal": 1,
   "xp": 50
  },
  {
   "id": "it",
   "t": [
    "IT 1호관부터 IT 4호관까지",
    "IT Buildings 1 to 4"
   ],
   "rx": "^IT [1-4]호관$",
   "goal": 4,
   "xp": 120
  },
  {
   "id": "eng",
   "t": [
    "공대 호관 다섯 곳",
    "Five engineering halls"
   ],
   "rx": "^공대 ?[0-9]+A?호관$",
   "goal": 5,
   "xp": 120
  },
  {
   "id": "hum",
   "t": [
    "인문대학, 사회과학대학, 경상대학, 법과대학 들러 보기",
    "Humanities, Social Science, Business and Law colleges"
   ],
   "rx": "^인문대학$|^사회과학대학$|^경상대학$|^법과대학$",
   "goal": 4,
   "xp": 100
  },
  {
   "id": "dorm",
   "t": [
    "생활관 세 곳 둘러보기",
    "Tour three dorms"
   ],
   "kind": "dorm",
   "goal": 3,
   "xp": 80
  }
 ],
 "testBuilding": "본관"
};
document.documentElement.style.setProperty("--c1", "#a4123f");
document.documentElement.style.setProperty("--c2", "#d0353f");
/* school-mascot: 학교 색과 상징물(mascot.js, loading.js가 읽는다). 출처는 mascot.source */
Object.assign(window.SCHOOL, {
 "colors": {
  "main": "#a4123f",
  "accent": "#f2c14e"
 },
 "mascot": {
  "kind": "ox",
  "stripes": true,
  "body": "#9a6a3a",
  "belly": "#d9b48a",
  "dark": "#2b1a10",
  "name": [
   "호반우",
   "Hobanwoo"
  ],
  "about": [
   "경북대 상징동물 호반우는 호랑이 무늬를 두른 토종 칡소로, 순하지만 힘이 세요.",
   "Hobanwoo, KNU's symbol animal, is a native Korean brindle cow with tiger stripes, gentle but strong."
  ],
  "lines": [
   [
    "음머! 일청담 한 바퀴 돌고 왔어요.",
    "Moo! Just did a lap around Ilcheongdam."
   ]
  ],
  "source": "https://knu.ac.kr/wbbs/wbbs/download/KNU_Character(Mark)_Manual.pdf",
  "emoji": "🐂"
 }
});

/* school-landmarks: 대표 랜드마크(campus-landmarks.js가 읽는다). 자리는 OSM 노드와 길, 모양은 공개 자료 설명을 보고 단순화한 것 */
window.SCHOOL.landmarks = [
 {"id": "gate", "kind": "gate", "style": "arch", "at": [357, 547], "name": ["경북대학교 정문", "KNU Main Gate"], "plate": ["경북대학교", "KYUNGPOOK NATIONAL UNIVERSITY"], "about": ["대학로 쪽으로 난 정문. 신입생 사진의 단골 배경이에요.", "The main gate facing Daehak-ro, a classic spot for freshman photos."]},
 {"id": "clock", "kind": "clocktower", "at": [152, 148.2], "name": ["시계탑", "Clock Tower"], "about": ["일청담 옆 시계탑. 약속 장소로 '시계탑 앞'이면 다 알아들어요.", "The clock tower by Ilcheongdam. Say 'at the clock tower' and everyone knows where to meet."], "h": 16, "r": 1.8},
 {"id": "ilcheong", "kind": "fountain", "at": [156, 203.3], "name": ["일청담 분수", "Ilcheongdam Fountain"], "about": ["캠퍼스 한가운데 연못 일청담의 분수. 봄이면 벚꽃이 물에 비쳐요.", "The fountain in Ilcheongdam, the pond at the heart of campus. Cherry blossoms reflect here in spring."], "r": 4}
];

# 학교별 콘텐츠. 사실은 위키백과(한국어) 공개 문서와 OSM 지도 이름으로 확인한 것만, 장면은 지어낸 이야기.
# 실존 인물 이름 금지. 가운뎃점 금지(역사 표기 5·18, 10·16 예외).

def T(ko, en): return [ko, en]

COMMON_TITLES = lambda local: [
    [1, "새내기", "Freshman"], [3, local[0][0], local[0][1]], [5, "캠퍼스 지도 장인", "Campus Cartographer"],
    [8, local[1][0], local[1][1]], [12, "중도 단골", "Library Regular"], [16, local[2][0], local[2][1]],
    [20, "졸업 프로젝트 생존자", "Capstone Survivor"], [25, local[3][0], local[3][1]], [30, local[4][0], local[4][1]]]

S = {}

S['pnu'] = dict(
  short=T("부산대", "PNU"), full=T("부산대학교", "Pusan National University"), campus=T("부산캠퍼스", "Busan campus"),
  colors=("#005baa", "#00a651"), gate_from=(496, 306),
  titles=COMMON_TITLES([("장전동 산책러", "Jangjeon-dong Stroller"), ("넉넉한터 단골", "Neongneokhanteo Regular"), ("새벽벌 독서가", "Saebyeokbeol Reader"), ("금정산 바람", "Geumjeongsan Breeze"), ("효원 전설", "Hyowon Legend")]),
  quests=[
    dict(id="lib", t=T("새벽벌도서관과 중앙도서관 둘 다 찾기", "Find both Saebyeokbeol Library and the Central Library"), rx="새벽벌도서관|중앙도서관", goal=2, xp=80),
    dict(id="eng", t=T("공학관 다섯 곳 둘러보기", "Tour five engineering buildings"), rx="공학관", goal=5, xp=120),
    dict(id="hum", t=T("인문관, 사회관, 법학관, 상학관 들러 보기", "Humanities, Social Science, Law and Business halls"), rx="^인문관$|^사회관$|^법학관$|상학관", goal=4, xp=100),
    dict(id="art", t=T("예술관, 음악관, 미술관, 조형관 둘러보기", "Tour the Arts, Music, Art and Design halls"), rx="^예술관$|^음악관$|^미술관$|^조형관$", goal=4, xp=100),
    dict(id="dorm", t=T("기숙사(진리관, 웅비관, 효원재) 찾기", "Find the dorms (Jinri, Woongbi, Hyowonjae)"), kind="dorm", goal=3, xp=80),
  ],
  facts=[
    T("부산대학교는 1946년 문을 열었고, 광복 뒤 처음 세워진 국립 종합대학으로 소개된다.", "Pusan National University opened in 1946 and is described as the first national comprehensive university founded after liberation."),
    T("학교 상징 동물은 독수리, 교색은 청색과 녹색이다.", "The school's symbol is the eagle, and its colors are blue and green."),
    T("10·16기념관 이름은 1979년 10월 16일 이 학교 학생들이 앞장선 부마민주항쟁에서 왔다.", "The 10.16 Memorial Hall is named for October 16, 1979, the start of the Bu-Ma Democratic Protests led by students here."),
    T("부산캠퍼스는 금정산 자락에 기대 있어 정문에서 안쪽으로 갈수록 길이 오르막이 된다.", "The Busan campus leans on the foot of Geumjeongsan, so paths climb uphill as you head in from the main gate."),
    T("새벽벌도서관의 '새벽벌'은 학교 별칭 효원(曉原)을 우리말로 푼 것이다.", "Saebyeokbeol, 'dawn field', is the native Korean rendering of Hyowon, the school's nickname."),
    T("캠퍼스는 부산, 양산, 밀양, 아미 네 곳에 있다. 이 게임은 금정구 장전동 부산캠퍼스다.", "PNU has four campuses: Busan, Yangsan, Miryang and Ami. This game is the Busan campus in Jangjeon-dong."),
  ],
  spots=[
    dict(id="gate", n="정문", r=24, d="부산대학로 쪽 정문. 지하철역에서 걸어온 사람들이 여기서 언덕을 오르기 시작한다.", en=dict(n="Main Gate", d="The main gate on Busandaehak-ro. People walking up from the subway start the climb here.")),
    dict(id="plaza", n="넉넉한터", area="넉넉한터", c=[0, 0], r=30, d="학생들이 모이는 넓은 마당. 축제 무대도, 동아리 공연도 여기서 열린다.", en=dict(n="Neongneokhanteo Plaza", d="A wide open plaza where students gather. Festival stages and club shows go up here.")),
    dict(id="field", n="대운동장", area="대운동장", c=[0, 0], r=40, d="트랙이 둘러싼 대운동장. 아침이면 걷기 운동하는 동네 사람들도 보인다.", en=dict(n="Main Stadium", d="The main field ringed by a track. In the morning you see neighbors out for a walk too.")),
    dict(id="peak", n="금정산 자락", peak=[-860, -870, -300, 870], c=[-700, 0], r=40, d="캠퍼스 뒤 금정산으로 이어지는 높은 곳. 내려다보면 장전동 지붕들과 온천천이 보인다.", en=dict(n="Geumjeongsan Slope", d="High ground leading up to Geumjeongsan behind campus. Below you see Jangjeon-dong rooftops and the Oncheoncheon stream.")),
  ],
  roles=dict(
    fresh=["gate", "중앙도서관 (제1도서관)", "학생회관", "plaza", "새벽벌도서관(제2도서관)"],
    grad=["제11공학관", "새벽벌도서관(제2도서관)", "공동실험실습관", "금정회관", "peak"],
    staff=["대학본부", "gate", "10.16기념관", "박물관 A동"],
    local=dict(id="hiker", icon="🥾", n=T("금정산 등산객", "Geumjeongsan Hiker"), d=T("동네 주민. 캠퍼스를 지나 금정산 쪽으로 오른다.", "A local walking through campus up toward Geumjeongsan."),
      steps=[("gate", T("정문으로 들어서기", "Enter through the main gate"), T("주말 아침. 산으로 가는 길에 학교 구경을 하기로 한다.", "A weekend morning. You decide to look around campus on the way to the mountain.")),
             ("박물관 A동", T("박물관 들러 보기(E)", "Stop by the Museum (E)"), T("전시실 안이 조용하다. 이 언덕의 오랜 이야기가 유리장 안에 있다.", "The gallery is quiet. The long story of this hillside sits behind glass.")),
             ("field", T("대운동장 한 바퀴", "One lap of the main stadium"), T("트랙을 도는 사람들 틈에 끼어 몸을 푼다.", "You warm up among the people circling the track.")),
             ("peak", T("금정산 자락까지 오르기", "Climb to the Geumjeongsan slope"), T("숨이 차오를 즈음 바다 쪽 하늘이 트인다.", "Just as you run out of breath, the sky opens toward the sea."))])),
)

S['kyungpook'] = dict(
  short=T("경북대", "KNU"), full=T("경북대학교", "Kyungpook National University"), campus=T("대구캠퍼스", "Daegu campus"),
  colors=("#a4123f", "#d0353f"), gate_from=(260, 706),
  titles=COMMON_TITLES([("산격동 산책러", "Sangyeok-dong Stroller"), ("일청담 오리 친구", "Friend of Ilcheongdam's Ducks"), ("IT관 야행성", "Night Owl of the IT Buildings"), ("복현 언덕 탐험가", "Bokhyeon Explorer"), ("경대 전설", "KNU Legend")]),
  quests=[
    dict(id="lib", t=T("중앙도서관 찾아가기", "Visit the Central Library"), kind="library", goal=1, xp=50),
    dict(id="it", t=T("IT 1호관부터 IT 4호관까지", "IT Buildings 1 to 4"), rx="^IT [1-4]호관$", goal=4, xp=120),
    dict(id="eng", t=T("공대 호관 다섯 곳", "Five engineering halls"), rx="^공대 ?[0-9]+A?호관$", goal=5, xp=120),
    dict(id="hum", t=T("인문대학, 사회과학대학, 경상대학, 법과대학 들러 보기", "Humanities, Social Science, Business and Law colleges"), rx="^인문대학$|^사회과학대학$|^경상대학$|^법과대학$", goal=4, xp=100),
    dict(id="dorm", t=T("생활관 세 곳 둘러보기", "Tour three dorms"), kind="dorm", goal=3, xp=80),
  ],
  facts=[
    T("경북대는 1946년 대구사범대학, 대구의과대학, 대구농과대학으로 승격한 학교들을 합쳐 1951년 종합대학으로 출범했다.", "KNU launched as a comprehensive university in 1951, combining Daegu's teachers, medical and agricultural colleges, which had been upgraded in 1946."),
    T("본캠퍼스는 대구 북구 산격동에 있고, 의대 쪽 캠퍼스는 중구, 제2캠퍼스는 상주에 있다.", "The main campus is in Sangyeok-dong, Buk-gu, Daegu. The medical campus is in Jung-gu, and a second campus is in Sangju."),
    T("대구와 경북에서는 학교를 흔히 '경대'라고 줄여 부른다.", "Around Daegu and Gyeongbuk people usually call it 'Gyeongdae' for short."),
    T("캠퍼스 한가운데 연못 일청담은 시험 기간 산책 코스로 사랑받는다.", "Ilcheongdam, the pond in the middle of campus, is a favorite exam-week walking loop."),
    T("공대와 IT대 건물은 '몇 호관'으로 불러서 처음 온 사람은 번호부터 외운다.", "Engineering and IT buildings go by number, so newcomers start by memorizing the numbers."),
  ],
  spots=[
    dict(id="gate", n="정문", r=24, d="대학로 쪽 정문. 버스에서 내리면 넓은 길이 캠퍼스 안쪽으로 곧게 뻗어 있다.", en=dict(n="Main Gate", d="The main gate on Daehak-ro. Off the bus, a wide road runs straight into campus.")),
    dict(id="pond", n="일청담", area="일청담", c=[150, -60], r=28, d="캠퍼스 한가운데 연못. 분수 소리 옆 벤치는 늘 자리가 없다.", en=dict(n="Ilcheongdam Pond", d="The pond at the heart of campus. Benches by the fountain are never free.")),
    dict(id="field", n="대운동장", area="대운동장 (Main Playground)", c=[0, 0], r=40, d="체육대회 날이면 학과 깃발이 줄지어 서는 대운동장.", en=dict(n="Main Field", d="On sports day department flags line up along this field.")),
    dict(id="park", n="KNU 센트럴파크", area="KNU 센트럴파크", c=[0, 0], r=30, d="잔디밭과 나무 그늘. 점심 먹고 잠깐 눕기 좋은 곳.", en=dict(n="KNU Central Park", d="Lawn and shade trees. A good place for a short lie-down after lunch.")),
  ],
  roles=dict(
    fresh=["gate", "본관", "경북대학교 중앙도서관", "pond", "복지관"],
    grad=["IT 4호관", "경북대학교 중앙도서관", "반도체융합연구동", "복현회관", "park"],
    staff=["본관", "gate", "경북대학교 대강당", "글로벌플라자"],
    local=dict(id="walker", icon="🦆", n=T("일청담 산책객", "Ilcheongdam Walker"), d=T("동네 주민. 저녁마다 캠퍼스를 한 바퀴 돈다.", "A neighbor who loops the campus every evening."),
      steps=[("gate", T("정문으로 들어서기", "Enter through the main gate"), T("퇴근길에 운동화를 갈아 신고 캠퍼스로 들어선다.", "On the way home from work you switch to sneakers and walk in.")),
             ("pond", T("일청담 한 바퀴", "One lap of Ilcheongdam"), T("물가에 오리 몇 마리가 줄지어 떠 있다.", "A few ducks float in a line by the water.")),
             ("경북대학교 박물관", T("박물관 앞 들러 보기(E)", "Stop by the Museum (E)"), T("마당의 오래된 석물 앞에서 잠깐 걸음을 멈춘다.", "You pause in front of the old stone relics in the yard.")),
             ("field", T("대운동장에서 마무리 걷기", "Finish with a walk at the main field"), T("트랙 위로 해가 진다. 오늘도 만 보를 넘겼다.", "The sun sets over the track. Another ten thousand steps."))])),
)

S['chonnam'] = dict(
  short=T("전남대", "CNU"), full=T("전남대학교", "Chonnam National University"), campus=T("광주캠퍼스", "Gwangju campus"),
  colors=("#00704a", "#1f9d6b"), gate_from=None, start_near=(122, 180),
  titles=COMMON_TITLES([("용봉동 산책러", "Yongbong-dong Stroller"), ("봉지 벤치 단골", "Bongji Bench Regular"), ("민주마루 탐방가", "Minju Maru Visitor"), ("용봉탑 수호자", "Keeper of Yongbong Tower"), ("전대 전설", "CNU Legend")]),
  quests=[
    dict(id="lib", t=T("중앙도서관과 도서관 별관 찾기", "Find the Central Library and its annex"), rx="중앙도서관|도서관 별관", goal=2, xp=80),
    dict(id="hist", t=T("민주마루와 민주역사기념관 들러 보기", "Visit Minju Maru and the Democracy History Hall"), rx="민주마루|민주역사기념관", goal=2, xp=100),
    dict(id="eng", t=T("공과대 호관 네 곳", "Four engineering halls"), rx="^공과대 [0-9]호관$", goal=4, xp=100),
    dict(id="hum", t=T("인문대 1, 2, 3호관", "Humanities halls 1, 2 and 3"), rx="^인문대 [1-3]호관$", goal=3, xp=90),
    dict(id="dorm", t=T("생활관 세 곳 둘러보기", "Tour three dorms"), kind="dorm", goal=3, xp=80),
  ],
  facts=[
    T("전남대학교는 1952년 문을 연 호남의 거점국립대학이다. 광주, 여수, 화순에 캠퍼스가 있다.", "Chonnam National University opened in 1952 as the flagship national university of the Honam region, with campuses in Gwangju, Yeosu and Hwasun."),
    T("학교 상징은 용과 봉황이다. 캠퍼스가 있는 동네 이름도 용봉동이다.", "The school's symbols are the dragon and the phoenix, and the neighborhood is even called Yongbong-dong."),
    T("1980년 5월 18일 아침, 전남대 정문 앞에서 학생들과 계엄군이 맞선 일이 5·18민주화운동의 시작으로 기록된다.", "On the morning of May 18, 1980, students faced martial law troops at the CNU main gate, recorded as the start of the 5.18 Democratic Uprising."),
    T("캠퍼스 곳곳에 5·18 소공원, 오월열사 기억정원 같은 기억의 장소가 있다.", "Places of remembrance such as the 5.18 Park and the May Martyrs Memorial Garden are scattered around campus."),
    T("봉지는 캠퍼스 안 연못이다. 물가 산책길이 시험 기간 쉼터가 된다.", "Bongji is the pond on campus. Its waterside path becomes an exam-week refuge."),
  ],
  spots=[
    dict(id="gate", n="용봉탑", r=24, d="학교 상징 용과 봉황을 담은 탑. 캠퍼스 약속 장소로 자주 쓰인다.", en=dict(n="Yongbong Tower", d="A tower carrying the school's dragon and phoenix. A common meeting spot on campus.")),
    dict(id="square", n="5·18광장", area="5.18광장", c=[0, 0], r=30, d="1980년 5월을 기억하는 광장. 해마다 5월이면 추모 행사가 열린다.", en=dict(n="5.18 Square", d="A square remembering May 1980. Memorial events are held here every May.")),
    dict(id="pond", n="봉지", area="봉지", c=[0, 0], r=28, d="캠퍼스 안 연못. 물가를 따라 걷다 보면 머리가 조금 가벼워진다.", en=dict(n="Bongji Pond", d="The campus pond. A walk along the water clears your head a little.")),
    dict(id="field", n="종합운동장", area="전남대종합운동장", c=[0, 0], r=40, d="체육대회 날이면 응원 소리로 가득 차는 운동장.", en=dict(n="Sports Ground", d="On sports day this ground fills with cheering.")),
  ],
  roles=dict(
    fresh=["gate", "대학본부", "중앙도서관", "pond", "제1학생마루"],
    grad=["AI융합대학", "중앙도서관", "공동실험실습관", "용봉관", "pond"],
    staff=["대학본부", "gate", "용봉문화관", "민주마루"],
    local=dict(id="memory", icon="🌿", n=T("오월길 걷는 사람", "May Path Walker"), d=T("광주 시민. 캠퍼스 안 기억의 장소들을 차례로 걷는다.", "A Gwangju local walking the campus places of remembrance in turn."),
      steps=[("gate", T("용봉탑에서 출발", "Start at Yongbong Tower"), T("오늘은 천천히 걸으며 오래된 이야기를 따라가 보기로 한다.", "Today you walk slowly and follow an old story.")),
             ("square", T("5·18광장 찾기", "Find 5.18 Square"), T("광장 가운데 서니 바람 소리만 들린다.", "Standing in the middle of the square, you hear only the wind.")),
             ("민주역사기념관", T("민주역사기념관 둘러보기(E)", "Look around the Democracy History Hall (E)"), T("사진 속 학생들 나이가 지금 학생들과 같다.", "The students in the photos are the same age as the students outside.")),
             ("pond", T("봉지 물가에서 쉬기", "Rest by Bongji Pond"), T("물가 벤치에 앉아 오늘 본 것들을 천천히 떠올린다.", "On a bench by the water you slowly go over what you saw today."))])),
)

S['jbnu'] = dict(
  short=T("전북대", "JBNU"), full=T("전북대학교", "Jeonbuk National University"), campus=T("전주캠퍼스", "Jeonju campus"),
  colors=("#004ea2", "#2f80d0"), gate_from=(-313, 579), gate_in=40,
  titles=COMMON_TITLES([("덕진동 산책러", "Deokjin-dong Stroller"), ("건지광장 단골", "Geonji Plaza Regular"), ("표범의 친구", "Friend of the Leopard"), ("건지산 숲길 탐험가", "Geonjisan Trail Explorer"), ("전북대 전설", "JBNU Legend")]),
  quests=[
    dict(id="lib", t=T("중앙도서관 찾아가기", "Visit the Central Library"), rx="^중앙도서관$", goal=1, xp=50),
    dict(id="eng", t=T("공과대학 호관 다섯 곳", "Five engineering halls"), rx="^공과대학 [0-9]호관$", goal=5, xp=120),
    dict(id="hum", t=T("인문대학, 사회과학대학, 상과대학 들러 보기", "Humanities, Social Science and Business colleges"), rx="^인문대학 1호관$|^사회과학대학$|^상과대학 1호관$", goal=3, xp=90),
    dict(id="art", t=T("예술대학과 박물관 둘러보기", "Tour the Arts college and museums"), rx="^예술대학 본관$|전북대학교박물관|자연사 박물관", goal=3, xp=90),
    dict(id="dorm", t=T("생활관 세 곳 둘러보기", "Tour three dorms"), kind="dorm", goal=3, xp=80),
  ],
  facts=[
    T("전북대학교는 1947년 호남에서 처음 세워진 국립대학으로 소개된다.", "Jeonbuk National University, founded in 1947, is described as the first national university in the Honam region."),
    T("학교 상징 동물은 표범이다. 캠퍼스 안에 표범 조각상이 있다.", "The school's symbol animal is the leopard, and there is a leopard statue on campus."),
    T("건학 이념은 자유, 정의, 창조다.", "Its founding ideals are freedom, justice and creativity."),
    T("신정문은 기와지붕을 얹은 한옥 모양 정문이다. 전주 한옥마을과 잘 어울린다는 말을 듣는다.", "The new main gate is a hanok-style gate with a tiled roof, said to suit Jeonju's hanok heritage."),
    T("캠퍼스 북쪽은 건지산 숲과 맞닿아 있어 수업 사이에 숲길을 걷는 사람이 많다.", "The north side of campus meets the Geonjisan forest, so many people walk the trails between classes."),
  ],
  spots=[
    dict(id="gate", n="신정문", r=26, d="기와지붕을 얹은 한옥 정문. 사진 찍는 사람이 늘 몇 명 있다.", en=dict(n="New Main Gate", d="A hanok gate under a tiled roof. There are always a few people taking photos.")),
    dict(id="leopard", n="표범상", near_xy=(-372, 313), r=22, d="학교 상징 표범 조각상. 시험 전날 쓰다듬고 가는 학생도 있다고 한다.", en=dict(n="Leopard Statue", d="The school's leopard statue. Some students give it a pat before an exam.")),
    dict(id="field", n="대운동장", area_t="pitch", c=[0, 0], area="운동장", r=40, d="체육대회와 축제가 열리는 운동장.", en=dict(n="Main Field", d="The field where sports day and festivals happen.")),
    dict(id="peak", n="건지산 숲길", area="건지산", c=[600, -700], r=45, d="캠퍼스 뒤 건지산 숲. 나무 사이로 바람이 시원하다.", en=dict(n="Geonjisan Forest Trail", d="The Geonjisan woods behind campus. The breeze between the trees is cool.")),
  ],
  roles=dict(
    fresh=["gate", "대학본부", "중앙도서관", "leopard", "후생관"],
    grad=["공과대학 7호관", "중앙도서관", "전북대학교 합동연구동", "진수당", "peak"],
    staff=["대학본부", "gate", "삼성문화회관", "전대학술문화관"],
    local=dict(id="hiker", icon="🌲", n=T("건지산 산책객", "Geonjisan Walker"), d=T("전주 시민. 캠퍼스를 지나 건지산 숲길로 간다.", "A Jeonju local walking through campus to the Geonjisan trails."),
      steps=[("gate", T("신정문으로 들어서기", "Enter through the new main gate"), T("기와 처마 아래를 지나며 오늘 걸을 길을 그려 본다.", "Passing under the tiled eaves, you picture today's route.")),
             ("전북대학교박물관", T("박물관 들러 보기(E)", "Stop by the Museum (E)"), T("전북 땅에서 나온 유물들이 조용히 기다리고 있다.", "Artifacts dug from Jeonbuk soil wait quietly.")),
             ("leopard", T("표범상과 인사", "Say hello to the leopard"), T("표범은 오늘도 같은 자세로 캠퍼스를 지킨다.", "The leopard guards the campus in the same pose as always.")),
             ("peak", T("건지산 숲길로", "Into the Geonjisan trails"), T("숲에 들어서자 도시 소리가 한 겹 멀어진다.", "Once in the woods, the city noise fades a layer."))])),
)

S['chungnam'] = dict(
  short=T("충남대", "CNU"), full=T("충남대학교", "Chungnam National University"), campus=T("대덕캠퍼스", "Daedeok campus"),
  colors=("#003876", "#0b6bb8"), gate_from=None, start_near=(-175, 395),
  titles=COMMON_TITLES([("궁동 산책러", "Gung-dong Stroller"), ("반도지 벤치 단골", "Bandoji Bench Regular"), ("백마 기수", "White Horse Rider"), ("어은동산 탐험가", "Eeun Hill Explorer"), ("충남대 전설", "CNU Legend")]),
  quests=[
    dict(id="lib", t=T("중앙도서관 찾아가기", "Visit the Central Library"), rx="충남대학교 중앙도서관", goal=1, xp=50),
    dict(id="eng", t=T("공과대학 호관 네 곳", "Four engineering halls"), rx="^공과대학 ?[0-9]호관$", goal=4, xp=100),
    dict(id="sci", t=T("자연과학대학 호관 세 곳", "Three natural science halls"), rx="^자연과학대학 [0-9]호관$", goal=3, xp=90),
    dict(id="union", t=T("학생회관 세 곳 다 들러 보기", "Visit all three student unions"), rx="학생회관", goal=3, xp=90),
    dict(id="dorm", t=T("학생생활관 다섯 동", "Five dorm buildings"), kind="dorm", goal=5, xp=100),
  ],
  facts=[
    T("충남대학교는 1952년 도립 종합대학으로 세워졌다. 처음 캠퍼스는 대전 대사동의 보운캠퍼스였다.", "Chungnam National University was founded in 1952 as a provincial comprehensive university. Its first campus was Boun campus in Daesa-dong, Daejeon."),
    T("1962년 대학 정비 때 충북대와 잠시 합쳐 국립 충청대학교가 되었다가, 1963년 다시 나뉘었다.", "In the 1962 university reorganization it briefly merged with Chungbuk into Chungcheong National University, then split again in 1963."),
    T("학교 상징은 은행나무, 철쭉, 백마다. 캠퍼스 안에 백마상이 있다.", "The school's symbols are the ginkgo, the azalea and the white horse, and there is a white horse statue on campus."),
    T("대덕캠퍼스는 대전 유성구 궁동에 있고, 대덕연구단지와 가깝다.", "The Daedeok campus is in Gung-dong, Yuseong-gu, close to the Daedeok research complex."),
    T("가을이면 은행나무 길이 노랗게 물들어 사진 찍는 사람이 많다.", "In autumn the ginkgo paths turn yellow and fill with people taking photos."),
  ],
  spots=[
    dict(id="gate", n="백마상", r=24, d="학교 상징 백마 조각상. 신입생 단체 사진이 여기서 많이 찍힌다.", en=dict(n="White Horse Statue", d="The school's white horse statue. Many freshman group photos are taken here.")),
    dict(id="pond", n="반도지", area="반도지", c=[0, 0], r=28, d="캠퍼스 안 연못. 물가 산책길이 짧아도 기분 전환에 딱 좋다.", en=dict(n="Bandoji Pond", d="A pond on campus. The waterside path is short but perfect for a reset.")),
    dict(id="pond2", n="영탑지", area="영탑지", c=[0, 0], r=28, d="또 하나의 연못. 저녁이면 물에 건물 불빛이 비친다.", en=dict(n="Yeongtapji Pond", d="Another pond. In the evening the building lights reflect on the water.")),
    dict(id="peak", n="어은동산", area="어은동산", c=[0, 0], r=40, d="캠퍼스 옆 작은 숲 동산. 연구단지 쪽 하늘이 트인다.", en=dict(n="Eeun Hill", d="A small wooded hill by campus. The sky opens toward the research complex.")),
  ],
  roles=dict(
    fresh=["gate", "충남대학교 본부", "충남대학교 중앙도서관", "pond", "제2학생회관"],
    grad=["공과대학 4호관", "충남대학교 중앙도서관", "산학연교육연구관", "충남대학교 제3학생회관", "pond2"],
    staff=["충남대학교 본부", "gate", "정심화국제문화회관", "충남대학교 박물관"],
    local=dict(id="ginkgo", icon="🍂", n=T("은행나무길 산책객", "Ginkgo Path Walker"), d=T("대전 시민. 가을 캠퍼스를 걸으러 왔다.", "A Daejeon local here for an autumn walk on campus."),
      steps=[("gate", T("백마상에서 출발", "Start at the White Horse Statue"), T("노랗게 물든 길 끝에 백마가 서 있다.", "At the end of the yellow path stands the white horse.")),
             ("충남대학교 박물관", T("박물관 들러 보기(E)", "Stop by the Museum (E)"), T("전시실을 한 바퀴 돌고 나니 다리가 조금 풀린다.", "After a lap of the galleries your legs loosen up.")),
             ("pond", T("반도지 물가 걷기", "Walk by Bandoji Pond"), T("떨어진 은행잎이 물 위에 동동 떠 있다.", "Fallen ginkgo leaves bob on the water.")),
             ("peak", T("어은동산 오르기", "Climb Eeun Hill"), T("동산 위에서 보니 캠퍼스 지붕이 노란 숲 사이에 박혀 있다.", "From the hill, the campus roofs sit tucked into a yellow forest."))])),
)

S['kangwon'] = dict(
  short=T("강원대", "KNU"), full=T("강원대학교", "Kangwon National University"), campus=T("춘천캠퍼스", "Chuncheon campus"),
  colors=("#00539f", "#2c8fd6"), gate_from=(-527, 34), gate_in=30,
  titles=COMMON_TITLES([("효자동 산책러", "Hyoja-dong Stroller"), ("연적지 벤치 단골", "Yeonjeokji Bench Regular"), ("춘천 닭갈비 원정대", "Chuncheon Dakgalbi Squad"), ("구름다리 건너는 사람", "Cloud Bridge Crosser"), ("강대 전설", "KNU Legend")]),
  quests=[
    dict(id="lib", t=T("중앙도서관과 제2도서관 찾기", "Find the Central Library and Library 2"), rx="^중앙도서관$|^제2도서관$", goal=2, xp=80),
    dict(id="eng", t=T("공과대학 호관 다섯 곳", "Five engineering halls"), rx="^공과대학 [0-9]호관$", goal=5, xp=120),
    dict(id="sci", t=T("자연과학대학 호관 세 곳", "Three natural science halls"), rx="^자연과학대학 [0-9]호관$", goal=3, xp=90),
    dict(id="forest", t=T("산림대 1호관, 2호관과 구름다리", "Forestry halls 1 and 2 and the Cloud Bridge"), rx="산림대1호관|산림대2호관|산림대 구름다리", goal=3, xp=100),
    dict(id="dorm", t=T("생활관 네 곳 둘러보기", "Tour four dorms"), kind="dorm", goal=4, xp=100),
  ],
  facts=[
    T("강원대학교는 1947년 춘천에서 문을 열었다.", "Kangwon National University opened in Chuncheon in 1947."),
    T("2026년 3월 1일 국립강릉원주대학교와 합쳐 춘천, 강릉, 삼척, 원주 네 캠퍼스 체제의 통합 강원대학교가 되었다.", "On March 1, 2026 it merged with Gangneung-Wonju National University into one Kangwon National University with campuses in Chuncheon, Gangneung, Samcheok and Wonju."),
    T("통합 뒤 학생 수가 약 3만 명으로, 전국에서 손꼽히는 큰 국립대가 되었다.", "After the merger it has about 30,000 students, one of the largest national universities in Korea."),
    T("춘천캠퍼스에는 연적지라는 연못과 산책로가 있다.", "The Chuncheon campus has a pond and walking path called Yeonjeokji."),
    T("산림과학대학이 있는 학교답게 캠퍼스 동쪽에는 나무가 우거진 길이 많다.", "Fitting a school with a forest science college, the east side of campus is full of tree-lined paths."),
  ],
  spots=[
    dict(id="gate", n="정문", r=24, d="강원대 정문. 춘천 시내 쪽 버스가 여기 선다.", en=dict(n="Main Gate", d="The KNU main gate, where buses from downtown Chuncheon stop.")),
    dict(id="pond", n="연적지", area="연적지", c=[0, 0], r=28, d="캠퍼스 연못 연적지. 봄이면 물가에 꽃이 핀다.", en=dict(n="Yeonjeokji Pond", d="Yeonjeokji, the campus pond. In spring flowers bloom along the water.")),
    dict(id="field", n="대운동장", area="대운동장", c=[0, 0], r=40, d="트랙과 잔디가 있는 대운동장.", en=dict(n="Main Field", d="The main field with its track and grass.")),
    dict(id="plaza", n="미래광장", area="미래광장", c=[0, 0], r=30, d="학생들이 모이는 넓은 광장. 축제 때는 무대가 선다.", en=dict(n="Mirae Plaza", d="A wide plaza where students gather. A stage goes up during the festival.")),
  ],
  roles=dict(
    fresh=["gate", "강원대학교 대학본부", "중앙도서관", "pond", "백령아트센터"],
    grad=["의생명과학대학 A동", "중앙도서관", "환경연구소", "한울관", "plaza"],
    staff=["강원대학교 대학본부", "gate", "60주년 기념관", "강원대학교 중앙박물관"],
    local=dict(id="walker", icon="🌳", n=T("숲길 산책객", "Forest Path Walker"), d=T("춘천 시민. 캠퍼스 나무길을 따라 걷는다.", "A Chuncheon local strolling the tree-lined campus paths."),
      steps=[("gate", T("정문으로 들어서기", "Enter through the main gate"), T("호수의 도시 아침 공기는 늘 조금 차갑다.", "Morning air in this lake city is always a little cool.")),
             ("pond", T("연적지 한 바퀴", "One lap of Yeonjeokji"), T("물가에 앉은 학생들이 책 대신 하늘을 보고 있다.", "Students by the water are looking at the sky instead of their books.")),
             ("산림대 구름다리", T("산림대 구름다리 건너기(E)", "Cross the forestry Cloud Bridge (E)"), T("다리 위에서 보니 나무 꼭대기가 발아래에 있다.", "From the bridge the treetops are below your feet.")),
             ("field", T("대운동장에서 마무리", "Finish at the main field"), T("트랙을 한 바퀴 돌며 오늘 걸음을 채운다.", "A lap of the track tops up today's steps."))])),
)

S['gnu'] = dict(
  short=T("경상국립대", "GNU"), full=T("경상국립대학교", "Gyeongsang National University"), campus=T("가좌캠퍼스", "Gajwa campus"),
  colors=("#0a3d91", "#1b7fd1"), gate_from=(470, 315),
  titles=COMMON_TITLES([("가좌동 산책러", "Gajwa-dong Stroller"), ("느티나무 그늘 단골", "Zelkova Shade Regular"), ("공룡 발자국 탐정", "Dinosaur Track Detective"), ("진주성 원정대", "Jinju Fortress Squad"), ("경상국립대 전설", "GNU Legend")]),
  quests=[
    dict(id="lib", t=T("중앙도서관 찾아가기", "Visit the Central Library"), rx="^중앙도서관$", goal=1, xp=50),
    dict(id="eng", t=T("공과대학 40X호관 네 곳", "Four engineering halls (40X)"), rx="^공과대학 40[0-9]호관$", goal=4, xp=100),
    dict(id="agri", t=T("농업생명과학대학 건물 세 곳", "Three agriculture and life science buildings"), rx="^농생[0-9]호관$|농업생명과학", goal=3, xp=90),
    dict(id="hum", t=T("인문 1호관, 2호관, 사회과학대학, 법과대학", "Humanities 1 and 2, Social Science and Law"), rx="^인문[12]호관$|^사회과학대학$|^법과대학$", goal=4, xp=100),
    dict(id="dorm", t=T("기숙사 네 곳 둘러보기", "Tour four dorms"), kind="dorm", goal=4, xp=100),
  ],
  facts=[
    T("경상국립대학교는 1948년 진주에서 문을 열었다.", "Gyeongsang National University opened in Jinju in 1948."),
    T("2021년 경상대학교와 경남과학기술대학교가 합쳐 지금의 경상국립대학교가 되었다.", "In 2021 Gyeongsang National University and Gyeongnam National University of Science and Technology merged into today's GNU."),
    T("학교 상징 동물은 공룡, 나무는 느티나무다. 경남에서 공룡 발자국 화석이 많이 나온 것과 이어진다.", "The school's symbol animal is the dinosaur and its tree is the zelkova, a nod to the many dinosaur track fossils found in Gyeongnam."),
    T("캠퍼스는 진주 가좌동과 칠암동, 통영, 창원 등에 있다. 이 게임은 가좌캠퍼스다.", "GNU has campuses in Jinju's Gajwa and Chilam, Tongyeong, Changwon and more. This game is the Gajwa campus."),
    T("가좌캠퍼스 건물에는 '401호관'처럼 번호가 붙어 있어 강의실을 찾을 때 숫자가 길잡이가 된다.", "Gajwa buildings carry numbers like 'Hall 401', so numbers are your guide to classrooms."),
  ],
  spots=[
    dict(id="gate", n="정문", r=24, d="진주대로 쪽 정문. 시내버스가 여기서 학생들을 내려놓는다.", en=dict(n="Main Gate", d="The main gate on Jinju-daero, where city buses drop off students.")),
    dict(id="stage", n="야외공연장", near="야외공연장", dx=0, dz=-30, c=[333, 238], r=28, d="축제 때 무대가 서는 야외공연장. 평소엔 계단에 앉아 쉬는 사람이 많다.", en=dict(n="Outdoor Stage", d="An outdoor stage that comes alive during the festival. On normal days people sit on its steps.")),
    dict(id="museum", n="박물관 앞마당", near="경상국립대학교박물관", dx=0, dz=30, c=[247, -56], r=26, d="박물관 앞마당. 공룡을 상징으로 삼은 학교답게 화석 이야기가 자주 나온다.", en=dict(n="Museum Yard", d="The museum yard. Fittingly for a school with a dinosaur mascot, fossils come up a lot.")),
  ],
  roles=dict(
    fresh=["gate", "대학본부", "중앙도서관", "학생회관", "stage"],
    grad=["컴퓨터과학관", "중앙도서관", "공동실험실습관", "아람관", "museum"],
    staff=["대학본부", "gate", "GNU컨벤션센터", "경상국립대학교박물관"],
    local=dict(id="dino", icon="🦕", n=T("공룡 발자국 탐험가", "Dino Track Explorer"), d=T("공룡을 좋아하는 진주 어린이와 보호자. 학교 상징 공룡을 찾아 나선다.", "A Jinju kid who loves dinosaurs, with a grown-up. Off to find the school's dinosaur."),
      steps=[("gate", T("정문으로 들어서기", "Enter through the main gate"), T("'여기 학교 상징이 공룡이래!' 아이 목소리가 높다.", "'The school mascot is a dinosaur!' The kid is excited.")),
             ("경상국립대학교박물관", T("박물관 둘러보기(E)", "Look around the Museum (E)"), T("유리장 앞에서 아이가 한참 움직이지 않는다.", "The kid stays glued to a display case for a long time.")),
             ("stage", T("야외공연장 계단에서 간식", "Snack on the outdoor stage steps"), T("계단에 앉아 공룡 이름 대기 놀이를 한다.", "You sit on the steps and take turns naming dinosaurs.")),
             ("중앙도서관", T("중앙도서관에서 공룡 책 찾기(E)", "Find a dinosaur book at the Central Library (E)"), T("두꺼운 화석 도감을 펼치자 아이 눈이 반짝인다.", "The kid's eyes light up as a thick fossil guide falls open."))])),
)

S['cbnu'] = dict(
  short=T("충북대", "CBNU"), full=T("충북대학교", "Chungbuk National University"), campus=T("청주캠퍼스", "Cheongju campus"),
  colors=("#a50034", "#d1335b"), gate_from=(-326, -462), gate_in=30,
  titles=COMMON_TITLES([("개신동 산책러", "Gaesin-dong Stroller"), ("솔못 벤치 단골", "Solmot Bench Regular"), ("천문대 별지기", "Observatory Stargazer"), ("중문 맛집 원정대", "Middle Gate Food Squad"), ("충북대 전설", "CBNU Legend")]),
  quests=[
    dict(id="lib", t=T("중앙도서관 구관과 신관, 과학기술도서관", "Central Library old and new wings, and the Science Library"), rx="중앙도서관|과학기술도서관", goal=3, xp=100),
    dict(id="sci", t=T("자연대 호관 네 곳", "Four natural science halls"), rx="^자연대 [0-9]호관$|자연과학대학 본관", goal=4, xp=100),
    dict(id="eng", t=T("공학관, 건설공학관, 토목공학관, 제5 공학관", "Engineering, Construction, Civil and Engineering Hall 5"), rx="공학관", goal=4, xp=100),
    dict(id="hum", t=T("인문대학, 사회과학대학, 경영대학 본관", "Humanities, Social Science and Business main halls"), rx="^인문대학 본관$|^사회과학대학 본관$|^경영대학 본관$", goal=3, xp=90),
    dict(id="star", t=T("충북대 천문대 찾기", "Find the CBNU Observatory"), rx="천문대", goal=1, xp=60),
  ],
  facts=[
    T("충북대학교는 1951년 도립 청주초급농과대학으로 문을 열었다.", "Chungbuk National University opened in 1951 as the provincial Cheongju Junior Agricultural College."),
    T("1953년 청주농과대학, 1956년 충북대학을 거쳐 1977년 국립 충북대학교가 되었다.", "It became Cheongju Agricultural College in 1953, Chungbuk College in 1956, and Chungbuk National University in 1977."),
    T("교훈은 진리, 정의, 개척이다. 캠퍼스 건물 이름에도 진리관, 정의관, 개척관이 있다.", "Its motto is truth, justice and pioneering, and you can find Jinri, Jeongui and Gaecheok halls on campus."),
    T("캠퍼스 안에 천문대가 있어 밤하늘 관측 행사가 열리기도 한다.", "There is an observatory on campus, which sometimes hosts night sky viewings."),
    T("학교 앞 중문 일대는 학생들의 밥집, 카페 거리로 알려져 있다.", "The area around the middle gate is known as the students' street of restaurants and cafes."),
  ],
  spots=[
    dict(id="gate", n="정문", r=24, d="충대로 쪽 정문. 버스에서 내린 학생들이 언덕길로 흩어진다.", en=dict(n="Main Gate", d="The main gate on Chungdae-ro. Students off the bus spread out along the slopes.")),
    dict(id="pond", n="솔못", area="솔못", c=[0, 0], r=28, d="캠퍼스 연못 솔못. 소나무 그늘이 물가까지 내려온다.", en=dict(n="Solmot Pond", d="Solmot, the campus pond. Pine shade reaches down to the water.")),
    dict(id="plaza", n="탈마당", area="탈마당 (S8)", c=[0, 0], r=28, d="학생들이 모여 노는 마당. 공연과 행사가 자주 열린다.", en=dict(n="Talmadang Yard", d="A yard where students gather. Shows and events happen here often.")),
  ],
  roles=dict(
    fresh=["gate", "대학본부", "중앙도서관 신관", "pond", "신학생회관"],
    grad=["학연산공동기술연구원", "과학기술도서관", "공동실험실습관", "은하수식당(교직원)", "pond"],
    staff=["대학본부", "gate", "개신문화관", "충북대학교 박물관"],
    local=dict(id="stars", icon="🔭", n=T("별 보러 온 사람", "Stargazer"), d=T("청주 시민. 천문대 관측 행사에 맞춰 캠퍼스를 걷는다.", "A Cheongju local walking campus before an observatory viewing night."),
      steps=[("gate", T("정문으로 들어서기", "Enter through the main gate"), T("해가 지기 전에 캠퍼스를 한 바퀴 돌아보기로 한다.", "You decide to loop the campus before sunset.")),
             ("충북대학교 박물관", T("박물관 들러 보기(E)", "Stop by the Museum (E)"), T("오래된 유물 앞에서 시간 감각이 잠깐 흐려진다.", "In front of old relics your sense of time blurs for a moment.")),
             ("pond", T("솔못에서 해 지는 것 보기", "Watch the sunset at Solmot"), T("물 위로 하늘색이 천천히 바뀐다.", "The sky's color shifts slowly over the water.")),
             ("충북대 천문대", T("천문대에서 별 보기(E)", "Stargaze at the observatory (E)"), T("망원경 너머로 토성 고리가 보인다. 작은 탄성이 터진다.", "Through the telescope you see Saturn's rings. A small gasp escapes."))])),
)

S['jejunu'] = dict(
  short=T("제주대", "JNU"), full=T("제주대학교", "Jeju National University"), campus=T("아라캠퍼스", "Ara campus"),
  colors=("#0066b3", "#29a3d6"), gate_from=None, start_near=(16, -60),
  titles=COMMON_TITLES([("아라동 산책러", "Ara-dong Stroller"), ("아라연 벤치 단골", "Arayeon Bench Regular"), ("감귤 연구원", "Tangerine Researcher"), ("권제오름 탐험가", "Gwonje Oreum Explorer"), ("제대 전설", "JNU Legend")]),
  quests=[
    dict(id="lib", t=T("중앙도서관과 디지털도서관 찾기", "Find the Central Library and the Digital Library"), rx="^중앙도서관$|^디지털도서관$", goal=2, xp=80),
    dict(id="eng", t=T("공과대학 호관 세 곳", "Three engineering halls"), rx="^공과대학 [0-9]호관$", goal=3, xp=90),
    dict(id="sea", t=T("해양과학대학 호관 세 곳", "Three ocean science halls"), rx="^해양과학대학 [0-9]호관$", goal=3, xp=90),
    dict(id="hum", t=T("인문대학, 사회과학대학, 경상대학 들러 보기", "Humanities, Social Science and Business colleges"), rx="^인문대학 1호관$|^사회과학대학$|^경상대학 1호관$", goal=3, xp=90),
    dict(id="dorm", t=T("학생생활관 네 곳 둘러보기", "Tour four dorm buildings"), kind="dorm", goal=4, xp=100),
  ],
  facts=[
    T("제주대학교는 1952년 제주의 교육계 사람들이 힘을 모아 세운 학교에서 시작했다.", "Jeju National University began in 1952 with a school founded by Jeju's educators working together."),
    T("학교 상징 동물은 사슴, 학교 나무는 비자나무다.", "The school's symbol animal is the deer, and its tree is the nutmeg yew."),
    T("아라캠퍼스는 한라산 북쪽 기슭, 제주시 아라동에 있다. 캠퍼스가 해발 200미터가 넘는 곳에 있다.", "The Ara campus sits on the northern slope of Hallasan in Ara-dong, Jeju City, more than 200 meters above sea level."),
    T("감귤화훼과학기술센터가 있을 만큼 제주 농업과 가까운 연구를 많이 한다.", "With a Citrus and Flower Science Center on campus, a lot of its research is close to Jeju farming."),
    T("해양과학대학이 있어 바다와 수산을 공부하는 학생이 많다.", "It has a College of Ocean Sciences, so many students study the sea and fisheries."),
  ],
  spots=[
    dict(id="gate", n="본관 앞", r=24, d="본관 앞 마당. 맑은 날이면 남쪽으로 한라산이 보인다.", en=dict(n="Main Hall Yard", d="The yard in front of the main hall. On clear days Hallasan rises to the south.")),
    dict(id="pond", n="아라연", area="아라연", c=[0, 0], r=28, d="캠퍼스 연못 아라연. 돌담과 물이 어우러진 제주다운 풍경이다.", en=dict(n="Arayeon Pond", d="Arayeon, the campus pond. Stone walls and water make a very Jeju scene.")),
    dict(id="field", n="대운동장", area="대운동장", c=[0, 0], r=40, d="한라산을 등지고 선 대운동장.", en=dict(n="Main Field", d="The main field with Hallasan at its back.")),
    dict(id="peak", n="권제오름", area="권제오름", c=[0, 0], r=40, d="캠퍼스 가까이 있는 작은 오름. 오르면 제주 시내와 바다가 내려다보인다.", en=dict(n="Gwonje Oreum", d="A small volcanic cone near campus. From the top you see Jeju City and the sea.")),
  ],
  roles=dict(
    fresh=["gate", "본관", "중앙도서관", "pond", "학생회관"],
    grad=["해양과학대학 1호관", "중앙도서관", "공동실험실습관", "감귤화훼과학기술센터", "peak"],
    staff=["본관", "gate", "아라뮤즈홀", "제주대학교 박물관"],
    local=dict(id="oreum", icon="⛰️", n=T("오름 걷는 사람", "Oreum Walker"), d=T("제주 사람. 캠퍼스를 지나 오름에 오른다.", "A Jeju local walking through campus up to an oreum."),
      steps=[("gate", T("본관 앞에서 출발", "Start at the main hall yard"), T("바람이 세다. 모자를 꾹 눌러쓴다.", "The wind is strong. You pull your hat down tight.")),
             ("제주대학교 박물관", T("박물관 들러 보기(E)", "Stop by the Museum (E)"), T("섬 사람들의 옛 살림살이가 전시실을 채우고 있다.", "The old household tools of island life fill the gallery.")),
             ("pond", T("아라연 돌담 따라 걷기", "Walk the stone walls of Arayeon"), T("돌 틈으로 바람이 빠져나가는 소리가 난다.", "You hear the wind slipping through the gaps in the stones.")),
             ("peak", T("권제오름 오르기", "Climb Gwonje Oreum"), T("꼭대기에 서니 바다와 한라산이 한눈에 들어온다.", "From the top you take in the sea and Hallasan at once."))])),
)

ORDER = ['kyungpook', 'pnu', 'chonnam', 'jbnu', 'chungnam', 'kangwon', 'gnu', 'cbnu', 'jejunu']

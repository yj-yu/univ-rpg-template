import sys,re
ROW="| `campus-audio.js`, `campus-food.js`, `campus-critters.js`, `campus-daily.js`, `campus-photo.js`, `campus-lamps.js` | 같음 | 생활 기능. 파일 없는 Web Audio 소리(🔊), 식당 카드의 학식 버프(K.speedMul, 체력 회복, 하루 세 끼), 고양이와 비둘기(InstancedMesh, E로 쓰다듬기), 오늘의 도전 3개(🎯, K.clock.day마다), 사진(P, 사진첩 Shift+P, 📷), 큰길 가로등(InstancedMesh 2개, 밤에 발광). ui.js가 카드를 열 때 `K.emit(\"card\", {B, res, row})`를 내서 카드에 단추를 단다. 저장 키는 `SCHOOL.id + \".food\"` 처럼 학교별. 테스트 `tests/featurestest.js`, 다른 저장소에는 `gen/add_features.py` |\n"
PLAY="- 식당이나 학생회관 카드에서 오늘의 메뉴를 먹으면 체력이 차고 한동안 빨리 걸어요. 고양이 옆에서 E로 쓰다듬고, P로 사진을 찍어 사진첩(Shift+P)에 모아 보세요. 🎯 단추에는 날마다 바뀌는 오늘의 도전이 있어요.\n"
ROW2="| `campus-talk.js`, `campus-encounters.js` | 같음 | 걷는 사람(K.combat.pedestrians)에게 E로 말 걸기, 가끔 심부름 부탁(K.errand: 목적지 빛기둥, 남은 거리와 시간). 돌발 사건(K.encounters.spawn: 잃어버린 지갑, 버스킹, 소나기)이 몇 분마다, 자동 테스트에서는 꺼짐. 걷는 사람이 붙을 건물은 school-routes.js가 `window.CampusPeople`로 정한다(학교 파일에 있으면 그것). 테스트 `tests/talktest.js` |\n"
PLAY2="- 길을 걷는 사람 옆에서 E를 누르면 말을 걸 수 있어요. 가끔 부탁을 하는데, 들어주면 노란 빛기둥으로 가면 돼요. 캠퍼스에는 가끔 잃어버린 지갑, 버스킹, 소나기 같은 일이 생겨요.\n"
ROW3="| `campus-travel.js` | 같음 | 캠퍼스 여권과 여행. 허브(yj-yu/univ-rpg)의 passport.js(localStorage `univ.passport.v1`, 같은 출처라 모든 게임이 공유)를 불러 쓰고, 못 불러오면 같은 형식의 대체판. 시작 때 stamp(SCHOOL.id), 학교 XP를 Passport.xp로. 🧭 창은 허브 games.json의 캠퍼스를 가나다 순으로 보여 주고 Passport.travel로 이동(멀티 방에 있으면 ?room=&autojoin=1). ?from=으로 오면 환영과 첫 방문 30 XP. 멀티 이름과 여권 이름을 서로 채운다. SCHOOL.id는 games.json id와 같아야 한다. 테스트 `tests/traveltest.js` |\n"
PLAY3="- 🧭 캠퍼스 여행 단추로 다른 대학 캠퍼스로 넘어갈 수 있어요. 이름과 레벨, 방문 도장이 여권에 남아 어느 캠퍼스에서나 이어지고, 친구와 같은 방에 있으면 같이 넘어가요.\n"
ROW4="| `campus-chat.js`, `server/chat.js` | 같음 | 쉬운 온라인과 전체 채팅. 시작 2.5초 뒤 이 학교 광장 방(plaza)에 여권 이름으로 자동 접속(localStorage `univ.online`=off면 안 함, 자동 테스트에서도 안 함). 같은 서버 `/ws?chat=1`(Cloudflare ChatHub DO 하나, 로컬은 index.js)로 모든 캠퍼스 한 채널, 최근 80개 기록, 200자, 1.5초에 한 번. 탭: 전체, 우리 학교, 우리 방. T 키, 💬. 테스트 `node tests/chattest.js`, `node --test server/chat.test.js` |\n"
PLAY4="- 들어오면 자동으로 우리 학교 광장 방에 접속해요. T나 💬로 채팅창을 열면 모든 캠퍼스 사람들의 말을 함께 보고, 전체, 우리 학교, 우리 방으로 골라 볼 수 있어요.\n"
for d in sys.argv[1:]:
    h=open(f'{d}/HANDOFF.md').read()
    if 'campus-audio.js' not in h:
        m=re.search(r'^\| `school-routes\.js`.*\n',h,re.M)
        if m: h=h[:m.end()]+ROW+h[m.end():]
        else: h=h.rstrip('\n')+'\n\n## 생활 기능\n\n| 파일 | 학교마다? | 내용 |\n| --- | --- | --- |\n'+ROW
        open(f'{d}/HANDOFF.md','w').write(h)
    if 'campus-talk.js' not in h:
        h=h.replace(ROW, ROW+ROW2) if ROW in h else h.rstrip('\n')+'\n'+ROW2
        open(f'{d}/HANDOFF.md','w').write(h)
    r=open(f'{d}/README.md').read()
    if '사진첩' not in r:
        m=re.search(r'^- 그래픽이 무거우면.*\n',r,re.M)
        if m: r=r[:m.start()]+PLAY+r[m.start():]; open(f'{d}/README.md','w').write(r)
        else: print('README no anchor',d)
    h=open(f'{d}/HANDOFF.md').read()
    if 'campus-travel.js' not in h:
        h=h.replace(ROW2, ROW2+ROW3) if ROW2 in h else h.rstrip('\n')+'\n'+ROW3
        open(f'{d}/HANDOFF.md','w').write(h)
    h=open(f'{d}/HANDOFF.md').read()
    if 'campus-chat.js' not in h:
        h=h.replace(ROW3, ROW3+ROW4) if ROW3 in h else h.rstrip('\n')+'\n'+ROW4
        open(f'{d}/HANDOFF.md','w').write(h)
    r=open(f'{d}/README.md').read()
    if '광장 방에 접속' not in r and PLAY3 in r: r=r.replace(PLAY3, PLAY3+PLAY4); open(f'{d}/README.md','w').write(r)
    r=open(f'{d}/README.md').read()
    if '캠퍼스 여행 단추' not in r and PLAY2 in r: r=r.replace(PLAY2, PLAY2+PLAY3); open(f'{d}/README.md','w').write(r)
    r=open(f'{d}/README.md').read()
    if '말을 걸 수' not in r and PLAY in r: open(f'{d}/README.md','w').write(r.replace(PLAY, PLAY+PLAY2))
    print('docs',d)

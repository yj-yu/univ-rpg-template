#!/usr/bin/env python3
# 학교 정문 실제 모양 부품 목록(2026-12-04, 카카오 로드뷰를 눈으로 참고, 캡처는 저장하지 않음).
# 쓰기: python3 gen/gate_parts.py <학교 id...>  (예: jbnu kumoh). 학교 폴더 ../<id>-rpg/school.js 의 "id": "gate" 줄을 고친다.
# 학교 school.js가 원본이 된다. 여기서 고쳐 다시 쓰거나 school.js 줄을 직접 고쳐도 된다.
import math
def B(s,p,c,**k): d={"t":"box","s":s,"p":p,"c":c}; d.update(k); return d
def CY(s,p,c,**k): d={"t":"cyl","s":s,"p":p,"c":c}; d.update(k); return d
def BL(r,p,c,**k): d={"t":"ball","s":[r,1],"p":p,"c":c}; d.update(k); return d
def PL(s,p,**k): d={"t":"plate","s":s,"p":p}; d.update(k); return d
def SH(pts,d,p,c,**k): x={"t":"shape","pts":pts,"d":d,"p":p,"c":c}; x.update(k); return x
def mirror(pts): return [[-a,b] for a,b in pts][::-1]
GRAN="#c9c6be"; DGRAN="#9b978d"; WHITE="#ecebe6"; GREEN="#3d6b3f"; DARK="#3b3d40"
def shrub(x,z,r=1.0): return BL(r,[x,r*.6,z],GREEN,k=[1.3,.7,1])
def pine(x,z,h=5): return [CY([.18,.25,h*.45,7],[x,h*.22,z],"#6b4a33"),BL(h*.22,[x,h*.6,z],"#2f5a39",k=[1.3,.8,1.3])]
def namestone(x,z,w,h,d,c,txt=None,fg="#2b2b2b",bg=None,ry=0):
  out=[B([w,h,d],[x,h/2,z],c,r=[0,ry,0])]
  pl=PL([w*.8,h*.42],[x,h*.55,z+d/2+.02],bg=bg or c,fg=fg,ry=ry)
  if txt: pl["text"]=txt
  out.append(pl); return out

S={}
# 경북대: 문 없음, 진입로 왼쪽 잔디에 큰 자연석 이름돌과 선돌, 소나무
S["kyungpook"]=dict(w=10,parts=[
  BL(1,[-12,1.0,2],"#b9b2a3",k=[2.3,1.35,1.3]),
  PL([3.4,.8],[-12,1.35,3.25],bg="#b9b2a3",fg="#2b2b2b"),
  B([1.1,3.3,.7],[-16.5,1.65,1],"#a9a69c",r=[0,12,3]),
  B([5.5,.25,3],[-12,.12,2],"#8c8a84"),
  *pine(-20,-3),*pine(-8,-6,6),*pine(13,-2,5.5),*pine(16,4,4.5)],
  about=["따로 세운 문 없이 탁 트인 입구예요. 진입로 왼쪽 잔디밭에 학교 이름을 새긴 큰 자연석과 날씬한 선돌이 서 있고, 둘레는 소나무 숲이에요.","An open entrance with no gate frame. A big natural boulder carved with the school name and a slim standing stone sit on the lawn left of the road, framed by pines."])
# 충북대: 사암색 돌탑 셋, 가운데 14m에 붉은 방패 교표
SAND="#cdb892"
S["cbnu"]=dict(w=20,parts=[
  B([2.4,14,2.4],[0,7,0],SAND), B([2.8,.5,2.8],[0,14.25,0],"#b9a47f"),
  CY([1,1,.25,20],[0,11.8,1.25],"#b0242c",r=[90,0,0]),
  PL([1.2,.5],[0,11.8,1.39],text=["충북대","CBNU"],bg="#b0242c",fg="#f6efe0"),
  PL([7,1.1],[0,6.5,1.22],vert=True,bg=SAND,fg="#5a2b20"),
  B([1.9,9,1.9],[9.5,4.5,0],SAND,m=1), B([2.2,.4,2.2],[9.5,9.2,0],"#b9a47f",m=1),
  B([7,1.5,1.1],[16,.75,3],"#b7a37f"), CY([.55,.55,.12,16],[13.6,1.0,3.58],"#b0242c",r=[90,0,0]),
  PL([4.6,.6],[16.6,.85,3.57],bg="#b7a37f",fg="#2d2520"),
  CY([.06,.07,9,6],[20,4.5,-2],"#d9d9d9",rep=[3,0,0,2.4])],
  about=["사암빛 돌탑 셋이 서 있는 정문이에요. 가운데 분리대의 가장 높은 탑에 붉은 방패 교표가 달려 있고, 오른쪽 낮은 돌담에도 교표와 학교 이름이 있어요.","Three sandstone pylons mark the gate. The tallest one stands in the median with the red shield emblem near the top, and a low stone wall on the right carries the emblem and the school name."])
# 창원대: 보도마다 화강석 기둥 두 개와 보, 낮은 담, 분리대에 파란 입체 글자
S["changwon"]=dict(w=16,parts=[
  B([1.5,5,1.5],[8.8,2.5,0],"#b8b6b0",m=1), B([1.5,5,1.5],[13.6,2.5,0],"#b8b6b0",m=1),
  B([1.8,.35,1.8],[8.8,5.17,0],"#a3a19b",m=1), B([1.8,.35,1.8],[13.6,5.17,0],"#a3a19b",m=1),
  B([6.6,.9,1.6],[11.2,4.3,0],"#b8b6b0",m=1),
  B([9,1.2,.6],[19,.6,0],"#aeaca6",m=1),
  B([10,.35,.6],[0,.17,6],"#e9e9e6"),
  PL([9.2,1.0],[0,.9,6.32],text=["CHANGWON NATIONAL UNIVERSITY","CHANGWON NATIONAL UNIVERSITY"],bg="#f4f4f2",fg="#1d4f9c"),
  PL([4.8,.6],[11.2,4.3,.82],bg="#b8b6b0",fg="#2a2a2a",m=1)],
  about=["차도를 가로지르지 않는 정문이에요. 양쪽 보도 위에 회색 화강석 기둥 두 개를 보로 이은 사람 문이 하나씩 있고, 분리대 섬에는 파란 영문 글자가 서 있어요.","This gate does not span the road. Each sidewalk gets its own walk-through portal of two grey granite pillars and a lintel, and blue letters spell the school name on the median island."])
# 전남대: 보도 위 평지붕 문 한 쌍, 가는 콘크리트 탑, 흰 경비실
BEIGE="#d6ccb6"
S["chonnam"]=dict(w=14,parts=[
  B([1.4,5,1.4],[7.5,2.5,0],BEIGE,m=1), B([1.4,5,1.4],[16.5,2.5,0],BEIGE,m=1),
  B([11,.7,4],[12,5.35,0],"#e2dccd",m=1),
  PL([6,.55],[12,5.35,2.02],m=1,bg="#e2dccd",fg="#2b3a5a"),
  B([1.5,12,1.5],[-20,6,0],"#cfcac0"),
  B([.3,4,.3],[-20.6,14,-.6],"#cfcac0"),B([.3,4,.3],[-19.4,14,-.6],"#cfcac0"),B([.3,4,.3],[-20.6,14,.6],"#cfcac0"),B([.3,4,.3],[-19.4,14,.6],"#cfcac0"),
  B([1.6,.4,1.6],[-20,16.2,0],"#cfcac0"), B([1.6,.25,1.6],[-20,12.1,0],"#bdb8ae"),
  B([5,3,4],[21,1.5,4],WHITE), B([5.8,.35,4.8],[21,3.15,4],"#c9c9c4")],
  about=["5·18 민주화운동이 시작된 곳이에요. 차도를 가로지르는 문 대신 양쪽 보도 위에 굵은 기둥과 평지붕을 얹은 문이 한 쌍 있고, 왼쪽에 위가 뚫린 가는 콘크리트 탑이 서 있어요.","Where the May 18 Democratic Uprising began on the morning of 18 May 1980. Instead of spanning the road, a pair of flat-roofed portals on stout pillars covers the sidewalks, with a slim concrete tower, open at the top, on the left."])
# 충남대: 길을 넘는 뾰족한 A자 아치
PINK="#cfa995"
S["chungnam"]=dict(w=22,at=[-266,805],parts=[
  SH([[-10.5,0],[-7.6,0],[0,12.6],[7.6,0],[10.5,0],[0,15.8]],2.4,[0,0,0],PINK),
  B([3.6,.6,3],[9.1,.3,0],"#b99484",m=1),
  PL([4.6,.9],[0,9.4,1.22],bg=PINK,fg="#3a2620")],
  about=["두 다리가 비스듬히 올라가 꼭대기에서 만나는 뾰족한 A자 아치가 대학로 쪽 길을 넘어요. 분홍빛 도는 돌빛이에요.","A pointed A-shaped arch whose two leaning legs meet at the top spans the road on the Daehak-ro side, in pinkish stone."])
# DGIST: 가는 유리 간판탑, 분리대 차단기
S["dgist"]=dict(w=10,parts=[
  B([.25,10,.25],[-10.2,5,0],"#8e959b"),B([.25,10,.25],[-8.4,5,0],"#8e959b"),
  B([1.5,9.2,.35],[-9.3,5.2,0],"#7fa7bd"), B([2.1,.3,.6],[-9.3,10.1,0],"#8e959b"),
  PL([6.5,.9],[-9.3,5.4,.2],vert=True,text=["DGIST","DGIST"],bg="#2d4a66",fg="#ffffff"),
  B([1.1,2.3,1.1],[0,1.15,3],WHITE), CY([.12,.12,1.2,6],[.9,.6,3],"#e3b21c"), B([4,.12,.12],[2.6,1.0,3],"#e3b21c")],
  about=["아치 없이 열린 입구예요. 길가에 유리와 금속 틀로 된 가는 간판탑이 서 있고, 분리대에는 노란 차단기 부스가 있어요.","An open entrance without an arch. A slim sign tower of glass and metal framing stands by the road, and yellow parking barriers sit in the median."])
# GIST: 낮은 돌 간판, 둥근 소나무, 작은 정자, 주황 부스
S["gist"]=dict(w=6,at=[-206,423],rot=-24,parts=[
  *namestone(0,0,5,1.6,1.2,"#ddd7ca",fg="#1e3d6b"),
  BL(1.1,[-4,1.5,-2],"#2f5a39",k=[1.2,.9,1.2]),CY([.15,.2,1,6],[-4,.5,-2],"#6b4a33"),
  BL(1.1,[4,1.5,-2],"#2f5a39",k=[1.2,.9,1.2]),CY([.15,.2,1,6],[4,.5,-2],"#6b4a33"),
  CY([.1,.1,2.6,6],[-1.4,1.3,-6.4],"#7a5a3e",rep=[2,2.8,0,0]),CY([.1,.1,2.6,6],[-1.4,1.3,-8.6],"#7a5a3e",rep=[2,2.8,0,0]),
  {"t":"roof","p":[0,3.1,-7.5],"k":[4.4,1.2,3.4],"c":"#5c5f63"},
  B([1.6,2.4,1.6],[7,1.2,4],"#e07a2b"), B([2,.25,2],[7,2.5,4],"#d0d0cc")],
  about=["첨단과기로에서 들어오는 입구 섬에 낮은 돌 간판이 있어요. 둥글게 다듬은 소나무, 작은 정자, 주황 차단기 부스가 둘레에 있어요.","On the island at the entrance from Cheomdangwagi-ro sits a low stone sign, with round-trimmed pines, a small pavilion and an orange barrier booth around it."])
# 경국대: 길 오른쪽 잔디의 길고 낮은 어두운 이름벽
S["gknu"]=dict(w=10,parts=[
  B([15,1.6,.8],[13,.8,2],DARK), B([15.4,.15,1.0],[13,1.65,2],"#2c2e31"),
  PL([10,.75],[13,1.08,2.42],bg=DARK,fg="#f1efe8"),
  PL([10,.32],[13,.45,2.42],text=["GYEONGKUK NATIONAL UNIVERSITY","GYEONGKUK NATIONAL UNIVERSITY"],bg=DARK,fg="#d8d4c8")],
  about=["안동대학교정문교차로에서 들어오면 오른쪽 잔디밭에 길고 낮은 짙은 회색 이름벽이 있어요. 큰 한글 교명 아래에 영문 교명이 적혀 있어요.","Coming in from the junction, a long, low dark-grey name wall stands on the lawn to the right, with the Korean name in large letters above the English one."])
# 경상국립대: 뾰족 아치 셋
GNU="#d9c2b0"
S["gnu"]=dict(w=26,at=[440,233],parts=[
  {"t":"lancet","s":[15,18,1.6,1.5],"p":[0,0,0],"c":GNU},
  {"t":"lancet","s":[7,10,1.1,1.3],"p":[11.6,0,0],"c":GNU,"m":1},
  B([2.2,.6,2],[7.4,.3,0],"#c4ac99",m=1), B([1.6,.5,1.8],[15.2,.25,0],"#c4ac99",m=1),
  B([.08,.04,1.52],[0,4,0],"#b9a291",rep=[6,0,2.2,0]),
  PL([5,.85],[0,12.2,.77],bg=GNU,fg="#2a2f3a")],
  about=["뾰족한 아치 세 개로 된 정문이에요. 가운데 큰 아치가 찻길을 넘고 양쪽 작은 아치는 보도 위에 있어요. 위로 갈수록 가늘어지는 연한 분홍빛 돌이에요.","Three pointed arches form the gate. The big middle one spans the road and two smaller ones cover the sidewalks, all in pale pinkish stone that tapers toward the top."])
# 한밭대: 높이 다른 화강석 탑들과 ㄱ자 보
HG="#c9c9c4"
S["hanbat"]=dict(w=18,parts=[
  B([2.5,11,2.5],[-11,5.5,0],HG), B([2.5,15,2.5],[-1.4,7.5,0],HG), B([2.5,13,2.5],[1.4,6.5,0],"#bdbdb8"),
  B([2.5,12,2.5],[11,6,0],HG), B([8.5,1.5,2.5],[6.0,11.25,0],HG),
  PL([5,.8],[6.0,11.25,1.27],bg=HG,fg="#203a63"),
  PL([7,.9],[-11,6,1.27],vert=True,bg=HG,fg="#203a63"),
  B([.08,.8,.08],[14,.4,3],"#f2f2f2",rep=[8,1.2,0,0]),B([9,.08,.08],[18.2,.75,3],"#f2f2f2"),
  *pine(-15,-2,5),*pine(16,-3,5)],
  about=["밝은 회색 화강석 사각 탑 여럿이 높이를 달리해 서 있는 정문이에요. 오른쪽 탑에서 두꺼운 보가 ㄱ자로 차로 위로 뻗어 나와요.","Square towers of light grey granite rise to different heights. From the right tower a thick beam reaches out over the lane like an upside-down L."])
# 한경국립대: 기둥 둘과 반원 아치, 돌 공, 곡선 날개
HK="#cfcdc6"
wing=[[8,0],[8,7]]+[[14-6*math.cos(math.radians(a)),7-7*math.sin(math.radians(a))] for a in range(10,91,10)]
S["hknu"]=dict(w=16,parts=[
  B([1.6,7,1.6],[7.2,3.5,0],HK,m=1), B([2,.4,2],[7.2,7.2,0],"#bdbbb4",m=1),
  {"t":"arc","s":[8.0,1.2,1.6,180],"p":[0,7,0],"c":HK},
  BL(1.0,[0,16.0,0],"#d8d6cf"), B([1.2,.3,1.2],[0,15,0],"#bdbbb4"),
  SH(wing,1.2,[0,0,0],HK), SH(mirror(wing),1.2,[0,0,0],HK),
  B([6,3,4],[-17,1.5,4],"#e0ddd5"), B([6.6,.3,4.6],[-17,3.15,4],"#9a9a96"),
  PL([5,.8],[0,9.4,.82],bg=HK,fg="#1d3d6b")],
  about=["밝은 회색 돌기둥 두 개를 반원 아치로 잇고 꼭대기에 돌 공을 얹은 정문이에요. 기둥 바깥으로 곡선 날개벽이 내려와요.","Two light grey stone pillars joined by a semicircular arch with a stone sphere on top. Curved wing walls sweep down on the outside."])
# 인천대: 파란 미닫이 철문과 둥근 교표 판
S["inu"]=dict(w=14,parts=[
  B([7,1.6,.15],[11,.8,0],"#2a5ea8",m=1), B([.12,1.6,.2],[8,.8,0],"#1d4a8a",m=1,rep=[6,1.2,0,0]),
  CY([1.1,1.1,.3,24],[7,1.6,0],"#ffffff",r=[90,0,0],m=1),
  PL([1.7,.55],[7,1.6,.17],text=["INU 인천대학교","INU"],bg="#ffffff",fg="#1d4f9c",m=1),
  shrub(0,4,1.4),shrub(0,8,1.2)],
  about=["송도캠퍼스 아카데미로 쪽 입구에는 큰 문 대신 양쪽에 파란 미닫이 철문이 있고, 끝에 'INU 인천대학교' 둥근 교표 판이 달려 있어요.","On the Academy-ro side of Songdo campus there is no big frame, just blue sliding steel gates on both sides ending in a round INU emblem panel."])
# 전북대: 한옥정문(OSM 신정문 자리), 가운데 통로와 양쪽 문간채
WOOD="#a9784a"; RF="#474b50"; ST="#9aa0a6"
hp=[]
for x in (-12.5,12.5):
  for z in (-3,3):
    hp+= [B([1.3,4.2,1.3],[x,2.1,z],ST), B([1.5,.3,1.5],[x,4.35,z],"#dcdcd6"), CY([.32,.34,2.6,10],[x,5.8,z],WOOD)]
S["jbnu"]=dict(w=24,rot=16.7,parts=hp+[
  B([26,.5,.45],[0,7.0,3],"#2f6b57"),B([26,.5,.45],[0,7.0,-3],"#2f6b57"),
  B([26.5,.4,7],[0,7.45,0],WOOD),
  {"t":"roof","p":[0,9.6,0],"k":[29,4.4,11],"c":RF}, B([20,.5,.5],[0,11.75,0],"#2e3135"),
  B([.6,.6,.7],[10.2,11.85,0],"#2e3135",r=[0,0,28],m=1),
  B([18,.9,24],[21.5,.45,0],"#bdb6a6",m=1), B([17,3.6,22.5],[21.5,2.7,0],"#e8e1cf",m=1),
  CY([.22,.24,3.6,8],[13.5,2.7,11.3],WOOD,m=1,rep=[6,3.2,0,0]),
  B([2.2,2.4,.12],[15.1,2.5,11.32],"#6e4a2c",m=1,rep=[5,3.2,0,0]),
  B([17.4,.45,23],[21.5,4.7,0],WOOD,m=1),
  {"t":"roof","p":[21.5,7.0,0],"k":[21,4.2,27],"c":RF,"m":1},
  PL([4.5,1.0],[0,6.1,3.25],bg="#1d2a2a",fg="#e9c46a")],
  about=["한옥으로 지은 정문이에요. 회색 돌로 쌓은 기둥 위에 나무 기둥과 보를 올리고 기와지붕을 얹었으며, 양쪽에는 살창문이 달린 문간채가 붙어 있어요.","A gate built as a hanok. Wooden posts and beams rise from grey stone piers under a tiled roof, with side wings fitted with latticed doors."])
# 제주대: 로터리 입구, 현무암 이름돌과 돌담
BAS="#3c3b39"
S["jejunu"]=dict(w=8,parts=[
  BL(1,[-11,1.1,1],BAS,k=[2.4,1.3,1.1]), PL([3.6,.8],[-11,1.3,2.15],bg=BAS,fg="#efeae0"),
  B([10,1.0,.7],[-18,.5,0],"#45433f",rep=[1,0,0,0]), BL(.35,[-14,1.1,0],"#4b4945",rep=[8,-1.1,0,0]),
  B([10,1.0,.7],[18,.5,0],"#45433f"), BL(.35,[14,1.1,0],"#4b4945",rep=[8,1.1,0,0])],
  about=["아라캠퍼스 입구는 따로 문을 세우지 않은 넓은 로터리예요. 길가에 구멍 숭숭한 현무암 이름돌과 낮은 돌담이 있어요.","Ara campus opens onto a wide roundabout with no gate frame. A porous basalt name stone and low stone walls line the roadside."])
# 강원대: 코니스 갓을 얹은 화강석 기둥과 구슬등 담
KG="#cfcdc7"
S["kangwon"]=dict(w=14,parts=[
  B([1.4,7.5,1.4],[7.6,3.75,0],KG,m=1), B([2.0,.5,2.0],[7.6,7.75,0],"#bab8b2",m=1), B([1.7,.3,1.7],[7.6,8.1,0],"#bab8b2",m=1),
  B([1.4,7.5,1.4],[12.6,3.75,0],KG), B([2.0,.5,2.0],[12.6,7.75,0],"#bab8b2"),
  B([10,1.2,.8],[13.5,.6,0],"#bdb9b0",m=1), BL(.3,[10,1.5,0],"#f6f4ec",m=1,rep=[5,2.0,0,0]),
  PL([5,.7],[-7.6,4.2,.72],vert=True,bg=KG,fg="#1c3b6e")],
  about=["길 양쪽에 넓은 갓을 얹은 화강석 기둥이 서 있고, 바깥으로 둥근 흰 구슬등을 올린 낮은 돌담이 이어져요.","Granite pillars with broad cornice caps stand on both sides of the road, with low stone walls topped by round white lamps running outward."])
# 해양대: 흰 돛 조형 정문
kp=[B([1.2+i*.3,.75,1.4+i*.15],[0,.4+i*.85,0],"#f2f3f1") for i in range(8)]
kp+=[B([6.5,.32,2.2],[i*.55,7.6+i*1.15,0],"#f4f5f3") for i in range(15)]
S["kmou"]=dict(w=26,at=[-212,194],parts=kp+[
  B([25,1.3,1.5],[-12.5,7.3,0],"#eeefed"),
  PL([12,.7],[-12.5,7.3,.77],bg="#eeefed",fg="#1d4f8a"),
  B([6,3.2,5],[-27,1.6,1],"#f1f1ef"), B([6.8,.35,5.6],[-27,3.35,1],"#d7d8d6"),
  B([9,.4,.6],[-36,.2,7],"#e0e0dd"),
  PL([8,2.2],[-36,1.5,7.32],text=["KMOU","KMOU"],bg="#ffffff",fg="#1d4f8a")],
  about=["방파제길 끝 아치섬 입구에 선 흰 조형 정문이에요. 분리대 기둥 위로 얇은 흰 판들이 비스듬히 쌓여 돛이나 파도처럼 솟고, 흰 가로보가 왼쪽 경비동까지 길을 건너요.","A white sculpture gate at the end of the causeway onto Achiseom. Thin white slats stack up at a slant from the median column like a sail or a wave, and a white beam crosses the road to the guard house."])
# 한체대: 회색 경비동
S["knsu"]=dict(w=8,parts=[
  B([10,3.0,4],[10,1.5,2],"#b9bcbf"), B([11,.4,5],[10,3.2,2],"#8e9296"),
  PL([3,.6],[13,2.4,4.02],text=["정문","Main Gate"],bg="#8e9296",fg="#ffffff"),
  *namestone(-9,1,4.4,1.3,.9,"#c8c4ba",fg="#203a63")],
  about=["양재대로 쪽 입구는 문 구조물 없이 열려 있어요. 오른쪽에 납작지붕 경비동이 있고 왼쪽 위로 보행 데크가 지나가요.","The entrance on the Yangjae-daero side is open with no gate frame, just a flat-roofed guard house on the right and a walking deck above on the left."])
# 교원대: 가운데 높은 돌기둥과 양쪽 기둥 쌍, 철 격자문
KB="#d8cdb6"
S["knue"]=dict(w=16,parts=[
  B([1.6,10,1],[0,5,0],KB), CY([.6,.6,.1,20],[0,8.8,.55],"#1f6b3a",r=[90,0,0]),
  PL([4.8,.75],[0,4.6,.52],vert=True,bg=KB,fg="#2a2f2a"),
  B([2,4.5,1.2],[8,2.25,0],KB,m=1), B([2,4.5,1.2],[13,2.25,0],KB,m=1),
  B([2.3,.25,1.5],[8,4.6,0],"#c6bba4",m=1), B([2.3,.25,1.5],[13,4.6,0],"#c6bba4",m=1),
  B([2.9,2.6,.1],[10.5,1.3,0],"#7d8288",m=1), B([.06,2.6,.14],[9.2,1.3,0],"#5f646a",m=1,rep=[8,.37,0,0])],
  about=["분리대에 높고 가는 돌기둥이 서 있어요. 위쪽에 둥근 녹색 교표가 있고 세로로 학교 이름이 새겨져 있어요. 양쪽 보도에는 굵은 돌기둥 한 쌍과 철 격자문이 있어요.","A tall, slim stone pillar stands in the median with the round green emblem near the top and the name carved vertically. Each sidewalk has a pair of stout pillars with a steel grille gate."])
# 공주대: 차단기와 표지석
S["kongju"]=dict(w=8,parts=[
  *namestone(-10,1,6,1.4,1,"#c9c4b8",fg="#21406e"),
  B([1,2.2,1],[0,1.1,3],WHITE), B([.25,1.1,.25],[.8,.55,3],"#e3b21c"), B([4,.1,.1],[2.8,1.0,3],"#e3b21c"),
  CY([.5,.35,.6,10],[6,.3,-3],"#f2f2ee",rep=[4,0,0,-4]), BL(.45,[6,.8,-3],"#e9a23b",rep=[4,0,0,-4],k=[1,.6,1])],
  about=["신관캠퍼스 입구는 따로 문을 세우지 않았어요. 차단기와 작은 부스, 길가의 흰 화분이 맞아 줘요.","The Singwan campus entrance has no gate frame. A barrier booth and white flower planters along the road greet you."])
# 금오공대: 가는 기둥이 받친 얇은 평지붕 판
S["kumoh"]=dict(w=26,rot=24.5,parts=[
  B([27.5,.8,4.6],[0,7.6,0],"#b7b8b6"), B([27.7,.2,4.8],[0,8.05,0],"#a5a6a4"),
  B([.8,7.6,.8],[0,3.8,0],"#a9aaa8"), B([.8,7.6,.8],[13,3.8,0],"#a9aaa8",m=1),
  PL([12,.55],[0,7.6,2.32],bg="#b7b8b6",fg="#1d3c6a"),
  B([1.2,3.0,.9],[1.4,1.5,1.6],"#cfd0cc",r=[0,18,4]), BL(1.3,[1.2,.3,1.4],GREEN,k=[1.6,.4,1.2])],
  about=["가는 회색 기둥들이 길 위로 얇은 콘크리트 평지붕 판을 받치고 있는 정문이에요. 가운데 기둥 아래 화단에는 선돌이 하나 서 있어요.","Slim grey pillars hold a thin concrete slab over the road. A standing stone sits in the planting bed at the foot of the middle pillar."])
# 군산대: 청록 유리 쐐기탑과 흰 트러스
sail=[[13,1.5],[18.5,1.5],[18.5,12],[13,6.5]]
tr=[B([31,.35,.35],[0,8.7,0],"#f4f4f2"),B([31,.35,.35],[0,7.0,0],"#f4f4f2")]
tr+=[B([.22,2.2,.22],[-14.25+i*2,7.85,0],"#f0f0ee",r=[0,0,45 if i%2 else -45]) for i in range(15)]
S["kunsan"]=dict(w=26,parts=tr+[
  B([6,1.5,3.6],[15.75,.75,0],"#f1f1ef",m=1),
  SH(sail,3,[0,0,0],"#3fa6a7"), SH(mirror(sail),3,[0,0,0],"#3fa6a7"),
  PL([12,.7],[0,7.85,.2],bg="#2f6f9a",fg="#ffffff")],
  about=["청록빛 유리를 씌운 돛 모양 탑 두 개가 길 양쪽에 비스듬히 솟고, 흰 강철 트러스 보가 그 위로 길을 건너요.","Two sail-shaped towers clad in teal glass rise at a slant on either side of the road, joined overhead by a white steel truss."])
# 목포대: 높이 다른 화강석 탑 쌍과 둥근 차양
MG="#c3c2bd"
S["mokpo"]=dict(w=12,at=[-600,264],parts=[
  B([2,11,2],[9,5.5,0],MG,m=1), B([2,9,2],[11.1,4.5,0],"#b5b4af",m=1),
  B([4.7,.9,2.3],[10.05,5.2,0],WHITE,m=1), PL([4,.6],[10.05,5.2,1.17],m=1,bg=WHITE,fg="#1e3a6a"),
  {"t":"arc","s":[3.4,.15,6,140],"p":[3.6,3.8,0],"c":"#b9bfc4","m":1},
  CY([.12,.12,3.8,6],[.9,1.9,-2.7],"#8a9096",m=1,rep=[2,5.4,0,0]),CY([.12,.12,3.8,6],[.9,1.9,2.7],"#8a9096",m=1,rep=[2,5.4,0,0])],
  about=["회전교차로 옆 입구에 밝은 회색 화강석 탑이 두 개씩 붙어 서 있고 흰 띠판에 학교 이름이 있어요. 진입 차로 위에는 둥근 금속 차양이 덮여 있어요.","By the roundabout, light grey granite towers stand in pairs with the name on a white band, and curved metal canopies cover the entry lanes."])
# 부경대: 열린 입구, 낮은 이름돌
S["pknu"]=dict(w=8,parts=[
  *namestone(-11,1,5,1.3,1,"#cfcbc1",fg="#123f7a"), shrub(0,3,1.5), shrub(0,7,1.3),
  B([12,1.4,.5],[14,.7,0],"#a9aaa6")],
  about=["대연캠퍼스 용소로 쪽 입구는 문 구조물 없이 열려 있어요. 분리대 화단과 낮은 이름돌, 오른쪽 대나무 숲이 보여요.","The Daeyeon campus entrance off Yongso-ro is open with no gate frame: a planted median, a low name stone and a bamboo grove on the right."])
# 부산대: 무지개문(1957, 흰 곡선 아치, 높이 12.3m, 폭 15.8m)
S["pnu"]=dict(w=16,style="parts",parts=[
  {"t":"arc","s":[7.9,1.0,1.6,180],"p":[0,0,0],"c":"#f2f1ec"},
  {"t":"arc","s":[6.4,.7,1.2,150],"p":[0,1.0,.2],"c":"#e6e4de"},
  B([1.8,.6,2],[7.1,.3,0],"#c9c6bc",m=1),
  PL([5,.8],[0,9.6,.82],bg="#f2f1ec",fg="#1f3e78")],
  about=["1957년 개교 10주년에 세운 옛 교문 무지개문이에요. 높이 12.3m, 폭 15.8m의 흰 곡선 아치로, 이름은 색이 아니라 무지개처럼 휜 모양에서 왔어요. 국가등록문화재예요.","The Rainbow Gate, the old school gate built in 1957 for the 10th anniversary. It is a white curved arch 12.3 m high and 15.8 m wide, named for its rainbow-like curve rather than its colors, and is a registered national heritage site."])
# UNIST: 열린 입구, 이름돌
S["unist"]=dict(w=8,parts=[*namestone(-10,1,5,1.3,1,"#d4d0c6",fg="#1b3f73"), *pine(-15,-2,5), *pine(13,-3,5)],
  about=["울주캠퍼스 입구는 따로 문을 세우지 않고 은행나무 길로 바로 이어져요.","The Ulju campus entrance has no gate frame and leads straight into a ginkgo-lined road."])

# 목포해양대: 흰 돛대 기둥 하나에 크고 작은 흰 곡선 띠 둘이 돛처럼 기대는 정문(위키미디어 공용 "Mokpo national maritime univ.jpg", CC BY-SA 4.0 사진을 보고 비율만 땀)
def sweep(cx,a,b,w0,w1,sgn,n=14):
  """사분 타원 띠: 발 (cx+sgn*a,0)에서 (cx,b)까지. 굵기 w0에서 w1로 가늘어짐. sgn -1이면 왼발, +1이면 오른발"""
  o=[];inn=[]
  for i in range(n+1):
    q=math.pi/2*i/n; w=w0+(w1-w0)*i/n
    o.append([round(cx+sgn*a*math.cos(q),2),round(b*math.sin(q),2)])
    inn.append([round(cx+sgn*(a-w)*math.cos(q),2),round((b-w)*math.sin(q),2)])
  return o+inn[::-1]
MW="#f1f1ee"
S["mmu"]=dict(w=28,parts=[
  SH(sweep(9.5,24.5,20.6,1.9,.45,-1),1.1,[0,0,0],MW),
  SH(sweep(6.6,7.6,11,1.3,.3,1),.9,[0,0,0],MW),
  CY([.32,.45,24,12],[8,12,0],MW), B([1.6,.5,1.6],[8,.25,0],"#2b2d30"),
  B([4.2,.7,2.4],[-13.6,.35,0],"#2b2d30"), B([3.2,.5,2],[13.2,.25,0],"#2b2d30"),
  CY([.95,.95,.15,24],[-12.4,1.6,.62],"#3a3f45",r=[90,0,0]), CY([.7,.7,.17,24],[-12.4,1.6,.63],"#c9b36a",r=[90,0,0]),
  BL(1,[24,1.5,3],"#a99f8f",k=[3.2,1.7,1.6]), PL([4.2,.8],[24,1.7,4.65],bg="#a99f8f",fg="#2b2b2b"),
  *pine(-24,-2,7),*pine(-27,3,6)],
  about=["흰 돛대 같은 기둥 하나에 크고 작은 흰 곡선 띠 두 개가 돛처럼 기대 선 정문이에요. 큰 띠는 길 왼쪽에서 솟아 기둥 꼭대기 가까이까지 휘어 올라가고, 오른쪽에 학교 이름을 새긴 큰 돌이 있어요.","A single white mast with two white curved bands leaning on it like sails. The big band rises from the left side of the road and sweeps up to near the top of the mast, and a large stone carved with the school name sits on the right."])

# 순천대: 돌덩이를 쌓은 큰 기둥 넷(가운데 둘이 더 높다), 오른쪽 기둥에 녹색 세로 이름판, 보도 쪽 철 접이문
# 근거: commons.wikimedia.org File:Suncheon National University.JPG (CC BY-SA 3.0)
SG="#bcb9b1"; SJ="#8f8c84"
def stackpost(x,w,h,d):
  return [B([w,h,d],[x,h/2,0],SG), B([w+.04,.07,d+.04],[x,h/5,0],SJ,rep=[4,0,h/5,0]),
          B([.07,h,d+.04],[x,h/2,0],SJ), B([w+.3,.3,d+.3],[x,.15,0],"#a6a39b")]
S["sunchon"]=dict(w=18,parts=[
  *stackpost(-10.5,3.2,5.6,2.4), *stackpost(10.5,3.2,5.6,2.4),
  *stackpost(-20.5,2.8,4.4,2.2), *stackpost(20.5,2.8,4.4,2.2),
  PL([2.6,.7],[10.5,3.4,1.23],vert=True,text=["국립순천대학교","SCNU"],bg="#2f7d4a",fg="#f4f4ee"),
  B([2.2,2.1,.12],[13.3,1.05,.6],"#9aa0a6",m=1), B([.05,2.1,.16],[12.4,1.05,.6],"#6f757b",m=1,rep=[7,.3,0,0]),
  B([2.2,2.1,.12],[17.7,1.05,.6],"#9aa0a6",m=1), BL(.8,[15.5,.45,-1.5],"#b04d6b",k=[1.6,.5,1],m=1)],
  about=["회색 돌덩이를 층층이 쌓은 큰 기둥 네 개가 길과 보도를 나눠 서 있는 정문이에요. 가운데 두 기둥이 더 높고, 오른쪽 기둥에는 녹색 세로 이름판이 붙어 있어요. 문 너머로는 곧은 진입로 끝에 산자락이 보여요.","Four big pillars of stacked grey stone blocks split the road from the sidewalks. The middle two are taller, and the right one carries a green vertical name plate. Through the gate a straight avenue runs toward the hills."])

# 교통대: 분리대에 높고 가는 돌기둥(교표), 양쪽 보도 위에 돌기둥 셋과 금빛 이름 들보, 바깥 끝은 비스듬히 솟은 돌 날개
# 근거: commons.wikimedia.org File:Knut20140725 165512.jpg, File:Re20140723 064451.jpg (CC BY-SA 4.0)
UG="#cdc8bc"; UJ="#a39f95"
ufin=[[13,6.3],[21.8,10.4],[21.8,0],[18.4,0],[18.4,6.3]]
S["ut"]=dict(w=18,parts=[
  B([1.7,13,1.3],[0,6.5,0],UG), B([.45,12.6,1.36],[.65,6.3,0],"#4a4c50"),
  B([1.74,.06,1.34],[0,1.6,0],UJ,rep=[7,0,1.6,0]),
  CY([.42,.42,.08,20],[-.15,11.6,.68],"#7a1f35",r=[90,0,0]),
  B([1.4,5.6,1.4],[10,2.8,0],UG,m=1,rep=[3,4.5,0,0]),
  B([10.8,1.1,1.7],[14.5,6.15,0],UG,m=1), B([11,.12,1.8],[14.5,5.62,0],UJ,m=1),
  PL([8,.55],[14.5,6.15,.87],text=["국립한국교통대학교","KOREA NATIONAL UNIVERSITY OF TRANSPORTATION"],bg=UG,fg="#b58a2e",m=1),
  SH(ufin,1.3,[0,0,0],UG), SH(mirror(ufin),1.3,[0,0,0],UG),
  B([1.44,.06,1.44],[10,1.4,0],UJ,m=1,rep=[3,4.5,0,0]), B([1.44,.06,1.44],[10,2.8,0],UJ,m=1,rep=[3,4.5,0,0]),
  B([1.44,.06,1.44],[10,4.2,0],UJ,m=1,rep=[3,4.5,0,0])],
  about=["분리대에 높고 가는 돌기둥이 서 있고 꼭대기 가까이에 교표가 있어요. 양쪽 보도 위로는 돌기둥 셋이 금빛 학교 이름을 새긴 들보를 받치고, 바깥 끝은 돌 날개가 비스듬히 솟아 있어요.","A tall, slim stone pillar with the emblem near its top stands in the median. Over each sidewalk three stone posts carry a beam with the school name in gold, and the outer end rises in a slanted stone wing."])

import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
for sc,spec in [(k,v) for k,v in S.items() if k in sys.argv[1:]]:
  p=os.path.join(ROOT, f'{sc}-rpg', 'school.js'); L=open(p).read().split('\n'); done=0
  for i,l in enumerate(L):
    if '"id": "gate"' in l and '"kind": "gate"' in l:
      st=l.strip(); tail=st[len(st.rstrip(',')):] ; o=json.loads(st.rstrip(','))
      o['style']='parts'
      for k in ('colors',): o.pop(k,None)
      for k,v in spec.items():
        if k=='about': o['about']=v
        else: o[k]=v
      ind=l[:len(l)-len(l.lstrip())]
      L[i]=ind+json.dumps(o,ensure_ascii=False,separators=(', ',': '))+tail; done+=1
  assert done==1,(sc,done)
  t='\n'.join(L)
  open(p,'w').write(t)
  print(sc,'ok')

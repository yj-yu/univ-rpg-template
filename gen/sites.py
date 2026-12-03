# 학교별 지도 설정: 캠퍼스 경계(OSM)와 그 bbox
S = {
 'pnu':      dict(name='부산대학교 부산캠퍼스', en='Pusan National University, Busan campus', way=472067907, bb=(129.0739,35.2299,129.0847,35.2385)),
 'kyungpook':dict(name='경북대학교 대구캠퍼스', en='Kyungpook National University, Daegu campus', way=224705986, bb=(128.6039,35.8850,128.6168,35.8959)),
 'chonnam':  dict(name='전남대학교 광주캠퍼스', en='Chonnam National University, Gwangju campus', way=105125653, bb=(126.8971,35.1717,126.9125,35.1821)),
 'jbnu':     dict(name='전북대학교 전주캠퍼스', en='Jeonbuk National University, Jeonju campus', way=35424732, bb=(127.1240,35.8408,127.1463,35.8526)),
 'chungnam': dict(name='충남대학교 대덕캠퍼스', en='Chungnam National University, Daedeok campus', way=62102265, bb=(127.3390,36.3620,127.3567,36.3780)),
 'kangwon':  dict(name='강원대학교 춘천캠퍼스', en='Kangwon National University, Chuncheon campus', way=300174122, bb=(127.7370,37.8611,127.7526,37.8733)),
 'gnu':      dict(name='경상국립대학교 가좌캠퍼스', en='Gyeongsang National University, Gajwa campus', way=555195681, bb=(128.0920,35.1489,128.1066,35.1603)),
 'cbnu':     dict(name='충북대학교 청주캠퍼스', en='Chungbuk National University, Cheongju campus', rel=6705106, bb=(127.4500,36.6226,127.4635,36.6337)),
 'jejunu':   dict(name='제주대학교 아라캠퍼스', en='Jeju National University, Ara campus', way=369649909, bb=(126.5555,33.4497,126.5684,33.4603)),
}
KINDS = [["dorm","생활관|기숙사|학사|BTL|dormitory"],["food","식당|카페|cafeteria|restaurant|cafe|복지관"],["library","도서관|library"],
 ["club","학생회관|체육관|강당|문화관|스포츠|gym"],["admin","본부|본관|행정|admin"],["lab","연구|실험|센터|온실|institute|lab"]]

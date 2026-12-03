# 사진 올리기와 갤러리(campus-shots.js, 서버 /photos)를 학교 저장소에 옮긴다.
# python3 gen/add_shots.py kyungpook-rpg pnu-rpg ...   (index.html은 통째로 바꾸지 않고 campus-photo.js 다음 줄에 한 줄만 넣는다)
import os, shutil, sys
BASE = os.environ.get("SCHOOLS_DIR", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
W = os.path.join(BASE, "univ-rpg-template")
FILES = ["campus-shots.js", "tests/shotstest.js", "server/photos.js", "server/photos.test.js", "server/worker.js", "server/index.js", "server/wrangler.toml", "server/package.json"]
for name in sys.argv[1:]:
    d = os.path.join(BASE, name)
    for f in FILES: shutil.copy(os.path.join(W, f), os.path.join(d, f))
    p = os.path.join(d, "index.html"); h = open(p).read()
    if "campus-shots.js" not in h:
        a = '<script src="campus-photo.js"></script>\n'
        assert a in h, name
        h = h.replace(a, a + '<script src="campus-shots.js"></script>\n', 1); open(p, "w").write(h)
    print("shots", name)

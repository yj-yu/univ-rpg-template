#!/usr/bin/env python3
"""랄프 루프 회고용 통계: PROGRESS.md 한 줄 기록에서 회차별 걸린 분, 결과, 일 종류별 성공률을 뽑는다.
쓰는 법: python3 docs/ralph/stats.py  (템플릿 저장소 어디서든)
줄 모양: `- HH:MMZ #회차 T번호... 결과 | 저장소 | 걸린 분 | 한 일`
"""
import os, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
def _read(*names):
    return "".join(open(os.path.join(HERE, n), encoding="utf-8").read() + "\n" for n in names if os.path.exists(os.path.join(HERE, n)))
lines = [l for l in _read("PROGRESS.md", "archive/PROGRESS.md").splitlines(True) if l.startswith("- ") and not l.startswith("- SYNC")]
tasks_txt = _read("TASKS.md", "archive/TASKS-done.md")

# 일 번호 → 종류(TASKS.md 절 제목)
kind = {}
sec = "기타"
for l in tasks_txt.splitlines():
    if l.startswith("## "):
        sec = l[3:].split("(")[0].strip()
    for m in re.finditer(r"\bT(\d+)\b", l):
        kind.setdefault("T" + m.group(1), sec)

rows = []
for l in lines:
    parts = [p.strip() for p in l[2:].split("|")]
    head = parts[0]
    who = re.search(r"#(\d+)", head)
    mins = re.search(r"(\d+)\s*분", parts[2]) if len(parts) > 2 else None
    ts = re.findall(r"\bT\d+\b", head)
    # 같은 머리에 '중단'과 'push'가 섞이면 일마다 가까운 결과 낱말을 본다
    res = {}
    for t in ts:
        after = head.split(t, 1)[1]
        m = re.search(r"(push|중단|실패)", after)
        res[t] = m.group(1) if m else "?"
    rows.append({
        "run": "#" + who.group(1) if who else "사람/다른 스레드",
        "min": int(mins.group(1)) if mins else None,
        "tasks": res,
    })

print("회차별 걸린 분")
for r in rows:
    print(f"  {r['run']:<16} {str(r['min'] or '-'):>3}분  " + ", ".join(f"{t}:{v}" for t, v in r["tasks"].items()))

ralph = [r for r in rows if r["run"].startswith("#") and r["min"]]
if ralph:
    ms = [r["min"] for r in ralph]
    print(f"\n랄프 회차 {len(ms)}번, 평균 {sum(ms)/len(ms):.1f}분, 가장 긴 {max(ms)}분 (한 시간 중 쓴 몫 {100*sum(ms)/len(ms)/60:.0f}%)")

cnt = collections.defaultdict(lambda: collections.Counter())
for r in rows:
    for t, v in r["tasks"].items():
        cnt[kind.get(t, "기타")][v] += 1
print("\n일 종류별 결과")
for k, c in cnt.items():
    tot = sum(c.values())
    print(f"  {k:<24} {c['push']}/{tot} 성공  " + " ".join(f"{a}{b}" for a, b in c.items() if a != "push"))

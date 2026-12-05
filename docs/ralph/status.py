#!/usr/bin/env python3
"""학교 30곳 상태표. `python3 docs/ralph/status.py [/home/user]` -> 표준출력에 마크다운 표.
facts, tales(이야기 길+명물+사람), 정문 parts, facades, 랜드마크 수, 최근 Pages 결과."""
import json, os, subprocess, sys, glob
root = sys.argv[1] if len(sys.argv) > 1 else "/home/user"
JS = "const fs=require('fs');const P=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>'':P,apply:()=>P,construct:()=>P});global.document=P;global.window={location:{search:''},addEventListener(){}};try{eval(fs.readFileSync(process.argv[1],'utf8'))}catch(e){}" \
     "const S=window.SCHOOL||{},L=S.landmarks||[],g=L.find(l=>l.kind=='gate');" \
     "console.log(JSON.stringify({name:[].concat(S.short||S.name||'')[0],lm:L.length,gate:g?(g.style||'box'):'-',fac:!!S.facades}))"
def n(p, keys):
    try: d = json.load(open(p))
    except Exception: return "-"
    return sum(len(d.get(k, [])) for k in keys)
def pages(repo):
    try:
        r = subprocess.run(["gh", "api", f"repos/yj-yu/{repo}/actions/workflows/pages.yml/runs?per_page=1", "--jq", ".workflow_runs[0]|.conclusion+\" \"+.created_at[5:16]"], capture_output=True, text=True, timeout=20)
        return r.stdout.strip() or "?"
    except Exception: return "?"
print("| 저장소 | 이름 | facts | tales | 정문 | facades | 랜드마크 | Pages |\n|---|---|---|---|---|---|---|---|")
for d in sorted(glob.glob(os.path.join(root, "*-rpg"))):
    repo = os.path.basename(d)
    if not os.path.exists(os.path.join(d, "school.js")): continue
    try: s = json.loads(subprocess.run(["node", "-e", JS, os.path.join(d, "school.js")], capture_output=True, text=True, timeout=20).stdout)
    except Exception: s = {"name": "?", "lm": "?", "gate": "?", "fac": "?"}
    print(f"| {repo} | {s['name']} | {n(d+'/content/facts.json',['facts'])} | {n(d+'/content/tales.json',['trails','finds','folks'])} | {s['gate']} | {'O' if s['fac'] else '-'} | {s['lm']} | {pages(repo)} |")

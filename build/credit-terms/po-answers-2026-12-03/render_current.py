#!/usr/bin/env python3
"""Render the live TMS cases (tms-live-2026-12-03.json) as plain text for reading. Usage: render_live.py START END (line range) | --ids id,id"""
import json,re,html,csv,sys
B="/home/user/Manual-test-Cases/build/credit-terms/"
L=json.load(open('/home/user/Manual-test-Cases/build/credit-terms/po-answers-2026-12-03/tms-current-2026-12-03.json'))
M={r["case_id"]:r for r in csv.DictReader(open(B+"testrail-id-map.csv"))}
def strip(s):
    s=s or ""
    s=re.sub(r"<a [^>]*>(.*?)</a>",r"[\1]",s)
    s=re.sub(r"<li[^>]*>","\n- ",s); s=re.sub(r"<br\s*/?>|</p>|</ol>|</ul>","\n",s)
    s=html.unescape(re.sub(r"<[^>]+>","",s))
    s=s.replace("Attached pictures (stored in TestRail — sign in to TestRail to open them)","PICS:")
    return re.sub(r"\n\s*\n+","\n",re.sub(r"[ \t]+"," ",s)).strip()
def render(cid,f):
    m=M.get(cid,{}); n=0; lines=[]
    for ln in strip(f.get('steps')).split("\n"):
        if ln.startswith("- "): n+=1; ln=f"{n}. "+ln[2:]
        lines.append(ln)
    return f"#### {cid} {m.get('key','?')} {m.get('section','?')} v{f['version_no']} u{f['updated_by']} refs={f['refs']}\nT: {f['title']}\nP:{strip(f['preconditions'])}\nS:\n"+"\n".join(lines)+f"\nE:{strip(f['expected'])}\n"
if len(sys.argv)>1 and sys.argv[1]=="--ids":
    for c in sys.argv[2].split(","): print(render(c,L[c]))
else:
    txt="\n".join(render(c,f) for c,f in L.items()).split("\n")
    a,b=int(sys.argv[1]),int(sys.argv[2]); print("\n".join(txt[a-1:b]))

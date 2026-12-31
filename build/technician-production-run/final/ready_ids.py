#!/usr/bin/env python3
"""ready_ids.py <round> [minus,ids] — the ids whose newest run in this round went to the end with every line proved or noted in judged.json, not held, comma-separated, for post_run90.py --only."""
import glob,json,os,sys
H=os.path.dirname(os.path.abspath(__file__)); L=lambda f,d: json.load(open(f'{H}/{f}')) if os.path.exists(f'{H}/{f}') else d
R=f'/tmp/claude-0/tp/final/{sys.argv[1]}'; no=set(sys.argv[2].split(',')) if len(sys.argv)>2 else set(); J=L('judged.json',{}); hold=set(L('hold.json',{}))|(set(L('firstrun.json',[]))-set(L('cleared.json',[]))); b={}
for f in glob.glob(R+'/out/*/*/result.json'):
    try: j=json.load(open(f))
    except Exception: continue
    if j['id'] not in b or os.path.getmtime(f)>b[j['id']][0]: b[j['id']]=(os.path.getmtime(f),j)
D=L('results/'+sys.argv[1]+'-done.json',[])
print(','.join(sorted(i for i,(m,j) in b.items() if j.get('lines') and not j.get('stopped') and i not in no and i not in hold and i not in D and all(l['st']=='ok' or f"{l['step']}.{l['k']}" in J.get(i,{}) for l in j['lines']))))

"""After the build verification session's edits of 28 Dec 2026 20:19 UTC: its text is kept, only our own parts go on top (Rule 161). Run after merge.py."""
import json,os,re
from fx import *
H=os.path.dirname(os.path.abspath(__file__)); M=json.load(open(H+'/MERGED.json')); E=M['edits']
FULL=next(p for p in E['10008398']['pre'] if p.startswith('Make sure Technician Production was last left on the Completed tab'))
def rep(v,a,b): assert any(a in x for x in v),a; return [x.replace(a,b) for x in v]
for i in(10006205,10008394,10008395,10008397,10008398,10008399,10008400,10008401,10008406):
    o=E[str(i)]; n=load(i); d=dict(o,**{f:n[f] for f in('title','pre','steps','exp','tail','refs')})
    if FULL in o['pre']: at=next(k+1 for k,p in enumerate(d['pre']) if p.startswith('Use a desktop browser')); d['pre'].insert(at,FULL)
    if i in(10008394,10008395): d['title']=o['title']; d['steps']=rep(d['steps'],'Save & Close','Save & close')
    if i==10008395: d['tail']=rep(d['tail'],'Save & Close','Save & close')
    if i==10008406:
        d['steps']=rep(d['steps'],'Open the downloaded file.','Open the downloaded file in a plain text editor (for example Notepad or TextEdit).')
        d['exp']=[[x.replace('Labor Earned $300.00: both lines.','Labor Earned 300.00 (plain numbers, no "$"): both lines.') for x in r] for r in d['exp']]
    E[str(i)]=d
E.pop('10008402',None)      # retired by the build verification session on the QA lead's word: left alone
N={d['key']:d for d in M['new']}
for k in('S4-58','S4-59','S4-61'):
    d=N[k]; L=f'"TP-{k} Line 1"'
    d['pre']=rep(d['pre'],f'{L} is marked Complete today.',f'{L} is marked Complete today: click Complete on it, type a short text in Tech Story and click "Complete Line".')
    d['steps']=rep(d['steps'],'Set Status to "In Progress".','Set Status to "Authorized".')
    d['exp']=[[x.replace('Status reads "In Progress".','Status reads "Authorized".').replace(f'{L} is In Progress.',f'{L} reads Approved.') for x in r] for r in d['exp']]
    j=next(n for n,s in enumerate(d['steps']) if s=='Type a short text in Tech Story.'); assert d['steps'][j+1]=='Click Complete Line.' and d['steps'][j-1].startswith('Click Complete on')
    d['exp'][j-1]=['No window opens, because the line already has its tech story. The line reads Complete.']
    del d['steps'][j:j+2],d['exp'][j:j+2]
for i in('10008165','10008166'): E[i]['steps']=rep(E[i]['steps'],'Click Complete Line.','Click the button at the bottom of the window that completes the line ("Complete All Lines" or "Complete Line").')
json.dump(M,open(H+'/MERGED.json','w'),ensure_ascii=False,indent=1); print(len(E),'edits',len(N),'new')

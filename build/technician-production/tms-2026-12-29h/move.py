#!/usr/bin/env python3
"""Technician Production: the 47 on-hold tests to their story folders, new folder "Story 0", empty on-hold folder removed, run 90 description. QA lead, 30 Dec 2026: "Yes, move the 47 tests to their story folders". No test text and no result is touched. Rules 138 (no text written), 142, 161."""
import sys,os,json; sys.path.insert(0,'../../testing-tools'); from tms_client import TMS
from concurrent.futures import ThreadPoolExecutor as X
t=TMS(log_path='ops-write.jsonl'); un=lambda r:r.get('data',r); ST='../tms-2026-12-14/state.json'; st=json.load(open(ST)); B=json.load(open('snap-before.json'))
M={int(k):v for k,v in json.load(open('MOVE-PLAN.json')).items()}; ROOT=10000216; HOLD=10000267; NAME='Story 0: Turn the report and the card on or off for a shop'
hold=[c['id'] for c in t.get_all('/projects/1/cases',{'section_id':HOLD})]
with X(6) as e: now=dict(zip(M,e.map(lambda i:un(t.case(i)),M)))
assert set(hold)<=set(M) and all(c['section_id'] in (HOLD,st['folders'].get(M[i])) and not c['deleted_at'] for i,c in now.items()),'STOP: folder changed'
chg=[i for i,c in now.items() if c['version_no']!=B['cases'][str(i)]['version_no']]; print('edited since the photograph (left as is):',chg)
def kids(): 
    def f(L):
        for s in L:
            if s['id']==ROOT: return s['children']
            r=f(s.get('children') or [])
            if r is not None: return r
    return f(t.tree(1))
if 'S0' not in st['folders']:
    ex=[s for s in kids() if s['name']==NAME]
    if ex: sid=ex[0]['id']
    else:
        c,d=t.create_section(1,NAME,parent_id=ROOT,description='The report and the My Timesheets summary card are off for every shop until ShopView turns them on. Some of these tests need a switch turned on or off while the test runs. The testers cannot do that themselves: ask the developer (Nikola Mitrovic) with the name of the organization and the switch.'); assert c<300,(c,d); sid=un(d)['id']
    st['folders']['S0']=sid; json.dump(st,open(ST,'w'),indent=1)
F=st['folders']; print('Story 0',F['S0'])
for i,s in M.items():
    if now[i]['section_id']==F[s]: continue
    c,d=t.move_case(i,F[s]); assert c<300,(i,c,d)
with X(6) as e: new=dict(zip(M,e.map(lambda i:un(t.case(i)),M)))
bad=[i for i in M if new[i]['section_id']!=F[M[i]] or any(new[i][k]!=now[i][k] for k in('title','preconditions','steps','expected','refs','version_no'))]; print('moved',len(M)-len(bad),'bad',bad); assert not bad
print([(s['id'],s['name'],s.get('case_count',s.get('cases_count'))) for s in kids()])

"""Bill To, 9 Dec 2026 (QA lead): cases held on another feature go to a folder "Held on {Feature Name - Release}".
Internal Work Orders ships in release 26.50.0 (#release-comms-26-50-0, 10 Dec 2026). 10 of our cases move; 10005187 (created by
Vladimir Tomovic) waits for the QA lead's permission (Rule 123). Then run 62 items are checked to show the case's library folder."""
import sys,json
sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
t=TMS(log_path='ops-write-2026-12-09.jsonl'); res={}
NAME='Held on Internal Work Orders - 26.50.0'; PARENT=10000025
tree=t.tree(1)
def find(nodes):
    for n in nodes:
        if n['id']==PARENT: return n
        r=find(n.get('children',[]))
        if r: return r
p=find(tree); ex=[c for c in p.get('children',[]) if c['name']==NAME]
if ex: sid=ex[0]['id']
else:
    code,b=t.create_section(1,NAME,parent_id=PARENT,description='Bill To cases that can run only once Internal Work Orders ships (release 26.50.0, 10 Dec 2026), because Bill To Story 15 depends on it. Not yet tested for that reason.')
    b=(b or {}).get('data',b) or {}; sid=b.get('id'); print('create folder',code,sid)
res['folder']=sid
MOVE=[10000826,10000827,10000828,10000829,10000830,10000831,10005911,10005912,10005923,10005924]
res['moved']=[]
for cid in MOVE:
    c=t.case(cid); c=c.get('data',c)
    if c['section_id']==sid: continue
    code,_=t.move_case(cid,sid); c2=t.case(cid); c2=c2.get('data',c2)
    res['moved'].append((cid,code,c2['section_id']==sid,c2.get('version_no')))
print('moved',res['moved'])
json.dump(res,open('move-result.json','w'),indent=1)

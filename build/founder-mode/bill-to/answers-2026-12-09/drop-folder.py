"""QA lead 9 Dec: "Move to a dropped folder (Recommended)" for 10000869 (Chris Ward, question 33: "Please drop that test from this release").
New folder under Bill To 10000025; case moved there; it stays out of run 62 (removed earlier, no result)."""
import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
t=TMS(log_path='ops-write-2026-12-09.jsonl'); CID=10000869
NAME='Not in this release - Public API invoice create switched off'
code,d=t.create_section(1,NAME,parent_id=10000025,description='Bill To cases the product owner dropped from this release: creating an invoice through the Public API stays switched off (PRD version 28, S19-R10; question 33, 9 Dec 2026). Not in the test run. Bring a case back into the run when that request is switched on.')
d=(d or {}).get('data',d) or {}; sid=d.get('id'); print('section',code,sid)
assert sid
print('move',t.move_case(CID,sid)[0])
c=t.case(CID); c=c.get('data',c); print('case section',c['section_id'],'deleted',c.get('deleted_at'))
print('in run 62', any(i['case_id']==CID for i in t.get_all('/runs/62/items')), 'run total', len(t.get_all('/runs/62/items')))
json.dump({'section_id':sid,'name':NAME,'case':CID},open('drop-folder-result.json','w'),indent=1)

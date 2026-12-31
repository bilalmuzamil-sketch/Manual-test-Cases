"""Technician Production: move 10008863 and 10008864 from "On hold - waiting for the developer" (10000270, stays) to Story 11 (10000227). QA lead, 31 Dec 2026: "Yes, move the two Technician Production tests to Story 11 - But do not delete the folder". Rule 142."""
import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
t=TMS(log_path='ops-write.jsonl'); un=lambda r:r.get('data',r); B=json.load(open('results-before.json'))['cases']
for i in (10008863,10008864):
    x=un(t.case(i)); assert x['section_id']==10000270 and x['version_no']==B[str(i)]['version_no'],i
    c,_=t.move_case(i,10000227); y=un(t.case(i)); print(i,c,y['section_id'],'v',y['version_no'],all(x[f]==y[f] for f in('title','preconditions','steps','expected','refs')))
o=un(t.call('GET','/runs/90')[1])['description']; open('run-description-before.html','w').write(o)
a='2 tests are on hold, in the folder &#34;On hold - waiting for the developer&#34;: they test a date range in the future on My Timesheets, which is not on the test site yet.'
assert o.count(a)==1; n=o.replace(a,'No tests are on hold at the moment; the folder &#34;On hold - waiting for the developer&#34; is empty.')
print(t.call('PATCH','/runs/90',{'description':n})[0]); g=un(t.call('GET','/runs/90')[1])['description']; print('No tests are on hold' in g, g.replace('No tests are on hold','')[:0]=='' , len(g),len(n))
f=un(t.call('GET','/sections/10000270')[1]); print('folder stays:',f['name'],len(t.get_all('/projects/1/cases',{'section_id':10000270})),'tests')

"""The 47 tests of requirements version 46/47, walked on v26.52.5-472a6b0 on 12/29/2026: only the ending changes, nothing else; the run then shows the newest text.
SEEN = everything in the expected result was seen: check line + READY. DIFF = the site does something else, expected result stays: READY without a check line (as C10008616). SWITCH = the on/off change itself is made by the developers during the test: READY without a check line.
usage: python3 tms_ready47.py [write]"""
import sys,re; from concurrent.futures import ThreadPoolExecutor as P; sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS
t=TMS(); W='write' in sys.argv
OLD='<p>AUTOMATION: Not available on Build to test Yet - Last checked 12/29/2026</p>'; READY='<p>AUTOMATION: READY</p>'; LINE='<p>Last checked against build v26.52.5-472a6b0 (QA site sv13755) on 12/29/2026.</p>'
R=lambda a,b:list(range(10000000+a,10000000+b+1))
SEEN=[10006198,10006205,10008407,10008804,10008806,10008807,10008811,10008812,10008824]+R(8829,8831)+R(8834,8839)+R(8841,8847)
DIFF=R(8815,8823)+R(8825,8828)+[10008832,10008833,10008840]; SWITCH=[10008802,10008803,10008805,10008808,10008809,10008810]
ids=SEEN+DIFF+SWITCH; assert len(set(ids))==47,len(set(ids)); done=[]
for i in ids:
    c=t.case(i); e=c['expected'].rstrip(); assert not c['deleted_at'] and c['automation_status']!=3 and c['created_by']==4,i
    if not e.endswith(OLD): print(i,'SKIPPED, ends with',re.sub('<[^>]+>',' ',e)[-90:]); continue
    assert c['updated_at']<='2026-12-29T16:18:46+00:00',(i,'changed after I read it',c['updated_at'])
    n=e[:-len(OLD)]+(LINE if i in SEEN else '')+READY; done.append(i)
    if W:
        t.update_case(i,{'expected':n}); d=t.case(i); assert d['expected']==n and all(d[f]==c[f] for f in ('title','steps','preconditions','refs')),(i,'read back differs')
print('seen',len(SEEN),'differs',len(DIFF),'switch',len(SWITCH),'to write' if not W else 'written',len(done))
if W: print(str(t.call('POST','/runs/90/items/update-version',{'case_ids':done}))[:200])

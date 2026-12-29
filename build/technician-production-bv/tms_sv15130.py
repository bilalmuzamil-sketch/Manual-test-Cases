"""SV-15130 is fixed on v26.52.5-1bc8dfc: the "expected to fail" part leaves C10008394 and C10008395; steps and expected results stay word for word. usage: python3 tms_sv15130.py [write]"""
import sys,re; sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS
t=TMS()
for i in (10008394,10008395):
    c=t.case(i); assert not c['deleted_at'] and c['automation_status']!=3 and c['created_by']==4
    e=c['expected']; a=e.index('<p></p><p>What you should see until defect SV-15130 is fixed'); assert e.endswith('AUTOMATION: READY - EXPECT FAIL (SV-15130)</p>')
    n=e[:a]+'<p></p><p>Last checked against build v26.52.5-1bc8dfc (QA site sv13755) on 12/29/2026.</p><p>AUTOMATION: READY</p>'
    print(i,len(e),'->',len(n),'removed:',re.sub('<[^>]+>',' ',e[a:])[:120])
    if 'write' in sys.argv:
        t.update_case(i,{'expected':n}); d=t.case(i); print('  read back equal',d['expected']==n,d['steps']==c['steps'],d['preconditions']==c['preconditions'])
if 'write' in sys.argv: print(t.call('POST','/runs/90/items/update-version',{'case_ids':[10008394,10008395]}))

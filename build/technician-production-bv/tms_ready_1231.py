"""31 Dec 2026: the tests walked on v26.52.5-42a1b5e get the check line; only the ending changes, nothing else. Refuses a test that changed after it was read (cases read live into argv file).
usage: python3 build/technician-production-bv/tms_ready_1231.py <cases-now.json> [write] [only,ids]"""
import sys,re,json; sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS
t=TMS(); W='write' in sys.argv; was={c['id']:c for c in json.load(open(sys.argv[1]))}
READY='<p>AUTOMATION: READY</p>'; LINE='<p>Last checked against build v26.52.5-42a1b5e (QA site sv13755) on 12/31/2026.</p>'
R=lambda a,b:list(range(10000000+a,10000000+b+1))
ids=[10008616,10008832,10008833,10008840,10008861,10008863,10008864]+R(8815,8823)+R(8825,8828)+R(8855,8859)
o=[a for a in sys.argv[2:] if re.fullmatch(r'[\d,]+',a)]
if o: ids=[int(x) for x in o[0].split(',')]
done=[]
for i in ids:
    c=t.case(i); e=c['expected'].rstrip(); assert not c['deleted_at'] and c['automation_status']!=3 and c['created_by']==4,i
    assert c['updated_at']==was[i]['updated_at'],(i,'changed after I read it',c['updated_at'])
    assert e.endswith(READY) and 'Last checked' not in e,(i,re.sub('<[^>]+>',' ',e)[-120:])
    n=e[:-len(READY)]+LINE+READY; done.append(i)
    if W:
        t.update_case(i,{'expected':n}); d=t.case(i); assert d['expected']==n and all(d[f]==c[f] for f in ('title','steps','preconditions','refs')),(i,'read back differs')
print('written' if W else 'to write',len(done),done)
if W: print(str(t.call('POST','/runs/90/items/update-version',{'case_ids':done}))[:200])

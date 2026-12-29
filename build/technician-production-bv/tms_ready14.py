"""The 14 tests whose set-up now names ready records of a deleted technician: only the "Last checked" line is added, nothing else changes; the run then shows the newest text.
usage: python3 tms_ready14.py <ids,comma> [write]   (ids = the ones SEEN on the site)"""
import sys,re; sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS
t=TMS(); ids=[int(x) for x in sys.argv[1].split(',')]; END='<p>AUTOMATION: READY</p>'; NEW='<p>Last checked against build v26.52.5-1bc8dfc (QA site sv13755) on 12/29/2026.</p>'; SEEN='2026-12-29T15:46:5'
for i in ids:
    c=t.case(i); assert not c['deleted_at'] and c['automation_status']!=3 and c['created_by']==4,i
    assert c['updated_at']<='2026-12-29T16:58:10',(i,'changed after I read it',c['updated_at'])
    e=c['expected'].rstrip(); assert e.endswith(END) and 'Last checked against' not in e,(i,e[-200:])
    n=e[:-len(END)]+NEW+END; print(i,re.sub('<[^>]+>',' ',n)[-150:])
    if 'write' in sys.argv:
        t.update_case(i,{'expected':n}); d=t.case(i); assert d['expected']==n and all(d[f]==c[f] for f in ('title','steps','preconditions','refs')),(i,'read back differs')
if 'write' in sys.argv: print(t.call('POST','/runs/90/items/update-version',{'case_ids':ids}))

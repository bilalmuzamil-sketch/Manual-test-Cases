"""C10008860 (QA lead's yes, 31 Dec 2026): one set-up line corrected, check line added; nothing else. usage: python3 build/technician-production-bv/tms_8860.py [write]"""
import sys; sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS
t=TMS(); i=10008860; c=t.case(i); assert c['updated_at']=='2026-12-30T16:02:46+00:00' and not c['deleted_at'] and c['automation_status']!=3 and c['created_by']==4
O='<li>TP-S4-87 Pat has exactly 1.00 hour of internal time today (Reports → Timesheet Activities → New, with a department and no work order).</li>'
N=('<li>TP-S4-87 Pat has exactly 1.00 hour of internal time today. Timesheet Activities offers only technicians, so make Pat a technician for a moment:<ol>'
'<li>Settings → Staff → the pencil icon on the TP-S4-87 Pat row: choose the Role "Technician", turn Technician on and click "Save &amp; Close".</li>'
'<li>Reports → Timesheet Activities → New: add the 1.00 hour for TP-S4-87 Pat with a department and no work order.</li>'
'<li>Settings → Staff → the pencil icon on the TP-S4-87 Pat row: choose the Role "Office User" again and click "Save &amp; Close". Technician goes off by itself.</li></ol></li>')
READY='<p>AUTOMATION: READY</p>'; LINE='<p>Last checked against build v26.52.5-42a1b5e (QA site sv13755) on 12/31/2026.</p>'
p=c['preconditions']; assert p.count(O)==1,p[-700:]; e=c['expected'].rstrip(); assert e.endswith(READY) and 'Last checked' not in e
new={'preconditions':p.replace(O,N),'expected':e[:-len(READY)]+LINE+READY}
if 'write' in sys.argv:
    t.update_case(i,new); d=t.case(i); print('same as sent',{k:d[k]==v for k,v in new.items()}, 'untouched',all(d[f]==c[f] for f in('title','steps','refs'))); print(d['preconditions'][-1100:])
    print(str(t.call('POST','/runs/90/items/update-version',{'case_ids':[i]}))[:100])
else: print('ok, would write')

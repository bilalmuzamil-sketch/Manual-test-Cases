"""C10008860: the corrected set-up line as plain lines instead of a list inside a list (no other test uses that). usage: ... [write]"""
import sys,html,re; sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS
t=TMS(); i=10008860; c=t.case(i); p=c['preconditions']; a=p.index('<li>TP-S4-87 Pat has exactly 1.00 hour'); z=p.index('</ol></li>',a)+len('</ol></li>')
q='&#34;'; R='Settings → Staff → the pencil icon on the TP-S4-87 Pat row'
n=(f'<li>TP-S4-87 Pat has exactly 1.00 hour of internal time today. Timesheet Activities offers only technicians, so make Pat a technician first: {R}, choose the Role {q}Technician{q}, turn Technician on and click {q}Save &amp; Close{q}.</li>'
f'<li>Then add the 1.00 hour: Reports → Timesheet Activities → New, with TP-S4-87 Pat, a department and no work order.</li>'
f'<li>After that, make Pat an office user again: {R}, choose the Role {q}Office User{q} and click {q}Save &amp; Close{q}. Technician goes off by itself.</li>')
new=p[:a]+n+p[z:]
if 'write' in sys.argv:
    t.update_case(i,{'preconditions':new}); d=t.case(i); print('as sent',d['preconditions']==new,'rest untouched',all(d[f]==c[f] for f in('title','steps','refs','expected'))); print(str(t.call('POST','/runs/90/items/update-version',{'case_ids':[i]}))[:60])
    print(re.sub(r'</li>','\n',re.sub(r'<(?!/li)[^>]+>','- ',html.unescape(d['preconditions'])))[-1300:]); print(d['expected'][-170:])

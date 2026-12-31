"""31 Dec 2026: set-up lines of four tests that need the administrator of a new organization to clock in. ONLY with the QA lead's yes. Changes set-up lines; C10008884 also gets its check line. Expected results stay.
usage: python3 build/technician-production-bv/tms_orgsetup.py [write]"""
import sys; sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS
t=TMS(); W='write' in sys.argv; IDS=(10008884,10008806,10008803,10008809)
READY='<p>AUTOMATION: READY</p>'; LINE='<p>Last checked against build v26.53.1-e1be285 (QA site sv13755) on 12/31/2026.</p>'
done=[]; src=t.case(10008804)['preconditions']
def one(p,o,n): assert p.count(o)==1,(o,p.count(o)); return p.replace(o,n)
def li(p,start): i=p.index('<li>'+start); return p[i:p.index('</li>',i)+5]
for i in IDS:
    c=t.case(i); assert not c['deleted_at'] and c['automation_status']!=3 and c['created_by']==4,i; p=c['preconditions']; new={}
    k={10008884:'TP-S0-14',10008806:'TP-S0-5',10008803:'TP-S0-2',10008809:'TP-S0-8'}[i]
    if i in (10008884,10008806):
        p=one(p,'turn Time Clock on and click','turn Time Clock and Technician on and click')
        a='and a work order for it with one approved line, &#34;%s Line 1&#34;.'%k
        p=one(p,a,a+' Click the line, choose yourself in Add Technician and click &#34;Save &amp; Close&#34;: Clock In in the top bar offers only lines you are on.')
    else:
        l=[li(src,s).replace('TP-S0-3',k) for s in ('Make a department in it','In Settings → Staff, on your own row','On the same row click the pencil icon')]
        loc=li(p,'Make its first location'); p=one(p,loc,loc+''.join(l))
    new['preconditions']=p
    if i==10008884:
        e=c['expected'].rstrip(); assert e.endswith(READY) and 'Last checked' not in e; new['expected']=e[:-len(READY)]+LINE+READY
    print(i,len(c['preconditions']),'->',len(p)); done.append(i)
    if W:
        t.update_case(i,new); d=t.case(i); assert all(d[a]==v for a,v in new.items()) and all(d[f]==c[f] for f in ('title','steps','refs')),(i,'read back differs')
print('written' if W else 'to write',done)
if W: print(str(t.call('POST','/runs/90/items/update-version',{'case_ids':done}))[:200])

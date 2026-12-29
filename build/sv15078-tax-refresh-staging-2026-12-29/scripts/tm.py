# tm.py ENV N [kinds]  - N saves of each kind on my own test records, one after another
import sys; sys.path.insert(0,'/tmp/t78'); from t import *
s=S(sys.argv[1]); N=int(sys.argv[2]); only=sys.argv[3].split(',') if len(sys.argv)>3 else None; R=s.R; tx=[R['tax'][f'ZZ78 QA Tax {i:02d}'] for i in (4,5)]; nt=len(s.taxes()); ship=bool(R['adr']); T0=time.time()
def rec(k,v):
    c=[a for a,_ in v]; q=[b for _,b in v]
    if not q: return
    l=f"{time.strftime('%FT%TZ',time.gmtime())}|{s.E}|{nt}|{k}|median {st.median(q):.2f}|max {max(q):.2f}|n {len(q)}|codes {sorted(set(c))}|{' '.join(f'{x:.2f}' for x in q)}"; print(l,flush=True); open('/tmp/t78/times.txt','a').write(l+'\n')
def go(k,fn):
    if only and k not in only: return
    v=[]
    for i in range(N):
        if time.time()-T0>50: print('time limit at',k,i); break
        v.append(fn(i))
    rec(k,v)
B=R['co']['B']; cu={'id':B,'company_id':B,'name':'ZZAUTOTEST SV-15078 B'}; ve={'credit_term':'COD','credit_limit':0,'name':'ZZAUTOTEST SV-15078 V'}
if 'ven' not in R: r=s.api('POST','/api/parts-catalogue/add-vendor',{**ve,'tax_id':tx[0]}); R['ven']=r[1]['data']['vendor_id']; s.save()
W=R['wo']['main']
go('read',lambda i:s.timed('GET','/api/staff/my-workplaces'))
if ship: go('shipto',lambda i:s.timed(*s.shipto(W,R['adr']['XY'[i%2]]))); s.api(*s.shipto(W))
go('wotax',lambda i:s.timed('POST',f'/api/work-orders/{W}/tax',{'tax':{'id':tx[i%2]}})); s.api('POST',f'/api/work-orders/{W}/tax',{})
go('custtax',lambda i:s.timed('POST','/api/customers/change',{**cu,'tax':{'id':tx[i%2]}}))
go('custname',lambda i:s.timed('POST','/api/customers/change',{**cu,'notes':f'n{i}'}))
c,r=s.api('POST','/api/customers/change',{**cu,'tax':None}); print('clear customer tax',c)
go('vendor',lambda i:s.timed('POST','/api/parts-catalogue/change-vendor',{**ve,'vendor_id':R['ven'],'tax_id':tx[i%2]}))

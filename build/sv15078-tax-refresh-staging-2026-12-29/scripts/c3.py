import sys; sys.path.insert(0,'/tmp/t78'); from t import *
R=json.load(open('st.json')); KEY=open('/tmp/tp/openapi-stg.txt').read().split()[0].strip(); H='https://api.staging.shopview.com/api/v1'
def pub(m,p,b=None,full=False):
    a=['curl','-s','-m','60','-X',m,'-H','Authorization: Bearer '+KEY,'-H','Content-Type: application/json','-w','\n%{http_code} %{time_starttransfer} %{time_appconnect}',H+p]
    if b is not None: a+=['-d',json.dumps(b)]
    o=subprocess.run(a,capture_output=True,text=True).stdout; t,_,c=o.rpartition('\n'); c=c.split(); return (int(c[0]),float(c[1])-float(c[2]))+((t,) if full else ())
tx=[R['tax']['ZZ78 QA Tax 06'],R['tax']['ZZ78 QA Tax 07']]; one=[pub('PATCH','/customers/'+R['cu9'][0],{'tax_id':tx[i%2]}) for i in range(6)]; print('one person',one)
def p(i): return [pub('PATCH','/customers/'+R['cu9'][i],{'tax_id':tx[j%2]}) for j in range(4)]
with TP(9) as x: Q=sum(x.map(p,range(9)),[])
q=[b for a,b in Q if a==200]; n=json.loads(pub('GET','/taxes?limit=1',full=True)[2])['pagination']; l=f"{time.strftime('%FT%TZ',time.gmtime())}|st|{n.get('total')}|9 at once, customer tax, public API|median {st.median(q):.2f}|max {max(q):.2f}|n {len(q)}|codes {sorted({a for a,_ in Q})}|"; print(l); open('times.txt','a').write(l+'\n')
for i in range(9): c=pub('PATCH','/customers/'+R['cu9'][i],{'tax_id':None})
print('released',c[0]); 
for k in ('01','05','06','07'): d=json.loads(pub('GET','/taxes/'+R['tax'][f'ZZ78 QA Tax {k}'],full=True)[2]); d=d.get('data',d); print(k,{x:d.get(x) for x in('is_deletable','updated_at') if x in d})

# trash-icon rules on Staging, my own taxes; plus: no other tax's icon may move because of my saves
import sys; sys.path.insert(0,'/tmp/t78'); from t import *
s=S('st'); R=s.R; tid={n[-2:]:i for n,i in R['tax'].items() if 'QA Tax' in n}; nm={i:n for n,i in tid.items()}; mine=set(tid.values()); A=R['co']['A'];B=R['co']['B']; W=R['wo']['main']; out=[]; T0=time.time()
KEY=open('/tmp/tp/openapi-stg.txt').read().split()[0].strip()
def dates():
    d={}
    for i in ('01','02','03','06'):
        o=subprocess.run(['curl','-s','-m','30','-H','Authorization: Bearer '+KEY,'https://api.staging.shopview.com/api/v1/taxes/'+tid[i]],capture_output=True,text=True).stdout
        try: x=json.loads(o); x=x.get('data',x); d[i]=x.get('updated_at')
        except Exception: d[i]=o[:80]
    return d
last={'f':None,'d':None}
def chk(label,used):
    T=s.taxes(); f={x['id']:x['isDeletable'] for x in T}; bad=[n for n,i in tid.items() if i in f and f[i]==(n in used)]
    oth=[x['name'] for x in T if x['id'] not in mine and last['f'] and x['id'] in last['f'] and last['f'][x['id']]!=x['isDeletable']]
    d=dates(); mv=[k for k in d if last['d'] and d[k]!=last['d'][k]]; exp=[k for k in d if last['f'] and last['f'][tid[k]]!=f[tid[k]]]
    ok='ok ' if not bad else 'BAD'; dk='dates ok' if sorted(mv)==sorted(exp) else f'DATES moved {mv} expected {exp}'
    l=f"{ok}|{label}|in use: {sorted(used)}|wrong: {bad}|{dk} {mv}|others changed: {oth}"; print(l,flush=True); open('/tmp/t78/flags.txt','a').write(time.strftime('%TZ ',time.gmtime())+l+'\n'); last['f'],last['d']=f,d
def ok(r,k):
    if r[0]>=300: print('!!',k,r[0],str(r[1])[:200]); 
    return r
def ship(w,a): return ok(s.api(*s.shipto(w,R['adr'][a] if a else None)),'ship')
def delete_refused(n): c,r=s.api('DELETE','/api/taxes/'+tid[n],q=True); l=f"delete of tax {n} in use -> {c} {str(r)[:110]}"; print(l); open('/tmp/t78/flags.txt','a').write(l+'\n')

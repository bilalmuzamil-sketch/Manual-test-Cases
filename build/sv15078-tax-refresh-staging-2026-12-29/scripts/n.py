import sys; sys.path.insert(0,'/tmp/t78'); from t import *
for e in ('st','prod'):
    s=S(e)
    for p in ('/api/parts-catalogue/vendors?pagination[rowsPerPage]=1','/api/parts-catalogue/vendors?limit=1'):
        c,r=s.api('GET',p,q=True); d=r.get('data') if isinstance(r,dict) else None; print(e,p,c,round(s.t,2),str({k:(len(v) if isinstance(v,list) else v) for k,v in d.items()} if isinstance(d,dict) else r)[:200])

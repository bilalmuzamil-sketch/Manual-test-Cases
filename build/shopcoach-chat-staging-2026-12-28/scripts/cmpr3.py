import pickle,json
from collections import Counter
W=json.load(open('/tmp/coach/wo.json'))['wo']; R=pickle.load(open('/tmp/coach/reopen.pkl','rb'))
n=pt=0; bad=[]; pk=None; planned=set(); drafts=Counter()
def nm(x): return (x.get('part_name') or x.get('description') or x.get('name') or '').strip().lower()
for k,L,t in R:
    if not t: continue
    by={l['line_id']:l for l in L or []}; seen=Counter()
    for p in t['plans']:
        if p['status']!='accepted' or not p['added']: 
            if p['status']=='accepted': bad.append((W[k]['n'],'accepted without added'))
            continue
        for a in p['added']['lines']:
            seen[a['line_id']]+=1; n+=1; q=next((x for x in p['proposal']['lines'] if x['number']==a['line']),None); l=by.get(a['line_id'])
            if not l: bad.append((W[k]['n'],a['number'],'line is gone',q and q['name'])); continue
            if not q: bad.append((W[k]['n'],a['line'],'no plan line')); continue
            d=[]
            if q['name'].strip()!=l['line_name'].strip(): d.append(('name',q['name'],l['line_name']))
            if abs((q['estimate'] or 0)*60-(l['time_estimate'] or 0))>.6: d.append(('est',q['estimate'],l['time_estimate']/60))
            if abs((q['tech_time_hours'] or 0)*60-(l['tech_time'] or 0))>.6: d.append(('tech',q['tech_time_hours'],l['tech_time']/60))
            if l['line_order']!=a['number']: d.append(('no',a['number'],l['line_order']))
            pr=l['part_requests']+l['parts']; 
            if pk is None and pr: pk={x:y for x,y in pr[0].items() if not isinstance(y,(list,dict))}
            ps=[x for x in q['parts'] if x.get('selected')]; pt+=len(ps)
            A=Counter((nm(x),round(float(x['quantity']),2)) for x in ps); B=Counter((nm(x),round(float(x.get('quantity') or x.get('requested_quantity') or x.get('qty') or 0),2)) for x in pr)
            if A!=B: d.append(('parts',dict(A-B),dict(B-A)))
            if d: bad.append((W[k]['n'],a['number'],*d))
    for i,c in seen.items():
        if c>1: bad.append((W[k]['n'],'same line used twice',i))
print('lines',n,'parts',pt,'mismatch',len(bad)); print(pk and {k:v for k,v in pk.items() if any(s in k for s in('qua','name','desc','unit'))})
for b in bad: print(str(b)[:330])

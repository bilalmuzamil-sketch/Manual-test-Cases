import sys; K=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
for k in K:
    v=api('GET','/api/work-orders/view/'+W[k]['id'])[1]['data']['work_order']; o={a:b for a,b in v.items() if any(z in a.lower() for z in('vin','engine','trim','vehicle')) and b}
    x=th(W[k]['id'])[1]; p=max(x.get('plans') or [],key=lambda p:p['created_at'],default=None)
    print(k,W[k]['n'],str(o)[:420])
    for l in (p or {'proposal':{'lines':[]}})['proposal']['lines']: print('   ',l['name'],l.get('estimate'),[(a['question'],a['value']) for a in l.get('assumed') or []],[a['text'][:110] for a in l.get('assumptions') or []],[q.get('name','')[:40] for q in l.get('parts') or []])

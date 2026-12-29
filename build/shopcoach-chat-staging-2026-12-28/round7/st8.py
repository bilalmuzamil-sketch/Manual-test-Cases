import sys,json; K=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
for k in K:
    c,t=th(W[k]['id']); print('##',k,c)
    for x in sorted(msgs(t['thread']['id']),key=lambda x:x.get('created_at') or '')[-5:]: print('  ',x.get('author_type'),'|',re.sub(r'\s+',' ',str(x.get('text') or x.get('content')))[:330])
    for p in (t.get('plans') or [])[-2:]: print('  plan',p.get('state') or p.get('status'),p.get('revision')); print('\n'.join(x[:330] for x in fmt(p)))

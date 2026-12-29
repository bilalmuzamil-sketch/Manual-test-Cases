import sys; K=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
for k in K:
    x=th(W[k]['id'])[1]; p=max(x.get('plans') or [],key=lambda p:p['created_at'],default=None)
    for l in p['proposal']['lines']: print(k,json.dumps({a:b for a,b in l.items() if a in('name','description','estimate','why','details','assumptions','steps','procedure','warnings','notes','parts_status','summary')})[:1500])

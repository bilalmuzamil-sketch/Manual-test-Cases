import sys,json; K=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
for k in K:
    for l in api('GET','/api/work-orders/lines/'+W[k]['id'])[1]['data']['collection']: print(k,W[k]['n'],l.get('line_name') or l.get('name'),'| saved:',repr(l.get('description')))

import sys,json; K=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
for k in K:
    L=api('GET','/api/work-orders/lines/'+W[k]['id'])[1]['data']['collection']; print(k,W[k]['n'],len(L))
    for l in L: print('   ',l.get('line_name') or l.get('name'),'|',l.get('status'),l.get('time_estimate'),l.get('tech_time'),[(p['quantity'],p['description']) for p in l.get('part_requests') or []])

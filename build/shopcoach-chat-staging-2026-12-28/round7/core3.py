import sys,json; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
def pr(k): t=json.dumps(api('GET','/api/work-orders/lines/'+W[k]['id'])[1]); return re.search(r'"part_requests": \[\{"id": "([0-9a-f-]+)"',t).group(1)
r=pr('h1'); print(api('POST','/api/work-orders/part/perform-request-status-action',{'part_request_id':r,'action':'pick','quantity':2,'binAllocations':[{'binLocationId':'12951d24-479b-11f1-9bed-020a144de1a3','quantity':2}]})[0])
for k in ('h1','h2'):
    for st in ('in_progress','complete'): print(k,st,api('POST','/api/work-orders/lines/change-status',{'line_id':W[k]['line'],'status':st})[0])
    t=json.dumps(api('GET','/api/work-orders/lines/'+W[k]['id'])[1]); print(k,re.findall(r'"status": "([^"]+)"',t)[:4],re.findall(r'"part_number": "([^"]+)"',t))

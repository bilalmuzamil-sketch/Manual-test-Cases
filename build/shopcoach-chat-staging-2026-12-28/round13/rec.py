import sys; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
for k,w in (('old','f5e362e8-5636-485f-9fe9-'),('new','554e5583-b14c-4b65-abb2-37e376387dc1')):
    if len(w)<36: w=re.search(w+'[0-9a-f]{12}',open('/tmp/coach/q/st/api/do_t.json').read())[0]
    r=api('GET',f'/api/shopcoach/work-orders/{w}/line-records')[1]['data']['records']; L=api('GET',f'/api/work-orders/lines/{w}?limit=50')[1]['data']['collection']; print(k,w,'lines',[(l['line_id'][:8],l['line_name']) for l in L],'records',[(x['lineId'][:8],x['planLine'],x['hours']) for x in r])

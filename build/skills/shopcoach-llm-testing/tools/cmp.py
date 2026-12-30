import sys; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
g=lambda k:api('GET',f"/api/work-orders/lines/{W[k]['id']}?limit=100")[1]['data']['collection']
def df(a,b,p=''):
    for k in sorted(set(a)|set(b)):
        x,y=a.get(k),b.get(k)
        if k in('part_requests','tasks') and isinstance(x,list): 
            continue
        if x!=y and not re.search(r'(^|_)id$|addedTo|line_order|part_order',k): print('  ',p+k,'| coach',str(x)[:110],'| hand',str(y)[:110])
L=g('kc_g'); s,h=L[0],L[2]; print('LINE'); df(s,h); print('TASK'); df(s['tasks'][0],h['tasks'][0]); print('PLAIN PART'); df(s['part_requests'][0],h['part_requests'][0]); 
k=g('kd_b')[0]['part_requests'][0]; n=[q for q in h['part_requests'] if q['part_number']][0]; print('NUMBERED PART'); df(k,n); print(n['catalogue_part_id'],k['catalogue_part_id'],k['description'],k['part_number'])

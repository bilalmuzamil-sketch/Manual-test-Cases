import sys,json; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
def one(k):
    o=[]
    for b in ({'line_id':W[k]['line'],'tech_story':'Replaced and tested.'},{'line_id':W[k]['line'],'story':'Replaced and tested.'}):
        c,r=api('POST','/api/work-orders/lines/change-story',b); o.append(c)
        if c<300: break
    o.append(api('POST','/api/work-orders/lines/change-status',{'line_id':W[k]['line'],'status':'complete'})); t=json.dumps(api('GET','/api/work-orders/lines/'+W[k]['id'])[1]); return k,str(o)[:200],re.findall(r'"status": "([^"]+)"',t)[:4]
print(one('h1')); print(one('h2'))
print(run(['h1n','Replace the rear brake shoes'])[:1800])

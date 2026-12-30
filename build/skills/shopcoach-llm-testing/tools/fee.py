import sys; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
import uuid
w=W['ke_b']['id']
def tot(n):
    v=api('GET','/api/work-orders/view/'+w)[1]['data']['work_order']; L=api('GET',f'/api/work-orders/lines/{w}?limit=100')[1]['data']['collection']
    print(n,{k:v[k] for k in v if re.search('total|price|tax|subtotal|adjust|fee|labou?r',k) and not isinstance(v[k],(dict))or k=='adjustments'} , 'labour',sum(l['total_labour_cost'] for l in L),[l['line_name'] for l in L]); f=api('GET',f'/api/invoices/{w}/preview'); 
r=api('POST','/api/work-orders/adjustments/add',{'workOrderId':w,'kind':'fee','name':'ZZ 10 pct labor','calculationType':'pct_labor','amount':10,'scope':'whole_wo','targetId':None,'taxable':False,'templateId':None}); print(r[0],str(r[1])[:200])
tot('before')
t=th(w)[1]; api('POST',f"/api/shopcoach/threads/{t['thread']['id']}/messages",{'content':'Also replace the alternator.'}); time.sleep(4)
for _ in range(30):
    c,t=th(w)
    if c==200 and not busy(t): break
    time.sleep(2)
p=max(t['plans'],key=lambda p:p['created_at']); print([(l['name'],l['estimate']) for l in p['proposal']['lines']]); print('add',api('POST',f"/api/shopcoach/plans/{p['id']}/commit",{'revision':p['revision'],'addAttemptId':str(uuid.uuid4())})[0]); time.sleep(2); tot('after')

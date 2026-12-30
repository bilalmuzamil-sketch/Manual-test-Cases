import sys; MODE_=sys.argv[1]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
exec(open('/home/user/Manual-test-Cases/build/skills/shopcoach-llm-testing/tools/fin2.py').read().split('def fin')[1].join(['def fin','']) if False else 'def fin'+open('/home/user/Manual-test-Cases/build/skills/shopcoach-llm-testing/tools/fin2.py').read().split('def fin')[1].split('\nfor ')[0])
import datetime
def st(k): 
    v=api('GET',f"/api/work-orders/view/{W[k]['id']}")[1]['data']['work_order']; return v['status_value'],v['invoice_status']
if MODE_=='ask':
    for k in ('kc_b','kc_e'):
        w=W[k]['id']; t=th(w)[1]
        if False:
            p=max(t['plans'],key=lambda p:p['created_at']); print('add',api('POST',f"/api/shopcoach/plans/{p['id']}/commit",{'revision':p['revision'],'addAttemptId':str(uuid.uuid4()) if 'uuid' in globals() else '11111111-2222-4333-8444-555555555501'})[0])
        print(k,api('POST',f"/api/shopcoach/threads/{t['thread']['id']}/messages",{'content':'Replace the alternator.'})[0])
if MODE_=='go':
    for k in ('kc_b','kc_e','kc_f'):
        if k!='kc_f': fin(k)
        for s in ('approved','in_progress','ready_for_review','complete'): r=api('POST','/api/work-orders/change-status',{'id':W[k]['id'],'status':s}); print(k,s,r[0],str(r[1])[:160] if r[0]>299 else '')
    d=datetime.date.today().isoformat(); r=api('POST','/api/invoices/create',{'work_order_id':W['kc_b']['id'],'issue_date':d,'due_date':d}); print('inv',r[0],str(r[1])[:200])
print({k:st(k) for k in('kc_b','kc_e','kc_f')})

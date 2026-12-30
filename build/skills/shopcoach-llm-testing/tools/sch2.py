import sys; MODE_=sys.argv[1]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
B=lambda: api('GET','/api/schedule/board?from=2026-12-30T07:00:00Z&to=2027-01-02T07:00:00Z')[1]['data']['board']
b=B(); w=W['kd_b']['id']
LN=lambda: api('GET',f'/api/work-orders/lines/{w}?limit=100')[1]['data']['collection']
def show():
    nm={l['line_id']:l['line_name'][:30] for l in LN()}
    for s in B()['shifts']:
        if s.get('workOrderId')==w or (s.get('workOrder') or {}).get('id')==w:
            t=json.dumps(s); print('SHIFT',s.get('coverage'),s.get('durationMinutes'),[n for i,n in nm.items() if i in t], {k:v for k,v in s.items() if k in('startsAt','endsAt','seriesId')})
    for l in LN(): print('LINE',l['line_name'][:40],l['status'],l['time_estimate'],[ (a.get('first_name') or a.get('name') or str(a))[:20] for a in l['assigned_techs']])
if MODE_=='shape':
    print({k:(len(v) if isinstance(v,(list,dict)) else v) for k,v in b.items()}); 
    for k,v in b.items():
        if isinstance(v,list) and v: print(k,str(v[0])[:600])
if MODE_=='make':
    def walk(x):
        if isinstance(x,dict):
            if ('staffId' in x or 'staff_id' in x): yield x
            for v in x.values(): yield from walk(v)
        elif isinstance(x,list):
            for v in x: yield from walk(v)
    ds=b['resources']['departments'] if 'departments' in b['resources'] else list(b['resources'].values())[0]; d=next(d for d in ds if any(isinstance(v,list) and v for v in d.values())); T=next(v for v in d.values() if isinstance(v,list) and v)[0]; print(str(d)[:300]); sid=T.get('staffId') or T.get('id')
    l=LN()[0]; print(api('POST','/api/work-orders/lines/change-status',{'line_id':l['line_id'],'status':'authorized'})[0])
    r=api('POST','/api/schedule/shifts',{'workOrderId':w,'lineIds':[x['line_id'] for x in LN() if x['status']=='authorized'],'staffId':sid,'departmentId':None,'startDate':'2026-12-31','startTime':'08:00','spreadMode':'single','totalMinutes':120,'perDayMinutes':None,'color':None,'note':None,'isAllDay':False,'acknowledgeLongSeries':False,'coverage':'whole_work_order'}); print(r[0],str(r[1])[:300]); show()
if MODE_=='show': show()

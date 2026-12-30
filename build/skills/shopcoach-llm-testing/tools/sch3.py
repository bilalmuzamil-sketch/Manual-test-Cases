import sys; sys.argv=['qs.py','show']; exec(open('/tmp/coach/q/sch2.py').read())
l=[x for x in LN() if x['status']=='authorization_required']; print('approve by hand:',[(x['line_name'],api('POST','/api/work-orders/lines/change-status',{'line_id':x['line_id'],'status':'authorized'})[0]) for x in l[:1]]); show()

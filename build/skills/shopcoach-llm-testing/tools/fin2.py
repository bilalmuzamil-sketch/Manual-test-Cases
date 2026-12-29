import sys,json; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
def fin(k,skip=()):
    i=W[k]['id']; o=[k,W[k]['n']]
    for l in api('GET',f'/api/work-orders/lines/{i}?limit=100')[1]['data']['collection']:
        if l['line_name'] in skip: continue
        api('POST','/api/work-orders/lines/change-status',{'line_id':l['line_id'],'status':'authorized'}); o.append(api('POST','/api/work-orders/lines/change-story',{'line_id':l['line_id'],'lineId':l['line_id'],'work_order_id':i,'tech_story':'Done.','techStory':'Done.','story':'Done.'})[0]); o.append(api('POST','/api/work-orders/lines/change-status',{'line_id':l['line_id'],'status':'complete'})[0])
    print(o)

import sys; K=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
import os,time
if not os.path.exists('/tmp/coach/q/.in') or time.time()-os.path.getmtime('/tmp/coach/q/.in')>3000: setup(); open('/tmp/coach/q/.in','w').write('1')
for k in K:
    r=api('GET',f"/api/work-orders/lines/{W[k]['id']}?limit=100")[1]; print(k,[x["line_name"] for x in r["data"]["collection"]])

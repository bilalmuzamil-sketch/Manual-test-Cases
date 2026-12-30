# slow.py key "msg" n : same message until n real answers came (service hiccups skipped)
import sys,json; ARGZ=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
T0=time.time(); 
for spec in ARGZ:
    k,m=spec.split('|'); w=W[k]['id']
    while time.time()-T0<88:
        t=th(w)[1]; tid=t['thread']['id']; b={x['id'] for x in msgs(tid)}; api('POST',f'/api/shopcoach/threads/{tid}/messages',{'content':m}); time.sleep(4)
        while busy(th(w)[1]) and time.time()-T0<100: time.sleep(2)
        n=[x for x in msgs(tid) if x['id'] not in b and x.get('author_type')!='user']; x=n[-1] if n else {}
        p=max(th(w)[1]['plans'],key=lambda p:p['created_at']); print('##',k,W[k]['n'],'>',m,'|',x.get('code'),'|',re.sub(r'\s+',' ',str(x.get('text')))[:150],'|',[(l.get('draft_label'),l.get('state')) for l in (p.get('proposal') or {}).get('lines',[]) if l.get('state')=='failed'],flush=True)
        if x.get('code')!='reply_failed': break
        time.sleep(8)

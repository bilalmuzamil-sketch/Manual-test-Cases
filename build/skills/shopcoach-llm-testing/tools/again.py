# again.py key "msg" ... : send messages to an existing chat, print reply and plan
import sys,json; ARGZ=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
k=ARGZ[0]; w=W[k]['id']
for m in ARGZ[1:]:
    t=th(w)[1]; tid=t['thread']['id']; b={x['id'] for x in msgs(tid)}; c,r=api('POST',f'/api/shopcoach/threads/{tid}/messages',{'content':m}); T=time.time(); time.sleep(3)
    while time.time()-T<80 and busy(th(w)[1]): time.sleep(2)
    print('##',k,W[k]['n'],'>',m,c,f'{time.time()-T:.0f}s'); [print('   SC:',x.get('code'),re.sub(r'\s+',' ',str(x.get('text') or x.get('content')))[:260]) for x in msgs(tid) if x['id'] not in b and x.get('author_type')!='user']
    p=max(th(w)[1]['plans'],key=lambda p:p['created_at']); print('     ',[(l.get('draft_label'),l['name'][:22],l.get('state'),l.get('estimate')) for l in p['proposal']['lines']],flush=True)

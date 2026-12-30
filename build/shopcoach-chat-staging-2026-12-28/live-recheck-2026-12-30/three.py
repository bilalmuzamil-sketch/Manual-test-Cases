import sys,re; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:").replace('time.time()-T<150','time.time()-T<240'))
import uuid; MS=['Drop 3 and 4.','Drop 3 and 4.','Keep only 4.','Keep only 4.','Take off 4.','Take off 4.','Take 4 off, the customer declined it.','Drop 3 and 4.']; ks=[f'ru_15341_{i}' for i in range(8)]; mk(ks,{'make':'Freightliner','model':'Cascadia','year':'2024'})
def two(a):
    k,m=a; run([k,'Replace the air dryer cartridge and the fuel cap.']); p=max(th(W[k]['id'])[1]['plans'],key=lambda p:p['created_at']); r=api('POST',f"/api/shopcoach/plans/{p['id']}/commit",{'revision':p['revision'],'addAttemptId':str(uuid.uuid4())}); time.sleep(4)
    run([k,'Replace the horn, the starter, the wiper blades and the left mirror.']); lab=lambda: [(l.get('draft_label'),l['name'],l.get('state'),'ticked' if l.get('selected') else '') for l in max(th(W[k]['id'])[1]['plans'],key=lambda p:p['created_at'])['proposal']['lines']]; b=lab(); c=run([k,m]); return f'## {k} {W[k]["n"]} ADD {r[0]} | {m}\nbefore {b}\n'+'\n'.join(x[:200] for x in c.split('\n') if 'SC:' in x)+f'\nafter {lab()}'
from concurrent.futures import as_completed
with TP(4) as x:
    for f in as_completed([x.submit(two,z) for z in zip(ks,MS)]): open('/tmp/coach/rr/o341b.txt','a').write(f.result()+'\n')
open('/tmp/coach/rr/o341b.txt','a').write('DONE\n')

import sys; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:").replace('time.time()-T<150','time.time()-T<240'))
import uuid; ks=['rt_15341_0','rt_15341_1','rt_15341_2']; mk(ks,{'make':'Freightliner','model':'Cascadia','year':'2019'})
def two(k):
    a=run([k,'Replace the wiper blades.']); p=max(th(W[k]['id'])[1]['plans'],key=lambda p:p['created_at']); r=api('POST',f"/api/shopcoach/plans/{p['id']}/commit",{'revision':p['revision'],'addAttemptId':str(uuid.uuid4())}); time.sleep(5)
    b=run([k,'Replace the horn, the starter and the left mirror.']); t=th(W[k]['id'])[1]; p=max(t['plans'],key=lambda p:p['created_at']); lab=lambda p:[(l.get('draft_label'),l['name'],l.get('state')) for l in p['proposal']['lines']]; L0=lab(p); n=L0[-2][0] if L0[-2][0] else '3'; n=re.sub(r'\D','',str(n)) or '3'
    c=run([k,f'Drop {n}.']); p=max(th(W[k]['id'])[1]['plans'],key=lambda p:p['created_at']); return f'## {k} ADD {r[0]}\nbefore {L0}\nasked: Drop {n}\n'+'\n'.join(x[:200] for x in c.split('\n') if 'SC:' in x)+f'\nafter {lab(p)}'
with TP(3) as x:
    for o in x.map(two,ks): open('o341.txt','a').write(o+'\n')
open('o341.txt','a').write('DONE\n')

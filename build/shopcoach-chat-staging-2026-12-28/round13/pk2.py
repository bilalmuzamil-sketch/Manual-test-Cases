import sys; I=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
for w in I:
    t=th(w)[1]; print('##',w[:8],'busy',busy(t))
    for p in t['plans']: print('  plan',p['id'][-6:],p.get('status'),'rev',p['revision'],p.get('created_at'),{a:p.get(a) for a in p if any(z in a for z in('held','hold','accept','added','lock'))},[(l['name'],l['state'],l['selected']) for l in p['proposal']['lines']])

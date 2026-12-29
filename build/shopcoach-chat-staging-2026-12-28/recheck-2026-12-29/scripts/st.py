import sys; E=sys.argv[1]; ks=sys.argv[2].split(','); sys.argv=['x',E]; exec(open('/tmp/coach/q/qs.py').read().split("if __name__")[0])
for k in ks:
    t=th(W[k]['id'])[1]; json.dump(t,open(D+f'api/{k}.json','w')); p=(t.get('plans') or [None])[-1]; print(k,W[k]['n'],'busy' if busy(t) else '', p and p['status'],'rev',p and p['revision'],'answers',json.dumps((p or {}).get('answers'))[:160])
    for l in (p.get('proposal') or {}).get('lines',[]): print('    ',l['number'],'[x]' if l['selected'] else '[ ]',l['name'],'|',l['state'],'| est',l['estimate'],'tech',l.get('tech_time_hours'),'| waits',json.dumps(l.get('waits_for')) if l.get('waits_for') else '-')

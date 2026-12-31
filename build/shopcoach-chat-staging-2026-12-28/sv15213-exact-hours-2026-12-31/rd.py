import sys,json
K=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
def f(k):
    c,t=th(W[k]['id']); o=[f"## {k} {W[k]['n']} {W[k]['id']}"]; json.dump(t,open(D+f'api/{k}.json','w'))
    for m in sorted(msgs(t['thread']['id']),key=lambda m:m.get('created_at') or ''): 
        if m.get('author_type')=='user': o.append(' > '+str(m.get('text') or m.get('content'))[:120])
    p=max(t['plans'],key=lambda p:p['created_at'],default=None)
    for l in (p or {}).get('proposal',{}).get('lines',[]): o.append(f"   {l['number']} {l['name']} est {l['estimate']}{'H' if l.get('hours_set_by_user_id') else ''} tech {l['tech_time_hours']} | {';'.join(q['part_name'] for q in l['parts'] or [])[:80]}")
    return '\n'.join(o)
with TP(6) as x:
    for r in x.map(f,K): print(r)

# rp.py <keys>: print the last plan and replies of finished chats from the live site
import sys,json; KEY=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
def one(k):
    c,t=th(W[k]['id']); o=[f"## {k} {W[k]['n']} {'STILL RUNNING' if busy(t) else ''}"]
    for m in msgs(t['thread']['id']): o.append(('   SC: ' if m.get('author_type')!='user' and m.get('role')!='user' else '> ')+re.sub(r'\s+',' ',str(m.get('text') or m.get('content')))[:420])
    ps=sorted(t['plans'],key=lambda p:p['created_at'])
    if ps:
        for l in (ps[-1].get('proposal') or {}).get('lines',[]): o.append(f"     {l['number']}{'[x]' if l.get('selected') else '[ ]'}{l['name'][:70]}|est {l.get('estimate')}|"+'; '.join(('' if q.get('selected',True) else '-')+f"{q['quantity']}x{q['part_name'][:38]}" for q in l['parts']))
    return '\n'.join(o)
with TP(8) as x: print('\n'.join(x.map(one,KEY)))

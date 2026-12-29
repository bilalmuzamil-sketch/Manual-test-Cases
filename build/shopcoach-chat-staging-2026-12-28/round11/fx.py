import sys; K=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
def one(k):
    c,t=th(W[k]['id']); p=t['plans'][-1]; o=[f'## {k} {W[k]["n"]} {c}']
    for m in msgs(t['thread']['id']): o.append('  '+str(m.get('author_type'))+' '+re.sub(r'\s+',' ',str(m.get('text') or m.get('content')))[:230]+' FACTS '+json.dumps(m.get('facts'))[:900])
    for l in p['proposal']['lines']: o.append('  L '+l['name']+' '+json.dumps(((l.get('labor') or {}).get('recommended') or {}).get('buffer'))+' '+str(l.get('estimate'))+' | '+'; '.join(('' if q.get('selected') else '-')+q['part_name'] for q in l['parts']))
    return '\n'.join(o)
with TP(4) as x: print('\n'.join(x.map(one,K)))

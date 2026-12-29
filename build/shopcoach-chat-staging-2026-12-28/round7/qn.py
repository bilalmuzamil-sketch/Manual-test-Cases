import json,os,sys
for k in sys.argv[1:]:
    f=f'/tmp/coach/q/st/api/{k}.json'
    if os.path.exists(f):
        p=json.load(open(f))['plans'][-1]; print(k,p.get('state') or p.get('status'),[q.get('text') for q in p.get('questions') or []])
        for l in p['proposal']['lines']: print('    ',l['name'],'|',l['description'],'|',l['estimate'],'|',[(q['quantity'],q.get('unit'),q['part_name'],q.get('selected',True)) for q in l.get('parts') or []])

# dump_items.py — print the pinned preconditions/steps/expected of run items (plain text, trimmed) for scripting. usage: python3 dump_items.py id id ...
import json,subprocess,sys,re,html
tok=open('/tmp/tms/token').read().strip()
def get(u):
    r=subprocess.run(['curl','-s','-H','Authorization: Bearer '+tok,'-H','Accept: application/json','https://tms.shopview.com/api/v1'+u],capture_output=True,text=True); return json.loads(r.stdout)
def txt(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' | ',h or ''))).replace('|  |','|').strip()
for i in sys.argv[1:]:
    j=get('/run-items/'+i); d=j.get('data',j); c=d.get('case_version') or d.get('content') or d
    print('=====',i,d.get('title'))
    for k in ('preconditions','steps','expected'):
        v=c.get(k) if isinstance(c,dict) else None
        if v is None: v=d.get(k)
        if isinstance(v,list): v=' || '.join(txt(s.get('content',''))+' => '+txt(s.get('expected','')) for s in v)
        else: v=txt(v)
        v=v.split('Source')[0] if k=='expected' else v
        print(' ',k.upper()+':',v[:900])

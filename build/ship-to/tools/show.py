# show.py <id> … — a test's own text with the newest result line by line, notes and picture folder
import json,glob,os,sys
C={}
for f in glob.glob('/home/user/Manual-test-Cases/build/ship-to/e2e/cases/*.json'):
    for c in json.load(open(f)): C[c['id']]=c
for i in sys.argv[1:]:
    c=C[i]; R=sorted([f for f in glob.glob('/tmp/claude-0/out/st-s*/*/result.json') if json.load(open(f))['id']==i],key=os.path.getmtime)
    j=json.load(open(R[-1])) if R else {'lines':[],'notes':[]}
    print('=====',i,c['title'],'\nDIR',os.path.dirname(R[-1]) if R else None,'jobs',{k:v['number'] for k,v in j.get('jobs',{}).items()})
    for k,p in enumerate(c['pre'],1): print(f'  P{k}',p[:330])
    L={(l['step'],l['k']):l for l in j['lines']}
    for n,s in enumerate(c['steps'],1):
        print(f'  S{n}',s[:330])
        for k,e in enumerate(c['exp'].get(str(n),[]),1):
            l=L.get((n,k),{}); print('     ',l.get('st','-'),'|',e[:260],('| ERR '+l['err'].replace('\n',' ')[:420]) if l.get('err') else '')
    print('  STOP',str(j.get('stopped'))[:500]); print('  NOTES',[n[:200] for n in j['notes']][:8])

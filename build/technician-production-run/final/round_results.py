"""res.py <round> — newest result per test of a round: counts, stopped, lines not ok"""
import glob,json,os,sys
R=f'/tmp/claude-0/tp/final/{sys.argv[1]}'; b={}
for f in glob.glob(R+'/out/*/*/result.json'):
    try: j=json.load(open(f))
    except Exception: continue
    t=os.path.getmtime(f)
    if j['id'] not in b or t>b[j['id']][0]: b[j['id']]=(t,j,f)
ok=[i for i,(t,j,f) in b.items() if not j.get('stopped') and j['lines'] and all(l['st']=='ok' for l in j['lines'])]
print('results',len(b),'all right',len(ok))
for i,(t,j,f) in sorted(b.items()):
    if i in ok: continue
    print(i,j['title'][:70],'| STOPPED '+str(j.get('stopped'))[:260] if j.get('stopped') else '|',f.split('/out/')[1].split('/')[0])
    for l in j['lines']:
        if l['st']!='ok': print('    ',l['step'],l['st'],l['exp'][:140],'| SEEN',str(l.get('seen'))[:220])

# bad.py — newest result of every test of the given sections that is not fully verified (step, line, error). Usage: bad.py 07 05
import json,glob,os,sys
for s in sys.argv[1:]:
    b={}
    for f in glob.glob(f'/tmp/claude-0/out/st-s{s}*/*/result.json'):
        j=json.load(open(f)); m=os.path.getmtime(f)
        if j['id'] not in b or m>b[j['id']][0]: b[j['id']]=(m,f,j)
    cs=json.load(open(f'/home/user/Manual-test-Cases/build/ship-to/e2e/cases/{s}.json')); ok=0; no=[]
    for c in cs:
        r=b.get(c['id']); n=sum(len(v) for v in c['exp'].values())
        if not r: no.append(c['id']); continue
        j=r[2]; bad=[l for l in j['lines'] if l['st']!='ok']
        if not bad and not j.get('stopped') and len(j['lines'])==n: ok+=1; continue
        import time; print('##',s,c['id'],c['title'][:70],'|',time.strftime('%H:%M',time.gmtime(r[0])),'|',str(j.get('stopped') or '')[:260].replace('\n',' '), '| run cut' if len(j['lines'])<n and not j.get('stopped') else '')
        for l in bad: print('    ',f"{l['step']}.{l['k']}",l['st'],l['was'][:170],'| GOT',str(l.get('got'))[:120],'| ERR',str(l.get('err'))[:220].replace('\n',' '))
    print('==',s,'ok',ok,'of',len(cs),'no result:',' '.join(no))

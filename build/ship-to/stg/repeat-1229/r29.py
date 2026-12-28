# r28.py — Ship To: compares the repeat run of the second full run (28-29 Dec) with the results of 26 Dec (lists of stg/run-lists.json). Usage: python3 r28.py main|solo|design|qb
import glob,json,os,sys,collections
t0=int(open('/tmp/claude-0/shipto/r29.start').read());R='/home/user/Manual-test-Cases/build/ship-to/'
L=json.load(open(R+'stg/run-lists.json'));best={};old={}
for f in glob.glob('/tmp/claude-0/out/st-g*/*/result.json'):
    if '/st-g91' in f or '/st-g92' in f: continue
    m=os.path.getmtime(f);j=json.load(open(f));d=best if m>t0 else old
    if j['id'] not in d or m>d[j['id']][0]: d[j['id']]=(m,j,f)
J={}
for p in ('run70/judged.json','judged.json'):
    if os.path.exists(R+p): J.update(json.load(open(R+p)))
W=sum((L[k] for k in sys.argv[1:]),[]) if len(sys.argv)>1 else L['main'];miss=[i for i in W if i not in best];st=collections.Counter();bad=[]
for i in W:
    if i not in best: continue
    j=best[i][1]
    if j.get('stopped'): bad.append((i,'STOPPED '+j['stopped'][:150]));st['stopped']+=1;continue
    B=[l for l in j['lines'] if l['st']!='ok']
    if not B: st['clean']+=1;continue
    o={(l['step'],l.get('k'),l['exp'][:40]):l['st'] for l in (old[i][1]['lines'] if i in old else [])}
    N=[l for l in B if o.get((l['step'],l.get('k'),l['exp'][:40])) in(None,'ok')]
    if N: st['new difference']+=1;bad.append((i,' ; '.join(f"{l['step']}.{l.get('k')} {l['st']} {l['exp'][:90]} → {str(l.get('seen'))[:140]}" for l in N[:3])))
    else: st['same as 26 Dec (judged then)']+=1
print(len(W),'wanted, no result',len(miss),miss[:12],dict(st),'builds',collections.Counter(best[i][1].get('build') for i in W if i in best))
for b in bad: print(*b)

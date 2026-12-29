"""For every live test: last content version, whose write it was (our logs), and the last result."""
import json,glob,collections,datetime as dt
S='/tmp/claude-0/s/009377708766/scratchpad/'; D={int(k):v for k,v in json.load(open(S+'verif.json')).items()}
p=lambda s:dt.datetime.fromisoformat(s.replace('Z','+00:00')) if '+' in s or 'Z' in s else dt.datetime.fromisoformat(s+'+00:00')
W=collections.defaultdict(list)
for f in glob.glob('../tms-*/ops*.jsonl'):
    for l in open(f):
        d=json.loads(l)
        if d['op']=='update_case' and d['http']<300: W[int(d['target'])].append(p(d['at']))
out={}
for i,v in D.items():
    V=sorted(v['versions'],key=lambda x:x['version_no']); R=sorted(v['results'],key=lambda r:r['created_at'])
    mine=[x for x in V if any(abs((p(x['created_at'])-w).total_seconds())<90 for w in W[i])]
    m=mine[-1] if mine else V[0]; o2=[x for x in V if x not in mine and x is not V[0]]; r=R[-1] if R else None
    out[i]=dict(title=v['case']['title'],section=v['case']['section_id'],last_version=V[-1]['version_no'],last_at=V[-1]['created_at'],my_version=m['version_no'],my_at=m['created_at'],matched=bool(mine) or len(V)==1,others=[(x['version_no'],x['created_at']) for x in o2],res=r and dict(status=r['status'],at=r['created_at'],ver=r['case_version_no'],build=r['version'],run=r['run_id']))
json.dump(out,open('verif.json','w'),indent=0,ensure_ascii=False)
if __name__=='__main__':
    c=collections.Counter()
    for i,o in out.items():
        r=o['res']; k=('none',) if not r else (r['status'],'after my change' if p(r['at'])>p(o['my_at']) else 'BEFORE my change','ver>=mine' if (r['ver'] or 0)>=o['my_version'] else 'ver<mine','later other edit' if o['last_version']>o['my_version'] else '')
        c[k]+=1
    print(len(out),'unmatched',sum(not o['matched'] for o in out.values()))
    for k,n in c.most_common(): print(n,k)

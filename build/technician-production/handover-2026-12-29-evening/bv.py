"""Build verified = the build verification session put its check line on the text after our last change. Compare the newest text with the newest text that carried a check line."""
import json,re,html,sys,collections
from diff import parts,delta
S='/tmp/claude-0/s/009377708766/scratchpad/'; A={int(k):v for k,v in json.load(open(S+'verif.json')).items()}
PARK={10000267:'on hold',10000232:'staging',10000266:'two days',10000264:'at the end',10000263:'retired'}
stamp=lambda e:re.search(r'Last checked against build (\S+)[^.]*? on (\d+/\d+/\d+)',html.unescape(re.sub('<[^>]+>','',e or '')))
mark=lambda e:(re.findall(r'AUTOMATION: [^<]*',html.unescape(e or '')) or ['none'])[-1].strip()
W=set()
import glob
for f in glob.glob('../tms-*/ops*.jsonl'):
    for l in open(f):
        d=json.loads(l)
        if d['op']=='update_case' and d['http']<300: W.add((int(d['target']),d['at'][:16]))
rows=[]
for i,v in A.items():
    c=v['case']; V=sorted(v['versions'],key=lambda x:x['version_no']); s=stamp(c['expected']); last=V[-1]
    mine=len(V)==1 or (i,last['created_at'][:16]) in W
    rows.append(dict(id=i,title=c['title'],where=PARK.get(c['section_id'],'normal'),stamp=s and s[1],date=s and s[2],mark=mark(c['expected']),last=last['created_at'],last_by='us' if mine else 'other session',versions=len(V),results=[(r['status'],r['created_at'][:16]) for r in v['results']]))
json.dump(rows,open('bv.json','w'),indent=0,ensure_ascii=False)
c=collections.Counter((r['where'],r['last_by'],r['stamp'],r['mark'][:40]) for r in rows)
for k,n in sorted(c.items(),key=str): print(n,k)
print(max(r['last'] for r in rows))
for r in rows:
    if r['where'] in('normal','two days','at the end') and (not r['stamp'] or r['last_by']=='us' or r['date']!='12/29/2026'): print(r['id'],r['where'],r['stamp'],r['date'],r['last'][:16],r['last_by'],r['title'])

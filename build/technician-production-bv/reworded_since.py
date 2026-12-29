#!/usr/bin/env python3
"""Tests of run 90 reworded after our check: which sentences went and came, grouped. Reads only. args: <checked.json> <out.json>"""
import sys,json,re,html,collections; sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS
from concurrent.futures import ThreadPoolExecutor
D=[d for d in json.load(open(sys.argv[1])) if d['group']=='REWORDED']; un=lambda r:r.get('data',r) if isinstance(r,dict) else r
def S(c):
    o={}
    for k in ('title','preconditions','steps','expected'):
        x=re.sub(r'<p>(Last checked|AUTOMATION)[^<]*</p>','',c.get(k) or ''); x=html.unescape(re.sub(r'</?(li|p|ol|ul)[^>]*>','\n',x)); x=re.sub(r'<[^>]+>','',x); o[k]=[re.sub(r'\s+',' ',l).strip() for l in x.split('\n') if l.strip()]
    return o
def one(d):
    t=TMS(); full=lambda n: un(t.ok('GET','/cases/%d/versions/%d'%(d['id'],n))); a,b=d['line since version'],d['version']
    A,B=S(full(a)),S(full(b)); return d['id'],d['title'],{k:([x for x in A[k] if x not in B[k]],[x for x in B[k] if x not in A[k]]) for k in A if A[k]!=B[k]}
R=list(ThreadPoolExecutor(6).map(one,D)); json.dump(R,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
f=collections.Counter(tuple(sorted(r[2])) for r in R); print('fields',f.most_common())
N=lambda s:re.sub(r'TP-S?\d+-\w+','TP',re.sub(r'\d+','#',s)); g=collections.Counter(); ex={}
for i,_,x in R:
    for k,(o,n) in x.items():
        for s in n: g[(k,'+',N(s)[:150])]+=1; ex.setdefault((k,'+',N(s)[:150]),i)
for k,v in g.most_common(45): print(v,ex[k],k)

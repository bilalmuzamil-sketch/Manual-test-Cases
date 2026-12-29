#!/usr/bin/env python3
"""READY tests of run 90 whose present text carries no check line: is there an older version with our line, and what changed since? Reads only. args: <ids comma> <out.json>"""
import sys,json,re,html; sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS
from concurrent.futures import ThreadPoolExecutor
un=lambda r:r.get('data',r) if isinstance(r,dict) else r
def S(c):
    o={}
    for k in ('title','preconditions','steps','expected'):
        x=html.unescape(re.sub(r'</?(li|p|ol|ul)[^>]*>','\n',re.sub(r'<p>(Last checked|AUTOMATION)[^<]*</p>','',c.get(k) or ''))); o[k]=[y for y in (re.sub(r'\s+',' ',l).strip() for l in re.sub(r'<[^>]+>','',x).split('\n')) if y and not re.match(r'(Step \d+:|Make sure Technician Production was last left.*|Last checked against.*|AUTOMATION.*|Not yet checked.*)$',y)]
    return o
def one(i):
    t=TMS(); c=t.case(i); n=c['version_no']; B=S(c)
    for v in range(n-1,0,-1):
        o=un(t.ok('GET','/cases/%d/versions/%d'%(i,v))); m=re.search(r'Last checked against build ([^<]*)',html.unescape(o.get('expected') or ''))
        if m: A=S(o); return i,c['title'],m.group(1),{k:([x for x in A[k] if x not in B[k]],[x for x in B[k] if x not in A[k]]) for k in A if A[k]!=B[k]},n,v
    return i,c['title'],None,{},n,None
R=list(ThreadPoolExecutor(6).map(one,[int(x) for x in sys.argv[1].split(',')])); json.dump(R,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
for r in R:
    print('##',r[0],r[1][:90],'|',r[2] or 'never had a line','| v',r[5],'to',r[4]); 
    for k,(o,n) in r[3].items():
        if o or n: print('   ',k,'-',' / '.join(x[:150] for x in o)[:260],'| +',' / '.join(x[:180] for x in n)[:360])

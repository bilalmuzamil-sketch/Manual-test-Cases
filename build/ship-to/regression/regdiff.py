#!/usr/bin/env python3
"""regdiff.py — compare what Production and Staging showed for the same regression steps (reg.ts files). Usage: regdiff.py [key prefix] [-q]. Lines with Ship To on Staging are listed apart."""
import sys,os,difflib,re
D='/tmp/claude-0/shipto/reg/'; pre=next((a for a in sys.argv[1:] if not a.startswith('-')),''); q='-q' in sys.argv
SHOP=[r'Truck Hill 1',r'Dubai Uae',r'Ajman, Abu Dhabi,?',r'\b97154545444\b',r'^0000$',r'\b0000\b',r'5454545454544544',r'Staging Heavy Duty - 9919',r'10842 West Charleston Boulevard',r'Suite 450-B',r'Las Vegas, Alberta,? ?(?:89135)?',r'^89135$',r'\(403\) 523 - 0488',r'REMIT PAYMENT TO|Remit Payment To',r'Staging Lethbridge - 4310',r'4310 9 Avenue North',r'Lethbridge, Alberta,? T1H 6N4',r'\(403\) 327 - 3405',r'GST# 812694966 RT0001',r'^(?:Any warranties on the parts|By authorizing repairs or services).*$']
def norm(L):
    o=[]
    for l in L:
        if len(l)>400: l=re.sub(r' (?=(?:Labor|Parts|Subtotal|Total|Tax|Bill To|BILL TO|Ship To|SHIP TO|ASSET|Unit|WORK|Work|Invoice|Estimate|Balance|Adjustments|REG|Terms|Payment|Amount|Credit|01|02)\b)','\n',l)
        for x in l.split('\n'):
            for r in SHOP: x=re.sub(r,'',x)
            x=re.sub(r'\s+',' ',x).strip(' ,|')
            if x: o.append(x)
    return o
def rd(s,k):
    p=f'{D}{s}/{k}.txt'; return norm(open(p).read().splitlines()) if os.path.exists(p) else None
ks=sorted({f[:-4] for s in ('prod','staging') if os.path.isdir(D+s) for f in os.listdir(D+s) if f.endswith('.txt') and f.startswith(pre)})
for k in ks:
    a,b=rd('prod',k),rd('staging',k)
    if a is None or b is None: print(f'## {k}: only on {"Staging" if a is None else "Production"}'); continue
    d=[l for l in difflib.unified_diff(a,b,lineterm='',n=0) if not re.match(r'^(---|\+\+\+|@@)',l)]
    print(f'## {k}: '+('SAME' if not d else f'{len(d)} different lines'))
    if not q:
        for l in d: print('   ',l[:260].replace('\n',' '))

import re,sys
t=''.join(open(f'/tmp/coach/rr/{f}').read() for f in sys.argv[2:]); rx=sys.argv[1]
for c in sorted(t.split('## ')[1:]):
    if not re.match(rx,c): continue
    L=c.split('\n'); print('##',L[0])
    for x in L[1:]:
        if x.startswith('>'): print('  ',x[:130])
        elif 'SC:' in x: print('    SC',x[8:260])
        elif 'ADD' in x: print(x)
        elif re.match(r'\s+Q |\s+ASK',x): print('    ',x.strip()[:200])
        elif re.match(r'\s+\S+\. \[',x):
            p=[y.strip() for y in x.split(' | ')]; print('    ',p[0],'|',p[1],'|',p[2],'|',p[3][:210])

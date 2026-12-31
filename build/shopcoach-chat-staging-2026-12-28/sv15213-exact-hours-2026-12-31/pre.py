import sys,json
sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
setup(); open('/tmp/coach/q/.in','w').write('1'); C=json.load(open('c.json'))
from collections import defaultdict
g=defaultdict(list)
for k in C: g[C[k]['veh']['year']].append(k)
for y,ks in g.items(): mk(ks,{'make':'Freightliner','model':'Cascadia','year':y})
print({k:W[k]['n'] for k in C})

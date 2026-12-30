# r.py out keys... : repeat a chat on a new order, 4 at a time, waiting up to 4 minutes per answer
import re,sys; OUT,KS=sys.argv[1],sys.argv[2:]; TKS=open('/tmp/coach/rr/a.py').read().split('import sys; part')[0]; exec(TKS); sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:").replace('time.time()-T<150','time.time()-T<240'))
EX={'15320':["Truck won't start. Diagnose it, and replace the starter if it is bad.",'Remove the diagnosis.','Go ahead with the starter.']}
J=[]
for x in KS:
    t,n=x.split('*') if '*' in x else (x,'1'); m=EX.get(t) or [z for z in TK if z[0]==t][0]; msg=m if t in EX else m[2]; y='2019' if t in EX or len(m)<4 else m[3]
    for i in range(int(n)):
        k=f'rs_{t}_{i}'
        while k in W: k+='x'
        mk([k],{'make':'Freightliner','model':'Cascadia','year':y}); J.append([k]+msg)
from concurrent.futures import as_completed
with TP(4) as x:
    for f in as_completed([x.submit(run,j) for j in J]): open('/tmp/coach/rr/'+OUT,'a').write(f.result()+'\n')
open('/tmp/coach/rr/'+OUT,'a').write('DONE\n')

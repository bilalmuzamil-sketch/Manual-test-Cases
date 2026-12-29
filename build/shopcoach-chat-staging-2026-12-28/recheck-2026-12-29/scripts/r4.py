import sys; E=sys.argv[1]; ks=sys.argv[2].split(','); sys.argv=['x',E]; exec(open('/tmp/coach/q/qs.py').read().split("if __name__")[0])
M=['Truck pulls to the left when braking, maybe a stuck caliper. Diagnose it or replace the caliper','Truck wanders and the steering is loose, maybe the steering gear box. Diagnose it or replace the gear box','AC blows warm, maybe the compressor. Diagnose it or replace the compressor']
S1={k:[M[i%3]] for i,k in enumerate(ks)}; mk(ks)
def go(k): o=run([k]+S1[k]); return k,o[-160:].replace('\n',' ')
with TP(6) as x: [print(r) for r in x.map(go,ks)]

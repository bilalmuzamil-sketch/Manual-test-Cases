import sys; E=sys.argv[1]; ks=sys.argv[2].split(','); sys.argv=['x',E]; exec(open('/tmp/coach/q/qs.py').read().split("if __name__")[0])
M=[['Replace the horn','Also replace the horn relay on that line'],['Replace the starter','Also replace the starter relay on that line'],['Replace the turbocharger','Also replace the air intake boot on that line']]
S1={k:M[i%3] for i,k in enumerate(ks)}; mk(ks)
def go(k): o=run([k]+S1[k]); return k,o[-160:].replace('\n',' ')
with TP(6) as x: [print(r) for r in x.map(go,ks)]

import sys; E=sys.argv[1]; sys.argv=['x',E]; exec(open('/tmp/coach/q/qs.py').read().split("if __name__")[0])
S1={'h1':['Replace the radiator'],'h2':['Replace the front shocks'],'h3':['Replace the turbocharger'],'h4':['Replace the front brakes'],'h5':['Replace the fuel filter'],'h6':['Replace the starter'],'h7':['Replace the engine air filter'],
'd1':['Coolant is disappearing and there is white smoke, maybe the EGR cooler. Diagnose it or replace the EGR cooler'],'d2':['Coolant is disappearing and there is white smoke, maybe the EGR cooler. Diagnose it or replace the EGR cooler'],'d3':['Battery drains overnight, maybe the alternator. Diagnose it or replace the alternator'],'d4':['Battery drains overnight, maybe the alternator. Diagnose it or replace the alternator'],'d5':['Truck pulls to the left when braking, maybe a stuck caliper. Diagnose it or replace the caliper'],'d6':['Truck pulls to the left when braking, maybe a stuck caliper. Diagnose it or replace the caliper']}
mk(list(S1))
def go(k): open(D+k+'.txt','w').write(run([k]+S1[k])); return k
with TP(7) as x: print(list(x.map(go,S1)))

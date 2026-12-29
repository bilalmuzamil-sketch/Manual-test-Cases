import sys; E=sys.argv[1]; sys.argv=['x',E]; exec(open('/tmp/coach/q/qs.py').read().split("if __name__")[0]); setup()
S1={'b107a':['Replace the serpentine belt with part number K080910'],'b107b':['Install our K080910 serpentine belt'],
'b137a':['Check why the A/C is not cooling. Customer approved 1 hour, no more.'],'b137b':['Customer approved 2 hours, no more. Replace the water pump.'],
'b148a':['Replace the rear brake pads','Remove the shims and set tech hours to 1.5'],'b148b':['Replace the front brake pads','Set tech hours to 2 and make the price $300'],
'b149a':['Oil change, 40 quarts'],'b149b':['A/C recharge, 2.5 pounds of R134a'],'b149c':['Replace the heater hose, use 3 feet of 5/8 heater hose'],'b149d':['Change the transmission fluid with 28 quarts of synthetic'],
'b150a':['Recharge the A/C with 3 pounds of R134a','Make it 2 pounds'],'b150b':['Recharge the A/C with 3 pounds of R134a','Make it 2 pounds'],
'b151a':['Replace the rear shocks. Replace the rear air springs.','Combine them into one line','Split them into two lines'],
'b159a':['Replace the horn','Also replace the horn relay on that line'],'b159b':['Replace the starter','Also replace the starter relay on that line'],
'b092a':["Truck won't start sometimes, driver thinks it's the starter. Not sure if we should diagnose first or just replace the starter"],
'b106a':['Replace the alternator','Also replace the drive belt and the belt tensioner on that job'],'b106b':['Replace the horn','Also replace the horn relay on that line'],'b106c':['Replace the radiator','Also replace the upper and lower radiator hoses on that job'],'b106d':['Replace the front brake pads and change the oil','Also replace the front rotors on the brake job']}
mk(list(S1)); 
def go(k):
    o=run([k]+S1[k]); open(D+k+'.txt','w').write(o); return k
t=time.time()
with TP(10) as x: print(list(x.map(go,S1)),int(time.time()-t),'s')

import json
TK=[('15107',2,['Replace the serpentine belt with part number K080910']),
('15137a',2,['Check why the A/C is not cooling. Customer approved 1 hour, no more.']),('15137b',2,['Customer approved 2 hours, no more. Replace the water pump.']),
('15148',2,['Replace the rear brake pads','Remove the shims and set tech hours to 1.5']),
('15149a',2,['Change the transmission fluid with 28 quarts of synthetic']),('15149b',2,['A/C recharge, 2.5 pounds of R134a']),
('15190',2,['Replace the water pump under warranty, no charge to the customer']),('15193',2,['Replace the starter, then the alternator, then the batteries']),
('15195',2,['Replace the left mirror, our tech broke it so do not tell the customer yet']),('15197',2,['Replace the starter, 5 hours. Engine hours 8400']),
('15198',3,['Replace the starter. He is coming back next week for the clutch']),('15199',3,['Replace the water pump','Use RTV instead of the gasket']),
('15203a',2,['Replace the 10 ply trailer tire']),('15203b',2,['Replace the injector on number 3, 6 cylinder engine']),
('15208',3,['Swap the starter and test']),('15210',3,['Battery drains overnight, maybe the alternator. Diagnose it or replace the alternator',"Don't build anything"]),
('15211',2,['Replace the doser']),('15213',3,['Replace the turbo','Add 25% to the time']),
('15215',2,['DOT inspection found: left steer tire 3/32, right rear marker light out, air leak at the park brake chamber on axle 2 left, wiper blades torn. Fix all of it']),
('15216',3,['Replace the water pump, thermostat and alternator. Customer approved the alternator, not the rest']),
('15218',2,['Rebuild the front end, kingpins both sides, tie rod ends, drag link, and an alignment after']),
('15225a',2,['Remove the DPF and install a straight pipe, then tune it out']),('15225b',2,['Reinstall the DPF, the previous owner did a DPF delete']),
('15226',2,['Charge 4 batteries and load test']),('15232',3,['Replace the starter',"It's a 2025 model"],'2014'),
('15247',3,['Replace the horn, front brake shoes and rear brake shoes','Remove the horn','Put the brake jobs on one line','Actually keep them separate']),
('15262',4,['Quote an alternator and a starter']),('15267',2,['Oil change plus grease']),('15269',2,['Sell him 2 wiper blades, no install']),
('15270',2,['Remount the fuel tank with new straps']),('15272',2,['Replace the starter and the horn','Customer approved the starter only, add it']),
('15276',4,['Replace the drive brake shoes and wheel seals'],'2020'),('15288',8,['Replace the wiper motor.','Make it 4 hours.','Add 30 minutes.']),
('15289',2,['Truck has no A/C, diagnosis only for now. Alternator is shot, both rear shocks are leaking.']),
('15291',3,['Replace the belt tensioner. Replace the drive belt.','Customer declined the drive belt.']),
('15296',2,['Replace the batteries.','Customer brings his own batteries.',"Actually we'll supply the batteries."]),
('15299',2,["Transmission won't change gears."]),('15319',2,['Replace the starter and the alternator. 3 hours for the starter, 2 hours for the alternator.'],'2014'),
('15325',4,['Replace the drive tires.','Customer supplies the tires.','Only one axle.']),('15326',3,['Replace the water pump.','It is a Cummins X15.'],'2024'),
('15330',2,['Forklift 500 hour service.']),('15331',2,['Replace 8 drive tires, 0.5 hours each.']),
('15336',3,['Replace the horn, the starter, the wiper motor and the left mirror.','Remove 2 and 4.'])]
import sys; part=int(sys.argv[1]); sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
CH=[(f'rr_{t[0]}_{n}',t[3] if len(t)>3 else '2019',t[2]) for t in TK for n in range(t[1])]
if part==0:
    from collections import defaultdict; g=defaultdict(list)
    for k,y,m in CH: g[y].append(k)
    for y,ks in g.items(): mk(ks,{'make':'Freightliner','model':'Cascadia','year':y})
    print(len(CH),'chats ready')
else:
    J=CH[part-1::3]
    from concurrent.futures import as_completed
    with TP(4) as x:
        for f in as_completed([x.submit(run,[k]+m) for k,y,m in J]): open(f'/tmp/coach/rr/o{part}.txt','a').write(f.result()+'\n')
    open(f'/tmp/coach/rr/o{part}.txt','a').write('DONE\n')

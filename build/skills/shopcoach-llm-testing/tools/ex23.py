import sys; sys.path.insert(0,'/tmp/coach/n'); from draw import *
R={'pad':None}
def stack(L,out):
    w=max(i.width for i in L); z=Image.new('RGB',(w,sum(i.height for i in L)+24*(len(L)-1)),'white'); y=0
    for i in L: z.paste(i,(0,y)); y+=i.height+24
    z.save(out); print(out,z.size)
C=[('gp_e','Truck S2-82708','The engine is "DD15". The label says "dD15".',(985,770,2540,938)),('dn_r','Truck S2-82030','The engine make is "PACCAR". The label says "pACCAR".',(925,690,2540,862)),('z1_211a','Truck S2-77624','The fluid is "DEF". The label says "dEF".',(985,792,2540,962))]
o=[shot('c23_'+k,c,t.replace('Truck','Work order'),'Staging, 29 December 2026',[],[('chip',1,{'ink':'outline'})],['1. '+x],f'g_{k}.png',f'rv_g_{k}',RED) for k,t,x,c in C]; stack(o,'guess-label.png')
o=[shot('c23_gp_e',(985,430,2540,960),'With "not the belt" in the message','Work order S2-82708, truck from 2014, Staging, 29 December 2026',[('msg',1)],[('est',2)],['1. The message says 5 hours.','2. Estimated is 6.25 h: 25% was added for the older truck.'],'h_a.png','rv_h_a',RED),
 shot('c23_gp_g',(985,495,2540,1010),'Without such a word','Work order S2-82710, also a truck from 2014',[('msg',1)],[('est',2)],['1. The message says 3 hours.','2. Estimated is 3.0 h, as typed.'],'h_b.png','rv_h_b',GREEN)]; stack(o,'typed-hours-2.png')

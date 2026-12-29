from draw import *
from PIL import Image
def stack(x,y,o):
    a,b=Image.open(x).convert('RGB'),Image.open(y).convert('RGB'); c=Image.new('RGB',(max(a.width,b.width),a.height+b.height+40),'white'); c.paste(a,(0,0)); c.paste(b,(0,a.height+40)); c.save(o); print(o,c.size)
shot('agb',(868,220,2560,860),'The alternator is not replaced, only checked (S2-77885)','The check is already done. The advisor asks for a new alternator.',[('m',1)],[('a',2,{'badge_side':'right'}),('h',3,{'badge_side':'left','ink':False}),('q',4,{'badge_side':'right'})],['1: the message.','2 and 3: the plan is another check, 0.75 h.','4: no alternator.'],'k1.png','rv/k1')
shot('aga',(868,320,2560,960),'The same with batteries (S2-77884)','4 new batteries asked for, none planned.',[('m',1)],[('a',2,{'badge_side':'right'}),('h',3,{'badge_side':'left','ink':False}),('q',4,{'badge_side':'right'})],['The plan is "Test 4 batteries", 0.75 h, with no batteries.'],'k2.png','rv/k2')
stack('k1.png','k2.png','needs.png'); stack('rv/k1_all.png','rv/k2_all.png','rv/k_all.png')
shot('afa',(868,270,2560,1140),'Natural-gas engine: the spark plugs are left off the job (S2-77861)','Truck: 2018 Freightliner Cascadia, engine "Cummins Westport ISX12 G". This engine runs on natural gas and has spark plugs.',[('m',1)],[('q',2,{'badge_side':'right'}),('o',3,{'badge_side':'right'})],['1: the message.','2: no parts on the job.','3: the reason: "the asset is diesel". It is not.'],'gas.png','rv/g1')

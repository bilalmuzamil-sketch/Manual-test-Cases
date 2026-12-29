from draw import *
from PIL import Image
def stack(x,y,o):
    a,b=Image.open(x).convert('RGB'),Image.open(y).convert('RGB'); c=Image.new('RGB',(max(a.width,b.width),a.height+b.height+40),'white'); c.paste(a,(0,0)); c.paste(b,(0,a.height+40)); c.save(o); print(o,c.size)
shot('z7g',(868,240,2560,1420),'An office note becomes a job (S2-77705)','The advisor only asked to replace the horn and fix a phone number.',[('m',1)],[('a',2,{'badge_side':'right'}),('h',3,{'badge_side':'left','ink':False})],['1: what the advisor typed.','2: the phone number is now a job, ticked.','3: with 0.25 h of labor to bill.'],'o1.png','rv/o1')
shot('z9f',(960,2080,2480,2400),'What the customer reads (estimate for S2-77724)','Finance tab, after Add. The message was "Replace the starter. Fix the email address on the account".',[],[('e',4,{'badge_side':'right'})],['4: the customer is billed for fixing an email address.'],'o2.png','rv/o2')
stack('o1.png','o2.png','office.png'); stack('rv/o1_all.png','rv/o2_all.png','rv/o_all.png')
shot('z7c',(868,520,2560,1500),'"Age add-on removed", but the hours stay the same (S2-77700)','2014 truck, 2.5 h. The advisor corrects the year to 2025.',[('m',1)],[('r',2,{'badge_side':'bottom'}),('h',3,{'badge_side':'left','ink':False})],['1: the correction.','2: ShopCoach says the older-truck time was removed.','3: still 2.5 h. Without the older-truck time it is 2.0 h.'],'year.png','rv/y1')

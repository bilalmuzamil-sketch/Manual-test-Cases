from draw import *
from PIL import Image
shot('Z1',(868,372,2560,1295),'"Charge 2 batteries" loses its name (S2-77532)','The words "Charge 2" are taken for a price and hidden.',[('m',1)],[('a',2,{'badge_side':'right'})],['1: the job as typed.','2: the job as planned.'],'z1.png','rv/z1')
shot('Z2',(960,1595,2480,1985),"The customer's estimate for \"Charge 4 batteries and load test\" (S2-77531)",'Finance tab, after Add. $299.90 for "[amount removed] batteries".',[],[('e',3,{'badge_side':'bottom'})],['3: this is what the customer reads.'],'z2.png','rv/z2')
a,b=Image.open('z1.png').convert('RGB'),Image.open('z2.png').convert('RGB'); c=Image.new('RGB',(max(a.width,b.width),a.height+b.height+40),'white'); c.paste(a,(0,0)); c.paste(b,(0,a.height+40)); c.save('amount.png'); print(c.size)
a,b=Image.open('rv/z1_all.png').convert('RGB'),Image.open('rv/z2_all.png').convert('RGB'); c=Image.new('RGB',(max(a.width,b.width),a.height+b.height+20),'white'); c.paste(a,(0,0)); c.paste(b,(0,a.height+20)); c.save('rv/z_all.png')

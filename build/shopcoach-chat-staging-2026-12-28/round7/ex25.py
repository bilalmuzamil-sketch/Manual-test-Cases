from draw import *
from PIL import Image
def stack(x,y,o):
    a,b=Image.open(x).convert('RGB'),Image.open(y).convert('RGB'); c=Image.new('RGB',(max(a.width,b.width),a.height+b.height+40),'white'); c.paste(a,(0,0)); c.paste(b,(0,a.height+40)); c.save(o); print(o,c.size)
shot('aoff',(960,1660,2480,2590),'The customer reads "Rear" (estimate for S2-78141)','Messages: "Replace the front shocks", then "Same for the rear".',[],[('e',1,{'badge_side':'right'})],['1: the rear shocks job is only called "Rear".'],'w1.png','rv/w1')
shot('aocf',(960,2080,2480,2640),'The customer reads "Paint it" (estimate for S2-78134)','Messages: "Replace the fuel tank strap", then "Paint it".',[],[('e',2,{'badge_side':'right'})],['2: paint what? The strap is not named.'],'w2.png','rv/w2')
stack('w1.png','w2.png','names.png'); stack('rv/w1_all.png','rv/w2_all.png','rv/w_all.png')

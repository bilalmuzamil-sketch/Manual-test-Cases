import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
P=60
def panel(src,js,crop,title,col):   # white margin both sides, so a box can close around text that reaches the screen edge
    im=Image.open(src).convert('RGB'); o=Image.new('RGB',(im.width+2*P,im.height),'white'); o.paste(im,(P,0)); f='ex/'+src; o.save(f)
    m=json.load(open(js)); x,b=m['text'],m['bub']; t=[max(x[0]-32,0)+P,b[1],min(max(x[2],b[2]),im.width)+P,b[3]]
    s=Shot(f,marks={'t':t}); s.box('t',color=col,ink=False); s.render(); s.review('ex/rev-'+src[:-4]); r=[crop[0]+(P if crop[0] else 0),crop[1],s.W if crop[2] is None else crop[2]+P,crop[3]]
    return title_band(frame(crop_snap(s,r)),title,size=26)
a=panel('st-390.png','st-390.json',(0,205,None,475),'BEFORE, phone width',RED)
b=panel('af-390.png','af-390.json',(0,205,None,525),'AFTER, phone width',GRN)
c=panel('st-1440.png','st-1440.json',(1240,292,None,568),'BEFORE, desktop',RED)
d=panel('af-1440.png','af-1440.json',(1240,206,None,482),'AFTER, desktop',GRN)
e=vstack([hstack([a,b]),c,d])
e=caption_band(e,[('Before: the link runs out of the message; on a phone part of it is off the screen.',False,RED),('After: the whole link is inside the message.',False,GRN),('Before: Staging, S2-73041, v26.52.4-8ce4030, 28 Dec 2026. After: QA site sv15156, S15156-19886, v26.52.4-6efa9de, 29 Dec 2026.',False,None)])
e.save('ex/long-link-before-after.png'); print(e.size)

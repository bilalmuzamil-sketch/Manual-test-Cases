# compose2.py — one landscape picture: the test site today (left, red box) beside the design (right, green box). Usage via import: pair(...)
from PIL import Image, ImageDraw, ImageFont
FB=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17); FR=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def pair(out, title, bimg, bcrop, bbox, bsay, dimg, dcrop, dbox, dsay, dlabel='The design (canvas page 1)', bl='The QA site today (9 Dec 2026)'):
    b=Image.open(bimg).convert('RGB').crop(bcrop); d=Image.open(dimg).convert('RGB').crop(dcrop)
    gap=max(40,500-b.width); W=max(b.width+d.width+20+gap, 1000); H=max(b.height,d.height)+150
    o=Image.new('RGB',(W,H),(255,255,255)); dr=ImageDraw.Draw(o)
    dr.rectangle((0,0,W,44),fill=(246,248,250)); dr.text((16,12),title,font=FB,fill=(20,24,32))
    x1,x2,y=20,b.width+20+gap,80
    dr.text((x1,54),bl,font=FB,fill=(200,35,45)); dr.text((x2,54),dlabel,font=FB,fill=(21,104,60))
    o.paste(b,(x1,y)); o.paste(d,(x2,y))
    for bx in ([bbox] if isinstance(bbox[0],int) else bbox): dr.rectangle((x1+bx[0],y+bx[1],x1+bx[2],y+bx[3]),outline=(200,35,45),width=3)
    for bx in ([dbox] if isinstance(dbox[0],int) else dbox): dr.rectangle((x2+bx[0],y+bx[1],x2+bx[2],y+bx[3]),outline=(21,104,60),width=3)
    yy=y+max(b.height,d.height)+12
    for i,l in enumerate(bsay.split('\n')): dr.text((x1,yy+i*20),l,font=FR,fill=(200,35,45))
    for i,l in enumerate(dsay.split('\n')): dr.text((x2,yy+i*20),l,font=FR,fill=(21,104,60))
    o.save(out); return o.size

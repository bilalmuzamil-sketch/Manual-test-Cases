import sys
from PIL import Image, ImageDraw, ImageFont
f,cap=sys.argv[1],sys.argv[2]
im=Image.open(f).convert('RGB')
try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',26)
except Exception: font=ImageFont.load_default()
d0=ImageDraw.Draw(im); words=cap.split(' '); lines=[]; cur=''
for w in words:
    t=(cur+' '+w).strip()
    if d0.textlength(t,font=font)>im.width-40: lines.append(cur); cur=w
    else: cur=t
lines.append(cur); h=36*len(lines)+20
c=Image.new('RGB',(im.width,im.height+h),(255,248,196)); c.paste(im,(0,h)); d=ImageDraw.Draw(c)
for i,l in enumerate(lines): d.text((20,10+36*i),l,fill=(30,30,30),font=font)
d.line([(0,h-1),(im.width,h-1)],fill=(181,155,0),width=2)
c.save(f)

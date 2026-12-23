# ticket_pic.py — landscape picture for a ticket: 2–3 crops side by side, each with a heading, red/green frame marks and a caption. Usage: /usr/bin/python3 ticket_pic.py spec.json
import json,sys
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; C={'bad':(200,35,45),'good':(21,120,60)}
s=json.load(open(sys.argv[1])); f1=ImageFont.truetype(F,28); f2=ImageFont.truetype(F,22); H=s.get('height',760); P=[]
def wrap(d,t,f,w):
    o=[];l=''
    for x in t.split():
        if d.textlength((l+' '+x).strip(),font=f)>w: o.append(l); l=x
        else: l=(l+' '+x).strip()
    return o+[l]
for p in s['parts']:
    m=Image.open(p['src']).convert('RGB'); x,y,w,h=p['crop']; m=m.crop((x,y,x+w,y+h)); k=H/h; m=m.resize((int(w*k),H)); d=ImageDraw.Draw(m)
    for a in p.get('marks',[]): X,Y,W_,H_=a[:4]; d.rectangle(((X-x)*k,(Y-y)*k,(X-x+W_)*k,(Y-y+H_)*k),outline=C[a[4]],width=5)
    P.append((m,p))
W=sum(m.width for m,_ in P)+30*(len(P)+1); d=ImageDraw.Draw(Image.new('RGB',(10,10)))
heads=[wrap(d,p['head'],f2,m.width) for m,p in P]; caps=[wrap(d,p['cap'],f2,m.width) for m,p in P]; hh=max(map(len,heads))*28; ch=max(map(len,caps))*28; T=wrap(d,s['title'],f1,W-60); th=len(T)*36+24
o=Image.new('RGB',(W,th+16+hh+10+H+16+ch+24),'white'); d=ImageDraw.Draw(o); d.rectangle((0,0,W,th),fill=(240,243,247)); [d.text((30,12+i*36),t,font=f1,fill=(20,24,32)) for i,t in enumerate(T)]
X=30
for (m,p),hd,cp in zip(P,heads,caps):
    c=C[p.get('kind','bad')]; [d.text((X,th+16+i*28),t,font=f2,fill=(20,24,32)) for i,t in enumerate(hd)]; y=th+16+hh+10; o.paste(m,(X,y)); d.rectangle((X-2,y-2,X+m.width+2,y+H+2),outline=(150,155,165),width=2); [d.text((X,y+H+16+i*28),t,font=f2,fill=c) for i,t in enumerate(cp)]; X+=m.width+30
o.save(s['out']); print(s['out'],o.size)

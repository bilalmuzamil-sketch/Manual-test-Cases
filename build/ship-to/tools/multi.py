# multi.py — one sheet of this run's step crops for several design tests, each with its design picture beside it. Usage: /usr/bin/python3 multi.py x,y,w,h(%) case:step[:design index] …
import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
r=[float(v) for v in sys.argv[1].split(',')]; W=620; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16); rows=[]
def lab(m,t): d=ImageDraw.Draw(m); d.rectangle((0,0,m.width,20),fill='black'); d.text((4,1),t,fill='yellow',font=F); return m
for a in sys.argv[2:]:
    p=a.split(':'); c,st=p[0],p[1]; D=sorted(glob.glob(f'/tmp/claude-0/shipto/design/{c}/*')); di=[int(i) for i in p[2].split('+')] if len(p)>2 and p[2] else []
    q=[float(v) for v in p[3].split(',')] if len(p)>3 else r
    d=os.path.dirname(max(glob.glob(f'/tmp/claude-0/out/st-s18*/run-{c}-*/result.json'),key=os.path.getmtime)); I=[]
    for s in st.split('+'):
        if not os.path.exists(f'{d}/step-{s}.png'): print('no picture',c,s); continue
        m=Image.open(f'{d}/step-{s}.png').convert('RGB'); w,h=m.size; m=m.crop((int(w*q[0]/100),int(h*q[1]/100),int(w*(q[0]+q[2])/100),int(h*(q[1]+q[3])/100))); m=m.resize((W,int(m.height*W/m.width))); I.append(lab(m,f'{c} step {s}'))
    for i in di: m=Image.open(D[i]).convert('RGB'); m=m.resize((W+240,int(m.height*(W+240)/m.width))); I.append(lab(m,'DESIGN '+os.path.basename(D[i])))
    if not I: continue
    o=Image.new('RGB',(sum(i.width+8 for i in I),max(i.height for i in I)),'black'); x=0
    for i in I: o.paste(i,(x,0)); x+=i.width+8
    rows.append(o)
o=Image.new('RGB',(max(i.width for i in rows),sum(i.height+8 for i in rows)),'red'); y=0
for i in rows: o.paste(i,(0,y)); y+=i.height+8
if o.width>2100: o=o.resize((2100,int(o.height*2100/o.width)))
o.save('/tmp/claude-0/multi.png'); print(o.size)

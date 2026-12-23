# pair.py <case id> [max] — one sheet for judging a design test: this run's screenshots on top, the test's own attached pictures under them, each labelled
import sys,glob,os,json
from PIL import Image,ImageDraw,ImageFont
i=sys.argv[1]; R=max(glob.glob(f'/tmp/claude-0/out/st-s18*/run-{i}-*/result.json'),key=os.path.getmtime); d=os.path.dirname(R)
A=sorted(glob.glob(d+'/step-*.png'),key=lambda p:(int(''.join(c for c in os.path.basename(p)[5:-4] if c.isdigit()) or 0),p)); A=[p for p in A if os.path.basename(p)[5:-4].isdigit()]; B=sorted(glob.glob(f'/tmp/claude-0/shipto/design/{i}/*'))
if len(sys.argv)>2: A=[p for p in A if os.path.basename(p)[5:-4] in sys.argv[2].split(',')]
W=900; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); T=[]
for p in A+B:
    m=Image.open(p).convert('RGB'); m=m.resize((W,int(m.height*W/m.width))); m=m.crop((0,0,W,min(m.height,760))); T.append((m,('SCREEN ' if p in A else 'DESIGN ')+os.path.basename(p)))
c=3; rows=[T[k:k+c] for k in range(0,len(T),c)]; H=sum(max(m.height for m,_ in r)+30 for r in rows); o=Image.new('RGB',(W*c,H),'white'); y=0; dr=ImageDraw.Draw(o)
for r in rows:
    for k,(m,t) in enumerate(r): dr.text((k*W+6,y+4),t,fill='red' if t[0]=='S' else 'blue',font=F); o.paste(m,(k*W,y+28))
    y+=max(m.height for m,_ in r)+30
o.save('/tmp/claude-0/shipto/pair.png'); print(o.size)

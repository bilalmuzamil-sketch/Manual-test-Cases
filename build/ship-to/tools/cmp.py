# cmp.py — side by side crop: this run's step picture left, the design picture right. Usage: /usr/bin/python3 cmp.py <case> <step> <design index|-> [x y w h in % for screen] [x y w h in % for design]
import sys,glob,os
from PIL import Image
c,st,di=sys.argv[1:4]; n=[float(v) for v in sys.argv[4:]]; a=n[:4] or [0,0,100,100]; b=n[4:8] or a
d=os.path.dirname(max(glob.glob(f'/tmp/claude-0/out/st-s18*/run-{c}-*/result.json'),key=os.path.getmtime)); print(d); D=sorted(glob.glob(f'/tmp/claude-0/shipto/design/{c}/*')); print([os.path.basename(x) for x in D])
def cut(p,r):
    m=Image.open(p).convert('RGB'); W,H=m.size; m=m.crop((int(W*r[0]/100),int(H*r[1]/100),int(W*(r[0]+r[2])/100),int(H*(r[1]+r[3])/100))); k=1000/m.width; m=m.resize((1000,int(m.height*k))); return m.crop((0,0,1000,min(1300,m.height)))
I=[cut(f'{d}/step-{q}.png',a) for q in st.split(',')]+([] if di=='-' else [cut(D[int(i)],b) for i in di.split(',')])
o=Image.new('RGB',(sum(i.width+16 for i in I),max(i.height for i in I)),'black'); x=0
for i in I: o.paste(i,(x,0)); x+=i.width+16
o.save('/tmp/claude-0/cmp.png'); print(o.size)

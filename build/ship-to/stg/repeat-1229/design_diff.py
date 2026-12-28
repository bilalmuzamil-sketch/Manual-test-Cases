# design_diff.py — Ship To: compares every step picture of the design tests of the second full run (28-29 Dec) with the one judged on 26 Dec (same test, same step) and prints the share of the picture that differs, largest first; side-by-side sheets of the worst ones in /tmp/claude-0/shipto/dd/. Usage: /usr/bin/python3 design_diff.py [how many sheets]
import json,glob,os,sys
from PIL import Image,ImageChops
t0=os.path.getmtime('/tmp/claude-0/shipto/r29.start');L=json.load(open('/home/user/Manual-test-Cases/build/ship-to/stg/run-lists.json'))['design'];N={};O={}
for d in glob.glob('/tmp/claude-0/out/st-g18*/run-*'):
    f=d+'/result.json'
    if not os.path.exists(f): continue
    i=json.load(open(f))['id'];m=os.path.getmtime(f);T=N if m>t0 else O
    if i not in T or m>T[i][0]: T[i]=(m,d)
R=[]
for i in L:
    if i not in N or i not in O: continue
    a={os.path.basename(p) for p in glob.glob(N[i][1]+'/step-*.png')};b={os.path.basename(p) for p in glob.glob(O[i][1]+'/step-*.png')}
    for s in sorted(a|b):
        if s not in a or s not in b: R.append((101,i,s,'only '+('new' if s in a else 'old')));continue
        x,y=(Image.open(p[i][1]+'/'+s).convert('L') for p in (N,O))
        if x.size!=y.size: R.append((100,i,s,f'{x.size} {y.size}'));continue
        x,y=(z.resize((400,int(400*z.height/z.width))) for z in (x,y));h=ImageChops.difference(x,y).point(lambda v:255 if v>40 else 0).histogram();R.append((round(100*h[255]/sum(h),2),i,s,''))
R.sort(reverse=True);print(len({r[1] for r in R}),'tests',len(R),'pictures; differs more than 3%:',sum(r[0]>3 for r in R));os.makedirs('/tmp/claude-0/shipto/dd',exist_ok=True)
for r in R[:40]: print(*r)
for k,r in enumerate([r for r in R if r[0]<101][:int(sys.argv[1]) if len(sys.argv)>1 else 0]):
    u,v=(Image.open(p[r[1]][1]+'/'+r[2]).convert('RGB') for p in (O,N));w=1000;u,v=(z.resize((w,int(z.height*w/z.width))) for z in (u,v));o=Image.new('RGB',(2*w+10,max(u.height,v.height)),'red');o.paste(u,(0,0));o.paste(v,(w+10,0));o.save(f'/tmp/claude-0/shipto/dd/{k:02d}-{r[1]}-{r[2]}')

import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
import json,glob
out=[]
for k,t in (('a','BEFORE the reset: Service Advisor role'),('b','AFTER clicking Reset To Template')):
    j=[x for x in (f'g12{k}.json',f'g12{k}.png.json') if glob.glob(x)][0]; m=json.load(open(j))
    s=Shot(f'g12{k}.png',j); c0=m['coach']; s.box('coach',1,color=GRN if k=='a' else RED,ink=False,rect=[c0[0]-8,c0[1]-2,c0[2]+8,c0[3]+2])
    s.box('ce',2,color=GRN)
    im=s.render(); s.review(f'rev12{k}'); h=m['h']; r=[h[0]-60,h[1]-40,m['coach'][2]+60,m['coach'][3]+46]
    c=im.crop([int(max(0,v)) for v in r]); out.append(title_band(c,t))
e=vstack(out); e=caption_band(e,[('1  Build lines with ShopCoach is on, and the reset turns it off.',True,None),('2  Create & Edit for work order lines stays on both times.',False,None),('Staging Heavy Duty, 28 December 2026, v26.52.4-8ce4030',False,None)])
e.save('role-reset.png'); print(e.size)

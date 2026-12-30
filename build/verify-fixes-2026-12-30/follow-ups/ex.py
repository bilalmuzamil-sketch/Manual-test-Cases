import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
s=Shot('/tmp/coach/v/ex1.png','/tmp/coach/v/ex1.json'); s.box('d1',1,color=RED); s.box('d2',2,color=RED); s.box('u2',3,color=GRN); im=s.render(); s.review('/tmp/coach/v/rev1')
c=im.crop((732,262,2560,1466)); e=vstack([title_band(c,'Production, S2-2322: the lines after one technician was deleted')])
e=caption_band(e,[('1 and 2  Two technicians were on the line. The deleted one stays as "Deleted user".',True,None),('3  Only the deleted technician was on the line. It says "Unassigned". This is right.',True,None),('Trucks Hill 2, 30 December 2026, v26.52.5-725af6b',False,None)]); e.save('/tmp/coach/v/deleted-user-stays.png'); print(e.size)
P=[]
for k,t in (('short','Short part description: the unit and vehicle are shown'),('long','Long part description: only the two dots are left of them')):
    j=json.load(open(f'/tmp/coach/v/p7{k}.json')); json.dump({'row':j['row']},open(f'/tmp/coach/v/x{k}.json','w')); s=Shot(f'/tmp/coach/v/p7{k}.png',f'/tmp/coach/v/x{k}.json'); s.box('row',1 if k=='short' else 2,color=GRN if k=='short' else RED,ink=False); im=s.render(); s.review(f'/tmp/coach/v/rev{k}')
    P.append(title_band(im.crop((974,200,2226,622)),t))
e=vstack(P); e=caption_band(e,[('The same work order, S2-2323, found by two of its parts.',True,None),('Production, Trucks Hill 2, 30 December 2026, v26.52.5-725af6b, window 1600 wide',False,None)]); e.save('/tmp/coach/v/search-unit-gone.png'); print(e.size)

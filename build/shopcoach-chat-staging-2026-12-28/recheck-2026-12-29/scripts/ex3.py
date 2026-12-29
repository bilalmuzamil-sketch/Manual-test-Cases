import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
s=Shot('p-f4.png','p-f4.json'); s.box('shopcoach_plan_line_1_name',1); s.box('shopcoach_plan_line_3_name',2)
s.render(); s.review('ex/rev-f4'); c=crop_snap(s,(1200,352,2870,2080))
c=caption_band(frame(c),[('1 and 2: the same diagnosis is in the plan twice, both ticked, 1.25 h each.',True,RED),('QA site sv15156, S15156-19908, v26.52.4-6efa9de, 29 December 2026',False,None)],size=30); c.save('ex/double-diagnosis.png')
def one(src,js,cols,title,crop):
    s=Shot(src,js); h=s.marks['hours']; s.box('part',1,color=cols); s.box('hours',2,color=GRN,ink=False,pad=4); s.render(); s.review('ex/rev-'+src[:-4]); return title_band(frame(crop_snap(s,crop)),title,size=30)
a=one('rn-a.png','rn-a.json',GRN,'1. Part renamed and hours typed by hand',(1230,690,2850,1290)); b=one('rn-c.png','rn-c.json',RED,'2. After "Also replace the starter relay on that line"',(1190,640,2850,1375))
e=caption_band(vstack([a,b]),[('1  The renamed part is marked Removed and a plain "Starter" is added.',True,RED),('2  The typed 9 hours stay.',True,GRN),('QA site sv15156, S15156-19919, v26.52.4-6efa9de, 29 December 2026',False,None)],size=30); e.save('ex/renamed-part.png'); print(e.size)

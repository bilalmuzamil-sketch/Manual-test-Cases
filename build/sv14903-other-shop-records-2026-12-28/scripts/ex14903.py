import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
G=(20,130,60); K=(25,25,25); B=(30,90,200)
def pad(im,w):
    o=Image.new('RGB',(w,im.height),'white'); o.paste(im,(0,0)); return o
a=Shot('ex/w-1.png',marks_json='ex/w-1.json'); a.box('ta',n=1,color=B); a.box('save',n=2,color=B); A=a.render(); a.review('ex/rv/w1')
b=Shot('ex/w-2.png',marks_json='ex/w-2.json'); b.box('h',n=3,color=G); b.box('n',n=4,color=G); b.box('sw',n=5,color=G); BB=b.render(); b.review('ex/rv/w2')
c=Shot('ex/w-3.png',marks_json='ex/w-3.json'); c.box('d',n=6,color=G); C=c.render(); c.review('ex/rv/w3')
sub='Staging, 28 December 2026. Customer login: Tia TwoShops (customer at both shops).'
p1=caption_band(header(frame(crop_snap(a,(500,0,2880,1560))),'1. An old tab still shows a request of Shop B. Shop A was opened in another tab.',sub,B),[('1: the description is changed in the old tab.   2: Save is clicked.',False,K)])
p2=caption_band(header(frame(crop_snap(b,(500,220,2380,860))),'2. The change is refused',"The page shown right after Save.",G),[("3: it says which shop the page belongs to.   4: nothing was saved.   5: the button to open Shop B.",False,K)])
p3=caption_band(header(frame(crop_snap(c,(500,0,2880,1360))),'3. After "Switch to ZZAUTOTEST Shop B"','The same request, opened by the button.',G),[('6: the old description is still there. Only Shop B is emailed when it is then edited and saved.',False,K)])
w=max(x.width for x in (p1,p2,p3)); o=vstack([pad(x,w) for x in (p1,p2,p3)]); o.save('ex/SV-14903-1-old-tab-is-refused.png'); print(o.size)

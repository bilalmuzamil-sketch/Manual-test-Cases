import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
G=(20,130,60); K=(25,25,25); RD=(190,30,30)
def pad(im,w):
    o=Image.new('RGB',(w,im.height),'white'); o.paste(im,(0,0)); return o
W=3200
b=Image.open('ev/before-slow.png').convert('RGB').crop((0,50,1962,1060)); b=b.resize((W,round(b.height*W/b.width)),Image.LANCZOS)
p1=header(b,'BEFORE the fix: 10 seconds after Save, the window is still saving','Staging, 28 December 2026, version v26.52.3-11911a6, 301 taxes. The save took 32.7 seconds.',RD)
a=Shot('ev/c1.png',marks_json='ev/c1.json'); a.box('notes',n=1,color=G); A=a.render(); a.review('ex/rv/c1')
p2=caption_band(header(frame(crop_snap(a,(0,0,3200,1700))),'AFTER the fix: 2 seconds after Save, the window is closed','Staging, 29 December 2026, version v26.52.4-487fd3d, 343 taxes. The save took 1.9 seconds.',G),[('1: the note typed in Edit Customer is saved.',False,K)])
w=max(p1.width,p2.width); o=vstack([pad(p1,w),pad(p2,w)]); o.save('ex/SV-15078-1-before-and-after.png'); print(o.size)
c=Shot('ev/c2.png',marks_json='ev/c2.json'); c.box('ship',n=1,color=G); c.render(); c.review('ex/rv/c2')
q1=caption_band(header(frame(crop_snap(c,(0,0,3200,1990))),'Work order S2-76484 now ships to an address with ZZ78 QA Tax 02','Staging, 29 December 2026.',K),[('1: the new Ship To. The green message says the tax changed with it.',False,K)])
d=Shot('ev/t0.png',marks_json='ev/t0.json'); d.box('n1',n=2,color=G,badge_side='right'); d.box('b1',n=3,color=G,badge_side='left'); d.box('n2',n=4,color=RD,badge_side='right'); d.box('b2',n=5,color=RD,badge_side='left'); d.render(); d.review('ex/rv/t0')
q2=caption_band(header(frame(crop_snap(d,(520,150,3200,760))),'Settings > Taxes, right after','Staging, 29 December 2026.',K),[('2 and 3: tax 01 was used before the change. Its trash icon is red again: it can be deleted.',False,K),('4 and 5: tax 02 is used now. Its trash icon is pale: it cannot be deleted.',False,K)])
def tip(f,y0,y1,h): return header(frame(Image.open(f).convert('RGB').crop((2500,y0,3200,y1))),h,'With the mouse on the trash icon.',K,size=26)
q3=hstack([tip('ev/t01.png',372,560,'Tax 01: "Delete Tax"'),tip('ev/t02.png',468,656,'Tax 02: "Cannot delete currently used tax"')])
w=max(x.width for x in (q1,q2,q3)); o=vstack([pad(x,w) for x in (q1,q2,q3)]); o.save('ex/SV-15078-2-trash-icons.png'); print(o.size)

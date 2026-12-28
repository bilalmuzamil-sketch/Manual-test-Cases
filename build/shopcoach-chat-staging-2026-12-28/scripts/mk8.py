import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
R=(200,30,30); G=(20,130,60); K=(25,25,25)
def sh(f,marks):
    a=Shot(f+'.png',marks_json=f+'.json')
    for m,n,c in marks: a.box(m,n=n,color=c,badge_side='top' if n<3 else 'left')
    i=a.render(); a.review('rev/'+f); return i
a=sh('z51',[('pn',1,R),('price',2,R)]); b=sh('zinv',[('num',3,G),('price',4,G)])
x=caption_band(header(frame(a.crop((572,340,2840,690))),'The work order after Add','S2-65649. I asked for part number K080910.',R,size=34),[('1: "(-)" means no part number was saved.   2: price $0.00.',False,K)],size=32)
y=caption_band(header(frame(b.crop((490,480,2840,680))),'The same part in Inventory at this location','One active part with this number, 1 available.',G,size=34),[('3: part number K080910.   4: price $126.02.',False,K)],size=32)
z=vstack([x,y]); z.save('partno.png'); print(z.size)

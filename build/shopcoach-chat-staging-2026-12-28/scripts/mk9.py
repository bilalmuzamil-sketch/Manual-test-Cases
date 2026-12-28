import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
R=(200,30,30); G=(20,130,60); K=(25,25,25); X=1186
def sh(f,marks):
    a=Shot(f+'.png',marks_json=f+'.json')
    for m,n,c in marks: a.box(m,n=n,color=c,badge_side='left')
    i=a.render(); a.review('rev/'+f); return i
a=sh('fl25',[('msg',1,R)]); b=sh('fl40',[('msg',2,R)]); g=Image.open('fl25b.png').convert('RGB'); h=Image.open('fl40b.png').convert('RGB')
c=lambda i:frame(i.crop((X,0,i.width,i.height)))
x=hstack([caption_band(header(c(a),'S2-63312, first second','Declined work order that has a chat.',R,size=32),[('1: "There is no ShopCoach Line Builder on S2-63312."',False,K)],size=28),caption_band(header(c(g),'S2-63312, a second later','The chat was there all along.',G,size=32),[('',False,K)],size=28)])
y=hstack([caption_band(header(c(b),'S2-63416, first second','Estimate that has a chat and a plan.',R,size=32),[('2: the start screen for a new chat.',False,K)],size=28),caption_band(header(c(h),'S2-63416, a second later','The existing chat and plan.',G,size=32),[('',False,K)],size=28)])
x.save('flA.png'); y.save('flB.png'); z=vstack([x,y]); z.save('flash.png'); print(z.size)

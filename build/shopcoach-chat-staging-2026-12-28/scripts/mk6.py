import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
R=(200,30,30); G=(20,130,60); K=(25,25,25); X=1200
def sh(f,marks):
    a=Shot(f+'.png',marks_json=f+'.json')
    for m,n,c in marks: a.box(m,n=n,color=c,ink='outline',badge_side='left' if m!='was' else 'right')
    i=a.render(); a.review('rev/'+f); return i
def f(i,t,b): return frame(i.crop((X,t,i.width,b)))
a=sh('x39',[('est',1,G),('tech',2,R)])
x=caption_band(header(f(a,300,1640),'S2-63414, after "Add ... the upper and lower radiator hoses to that job"','Both were 7.0 h before that message. Nobody typed any hours.',R,size=28),[('1: Estimated went up to 7.5 h for the added hoses.',False,K),('2: Tech is still 7.0 h, the figure without the hoses.',False,K)],size=26); x.save('tech.png'); print(x.size)
p=sh('x41a',[('est',1,G)]); q=sh('x41b',[('est',2,R)])
print(p.size)
p=caption_band(header(frame(p.crop((X,60,p.width,1300))),'Before: 12 h typed by hand','S2-63418. "hours set by you".',G,size=28),[('1: the hours I typed.',False,K)],size=26)
q=caption_band(header(frame(q.crop((X,60,q.width,1300))),'After asking for one more job on that line','The hours I typed are gone.',R,size=28),[('2: 8.0 h, "was 12.0 h", although work was added.',False,K)],size=26)
y=hstack([p,q]); y.save('hand.png'); print(y.size)

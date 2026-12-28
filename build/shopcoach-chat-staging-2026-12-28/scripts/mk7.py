import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
R=(200,30,30); G=(20,130,60); K=(25,25,25); X=1200
def sh(f,marks):
    a=Shot(f+'.png',marks_json=f+'.json')
    for m,n,c in marks: a.box(m,n=n,color=c,ink='outline',pad=4,badge_side='top' if n==1 else 'right')
    i=a.render(); a.review('rev/'+f); return i
def cut(f,i,b=408,t=26):
    y=int(json.load(open(f+'.json'))['line'][1]); return frame(i.crop((X,y-t,i.width,y+b)))
p=sh('y44a',[('est',1,G)]); q=sh('y44b',[('est',2,R)])
p=caption_band(header(cut('y44a',p),'Before: I typed 12 h','S2-65297.',G,size=30),[('1: my hours, marked "hours set by you".',False,K)],size=28)
q=caption_band(header(cut('y44b',q,364),'After: "Add ... radiator hoses to that job"','Work was added, but the hours went down.',R,size=30),[('2: 8.75 h. My 12 h is only shown as "was 12.0 h".',False,K)],size=28)
y=vstack([p,q]); y.save('hand.png'); print(y.size)
a=sh('x39',[('est',1,G),('tech',2,R)])
x=caption_band(header(cut("x39",a,452),'After "Add ... radiator hoses to that job"','S2-63414. Both were 7.0 h before. Nobody typed any hours.',R,size=30),[('1: Estimated went up to 7.5 h for the hoses.',False,K),('2: Tech is still 7.0 h.',False,K)],size=28); x.save('tech.png'); print(x.size)

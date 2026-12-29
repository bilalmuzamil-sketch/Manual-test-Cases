import sys,glob; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
K=(25,25,25); R=(200,30,30); G=(0,120,55); D='/home/user/Manual-test-Cases/build/sv15087-refused-card-message-2026-12-29/'
def panel(f,crop,title,sub,mk,caps,col,rv):
    s=Shot(f+'.png',marks_json=(f+'.json') if mk else None)
    for k,n,side in mk: s.box(k,n=n,color=col,ink=False,badge_side=side)
    s.render()
    if mk: s.review(rv)
    im=s.render().crop(crop)
    return caption_band(header(frame(im),title,sub,col,size=34),[(c,False,K) for c in caps])
def save(im,n): im.save(D+n); print(n,im.size)
def pad(ims):
    h=max(i.height for i in ims); o=[]
    for i in ims: z=Image.new('RGB',(i.width,h),'white'); z.paste(i,(0,0)); o.append(z)
    return o
C=(514,16,1800,1284)
save(hstack(pad([panel('b-lap',C,'BEFORE: nothing seems to happen','Staging, 28 Dec 2026, page 1366 x 650, just after the click',[],['The customer clicked Add Payment Method under ZZ US California.','No message is in view. It was at the top of the page, above ZZ US Texas.'],R,'rv/a'),
 panel('lap-1',C,'NOW: the reason is right there','Staging, 29 Dec 2026, same customer, same cards, same size',[('msg',1,'right')],['1: the message shows directly above the clicked button,','in full view, without scrolling.'],G,'rv/b')])),'1-laptop-before-and-now.png')
C=(0,0,1170,1992)
save(hstack(pad([panel('b-ph',C,'BEFORE: only "Contact support."','Staging, 28 Dec 2026, iPhone 12 Pro size',[('msg',1,'bottom')],['1: just after the tap, only the end of the','message is visible, far from the button.'],R,'rv/c'),
 panel('ip-1',C,'NOW: the whole message','Staging, 29 Dec 2026, iPhone 12 Pro size',[('msg',2,'right')],['2: the full message, directly above the','tapped button under ZZ US California.'],G,'rv/d')])),'2-phone-before-and-now.png')
save(panel('seq-3',(514,16,1800,1284),'NOW: only under the location that was clicked','Staging, 29 Dec 2026. California was refused first, then Texas was clicked.',[('msg',1,'right')],['1: the message moved to ZZ US Texas, above the button just clicked.','ZZ US California no longer shows one.'],G,'rv/e'),'3-only-under-the-clicked-location.png')

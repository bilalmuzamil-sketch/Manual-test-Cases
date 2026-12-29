import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
G=(20,130,60); K=(25,25,25); R=(210,20,20)
def pad(im,w):
    o=Image.new('RGB',(w,im.height),'white'); o.paste(im,(0,0)); return o
def one(n,col,t,sub,cap):
    s=Shot(f'ex/pp-New_York-{n}.png',marks_json=f'ex/pp-New_York-{n}.json'); s.box('loc',n=1,color=col); s.box('at',n=2,color=col); s.render(); s.review(f'ex/rv/pp{n}'); return caption_band(header(frame(crop_snap(s,(800,360,2560,1140))),t,sub,col),[(cap,False,K)])
a=one(1,G,'BEFORE Edit and Save','Production, service request 928, 29 December 2026.','1: Location is Truck Hill 1.   2: the time in the shop\'s own time zone.')
b=one(3,R,'AFTER Save (nothing was changed)','Production, the same request, 4 seconds after Save.','1: Location is now "-".   2: another day and time. This computer is set to New York time.')
w=max(a.width,b.width); o=vstack([pad(a,w),pad(b,w)]); o.save('ex/location-gone-after-save.png'); print(o.size)
import glob
fs=sorted(glob.glob('ex/rv/pp*/*.png')+glob.glob('ex/rv/pp*.png')); print(fs)

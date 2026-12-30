import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
R='/tmp/sv8736/raw/'; O='/home/user/Manual-test-Cases/build/verify-sv8736-2026-12-30/'; os.makedirs(O,exist_ok=True); RV='/tmp/sv8736/review/'; N=[0]
QA='QA site, build v26.52.3-805b7af'; PR='Production, build v26.53.0-ca1966b'
def rv(s,n): f=s.review(RV+n); N[0]+=len(f)
def recv(k,e,c):
    s=Shot(R+f'recv-{k}-{e}.png',R+f'recv-{k}-{e}.json'); s.box('sub',n=1,color=c); s.box('tot',n=2,color=c); s.render(); rv(s,f'recv-{k}-{e}')
    b=s.marks['box']; return crop_snap(s,(b[0]-20,b[1]-84,b[2]+20,b[3]+24))
def lst(k,e,c,n=3):
    s=Shot(R+f'list-{k}-{e}.png',R+f'list-{k}-{e}.json'); s.box('price',n=n,color=c,badge_side='bottom'); s.render(); rv(s,f'list-{k}-{e}')
    t=s.marks['table']; return crop_snap(s,(t[0]-20,t[1]-0,t[2]+20,t[3]+50))
def win(k,e,c,n=1):
    s=Shot(R+f'win-{k}-{e}.png',R+f'win-{k}-{e}.json'); s.box('sub',n=n,color=c); s.box('tot',n=n+1,color=c); s.render(); rv(s,f'win-{k}-{e}')
    d=s.marks['dlg']; p=s.marks['panel']; return crop_snap(s,(d[0]+16,d[1]+20,d[2]-16,p[3]+20))
def lab(img,t,sub,c): return frame(header(img,t,sub,c))
def pad(i,W):
    o=Image.new('RGB',(W,i.height),'white'); o.paste(i,(0,0)); return o
def save(i,n): i.save(O+n); print(n,i.size)
# 1 before / after
a=vstack([lab(recv('A','prod',RED),'BEFORE - Production: the order receive screen says $2,288.64',PR+'  |  30 Dec 2026  |  order S2-2326',RED),lab(lst('A','prod',RED),'BEFORE - Production: the Purchase Orders list says $2,288.65','Same order, same six costs. 1 cent apart.',RED),
 lab(recv('A','qa',GRN),'AFTER - QA site: the order receive screen says $2,288.65',QA+'  |  30 Dec 2026  |  order S8736-19851',GRN),lab(lst('A','qa',GRN),'AFTER - QA site: the Purchase Orders list says $2,288.65','Same order, same six costs. Now the same.',GRN)],30)
save(a,'01-before-after.png')
b=vstack([lab(recv('A','qa',GRN),'1. Receive screen of the purchase order',QA+'  |  order S8736-19851',GRN),lab(lst('A','qa',GRN),'2. Purchase Orders list','Parts > Purchase Orders, Total Cost column',GRN),lab(win('A','qa',GRN,4),'3. Receive parts window on the work order','Work order S8736-19851 > Parts > Receive > Select All',GRN)],30)
save(b,'02-three-places-agree-qa.png')
c=vstack([lab(recv('UIH','qa',RED),'QA site: the order receive screen says $14.78','3 parts at $4.925 each  |  '+QA+'  |  order S8736-19870',RED),lab(lst('UIH','qa',RED),'QA site: the Purchase Orders list says $14.77','Same order. 1 cent apart.',RED),lab(win('UIH','qa',BLU,4),'QA site: the Receive parts window on the work order says $14.78','Work order S8736-19870 > Parts > Receive > Select All',BLU)],30)
save(c,'03-half-a-cent-qa.png')
d=vstack([lab(recv('UIH','prod',BLU),'Production: the order receive screen says $14.77','3 parts at $4.925 each  |  '+PR+'  |  order S2-2345',BLU),lab(lst('UIH','prod',BLU),'Production: the Purchase Orders list says $14.77','Same order. These two agree here.',BLU),lab(win('UIH','prod',RED,4),'Production: the Receive parts window on the work order says $14.78','Work order S2-2345 > Parts > Receive > Select All. 1 cent apart.',RED)],30)
save(d,'04-half-a-cent-production.png')
def pdf(e,c):
    k=192/72; m={'tot':[480*k,397*k,530*k,412*k]}
    s=Shot(R+f'pdf-{e}-1.png',marks=m); s.box('tot',n=1,color=c); s.render(); rv(s,'pdf-'+e); return crop_snap(s,(40*k,85*k,560*k,425*k))
g=vstack([lab(pdf('prod',RED),'Production: the PDF of the order prints $2,288.64',PR+'  |  order S2-2326. Its lines add up to $2,288.65.',RED),lab(pdf('qa',RED),'QA site: the PDF of the order still prints $2,288.64',QA+'  |  order S8736-19851. Its lines add up to $2,288.65.',RED)],30)
save(g,'05-order-pdf-total.png')
print('marks',N[0])

import sys; sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
from PIL import Image
E='/home/user/Manual-test-Cases/build/sv14179-portal-org-profile-2026-12-18/ev2/'; O='/home/user/Manual-test-Cases/build/sv14179-portal-org-profile-2026-12-18/ev/'
def panel(tag, col, review):
    S=Shot(E+f'portal-{tag}/portal-home.png', E+f'portal-{tag}/portal-home.json'); S.box('logo',n=None,color=col,ink='outline',max_pad=8); S.render(); S.review(E+'review/'+review)
    l=S.marks['logo']; return crop_snap(S,(0,0,int(l[2])+30,int(l[3])+520),reach=120)
p=panel('P',GRN,'prod'); a=panel('A',GRN,'stgA'); b=panel('B',GRN,'stgB')
up=frame(Image.open(O+'orgb-logo.png').convert('RGB'))
row1=hstack([header(caption_band(frame(p),[('Logo after sign-in',True,None)],size=28),'BEFORE - Production','build v26.50.3-108db2b',RED,size=30),
             header(caption_band(frame(a),[('Logo after sign-in,',True,GRN),('as before',True,GRN)],size=28),'AFTER - Staging, org A','build v26.50.3-4c1633a',GRN,size=30)],gap=40)
row2=hstack([header(caption_band(frame(b),[('Header shows',True,GRN),('the new logo',True,GRN)],size=28),'AFTER - Staging, org B','build v26.50.3-4c1633a',GRN,size=30),
             header(caption_band(up,[('Uploaded just before',True,None),('sign-in: the same',True,None),('image, pixel for pixel',True,None)],size=28),'Uploaded logo','Organization B, 18 Dec 2026',GRN,size=30)],gap=40)
ex=title_band(vstack([row1,row2],gap=50),'SV-14179 - portal logo after sign-in')
ex.save(O+'SV-14179_portal-logo.png'); print(ex.size)

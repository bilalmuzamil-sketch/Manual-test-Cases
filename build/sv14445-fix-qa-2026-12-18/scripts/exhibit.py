import sys; sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
E='/home/user/Manual-test-Cases/build/sv14445-fix-qa-2026-12-18/ev2/'; O='/home/user/Manual-test-Cases/build/sv14445-fix-qa-2026-12-18/ev/'
def panel(path, boxes, rect, cap, review, inside=None):
    S=Shot(path+'.png', path+'.json')
    for name,n,col,ink in boxes: S.box(name,n=n,color=col,ink=ink,max_pad=8)
    S.render(); S.review(E+'review/'+review)
    if inside: d=S.marks[inside]; img=crop_safe(S,(d[0]+6,d[1]+6,d[2]-6,d[3]-6))
    else: img=crop_snap(S, rect)
    return caption_band(frame(img), cap, size=30)
# BEFORE (Staging S-46045)
st=E+'staging-gap-eba944x/'
b1=panel(st+'03-right-after',[('billto',1,RED,True)],(20,110,3180,1340),
  [('Right after Continue (0.6 s): the warning has closed at once, no invoice request was sent, no message', True, None),
   ('1  Bill To still "This Customer" while the change is still saving', False, None)],'stg-03')
b2=panel(st+'05-settled',[('billto',1,RED,True),('createbtn',2,RED,'outline')],(20,110,3180,1340),
  [('After the save finished: Bill To is 10 Trucking, but there is still no invoice', True, RED),
   ('1  Bill To "10 Trucking"   2  Create Invoice still offered: the user has to start again', False, None)],'stg-05')
before=header(vstack([b1,b2]),'BEFORE - Staging (without the fix)','build v26.50.3-4c1633a, 18 Dec 2026, work order S4-46045',RED,size=36)
before=title_band(before,'SV-14445 - Bill To changed while the discount warning loads, Continue pressed while it saves')
before.save(O+'SV-14445_before-staging.png'); print('before',before.size)
# AFTER (branch S-19860)
br=E+'branch-gap-d11d80x/'
a1=panel(br+'03-right-after',[('cont',1,GRN,'outline')],(20,110,3180,1340),
  [('Right after Continue: the warning stays open', True, None),('while the Bill To change saves', True, None),('1  Continue shows a spinner and waits', False, None)],'br-03',inside='dialog')
P=Shot(O+'S-19860-p-1.png', O+'S-19860-p-1.json'); P.box('cust',n=1,color=GRN,ink=True,max_pad=8); P.box('billto',n=2,color=GRN,ink=True,max_pad=8); P.render(); P.review(E+'review/br-pdf')
c=P.marks; pdf=crop_snap(P,(c['cust'][0]-60,c['cust'][1]-330,c['billto'][2]+380,c['billto'][3]+120))
a2=caption_band(frame(pdf),[('Then one invoice is created, after the save,', True, GRN),('billed to the new payer (printed INV-S14445-19860)', True, GRN),('1  CUSTOMER Abbey Custom Harvesting', False, None),('2  BILL TO Abbott & Sons Well Drilling', False, None)],size=30)
after=header(vstack([a1,a2]),'AFTER - QA branch sv14445 (with the fix)','index 18 Dec 2026 10:36 UTC, 18 Dec 2026, work order S14445-19860',GRN,size=36)
after.save(O+'SV-14445_after-branch.png'); print('after',after.size)
# messages (crop = the measured toast itself; no box needed)
ms=[]
import os
dirs={x.split('-')[1]:x for x in os.listdir(E) if x.startswith('branch-') and x.endswith('w')}
for key,title in [('fail','1  Bill To save fails after Continue'),('failbefore','2  Bill To save fails before Continue'),
                  ('offline1','3  No connection when Bill To is picked'),('offline2','4  Connection lost right after the save')]:
    d=dirs[key]; S=Shot(E+d+'/04-message.png',E+d+'/04-message.json'); S.render()
    m=S.marks['msg']
    cr=crop_snap(S,(m[0]-40,m[1]-30,min(S.W-1,m[2]+60),min(S.H-1,m[3]+6)),reach=200)
    wo=json.load(open(E+d+'/../../ev/seeded.json'))[0]['number'] if False else ''
    ms.append(caption_band(frame(cr),[(title,True,None)],size=28))
mx=title_band(vstack(ms,gap=30),'SV-14445 - messages when no invoice is made')
mx.save(O+'SV-14445_messages.png'); print('messages',mx.size)

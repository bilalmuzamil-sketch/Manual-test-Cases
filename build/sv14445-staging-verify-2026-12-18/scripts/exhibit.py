import sys, os; sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
E='/home/user/Manual-test-Cases/build/sv14445-staging-verify-2026-12-18/ev/'; O=E+'exhibits/'; R=E+'review/'; os.makedirs(O,exist_ok=True)
# AFTER on staging: warning waits with spinner, then invoice billed to the new payer
S=Shot(E+'staging-gap-da3bba/03-right-after.png',E+'staging-gap-da3bba/03-right-after.json'); S.box('cont',n=1,color=GRN,ink='outline',max_pad=8); S.render(); S.review(R+'gap')
d=S.marks['dialog']; a1=caption_band(frame(crop_safe(S,(d[0]+6,d[1]+6,d[2]-6,d[3]-6))),[('Right after Continue: the warning stays open',True,None),('while the Bill To change saves',True,None),('1  Continue shows a spinner and waits',False,None)],size=28)
P=Shot(E+'S-46252-p-1.png',E+'S-46252-p-1.json'); P.box('cust',n=2,color=GRN,ink=True,max_pad=8); P.box('billto',n=3,color=GRN,ink=True,max_pad=8); P.render(); P.review(R+'pdf')
c=P.marks; a2=caption_band(frame(crop_snap(P,(c['cust'][0]-60,c['custlabel'][1]-40,c['billto'][2]+300,c['billto'][3]+60))),[('Then one invoice is created, after the save,',True,GRN),('billed to the new payer (printed INV-S4-46252)',True,GRN),('2  CUSTOMER BT-S10-10 Original 73506   3  BILL TO 10 Trucking',False,None)],size=28)
x=header(vstack([a1,a2]),'AFTER - Staging (with the fix)','build v26.50.3-f5bc1a7, 18 Dec 2026, work orders S4-46251 / S4-46252',GRN,size=34)
x=title_band(x,'SV-14445 - Staging after the fix')
x.save(O+'SV-14445_after-staging.png'); print('after',x.size)
# messages
import glob
ms=[]
for key,title in [('fail-9c046c-w0','1  Bill To save fails after Continue'),('failbefore-0f6810-w1','2  Bill To save fails before Continue'),('offline1-2b053b-w2','3  No connection when Bill To is picked'),('offline2-d7679d-w3','4  Connection lost right after the save')]:
    dd=E+'staging-'+key+'/'; S=Shot(dd+'04-message.png',dd+'04-message.json'); S.render(); m=S.marks['msg']
    ms.append(caption_band(frame(crop_snap(S,(m[0]-40,m[1]-30,min(S.W-1,m[2]+60),min(S.H-1,m[3]+6)),reach=200)),[(title,True,None)],size=28))
mx=title_band(vstack(ms,gap=30),'SV-14445 - Staging messages')
mx.save(O+'SV-14445_messages-staging.png'); print('messages',mx.size)

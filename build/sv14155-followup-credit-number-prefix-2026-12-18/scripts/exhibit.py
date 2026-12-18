import sys, os; sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
E='/home/user/Manual-test-Cases/build/sv14155-followup-credit-number-prefix-2026-12-18/ev/'; O=E+'exhibits/'; R=E+'review/'; os.makedirs(O,exist_ok=True)
def row_panel(name, mark, rowmark, cap, review, extra=(0,40,0,40), n=1):
    S=Shot(E+name+'.png', E+name+'.json'); S.box(mark,n=n,color=RED,ink=True,max_pad=8); S.render(); S.review(R+review)
    r=S.marks[rowmark]; img=crop_snap(S,(r[0]-extra[0],r[1]-extra[1]-60,r[2]+extra[2],r[3]+extra[3]))
    return caption_band(frame(img), cap, size=26)
def dlg_panel(name, mark, cap, review, n=1):
    S=Shot(E+name+'.png', E+name+'.json'); S.box(mark,n=n,color=RED,ink=True,max_pad=8); S.render(); S.review(R+review)
    d=S.marks['dlg']; img=crop_safe(S,(d[0]+6,d[1]+6,d[2]-6,d[3]-6))
    return caption_band(frame(img), cap, size=26)
S1=Shot(E+'p1b-invoices-all.png',E+'p1b-invoices-all.json'); S1.box('toggle',n=1,color=RED,ink='outline',max_pad=8); S1.box('num',n=2,color=RED,ink=True,max_pad=8); S1.render(); S1.review(R+'p1b')
t=S1.marks['toggle']; r=S1.marks['row']
a1=caption_band(frame(crop_snap(S1,(r[0],t[1]-100,r[2],r[3]+40))),[('Customers -> @QA11885 -> Invoices tab',True,None),('1  "Open only" switched off   2  the store credit is "CM1-4419"',False,None)],size=26)
a2=row_panel('p4b-payments-expanded','num','row',[('Payments tab -> arrow on the $140.00 payment to open it',True,None),('3  the same credit is listed as "CM-4419"',False,RED)],'p4b',n=3,extra=(0,140,0,40))
a3=dlg_panel('p5-reverse-window','credit',[('Same row -> bin icon: the Reverse window',True,None),('4  "Credit CM-4419 restored"',False,RED)],'p5',n=4)
x=title_band(vstack([a1,a2,a3]),'Production - the same store credit shows two different numbers')
x.save(O+'credit-number-two-ways.png'); print('credit',x.size)
S6=Shot(E+'p6-payment-dialog-deposit.png',E+'p6-payment-dialog-deposit.json'); S6.render(); S6.review(R+'p6')
dr=S6.marks['depRow']; dl=S6.marks['dlg']
b1=caption_band(frame(crop_snap(S6,(dl[0]+20,dr[1]-260,dl[2]-20,dr[3]+40))),[('Invoices tab -> tick S1-2056 -> New Payment',True,None),('the held deposit is offered as "DEP1-5042"',False,None)],size=26)
b2=row_panel('p3-deposits-tab','num','row',[('Deposits tab',True,None),('1  the same deposit is "DEP-5042"',False,RED)],'p3',n=1)
x=title_band(vstack([b1,b2]),'Production - the same deposit shows two different numbers')
x.save(O+'deposit-number-two-ways.png'); print('deposit',x.size)

import sys, os; sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
E='/home/user/Manual-test-Cases/build/sv14155-tenant-ratchet-customer-lookups-2026-12-18/ev/'; O=E+'exhibits/'; R=E+'review/'
os.makedirs(O,exist_ok=True)
def dlg(name, cap, review, mark='dlg', size=26, boxes=()):
    S=Shot(E+name+'.png', E+name+'.json')
    for b,n,col,ink in boxes: S.box(b,n=n,color=col,ink=ink,max_pad=8)
    S.render(); S.review(R+review)
    d=S.marks[mark]; img=crop_safe(S,(d[0]+6,d[1]+6,d[2]-6,d[3]-6))
    return caption_band(frame(img), cap, size=size)
# 1 BEFORE (production) vs AFTER (staging): reverse a payment that used a store credit
b=dlg('prod-b-rev-02-dialog',[('Production: reverse a $135.00 payment',True,None),('that used a $20.00 store credit',True,None),('Lists invoice S1-2055 $155.00 and "Credit CM-4419 restored $20.00"',False,None),('After: payment Reversed, invoice $155.00 unpaid,',False,None),('credit back to $20.00',False,None)],'prod-rev')
a=dlg('b-rev-02-dialog',[('Staging: reverse a $119.23 payment',True,None),('that used a $20.00 store credit',True,None),('Lists invoice S2-46074 $139.23 and "Credit CM-4858 restored $20.00"',False,None),('After: payment Reversed, invoice $139.23 unpaid,',False,None),('credit back to $20.00',False,None)],'stg-rev')
bh=header(b,'BEFORE - Production','build v26.50.3-108db2b, 18 Dec 2026, customer @QA11885',BLUE if 'BLUE' in globals() else (40,90,200),size=30)
ah=header(a,'AFTER - Staging (with the change)','build v26.50.3-4c1633a, 18 Dec 2026, customer 1-Parth-customer',GRN,size=30)
x=title_band(hstack([bh,ah]),'SV-14155 - reversing a payment that used a credit: same on production and staging')
x.save(O+'SV-14155_1_before-after-reverse.png'); print('1',x.size)
# 2 staging: credits and deposits applied, deposit removed
p1=dlg('b-pay-01-dialog',[('1  Credit applied: CM2-4858 $20.00 "Fully consumed" on S2-46074',True,None),('Payment amount $119.23 = $139.23 - $20.00',False,None)],'stg-pay-credit')
p2=dlg('c2b-pay-01-dialog',[('2  Deposit applied: DEP2-5103 $15.00 "Fully consumed" on S2-46077',True,None),('Payment amount $147.44 = $162.44 - $15.00',False,None)],'stg-pay-dep')
p3=dlg('c2-rev-02-dialog',[('3  Removing it: reverse window gives back "Deposit DEP-5103 restored $15.00"',True,None),('After Reverse: S2-46077 back to $162.44, deposit back to Held $15.00',False,None)],'stg-rev-dep')
x=title_band(vstack([p1,p2,p3]),'SV-14155 - Staging: a credit memo and a deposit applied to invoices, then removed')
x.save(O+'SV-14155_2_credits-deposits.png'); print('2',x.size)
# 3 staging IBS
i1=dlg('ibs-03-remove-dialog',[('1  Remove from batch: "INV-S2-46098 will be moved back to Ready to Send"',True,None),('After Remove: S2-46098 back on Ready To Send, batch down to 2 invoices',False,None)],'stg-ibs-remove')
i2=dlg('ibs-07-pay-credit-dialog',[('2  Batch payment using the customer\'s $10.00 credit (CM-4861)',True,None),('S2-46098 $93.99, credit -$10.00 "Fully consumed", payment $83.99: batch Paid',False,None)],'stg-ibs-pay')
i3=dlg('ibs-09-reverse-dialog',[('3  Reversing that batch payment',True,None),('After Reverse: batch $83.99 unpaid again, S2-46098 unpaid, credit back to $10.00',False,None)],'stg-ibs-rev')
x=title_band(vstack([i1,i2,i3]),'SV-14155 - Staging: IBS batch remove, payment with a credit, and reverse')
x.save(O+'SV-14155_3_ibs.png'); print('3',x.size)
# 4 QuickBooks retry of a failed reverse (ShopView Reports -> QB Unexported)
def plain(name, rect, cap, review):
    S=Shot(E+name+'.png', E+name+'.json'); S.render(); S.review(R+review)
    return caption_band(frame(crop_snap(S, rect)), cap, size=26)
q1=plain('qb-retry',(540,300,3390,610),[('1  After reversing the $165.83 payment: a "Payment Reverse" row for 1-Parth-customer',True,RED),
  ('QuickBooks refused to void the $15.00 excess-payment receipt DEP-5103 because it was in a bank deposit:',False,None),
  ('"This transaction has been deposited. If you want to change or delete it, you must edit the deposit..."',False,None)],'qb-before')
q2=plain('qb-after-retry',(540,300,3390,610),[('2  Deposit removed in QuickBooks, then Export (retry) pressed on that row: the row is gone',True,GRN),
  ('QuickBooks (STAGING Canada sandbox) now shows DEP-5103 "Voided" and the $150.83 payment "Voided";',False,None),
  ('S2-46076 is back to "Due" in QuickBooks and unpaid $150.83 in ShopView',False,None)],'qb-after')
x=title_band(vstack([q1,q2]),'SV-14155 - Staging: QuickBooks retry of a failed payment reverse still completes')
x.save(O+'SV-14155_4_quickbooks-retry.png'); print('4',x.size)

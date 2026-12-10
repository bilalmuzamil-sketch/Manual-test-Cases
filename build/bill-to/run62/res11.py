"""res11.py — 10 Dec 2026, Bill To run 62 sections 11 and 20 (Reverse; asset Invoices tab), from s11a / s20a evidence:
296761 Passed, 296763 Passed + Note (buttons Title Case, as production today), 296844 Passed + Note (Customer column = the work order's contact, as production)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; R = {}; INV = [1980, 401, 428, 120]; MENU = [2492, 269, 203, 192]; WARN = [832, 690, 1216, 330]; CI = [2589, 170, 233, 77]
build(296761, [('Screenshot-1-payer.png', 'payer', 'BT-S11-1 Payer - Invoices tab', [([616, 498, 2204, 96], G, 'S12289-20013 (work order BT-S11-1-2) listed')]),
 ('Screenshot-2-fin-2.png', 'fin1', 'Work order BT-S11-1-1 (S12289-20011) - Finance tab', [(INV, G, 'Invoice INV-S12289-20011')]),
 ('Screenshot-3-menu-3.png', 'menu1', 'The invoice\'s three dots', [(MENU, G, 'Reverse')]),
 ('Screenshot-4-confirm-3.png', 'confirm1', 'After Reverse - the confirmation', [(WARN, G, '"This action will re-open and undo the invoice." - answered Reverse')]),
 ('Screenshot-5-reversed-3.png', 'done1', 'Work order BT-S11-1-1 after Reverse', [([60, 290, 150, 60], G, 'Complete'), (CI, G, 'Create Invoice')]),
 ('Screenshot-6-fin-4.png', 'fin2', 'Work order BT-S11-1-2 (S12289-20013) - Finance tab', [(INV, G, 'The invoice')]),
 ('Screenshot-7-menu-5.png', 'menu2', 'The invoice\'s three dots', [(MENU, G, 'Reverse')]),
 ('Screenshot-9-reversed-5.png', 'done2', 'Work order BT-S11-1-2 after Reverse', [([60, 260, 180, 60], G, 'Complete'), (CI, G, 'Create Invoice - same as BT-S11-1-1')]),
 ('Screenshot-10-card.png', 'card', 'Work order BT-S11-1-2 - Customer card', [([82, 1252, 396, 84], G, 'Bill To - still BT-S11-1 Payer')]),
 ('Screenshot-11-payer2.png', 'payer2', 'BT-S11-1 Payer - Invoices tab again', [([600, 420, 2230, 260], G, 'S12289-20013 no longer listed (Balance $0.00)')])])
R[296761] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: Reverse removes the invoice and the work order goes back to Complete, for a self-billed one and a billed-to-payer one alike → Verified/Passed (Screenshots 5 and 8)',
 'Step 1: the Invoices tab of "BT-S11-1 Payer" lists work order BT-S11-1-2\'s invoice (S12289-20013) → Verified/Passed (Screenshot 1)',
 'Step 2: work order BT-S11-1-1\'s Finance tab shows its invoice (INV-S12289-20011) → Verified/Passed (Screenshot 2)',
 'Step 3: three dots → Reverse asks "This action will re-open and undo the invoice. Are you sure you want to proceed?"; answered Reverse; the invoice is removed, the work order is Complete and "Create Invoice" shows → Verified/Passed (Screenshots 3, 4, 5)',
 'Step 4: work order BT-S11-1-2\'s Finance tab shows its invoice → Verified/Passed (Screenshot 6)',
 'Step 5: Reverse gives the same result: invoice removed, Complete, "Create Invoice" shows → Verified/Passed (Screenshots 7, 8)',
 'Step 6: the Customer card\'s "Bill To" still reads "BT-S11-1 Payer" → Verified/Passed (Screenshot 9)',
 'Step 7: the Invoices tab of "BT-S11-1 Payer" no longer lists the invoice (balance $0.00) → Verified/Passed (Screenshot 10)']
build(296763, [('Screenshot-1-fin.png', 'fin', 'Work order BT-S11-7 (S12289-20015) - Finance tab', [([60, 180, 420, 70], G, 'Paid'), ([1784, 2284, 535, 47], G, 'Balance $0.00')]),
 ('Screenshot-2-menu-2.png', 'menu', 'The invoice\'s three dots', [([2619, 269, 203, 192], G, 'Reverse')]),
 ('Screenshot-3-warning.png', 'warning', 'After Reverse - the Warning window', [([883, 870, 800, 60], G, '"This invoice has been paid, please delete payment before reversing."'), ([1448, 965, 545, 85], G, '"Open Payments" beside "Close" (shown Title Case)')]),
 ('Screenshot-4-payments.png', 'payments', 'After Open Payments - BT-S11-7 Solo, Payments tab', [([616, 500, 2220, 90], G, 'The $100.00 payment')]),
 ('Prod-paid-warning.png', 'prod', 'PRODUCTION today (app.shopview.com, work order S1-1946, paid) - the same Warning', [([832, 690, 1215, 400], G, 'Today\'s window: "Close" in Title Case, not capitals')])])
R[296763] = ['Passed (tested on the QA site qb1, 10 Dec 2026; production compared the same day).', 'Title: Reverse on a paid self-billed invoice shows the paid warning with "Open Payments" → Verified/Passed (Screenshot 3)',
 'Step 1: the invoice shows Balance $0.00 (Paid) → Verified/Passed (Screenshot 1)',
 'Step 2: a "Warning" window reads "This invoice has been paid, please delete payment before reversing." word for word, with "Open Payments" and "Close" side by side → Verified/Passed (Screenshot 3)',
 'Step 3: "Open Payments" opens the Payments tab of "BT-S11-7 Solo", listing the $100.00 payment → Verified/Passed (Screenshot 4)',
 'Note: the two buttons show in Title Case ("Open Payments", "Close"), not in capitals. The PRD says the window "shows its buttons in capitals, as it does today", but production today shows its "Close" button in Title Case too (Screenshot 5), so nothing has changed; passed on that basis and put to the QA lead.']
build(296844, [('Screenshot-2-inv.png', 'inv', 'Asset BT-TOT-7 Unit - Invoices tab', [([1470, 380, 170, 230], G, 'Customer column: "ZZ BillTo" (the contact) on both rows - never "BT-TOT-7 Payer"'), ([60, 1060, 440, 60], G, 'The asset belongs to BT-TOT-7 Branch')]),
 ('Prod-asset-invoices.png', 'prod', 'PRODUCTION today (app.shopview.com) - an asset\'s Invoices tab', [([1450, 380, 220, 140], G, 'Customer column shows the contact person ("ZZ CreditTerms"), as on qb1')])])
R[296844] = ['Passed (tested on the QA site qb1, 10 Dec 2026; production compared the same day).', 'Title: the asset\'s Invoices tab does not name the payer → Verified/Passed (Screenshot 1)',
 'Step 1: the asset page of "BT-TOT-7 Unit" opens (owner "BT-TOT-7 Branch") → Verified/Passed (Screenshot 1)',
 'Step 2: both invoices are listed (S12289-20056 and S12289-20055) → Verified/Passed (Screenshot 1)',
 'Step 2: the "Customer" column never reads "BT-TOT-7 Payer" → Verified/Passed (Screenshot 1)',
 'Note: the "Customer" column shows "ZZ BillTo" on both rows - the work order\'s contact person at BT-TOT-7 Branch - rather than the company name "BT-TOT-7 Branch". Production does the same today (an asset there shows the contact "ZZ CreditTerms", Screenshot 2), so this is how the column already works, not a Bill To change; passed on the "not the payer" point and put to the QA lead.']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

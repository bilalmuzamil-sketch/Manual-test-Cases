"""res20c.py — 10 Dec 2026, Bill To run 62 section 20: 296839 (part payment from the payer) and 296843 (Reverse → New Payer → invoice again) Passed; s20a + rp.mjs."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; R = {}; S = 'Screenshot-'; ROW = [616, 498, 2204, 96]; R1 = [556, 417, 2264, 96]; R2 = [556, 513, 2264, 96]; R3 = [556, 609, 2264, 96]; TD = [820, 310, 270, 45]; AG = 'A/R Aging Summary as of 12/09/2026 (today), Customer filter'
build(296839, [(S + '1-tab.png', 'tab', 'BT-TOT-2 Payer - Invoices tab', [([616, 498, 2204, 192], G, 'BT-TOT-2-1 $210.00 and BT-TOT-2-2 $95.50')]),
 (S + '2-tick.png', 'tick', 'BT-TOT-2-1 ticked', [([616, 594, 2204, 96], G, 'Ticked')]),
 (S + '3-window.png', 'window', 'New Customer Payment', [([240, 456, 2400, 700], G, 'BT-TOT-2-1\'s invoice - Payment amount $210.00')]),
 (S + '4-amount.png', 'amount', 'Amount changed', [([2204, 825, 368, 80], G, '$100.00')]), (S + '5-method.png', 'method', 'Payment Method picked', [([274, 787, 551, 96], G, 'Cash')]),
 (S + '6-paid.png', 'paid', 'After Make Payment', [([1880, 1532, 800, 248], G, '"The payment was saved" - a QuickBooks sync notice from the QA site')]),
 (S + '7-after.png', 'after', 'Invoices tab reloaded', [([616, 498, 2204, 192], G, 'BT-TOT-2-1 Balance $110.00 (Partially Paid); BT-TOT-2-2 $95.50')]),
 (S + 'R-aging.png', 'aging', AG + ': the BT-TOT-2 customers', [(R1, G, 'BT-TOT-2 Branch - $40.00'), (R2, G, 'BT-TOT-2 Payer - $205.50')]),
 ('Statement-9-p1.png', 'stmt', 'Statement of BT-TOT-2 Payer', [(TD, G, 'Total due $205.50')]),
 (S + '9-branch.png', 'branch', 'BT-TOT-2 Branch - Invoices tab', [(ROW, G, 'Only BT-TOT-2-3 - Balance $40.00')])])
R[296839] = ['Passed (tested on the QA site qb1, 10 Dec 2026, Fort Worth Fleet Center).', 'Title: a part payment from the payer lowers only the payer\'s balance, everywhere → Verified/Passed (Screenshots 7-10)',
 'Step 1: BT-TOT-2-1\'s invoice ($210.00) and BT-TOT-2-2\'s ($95.50) are listed → Verified/Passed (Screenshot 1)', 'Step 2: BT-TOT-2-1\'s invoice is ticked → Verified/Passed (Screenshot 2)',
 'Step 3: the "New Customer Payment" window lists BT-TOT-2-1\'s invoice with "Payment amount" $210.00 → Verified/Passed (Screenshot 3)', 'Step 4: the payment amount shows $100.00 → Verified/Passed (Screenshot 4)',
 'Step 5: the payment method (Cash) is picked → Verified/Passed (Screenshot 5)', 'Step 6: the payment is recorded ("The payment was saved") → Verified/Passed (Screenshot 6) - see Note',
 'Step 7: BT-TOT-2-1 shows Balance $110.00 and BT-TOT-2-2 $95.50; together $205.50 → Verified/Passed (Screenshot 7)', 'Step 8: A/R Aging: "BT-TOT-2 Payer" $205.50, "BT-TOT-2 Branch" still $40.00 → Verified/Passed (Screenshot 8)',
 'Step 9: the statement shows a balance of $205.50 → Verified/Passed (Screenshot 9)', 'Step 10: only BT-TOT-2-3\'s invoice is listed on "BT-TOT-2 Branch", Balance $40.00 → Verified/Passed (Screenshot 10)',
 'Note: after saving, the app showed an orange notice "QuickBooks sync is incomplete. The payment was saved, but the QuickBooks sync did not complete." - about the QA site\'s QuickBooks connection, not the payment.']
build(296843, [(S + '1-aging1.png', 'aging1', AG + ' (before)', [(R1, G, 'BT-TOT-5 Payer - $305.50 (the Customer filter offered only BT-TOT-5 Payer: the New Payer owed nothing)')]),
 (S + '2-fin.png', 'fin', 'Work order BT-TOT-5-1 (S12289-20051) - Finance tab', [([1980, 401, 428, 120], G, 'The $210.00 invoice')]),
 (S + '3-confirm.png', 'confirm', 'Reverse - the confirmation', [([832, 690, 1216, 404], G, '"This action will re-open and undo the invoice." - Reverse')]),
 (S + '4-reversed.png', 'reversed', 'After Reverse', [([2589, 170, 233, 77], G, 'Invoice removed - Create Invoice'), ([60, 290, 150, 60], G, 'Complete')]),
 (S + '5-picked.png', 'picked', 'Bill To changed', [([82, 1252, 396, 84], G, 'BT-TOT-5 New Payer')]),
 (S + '6-invoiced.png', 'invoiced', 'Create Invoice', [([1980, 401, 428, 120], G, 'Invoiced again - $210.00')]),
 (S + 'R-aging2.png', 'aging2', AG + ' (after)', [(R1, G, 'BT-TOT-5 New Payer - $210.00'), (R2, G, 'BT-TOT-5 Payer - $95.50')]),
 (S + '8-payer.png', 'payer', 'BT-TOT-5 Payer - Invoices tab', [(ROW, G, 'Only BT-TOT-5-2 - Balance $95.50')]),
 ('Statement-10-p1.png', 'stmt', 'Statement of BT-TOT-5 New Payer', [([100, 490, 990, 75], G, 'BT-TOT-5-1\'s invoice - $210.00'), (TD, G, 'Total due $210.00')])])
R[296843] = ['Passed (tested on the QA site qb1, 10 Dec 2026, Fort Worth Fleet Center).', 'Title: after Reverse and a new payer, the balance moves to the new payer → Verified/Passed (Screenshots 7-9)',
 'Step 1: A/R Aging: "BT-TOT-5 Payer" $305.50; "BT-TOT-5 New Payer" has no row (the report\'s Customer filter did not even offer it) → Verified/Passed (Screenshot 1)', 'Step 2: the Finance tab shows the $210.00 invoice → Verified/Passed (Screenshot 2)',
 'Step 3: Reverse asks to confirm ("This action will re-open and undo the invoice. Are you sure you want to proceed?") → Verified/Passed (Screenshot 3)', 'Step 4: the invoice is removed and BT-TOT-5-1 is Complete → Verified/Passed (Screenshot 4)',
 'Step 5: "Bill To" reads "BT-TOT-5 Payer" and can be changed (the list opens) → Verified/Passed (Screenshot 5)', 'Step 6: "Bill To" reads "BT-TOT-5 New Payer" → Verified/Passed (Screenshot 5)',
 'Step 7: BT-TOT-5-1 is Invoiced again for $210.00 → Verified/Passed (Screenshot 6)', 'Step 8: A/R Aging: "BT-TOT-5 Payer" $95.50 and "BT-TOT-5 New Payer" $210.00 → Verified/Passed (Screenshot 7)',
 'Step 9: only BT-TOT-5-2\'s invoice is listed on "BT-TOT-5 Payer", Balance $95.50 → Verified/Passed (Screenshot 8)', 'Step 10: the statement of "BT-TOT-5 New Payer" lists BT-TOT-5-1\'s invoice for $210.00, balance $210.00 → Verified/Passed (Screenshot 9)']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

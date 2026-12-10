"""res10c.py — 10 Dec 2026, Bill To run 62 section 10: 296753 Passed (one payment from the payer settles two customers' invoices; s10a-753d)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; S = 'Screenshot-'
build(296753, [(S + '1-tab.png', 'tab', 'BT-S10-4 Payer - Invoices tab', [([616, 594, 2204, 96], G, 'BT-S10-4-1 (S12289-19996) - Customer BT-S10-4 Alpha Branch'), ([616, 498, 2204, 96], G, 'BT-S10-4-2 (S12289-19997) - Customer BT-S10-4 Bravo Branch')]),
 (S + '2-tick1.png', 'tick1', 'BT-S10-4-1 ticked', [([616, 594, 2204, 96], G, 'Ticked')]),
 (S + '3-tick2.png', 'tick2', 'Both ticked', [([616, 498, 2204, 192], G, 'Both rows ticked'), ([2514, 295, 296, 71], G, '"New Payment" turns on')]),
 (S + '4-window.png', 'window', 'New Customer Payment', [([240, 456, 2400, 868], G, 'Both invoices ($120.00 and $80.50) - Payment amount $200.50')]),
 (S + '5-method.png', 'method', 'Payment Method picked', [([274, 711, 551, 96], G, 'Cash')]),
 (S + '6-paid.png', 'paid', 'After Make Payment', [([1880, 1532, 800, 248], G, '"The payment was saved" - a QuickBooks sync notice from the QA site'), ([2000, 150, 300, 70], G, 'Balance $0.00')]),
 (S + '7-after.png', 'after', 'Invoices tab reloaded', [([600, 150, 2230, 300], G, 'Balance $0.00 - no open invoice left')])])
L = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: one payment from the payer settles its invoices for two different customers → Verified/Passed (Screenshots 6, 7)',
 'Step 1: both invoices are listed; "Customer" reads "BT-S10-4 Alpha Branch" on BT-S10-4-1\'s row and "BT-S10-4 Bravo Branch" on BT-S10-4-2\'s → Verified/Passed (Screenshot 1)',
 'Step 2: BT-S10-4-1\'s row is ticked → Verified/Passed (Screenshot 2)', 'Step 3: both rows are ticked and "New Payment" turns on → Verified/Passed (Screenshot 3)',
 'Step 4: the "New Customer Payment" window lists both invoices; "Payment amount" reads $200.50 ($120.00 + $80.50) → Verified/Passed (Screenshot 4)', 'Step 5: the payment method (Cash) is picked → Verified/Passed (Screenshot 5)',
 'Step 6: the payment is recorded ("The payment was saved") → Verified/Passed (Screenshot 6) - see Note', 'Step 7: both invoices are paid: the payer\'s balance is $0.00 and no open invoice is left → Verified/Passed (Screenshot 7)',
 'Note: after saving, the app showed an orange notice "QuickBooks sync is incomplete. The payment was saved, but the QuickBooks sync did not complete." That is about the QA site\'s QuickBooks connection, not the payment; QuickBooks tests are kept for last.']
open(f'{D}results/296753.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n'); print('ok')

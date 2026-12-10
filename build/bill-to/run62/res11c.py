"""res11c.py — 10 Dec 2026, Bill To run 62: 309187 383932 Passed (s11a), 296754 FAILED at step 8 (ticket held — question to the QA lead), 296760 396670 Blocked
(Change Customer is not offered on an invoiced work order — same open question as 296717), from s10b."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; B = 'bad'; R = {}; S = 'Screenshot-'; WARN = [832, 690, 1216, 404]; MENU = [2492, 269, 203, 192]; BAL = [1780, 1236, 628, 50]; ROW = [616, 498, 2204, 96]; CI = [2589, 170, 233, 77]
build(309187, [(S + '1-fin.png', 'fin', 'Work order BT-S11-12 (S12289-20058) - Finance tab', [(BAL, G, 'Balance $50.00 ($100.00 - $30.00 - $20.00)')]), (S + '2-menu-2.png', 'menu', 'The invoice\'s three dots', [(MENU, G, 'Reverse')]),
 (S + '3-warning.png', 'warning', 'After Reverse - the Warning window', [(WARN, G, '"This invoice has been paid by BT-S11-12 Payer. Delete the payment before reversing." - no deposit message; Open Payments, Close')]),
 (S + '4-payments.png', 'payments', 'After Open Payments - BT-S11-12 Payer, Payments tab', [(ROW, G, 'The $20.00 payment')])])
R[309187] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: Reverse with a deposit and a payment applied shows the paid warning → Verified/Passed (Screenshot 3)',
 'Step 1: the invoice shows Balance $50.00 ($100.00 − $30.00 − $20.00) → Verified/Passed (Screenshot 1)',
 'Step 2: a "Warning" window reads "This invoice has been paid by BT-S11-12 Payer. Delete the payment before reversing.", with "Open Payments" and "Close" side by side → Verified/Passed (Screenshot 3)',
 'Step 2: it does not show the deposit message "This invoice has a deposit from BT-S11-12 Payer applied." → Verified/Passed (Screenshot 3)',
 'Step 3: the Payments tab of "BT-S11-12 Payer" opens and lists the $20.00 payment → Verified/Passed (Screenshot 4)', 'Note: the buttons show in Title Case, not capitals, the same as production\'s Warning today (see 296763).']
build(383932, [(S + '1-fin.png', 'fin', 'Work order BT-S11-14 (S12289-20059) - Finance tab', [(BAL, G, 'Balance $70.00')]),
 (S + '3-warning.png', 'warning', 'After Reverse - the Warning window', [(WARN, G, '"This invoice has a deposit from BT-S11-14 Payer applied. Reverse the payment that applied it before reversing." - Open Payments, Close')]),
 (S + '4-payments.png', 'payments', 'After Open Payments - BT-S11-14 Payer, Payments tab', [(ROW, G, 'The payment that applied the $30.00 deposit ($0.00 new money)')]),
 (S + '5-pay-confirm.png', 'pay-confirm', 'Trash icon on that payment - the Confirmation', [([832, 532, 1214, 720], G, '"Reverse this payment... Its invoice allocations will be undone." - reason typed, Reverse')]),
 (S + '6-pay-reversed.png', 'pay-reversed', 'After reversing the payment', [(ROW, G, 'The payment shows "Reversed"; the $30.00 deposit row is back')]),
 (S + '7-deposits.png', 'deposits', 'BT-S11-14 Payer - Deposits tab', [(ROW, G, 'DEP-5083 $30.00 for S12289-20059 - Held, on the payer')]),
 (S + '8-fin2.png', 'fin2', 'Finance tab again', [(BAL, G, 'Balance $100.00 - nothing applied')]),
 (S + '10-confirm-7.png', 'confirm', 'Reverse - no Warning, only the usual confirmation', [(WARN, G, '"This action will re-open and undo the invoice." - Reverse')]),
 (S + '11-reversed.png', 'reversed', 'After Reverse', [(CI, G, 'Invoice removed - Create Invoice'), ([60, 290, 150, 60], G, 'Complete')])])
R[383932] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: removing the payment that applied a deposit keeps the deposit on the payer → Verified/Passed (Screenshot 6)',
 'Step 1: the invoice shows Balance $70.00 ($100.00 − $30.00) → Verified/Passed (Screenshot 1)',
 'Step 2: a "Warning" window reads "This invoice has a deposit from BT-S11-14 Payer applied. Reverse the payment that applied it before reversing.", with "Open Payments" and "Close" → Verified/Passed (Screenshot 2)',
 'Step 3: the Payments tab of "BT-S11-14 Payer" lists the payment that applied the $30.00 deposit → Verified/Passed (Screenshot 3)',
 'Step 4: that payment was removed with its trash icon (reason, then Reverse) → Verified/Passed (Screenshots 4, 5) - see Note',
 'Step 5: the $30.00 deposit for work order BT-S11-14 is listed on the payer\'s Deposits tab (Held) - it stayed on the payer\'s account → Verified/Passed (Screenshot 6)',
 'Step 6: the invoice shows Balance $100.00 - nothing applied → Verified/Passed (Screenshot 7)', 'Step 7: no "Warning" window; the usual confirmation, then the invoice is removed and the work order is Complete → Verified/Passed (Screenshots 8, 9)',
 'Note: step 4 expects the payment to be "no longer listed"; the app keeps it on the Payments tab marked "Reversed" (as in 296764). The deposit is freed exactly as the test intends (steps 5-7).']
build(296754, [(S + '1-tick.png', 'tick', 'Tab 1 - BT-S10-5 Payer, Invoices tab', [(ROW, G, 'BT-S10-5\'s invoice ticked')]),
 (S + '2-window.png', 'window', 'Tab 1 - New Customer Payment', [([240, 536, 2400, 712], G, 'S12289-19998 - Payment amount $210.00')]),
 ('Tab2-3-reversed.png', 'reversed', 'Tab 2 - work order BT-S10-5 after Reverse', [(CI, G, 'Invoice removed - Complete')]),
 ('Tab2-5-picked.png', 'picked', 'Tab 2 - Bill To changed', [([82, 1252, 396, 84], G, 'BT-S10-5 New Payer')]),
 ('Tab2-6-invoiced.png', 'invoiced', 'Tab 2 - right after Create Invoice (the payment window opens by itself here; it was closed without paying)', [([2400, 380, 400, 200], G, 'INV-S12289-19998 - Invoiced again, Bill To BT-S10-5 New Payer')]),
 (S + '3-method.png', 'method', 'Tab 1 - Payment Method picked', [([274, 787, 551, 96], G, 'Cash')]),
 (S + '4-toast.png', 'toast', 'Tab 1 - within 1 second of Make Payment', [([1880, 1490, 800, 260], B, '"Could not find all transactions for payment." + "There was an error creating the payment. Please try again." - not the PRD message')]),
 (S + '5-at-4s.png', 'at-4s', 'Tab 1 - about 4 seconds later', [([1880, 1520, 800, 260], B, 'Both toasts still showing')]),
 (S + '6-payments.png', 'payments', 'BT-S10-5 Payer - Payments tab', [([600, 400, 2230, 200], G, 'No payment')]),
 (S + '7-newpayer.png', 'newpayer', 'BT-S10-5 New Payer - Invoices tab', [(ROW, G, 'S12289-19998 - Balance $210.00, nothing applied')])])
R[296754] = ['**Failed at Step 8 (Screenshot 7)** — tested on the QA site qb1, 10 Dec 2026.',
 'Fails against: PRD Bill To v28, Messages table M3 - "This payment can only be applied to invoices billed to [customer]." - Standard error toast (S10-R5: "The server refuses a payment applied to another customer\'s invoice with M3"; the standard error toast fades after 3 seconds).',
 '**Step 8: set up: invoice billed to "BT-S10-5 Payer", its "New Customer Payment" window open in tab 1. In tab 2: Reverse, pick "BT-S10-5 New Payer", Create Invoice. Back in tab 1: pick Cash, Make Payment.**',
 '**Step 8: you see two red toasts: "Could not find all transactions for payment." (caption "Please try to resolve this.") and "There was an error creating the payment. Please try again." - not "This payment can only be applied to invoices billed to BT-S10-5 Payer." → Failed (Screenshot 7)**',
 '**Step 8: both toasts are still showing about 4 seconds later (the test expects about 3 seconds) → Failed (Screenshot 8)**',
 'The refusal itself works: no payment is recorded and the invoice still shows Balance $210.00 (steps 9-10 → Verified/Passed, Screenshots 9, 10).',
 'Ticket: not raised yet. Production cannot show this (no Bill To there) and the second toast tells the user to "try again", which would fail the same way; put to the QA lead before any ticket.']
for item, key, cust, wo in [(296760, 'S10-10', 'BT-S10-10 Original', 'S12289-20008'), (396670, 'S10-11', 'BT-S10-11 Branch One', 'S12289-20009')]:
    build(item, [(S + '1-card.png', 'card', f'Work order {wo} (Invoiced)', [([48, 873, 464, 510], G, f'{cust} - no Change Customer (two arrows) on the card')]),
     ('Prod-invoiced.png', 'prod-inv', 'Production (9 Dec 2026) - invoiced work order S1-764', [([48, 824, 464, 404], G, 'Invoiced - no Change Customer button here either')]),
     ('Prod-complete.png', 'prod-comp', 'Production (9 Dec 2026) - Complete work order S1-1787', [([48, 824, 464, 404], G, 'Complete - the Change Customer button is there')])])
    R[item] = ['**Blocked at Step 2 (Screenshot 1)** — tested on the QA site qb1, 10 Dec 2026.',
     f'**Step 2: the test needs Change Customer (the two arrows on the Customer card) on invoiced work order {wo}. The app does not offer Change Customer on an invoiced work order → Blocked (Screenshot 1)**',
     'Production behaves the same today (Screenshots 2, 3). This is the same open question as the other invoiced Change Customer tests (asked 9 Dec 2026); waiting for the QA lead\'s decision; no ticket.',
     f'Step 1: work order {wo} opens, Invoiced, for "{cust}" → Verified/Passed (Screenshot 1)']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

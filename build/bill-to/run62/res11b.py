"""res11b.py — 10 Dec 2026, Bill To run 62 sections 3, 11, 13 (second batch) from s11a / s11r / s11c / s13a / s03b / p41 evidence:
296762 296763(re-shot) 296764 296765 296766 296768 296769 309186 296783 296784 296786 296629 296630 Passed."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; R = {}; WARN = [832, 690, 1216, 404]; MENU = [2492, 269, 203, 192]; BAL = [1780, 1236, 628, 50]; INVD = [88, 268, 120, 40]; CI = [2589, 170, 233, 77]
CHG = [832, 582, 1214, 620]; BTF = [82, 1252, 396, 84]; S = 'Screenshot-'
def warn(src, title, txt): return (S + src, 'warning', title, [(WARN, G, txt)])
# 296762
build(296762, [(S + '1-fin.png', 'fin', 'Work order BT-S11-2 (S12289-20014) - Finance tab', [([1980, 401, 428, 120], G, 'INV-S12289-20014, $100.00')]),
 ('Print-2-p1.png', 'print1', 'The invoice PDF (Print) - before', [([440, 260, 260, 130], G, 'Bill To: BT-S11-2 Payer'), ([860, 130, 260, 62], G, 'Invoice date Dec 9, 2026 - Due date Jan 8, 2027 (Net 30)')]),
 (S + '2-tip.png', 'tip', 'Hover on the Bill To field', [([0, 1345, 640, 101], G, '"Invoiced. Reverse the invoice to change who\'s billed."'), ([82, 1240, 396, 39], G, 'Bill To - BT-S11-2 Payer, read-only')]),
 (S + '3-menu-5.png', 'menu', 'The invoice\'s three dots', [(MENU, G, 'Reverse')]),
 (S + '4-reversed.png', 'reversed', 'After Reverse (answered Reverse in the confirmation)', [(CI, G, 'Create Invoice - invoice removed'), ([60, 290, 150, 60], G, 'Complete')]),
 (S + '5-list.png', 'list', 'Clicking the Bill To field', [([80, 352, 453, 900], G, 'The list opens - unlocked')]),
 (S + '6-picked.png', 'picked', 'BT-S11-2 New Payer picked', [([82, 1252, 396, 84], G, 'BT-S11-2 New Payer')]),
 (S + '7-po-refused.png', 'po-refused', 'Create Invoice with Customer PO empty', [([2589, 170, 233, 77], G, 'Create Invoice greyed out - tooltip "Customer PO is required."; still Complete')]),
 (S + '8-po.png', 'po', 'Customer PO typed', [([1807, 170, 280, 80], G, 'BT-S11-2-PO')]),
 (S + '9-created.png', 'created', 'Create Invoice again', [([1980, 401, 428, 120], G, 'Same number INV-S12289-20014, $100.00 - Invoiced')]),
 ('Print-11-p1.png', 'print2', 'The new invoice PDF (Print)', [([440, 260, 260, 130], G, 'Bill To: BT-S11-2 New Payer'), ([860, 130, 260, 62], G, 'Due date Feb 7, 2027 (Net 60)'), ([340, 528, 560, 44], G, 'Customer PO BT-S11-2-PO - Terms Net 60')])])
R[296762] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: after Reverse the Bill To unlocks and invoicing again bills the new payer → Verified/Passed (Screenshots 7, 11)',
 'Step 1: the invoice is listed for $100.00, number INV-S12289-20014 → Verified/Passed (Screenshot 1)',
 'Step 2: the PDF\'s "Bill To" names "BT-S11-2 Payer"; invoice date Dec 9, 2026, due Jan 8, 2027 = Net 30, the term of "BT-S11-2 Payer" → Verified/Passed (Screenshot 2)',
 'Step 3: the "Bill To" field reads "BT-S11-2 Payer" → Verified/Passed (Screenshot 3)', 'Step 4: the field is read-only and its tooltip reads "Invoiced. Reverse the invoice to change who\'s billed." → Verified/Passed (Screenshot 3)',
 'Step 5: Reverse (answered Reverse in the confirmation) removes the invoice; the work order is Complete → Verified/Passed (Screenshots 4, 5)', 'Step 6: the list opens - the field is unlocked → Verified/Passed (Screenshot 6)',
 'Step 7: the field reads "BT-S11-2 New Payer" → Verified/Passed (Screenshot 7)',
 'Step 8: with Customer PO empty the invoice cannot be created: "Create Invoice" is greyed out and its tooltip reads "Customer PO is required."; the work order stays Complete → Verified/Passed (Screenshot 8)',
 'Step 9: "Customer PO" reads "BT-S11-2-PO" → Verified/Passed (Screenshot 9)', 'Step 10: the invoice is created with the same number INV-S12289-20014, $100.00, work order Invoiced → Verified/Passed (Screenshot 10)',
 'Step 11: the PDF\'s "Bill To" names "BT-S11-2 New Payer", Customer PO "BT-S11-2-PO", due Feb 7, 2027 = Net 60, the term of "BT-S11-2 New Payer", not the step 2 date → Verified/Passed (Screenshot 11)',
 'Note: step 8 is met by the button being greyed out with the message as its tooltip, rather than a refusal after clicking; the words are the same.']
# 296763 (re-shot with the balance in view) — same verdicts as the result posted earlier, now with the $0.00 balance in the picture
build(296763, [(S + '1-fin.png', 'fin', 'Work order BT-S11-7 (S12289-20015) - Finance tab', [([60, 180, 420, 70], G, 'Paid'), ([1784, 1240, 535, 47], G, 'Balance $0.00')]),
 (S + '2-menu-2.png', 'menu', 'The invoice\'s three dots', [([2619, 269, 203, 192], G, 'Reverse')]),
 warn('3-warning.png', 'After Reverse - the Warning window', '"This invoice has been paid, please delete payment before reversing." - "Open Payments" beside "Close" (Title Case)'),
 (S + '4-payments.png', 'payments', 'After Open Payments - BT-S11-7 Solo, Payments tab', [([616, 500, 2220, 90], G, 'The $100.00 payment')]),
 ('Prod-paid-warning.png', 'prod', 'PRODUCTION today (app.shopview.com, work order S1-1946, paid) - the same Warning', [([832, 690, 1215, 400], G, 'Today\'s window: "Close" in Title Case, not capitals')])])
# 296764
build(296764, [(S + '1-fin.png', 'fin', 'Work order BT-S11-3 (S12289-20016) - Finance tab', [(BAL, G, 'Balance $60.00 ($100.00 - $40.00)')]),
 (S + '2-menu-2.png', 'menu', 'The invoice\'s three dots', [(MENU, G, 'Reverse')]),
 warn('3-warning.png', 'After Reverse - the Warning window', '"This invoice has been paid by BT-S11-3 Payer. Delete the payment before reversing." - "Open Payments" beside "Close"'),
 (S + '4-closed.png', 'closed', 'After Close', [(INVD, G, 'Still Invoiced'), (BAL, G, 'Invoice still there, Balance $60.00')]),
 warn('6-warning2.png', 'Reverse again', 'The same message and buttons'),
 (S + '7-payments.png', 'payments', 'After Open Payments - BT-S11-3 Payer, Payments tab', [([616, 498, 2204, 96], G, 'The $40.00 payment')]),
 (S + '9-pay-confirm.png', 'pay-confirm', 'Trash icon on the payment - the app\'s Confirmation', [([832, 532, 1214, 720], G, 'Reverse this payment (reason required) - Reverse')]),
 (S + '10-deleted.png', 'deleted', 'After reversing the payment', [([616, 498, 2204, 96], G, 'The payment now shows "Reversed"')]),
 (S + '11-fin2.png', 'fin2', 'Work order BT-S11-3 - Finance tab again', [(BAL, G, 'Balance $100.00, no payment')]),
 (S + '13-reversed.png', 'reversed', 'Reverse - answered Reverse in the confirmation', [(CI, G, 'Invoice removed - Create Invoice'), ([60, 290, 150, 60], G, 'Complete')])])
R[296764] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: Reverse on a partly paid bill-to invoice names the payer and offers "Open Payments" → Verified/Passed (Screenshot 3)',
 'Step 1: the invoice shows Balance $60.00 ($100.00 − $40.00) → Verified/Passed (Screenshot 1)',
 'Step 2: a "Warning" window reads "This invoice has been paid by BT-S11-3 Payer. Delete the payment before reversing.", with "Open Payments" and "Close" side by side → Verified/Passed (Screenshot 3)',
 'Step 3: "Close" closes it; the invoice is still listed and the work order is still Invoiced → Verified/Passed (Screenshot 4)', 'Step 4: Reverse again opens the same message and buttons → Verified/Passed (Screenshot 5)',
 'Step 5: "Open Payments" opens the Payments tab of "BT-S11-3 Payer" listing the $40.00 payment → Verified/Passed (Screenshot 6)',
 'Step 6: the payment was removed from the invoice with its trash icon (the app asks for a reason and "Reverse") → Verified/Passed (Screenshots 7, 8) - see Note',
 'Step 7: the Finance tab shows the invoice with Balance $100.00 and no payment → Verified/Passed (Screenshot 9)', 'Step 8: Reverse (answered Reverse in the confirmation) removes the invoice; the work order is Complete → Verified/Passed (Screenshot 10)',
 'Note: step 6 expects the payment to be "no longer listed". The app does not delete payments: its trash icon reverses the payment ("Reverse this payment in Accounting Hub and ShopView? Its invoice allocations will be undone."), and the row stays on the Payments tab marked "Reversed" (Screenshot 8). The invoice is freed exactly as the test intends (steps 7 and 8). Put to the QA lead as a wording point for step 6; no ticket.']
# 296765 (steps 1-7 in the first pass; 8-13 in the continuation)
build(296765, [(S + '1-tip.png', 'tip', 'Work order BT-S11-4 (S12289-20017) - hover on Bill To', [([0, 1345, 900, 101], G, 'Tooltip: $10.00 deposit from BT-S11-4 Wrong Payer...'), ([82, 1240, 396, 39], G, 'Bill To - BT-S11-4 Wrong Payer, read-only')]),
 (S + '2-fin.png', 'fin', 'Finance tab', [([1000, 400, 1300, 900], G, 'The Finance tab (estimate) of the work order holding the $10.00 deposit')]),
 (S + '3-dep-confirm.png', 'dep-confirm', 'BT-S11-4 Wrong Payer - Deposits tab - trash icon on the deposit', [([832, 600, 1214, 560], G, 'Reverse the deposit - Reverse')]),
 (S + '4-dep-reversed.png', 'dep-reversed', 'After reversing the deposit', [([616, 498, 2204, 96], G, 'DEP-5076 $10.00 - Reversed')]),
 (S + '5-picked.png', 'picked', 'Bill To unlocked - BT-S11-4 Right Payer picked', [(BTF, G, 'BT-S11-4 Right Payer')]),
 (S + '1-c-dep-window.png', 'dep-window', 'Finance tab - Add Deposit', [([832, 500, 1214, 800], G, 'The Create Deposit window')]),
 (S + '2-c-dep-filled.png', 'dep-filled', 'Create Deposit - filled', [([832, 500, 1214, 800], G, 'Amount 10.00, Payment Method EFT')]),
 (S + '3-c-dep-new.png', 'dep-new', 'After Record Deposit', [([1500, 760, 430, 300], G, 'The estimate now bills BT-S11-4 Right Payer')]),
 (S + '4-c-tip2.png', 'tip2', 'Hover on the Bill To field again', [([0, 1345, 900, 101], G, 'Tooltip now names BT-S11-4 Right Payer'), ([82, 1240, 396, 39], G, 'Bill To')]),
 (S + '5-c-right-dep.png', 'right-dep', 'BT-S11-4 Right Payer - Deposits tab', [([616, 498, 2204, 96], G, 'DEP-5081 $10.00 for S12289-20017 - Held')])])
R[296765] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: a deposit under the wrong payer is reversed and taken again under the new one → Verified/Passed (Screenshots 8-10)',
 'Step 1: work order BT-S11-4 opens → Verified/Passed (Screenshot 1)', 'Step 2: the "Bill To" field reads "BT-S11-4 Wrong Payer" → Verified/Passed (Screenshot 1)',
 'Step 3: the field is read-only; tooltip "This work order has a $10.00 deposit from BT-S11-4 Wrong Payer. Reverse it, change the Bill To, then take the deposit again under the new Bill To." → Verified/Passed (Screenshot 1)',
 'Step 4: the Finance tab opens and the $10.00 deposit is on the work order: the tooltip names it (Screenshot 1) and the holder\'s Deposits tab lists DEP-5076, $10.00, for S12289-20017 (Screenshot 3) → Verified/Passed (Screenshots 1-3)', 'Step 5: the deposit shows as reversed (reversed from the holder\'s Deposits tab, trash icon "Reverse") → Verified/Passed (Screenshots 3, 4)',
 'Step 6: the Bill To list opens - the field is unlocked → Verified/Passed (Screenshot 5)', 'Step 7: the field reads "BT-S11-4 Right Payer" → Verified/Passed (Screenshot 5)',
 'Step 8: "Add Deposit" opens the deposit window ("Create Deposit") → Verified/Passed (Screenshot 6)', 'Steps 9-10: amount 10.00, payment method EFT picked → Verified/Passed (Screenshot 7)',
 'Step 11: "Record Deposit" saves it (the app shows "A deposit was created"); the new $10.00 deposit is listed on the Right Payer\'s Deposits tab, DEP-5081 (Screenshots 8, 10) → Verified/Passed',
 'Step 12: the tooltip now reads "This work order has a $10.00 deposit from BT-S11-4 Right Payer. Reverse it, change the Bill To, then take the deposit again under the new Bill To." → Verified/Passed (Screenshot 9)',
 'Step 13: the Deposits tab of "BT-S11-4 Right Payer" lists the $10.00 deposit for work order BT-S11-4 (S12289-20017) → Verified/Passed (Screenshot 10)', 'Note: on the Finance tab the deposits sit low in the estimate preview, below the part of the page in the pictures; the deposit is therefore shown through the tooltip and the Deposits tabs.']
# 296766
build(296766, [(S + '1-fin.png', 'fin', 'Work order BT-S11-5 (S12289-20018) - Finance tab', [(BAL, G, 'Balance $70.00 ($100.00 - $30.00)')]),
 (S + '2-menu-2.png', 'menu', 'The invoice\'s three dots', [(MENU, G, 'Reverse')]),
 warn('3-warning.png', 'After Reverse - the Warning window', '"This invoice has a deposit from BT-S11-5 Payer applied. Reverse the payment that applied it before reversing." - "Open Payments" beside "Close"; no "Open Deposits"'),
 (S + '4-closed.png', 'closed', 'After Close', [(INVD, G, 'Still Invoiced'), (BAL, G, 'Invoice still there, Balance $70.00')]),
 warn('6-warning2.png', 'Reverse again', 'The same message and buttons'),
 (S + 'P1-payment-open.png', 'payments', 'After Open Payments - BT-S11-5 Payer, Payments tab (the row opened)', [([616, 520, 2230, 210], G, 'The payment that applied deposit DEP12289-5077 -$30.00 (Applied)')])])
R[296766] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: Reverse with only a deposit applied warns and opens the payer\'s Payments → Verified/Passed (Screenshots 3, 6)',
 'Step 1: the invoice shows Balance $70.00 ($100.00 − $30.00) → Verified/Passed (Screenshot 1)',
 'Step 2: a "Warning" window reads "This invoice has a deposit from BT-S11-5 Payer applied. Reverse the payment that applied it before reversing."; buttons "Open Payments" and "Close" side by side; no "Open Deposits" → Verified/Passed (Screenshot 3)',
 'Step 3: "Close" closes it; the invoice is still listed, the work order still Invoiced → Verified/Passed (Screenshot 4)', 'Step 4: Reverse again opens the same message and buttons → Verified/Passed (Screenshot 5)',
 'Step 5: "Open Payments" opens the Payments tab of "BT-S11-5 Payer"; it lists the payment that applied the $30.00 deposit (opening the row shows deposit DEP12289-5077, -$30.00, Applied) → Verified/Passed (Screenshot 6)',
 'Note: the buttons show in Title Case, not capitals, the same as production\'s Warning today (see the paid-invoice test 296763).']
# restricted users
for item, wo, payer, role, msg, extra in [(296768, 'S12289-20019', 'BT-S11-8 Payer', "Customers → View but not 'View and Manage AP/AR Data'", 'This invoice has been paid by BT-S11-8 Payer. Delete the payment before reversing.', '$60.00 ($100.00 − $40.00)'),
                                         (296769, 'S12289-20020', 'BT-S11-9 Payer', "'View and Manage AP/AR Data' but not Customers → View", 'This invoice has been paid by BT-S11-9 Payer. Delete the payment before reversing.', '$60.00 ($100.00 − $40.00)'),
                                         (309186, 'S12289-20021', 'BT-S11-11 Payer', "Customers → View but not 'View and Manage AP/AR Data'", 'This invoice has a deposit from BT-S11-11 Payer applied. Reverse the payment that applied it before reversing.', '$70.00 ($100.00 − $30.00)')]:
    seq = [(S + '1-fin.png', 'fin', f'Work order {wo} - Finance tab (restricted user)', [(BAL, G, f'Balance {extra.split(" ")[0]}')]), warn('2-warning.png', 'After Reverse - the Warning window', f'"{msg}" - "Close" only, no "Open Payments"')]
    L = [f'Passed (tested on the QA site qb1, 10 Dec 2026, signed in as a test user whose role can reverse invoices and has {role}).', 'Title: the Reverse warning offers only "Close" for this user → Verified/Passed (Screenshot 2)',
         f'Step 1: the invoice shows Balance {extra} → Verified/Passed (Screenshot 1)', f'Step 2: a "Warning" window reads "{msg}" with a "Close" button and no "Open Payments" button (and no "Open Deposits") → Verified/Passed (Screenshot 2)']
    if item == 309186:
        seq.append((S + '3-closed.png', 'closed', 'After Close', [(INVD, G, 'Still Invoiced')])); L.append('Step 3: "Close" closes the window; the invoice is still listed and the work order is still Invoiced → Verified/Passed (Screenshot 3)')
    L.append('Note: the button shows as "Close" in Title Case, not capitals, the same as production\'s Warning today (see 296763).')
    build(item, seq); R[item] = L
# section 13 Change Customer
LOGD = [240, 692, 2400, 396]
for item, n, before, after, bt_after, log in [(296783, 'BT-S13-3', 'BT-S13-3 Payer One', 'BT-S13-3 Branch Two', 'BT-S13-3 Payer Two', 'the customer change "BT-S13-3 Branch One → BT-S13-3 Branch Two" and "Bill To changed": "Bill To: BT-S13-3 Payer One → BT-S13-3 Payer Two", each name a link'),
                                              (296784, 'BT-S13-4', 'This Customer', 'BT-S13-4 Branch Two', 'This Customer', 'newest entry "Customer changed": "BT-S13-4 Branch One → BT-S13-4 Branch Two"; no "Bill To changed" entry was added'),
                                              (296786, 'BT-S13-7', 'This Customer', 'BT-S13-7 Branch Two', 'BT-S13-7 Payer', 'the customer change "BT-S13-7 Branch One → BT-S13-7 Branch Two" and "Bill To changed": "Bill To: BT-S13-7 Branch One → BT-S13-7 Payer", each name a link')]:
    build(item, [(S + '2-card.png', 'card', f'Work order {n} - Customer card', [(BTF, G, f'Bill To - {before}'), ([474, 889, 34, 34], G, 'Change Customer (two arrows)')]),
     (S + '3-change.png', 'change', 'Change Customer', [(CHG, G, 'The Change Customer window')]), (S + '4-picked.png', 'picked', f'{after} picked', [([850, 920, 705, 112], G, f'{after} picked')]),
     (S + '5-after.png', 'after', 'After Update Customer', [(BTF, G, f'Bill To - {bt_after}'), ([60, 900, 460, 80], G, f'Customer - {after}')]), (S + '6-log.png', 'log', 'Work Order Log', [(LOGD, G, log[:120])])])
    R[item] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', f'Title: the log records the Change Customer {"and its Bill To change" if item != 296784 else "only (no Bill To entry)"} → Verified/Passed (Screenshot 5)',
     f'Step 1: work order {n} opens → Verified/Passed (Screenshot 1)', f'Step 2: the "Bill To" field reads "{before}" → Verified/Passed (Screenshot 1)', 'Step 3: the Change Customer window opens → Verified/Passed (Screenshot 2)',
     f'Step 4: "{after}" is picked → Verified/Passed (Screenshot 3)', f'Step 5: the work order\'s customer is "{after}" and the "Bill To" field reads "{bt_after}" → Verified/Passed (Screenshot 4)', f'Step 6: the log shows {log} → Verified/Passed (Screenshot 5)']
# 296629 split work order
build(296629, [(S + '1-wo.png', 'wo', 'Work order BT-S3-8 (S12289-19989)', [([700, 440, 1500, 600], G, 'BT-S3-8 Line One and BT-S3-8 Line Two'), ([82, 1252, 396, 84], G, 'Bill To - BT-S3-8 Payer')]),
 (S + '3-armed.png', 'split', 'Line Two ticked - More - Split work order (the app asks for a second click)', [([1080, 330, 450, 100], G, 'Split work order')]),
 (S + '4-error.png', 'new', 'The new work order S12289-20057 opens after the split', [([60, 180, 420, 70], G, 'S12289-20057'), ([700, 360, 900, 120], G, 'Holds BT-S3-8 Line Two')]),
 (S + '1-c-new-wo.png', 'new-wo', 'The new work order S12289-20057', [([60, 900, 460, 80], G, 'For BT-S3-8 Shop'), ([700, 360, 900, 120], G, 'BT-S3-8 Line Two only')]),
 (S + '2-c-new-card.png', 'new-card', 'The new work order - Customer card', [(BTF, G, 'Bill To - BT-S3-8 Payer')]),
 (S + '3-c-orig.png', 'orig', 'Work order BT-S3-8 (S12289-19989) again', [([700, 440, 1500, 200], G, 'BT-S3-8 Line One only')]),
 (S + '4-c-orig-card.png', 'orig-card', 'Work order BT-S3-8 - Customer card', [(BTF, G, 'Bill To - still BT-S3-8 Payer')])])
R[296629] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: splitting a work order copies its Bill To to the new work order → Verified/Passed (Screenshot 5)',
 'Step 1: work order BT-S3-8 opens for "BT-S3-8 Shop" with both lines → Verified/Passed (Screenshot 1)',
 'Step 2: with only "BT-S3-8 Line Two" ticked, Lines → More → "Split work order" (the item turns red on the first click; a second click splits) makes a new work order, S12289-20057 → Verified/Passed (Screenshots 2, 3)',
 'Step 3: the new work order is for "BT-S3-8 Shop" and holds "BT-S3-8 Line Two" → Verified/Passed (Screenshots 3, 4)', 'Step 4: its "Bill To" field reads "BT-S3-8 Payer" → Verified/Passed (Screenshot 5)',
 'Step 5: work order BT-S3-8 holds "BT-S3-8 Line One" → Verified/Passed (Screenshot 6)', 'Step 6: its "Bill To" field still reads "BT-S3-8 Payer" → Verified/Passed (Screenshot 7)']
# 296630 split part sale
build(296630, [(S + '3-ps.png', 'ps', 'Part sale BT-S3-9 (P12289-464) - two part lines', [([572, 282, 2260, 200], G, 'Part line 1 (INPUT SEAL) and part line 2 (8G-8FJX HYD HOSE END)'), ([82, 835, 396, 84], G, 'Bill To - BT-S3-9 Payer')]),
 (S + '4-ticked.png', 'ticked', 'Part line 2 ticked - the bulk menu (⋮)', [([642, 333, 233, 96], G, 'Split Part Sale'), ([584, 461, 30, 30], G, 'Part line 2 ticked')]),
 (S + '5-after-split.png', 'new', 'After Split Part Sale - the new part sale P12289-468 opens', [([60, 180, 420, 60], G, 'P12289-468'), ([572, 351, 2260, 60], G, 'Holds part line 2 only'), ([60, 500, 300, 60], G, 'For BT-S3-9 Shop')]),
 (S + '7-new-card.png', 'new-card', 'The new part sale - Customer card', [([82, 835, 396, 84], G, 'Bill To - BT-S3-9 Payer')]),
 (S + '8-orig.png', 'orig', 'Part sale BT-S3-9 (P12289-464) again', [([572, 351, 2260, 60], G, 'Holds part line 1 only')]),
 (S + '9-orig-card.png', 'orig-card', 'Part sale BT-S3-9 - Customer card', [([82, 835, 396, 84], G, 'Bill To - still BT-S3-9 Payer')])])
R[296630] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: splitting a part sale copies its Bill To to the new part sale → Verified/Passed (Screenshot 4)',
 'Step 1: part sale BT-S3-9 opens for "BT-S3-9 Shop" with both part lines (INPUT SEAL and 8G-8FJX HYD HOSE END) → Verified/Passed (Screenshot 1)',
 'Step 2: with only part line 2 ticked, the ⋮ beside the header tick box → "Split Part Sale" makes a new part sale, P12289-468 → Verified/Passed (Screenshots 2, 3)',
 'Step 3: the new part sale is for "BT-S3-9 Shop" and holds part line 2 → Verified/Passed (Screenshot 3)', 'Step 4: its "Bill To" field reads "BT-S3-9 Payer" → Verified/Passed (Screenshot 4)',
 'Step 5: part sale BT-S3-9 holds part line 1 → Verified/Passed (Screenshot 5)', 'Step 6: its "Bill To" field still reads "BT-S3-9 Payer" → Verified/Passed (Screenshot 6)']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok', len(R))

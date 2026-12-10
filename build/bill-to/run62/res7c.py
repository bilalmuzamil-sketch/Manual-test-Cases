"""res7c.py — 10 Dec 2026, Bill To run 62 section 7: results for the five tests whose printed copy is the invoice PDF captured from the print icon
(pdfcap.mjs → pdf/<woId>-1.png): 296688 296689 296704 296706 296715. Pictures renumbered in step order, marks placed by eye."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'; S = json.load(open(D + 'seed07.json'))
CI = [2589, 170, 233, 77]; INVNO = [2030, 405, 385, 105]; DLG = [832, 88, 1216, 1612]; FBT = [1710, 790, 700, 275]; FBT1 = [920, 790, 1300, 260]
PBT = [602, 258, 504, 135]; PCU = [85, 258, 503, 135]; PDUE = [880, 155, 226, 30]; PTERMS = [341, 497, 122, 36]
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(src if src.startswith('/') else f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
P = lambda k: f"{D}pdf/{S[k]['id']}-1.png"; G = 'good'
build(296688, [('Screenshot-1-open.png', 'open', 'Work order BT-S7-1', [([82, 921, 251, 50], G, 'Work order for BT-S7-1 Branch')]),
 ('Screenshot-2-finance.png', 'finance', 'Finance tab', [(CI, G, 'Create Invoice')]),
 ('Screenshot-3-create-3.png', 'created', 'After Create Invoice', [(INVNO, G, 'Invoice INV-S12289-19913 created, dated today')]),
 (P('S7-1'), 'pdf', 'The invoice PDF opened by the print icon', [(PBT, G, 'Bill To - BT-S7-1 Payer, its address and phone 555-0121'), (PDUE, G, 'Due date Jan 8, 2027 = today + 30'), (PTERMS, G, "Terms Net 30 - the payer's term")])])
build(296706, [('Screenshot-1-open.png', 'open', 'Work order BT-S7-4', [([82, 921, 251, 50], G, 'Work order for BT-S7-4 Branch')]),
 ('Screenshot-2-finance.png', 'finance', 'Finance tab', [(CI, G, 'Create Invoice')]),
 ('Screenshot-3-create-3.png', 'created', 'After Create Invoice', [(INVNO, G, 'Invoice INV-S12289-19938 created')]),
 (P('S7-4'), 'pdf', 'The invoice PDF opened by the print icon', [(PBT, G, 'Bill To - BT-S7-4 Payer, BT-S7-4 Payer Road, 555-0142'), (PCU, G, 'BT-S7-4 Branch only in the Customer box')])])
build(296689, [('Screenshot-1-before.png', 'before', 'The invoice before the payer is changed', [(FBT, G, 'Bill To - BT-S7-2 Payer, BT-S7-2 Payer Road, 555-0122')]),
 ('Screenshot-2-edit-1-6.png', 'edit', 'Edit Customer of BT-S7-2 Payer - changed values', [(DLG, G, 'Renamed, new street, phone 555-0172, Net 15')]),
 ('Screenshot-3-saved-1-6.png', 'saved', 'After Save', [([60, 154, 460, 700], G, 'BT-S7-2 Payer Renamed saved')]),
 ('Screenshot-4-after.png', 'after', 'Work order BT-S7-2, Finance tab', [(FBT, G, 'Bill To unchanged')]),
 (P('S7-2'), 'pdf', 'The invoice PDF opened by the print icon, after the change', [(PBT, G, 'Still BT-S7-2 Payer, BT-S7-2 Payer Road, 555-0122'), (PDUE, G, 'Due date still Jan 8, 2027 (30 days, not 15)')])])
build(296704, [('Screenshot-1-create-3.png', 'created', 'Work order BT-S7-3 - after Create Invoice', [(INVNO, G, 'Invoice INV-S12289-19937 created')]),
 (D + 'ev/296704/Screenshot-2-inv1.png', 'inv1', 'The invoice on the Finance tab', [(FBT1, G, 'Bill To - BT-S7-3 Solo, 555-0131')]),
 ('Screenshot-3-cust.png', 'cust', 'Customer page of BT-S7-3 Solo', [([94, 446, 392, 39], G, 'Phone 555-0131')]),
 ('Screenshot-4-edit-6-8.png', 'edit', 'Edit Customer - phone 555-0132', [(DLG, G, 'Phone changed to 555-0132')]),
 ('Screenshot-5-saved-6-8.png', 'saved', 'After Save', [([60, 154, 460, 700], G, 'Phone 555-0132 saved')]),
 (P('S7-3'), 'pdf', 'The invoice PDF opened by the print icon, after the change', [(PBT, G, 'Still 555-0131, not 555-0132')])])
build(296715, [('Tab2-1-tab2.png', 'tab2', 'Second tab - work order BT-S7-27', [([82, 1240, 396, 80], G, 'Bill To - BT-S7-27 First Payer')]),
 ('Tab2-2-picked.png', 'picked', 'Second tab - Bill To picked', [([82, 1240, 396, 80], G, 'Bill To - BT-S7-27 Second Payer')]),
 ('Screenshot-1-tab1.png', 'tab1', 'First tab, not reloaded', [(CI, G, 'Still shows Create Invoice')]),
 ('Screenshot-2-create-4.png', 'created', 'First tab - after Create Invoice', [(INVNO, G, 'Invoice created - no message asking to reload')]),
 (P('S7-27'), 'pdf', 'The invoice PDF opened by the print icon', [(PBT, G, 'Bill To - BT-S7-27 Second Payer')]),
 ('Screenshot-4-invoices.png', 'invoices', 'Invoices tab of BT-S7-27 Second Payer', [([1290, 527, 183, 39], G, "Work order BT-S7-27's invoice listed")])])
H = 'Passed (tested on the QA site qb1, 9 Dec 2026).'
R = {296688: [H, "Title: a new invoice prints the payer's details and the due date from its credit term → Verified/Passed (Screenshot 4)",
 'Step 1: work order BT-S7-1 opens for "BT-S7-1 Branch" → Verified/Passed (Screenshot 1)', 'Step 2: the Finance tab shows "Create Invoice" → Verified/Passed (Screenshot 2)',
 'Step 3: the invoice INV-S12289-19913 is created, dated Dec 9, 2026 (today) → Verified/Passed (Screenshot 3)',
 'Step 4: the printed "Bill To" block shows "BT-S7-1 Payer", "BT-S7-1 Payer Road", Calgary and 555-0121 - not the branch\'s details; the due date is Jan 8, 2027, today + 30 days from the payer\'s Net 30 term (the branch\'s COD would make it due today) → Verified/Passed (Screenshot 4)'],
296706: [H, "Title: the modern invoice's Bill To block prints the payer's name, address and phone → Verified/Passed (Screenshot 4)",
 'Step 1: work order BT-S7-4 opens for "BT-S7-4 Branch" → Verified/Passed (Screenshot 1)', 'Step 2: the Finance tab shows "Create Invoice" → Verified/Passed (Screenshot 2)', 'Step 3: the invoice INV-S12289-19938 is created → Verified/Passed (Screenshot 3)',
 'Step 4: the modern document\'s "Bill To" block shows "BT-S7-4 Payer", "BT-S7-4 Payer Road", Calgary and 555-0142 - not "BT-S7-4 Branch" or its road → Verified/Passed (Screenshot 4)'],
296689: [H, 'Title: later changes to the payer do not change an existing invoice → Verified/Passed (Screenshot 5)',
 'Before step 1: the invoice shows "BT-S7-2 Payer", "BT-S7-2 Payer Road", 555-0122, due Jan 8, 2027 (Net 30) (Screenshot 1)',
 'Steps 1 to 6: in Edit Customer the payer is renamed "BT-S7-2 Payer Renamed", Address 1 "BT-S7-2 New Street", phone 555-0172, Credit Terms Net 15 → Verified/Passed (Screenshot 2)',
 'Step 7: the window closes and the customer page shows "BT-S7-2 Payer Renamed" → Verified/Passed (Screenshot 3)', 'Steps 8 and 9: work order BT-S7-2 opens and the Finance tab shows the invoice → Verified/Passed (Screenshot 4)',
 'Step 10: the printed "Bill To" block still shows "BT-S7-2 Payer", "BT-S7-2 Payer Road" and 555-0122, not the new name, street or phone; the due date is still Jan 8, 2027 (30 days), not 15 → Verified/Passed (Screenshot 5)'],
296704: [H, 'Title: a self-billed invoice keeps the phone it was created with → Verified/Passed (Screenshot 6)',
 'Steps 1 to 3: work order BT-S7-3 opens for "BT-S7-3 Solo" and the invoice INV-S12289-19937 is created → Verified/Passed (Screenshot 1)',
 'Step 4: the "Bill To" block shows "BT-S7-3 Solo" with 555-0131 → Verified/Passed (Screenshot 2)', 'Step 5: the customer page shows 555-0131 → Verified/Passed (Screenshot 3)',
 'Steps 6 and 7: the Edit Customer window opens and the phone field shows 555-0132 → Verified/Passed (Screenshot 4)', 'Step 8: the window closes and the customer page shows 555-0132 → Verified/Passed (Screenshot 5)',
 'Steps 9 to 11: the printed invoice\'s "Bill To" block still shows 555-0131, not 555-0132 → Verified/Passed (Screenshot 6)'],
296715: [H, 'Title: Create Invoice on an old page bills the Bill To picked in another tab → Verified/Passed (Screenshots 4, 5)',
 'Step 1: in the second tab "Bill To" reads "BT-S7-27 First Payer" → Verified/Passed (Screenshot 1)', 'Step 2: "Bill To" reads "BT-S7-27 Second Payer" → Verified/Passed (Screenshot 2)',
 'Step 3: the first tab still shows the Finance tab with "Create Invoice" → Verified/Passed (Screenshot 3)', 'Step 4: the invoice is created; no message asks to reload → Verified/Passed (Screenshot 4)',
 'Step 5: the printed "Bill To" block names "BT-S7-27 Second Payer", not "BT-S7-27 First Payer" → Verified/Passed (Screenshot 5)', "Step 6: work order BT-S7-27's invoice is listed on the Invoices tab of \"BT-S7-27 Second Payer\" → Verified/Passed (Screenshot 6)"]}
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

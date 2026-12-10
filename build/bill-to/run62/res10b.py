"""res10b.py — 10 Dec 2026, Bill To run 62 section 10 (Receivables follow the Bill To), from s10a-r2: 296750 296751 296755 Passed."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; R = {}; S = 'Screenshot-'; ROW = [616, 498, 2204, 96]; EMPTY = [600, 540, 2230, 120]; DLG = [832, 450, 1214, 900]
build(296750, [(S + '1-payer-inv.png', 'payer-inv', 'BT-S10-1 Payer - Invoices tab', [(ROW, G, 'S12289-19994 - Customer BT-S10-1 Branch - Total and Balance $210.00')]),
 (S + '3-branch-inv.png', 'branch-inv', 'BT-S10-1 Branch - Invoices tab', [(EMPTY, G, 'S12289-19994 not listed (nothing to pay from this side)')]),
 (S + '5-aging.png', 'aging', 'A/R Aging Summary, as of 12/09/2026 (today)', [([556, 897, 2264, 96], G, 'BT-S10-1 Payer - $210.00 under Current'), ([556, 830, 2264, 60], G, 'The row above is BT-P14 Probe: no BT-S10-1 Branch row (it would sit here, A to Z)')]),
 ('Statement-4-p1.png', 'stmt-payer', 'Statement of BT-S10-1 Payer (Print statement)', [([100, 490, 990, 75], G, 'Invoice S12289-19994 - $210.00'), ([820, 310, 270, 45], G, 'Total due $210.00')]),
 (S + '4-branch-stmt.png', 'stmt-branch', 'BT-S10-1 Branch - Invoices tab', [([2120, 285, 95, 85], G, 'Print statement is switched off - nothing to print')])])
R[296750] = ['Passed (tested on the QA site qb1, 10 Dec 2026, Fort Worth Fleet Center).', 'Title: an invoice billed to the payer sits on the payer\'s tab, A/R Aging and statement → Verified/Passed (Screenshots 1, 3, 4)',
 'Step 1: work order BT-S10-1\'s invoice (S12289-19994) is listed on "BT-S10-1 Payer" with Total $210.00 and Balance $210.00; the "Customer" column reads "BT-S10-1 Branch" → Verified/Passed (Screenshot 1)',
 'Step 2: the invoice is not listed on the tab of "BT-S10-1 Branch" → Verified/Passed (Screenshot 2)',
 'Step 3: A/R Aging: the row of "BT-S10-1 Payer" shows $210.00 under Current (today\'s invoices); "BT-S10-1 Branch" has no row → Verified/Passed (Screenshot 3)',
 'Step 4: the statement of "BT-S10-1 Payer" lists invoice S12289-19994 for $210.00, total due $210.00 → Verified/Passed (Screenshot 4)',
 'Step 5: "BT-S10-1 Branch" has nothing to show: its "Print statement" button is switched off → Verified/Passed (Screenshot 5)']
build(296751, [(S + '1-finance.png', 'finance', 'Work order BT-S10-2 (S12289-19995) - Finance tab', [([2356, 170, 214, 71], G, 'Add Deposit - no deposit yet')]),
 (S + '2-dialog.png', 'dialog', 'Add Deposit', [(DLG, G, 'The Create Deposit window')]), (S + '3-filled.png', 'filled', 'Create Deposit - filled', [(DLG, G, 'Amount 50.00, payment method picked')]),
 (S + '4-saved.png', 'saved', 'After Record Deposit', [([2194, 1698, 400, 67], G, '"A deposit was created"')]),
 (S + '5-tooltip.png', 'tooltip', 'Hover on the Bill To field', [([0, 1357, 900, 140], G, 'Tooltip: $50.00 deposit from BT-S10-2 Payer...'), ([82, 1252, 396, 39], G, 'Bill To - BT-S10-2 Payer, read-only')]),
 (S + '6-payer-dep.png', 'payer-dep', 'BT-S10-2 Payer - Deposits tab', [(ROW, G, 'DEP-5080 $50.00 for S12289-19995 - Held')]),
 (S + '7-branch-dep.png', 'branch-dep', 'BT-S10-2 Branch - Deposits tab', [(EMPTY, G, 'Not listed')])])
R[296751] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: a deposit lands on the account of the Bill To at the time it is taken → Verified/Passed (Screenshots 6, 7)',
 'Step 1: the Finance tab shows no deposit → Verified/Passed (Screenshot 1)', 'Step 2: "Add Deposit" opens the deposit window → Verified/Passed (Screenshot 2)',
 'Steps 3-4: the amount reads 50.00 and a payment method is picked → Verified/Passed (Screenshot 3)', 'Step 5: "Record Deposit" saves the $50.00 deposit (the app shows "A deposit was created"); it is listed on the payer\'s Deposits tab → Verified/Passed (Screenshots 4, 6)', 'Note: on the Finance tab the deposit sits low in the estimate preview, below the part of the page in the picture; it is shown through the message and the Deposits tab.',
 'Step 6: the "Bill To" field reads "BT-S10-2 Payer" → Verified/Passed (Screenshot 5)',
 'Step 7: the field is read-only; tooltip "This work order has a $50.00 deposit from BT-S10-2 Payer. Reverse it, change the Bill To, then take the deposit again under the new Bill To." → Verified/Passed (Screenshot 5)',
 'Step 8: the Deposits tab of "BT-S10-2 Payer" lists the $50.00 deposit for work order BT-S10-2 (S12289-19995) → Verified/Passed (Screenshot 6)',
 'Step 9: the Deposits tab of "BT-S10-2 Branch" does not list it → Verified/Passed (Screenshot 7)']
build(296755, [(S + '1-tab.png', 'tab', 'BT-S10-6 Payer - Invoices tab', [([616, 402, 2204, 96], G, '"Customer" column after "No." and before "Memo"'), ([616, 594, 2204, 96], G, 'BT-S10-6-1: BT-S10-6 Branch'), ([616, 498, 2204, 96], G, 'BT-S10-6-2 (self-billed): blank')]),
 (S + '2-search.png', 'search', 'Searched for BT-S10-6-2\'s invoice number', [([616, 402, 2204, 190], G, 'Only BT-S10-6-2, Customer column still shown, blank')]),
 (S + '3-cleared.png', 'cleared', 'Search cleared', [([616, 498, 2204, 192], G, 'Both invoices listed again')]),
 (S + '5-renamed.png', 'renamed', 'Edit Customer of BT-S10-6 Branch', [([850, 212, 1148, 112], G, 'Name: BT-S10-6 Branch Renamed')]),
 (S + '6-saved.png', 'saved', 'After Save', [([60, 154, 460, 120], G, 'BT-S10-6 Branch Renamed')]),
 (S + '7-after.png', 'after', 'BT-S10-6 Payer - Invoices tab again', [([616, 594, 2204, 96], G, 'Still "BT-S10-6 Branch" - the name saved on the invoice')])])
R[296755] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: the payer\'s Invoices tab Customer column keeps the name saved on the invoice → Verified/Passed (Screenshot 6)',
 'Step 1: a "Customer" column shows right after "No." and before "Memo"; BT-S10-6-1\'s row reads "BT-S10-6 Branch", BT-S10-6-2\'s row is blank → Verified/Passed (Screenshot 1)',
 'Step 2: searching for BT-S10-6-2\'s invoice number lists only it; the "Customer" column still shows, blank on that row → Verified/Passed (Screenshot 2)', 'Step 3: clearing the search lists both again → Verified/Passed (Screenshot 3)',
 'Steps 4-6: the customer page of "BT-S10-6 Branch" opens, Edit Customer opens, the name field reads "BT-S10-6 Branch Renamed" → Verified/Passed (Screenshot 4)',
 'Step 7: the window closes and the page shows "BT-S10-6 Branch Renamed" → Verified/Passed (Screenshot 5)',
 'Step 8: BT-S10-6-1\'s row still reads "BT-S10-6 Branch" under "Customer", not "BT-S10-6 Branch Renamed" → Verified/Passed (Screenshot 6)']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

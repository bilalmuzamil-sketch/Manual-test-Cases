"""res20.py — 10 Dec 2026, Bill To run 62 section 20 (Totals and balances follow the Bill To): 296838 296840 Passed (s20a + rp.mjs report pictures)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; R = {}; S = 'Screenshot-'; ROW = [616, 498, 2204, 96]; R1 = [556, 417, 2264, 96]; R2 = [556, 513, 2264, 96]; TD = [820, 310, 270, 45]
build(296838, [(S + '1-payer.png', 'payer', 'BT-TOT-1 Payer - Invoices tab', [([616, 594, 2204, 96], G, 'BT-TOT-1-1: $210.00 - Customer BT-TOT-1 Branch'), (ROW, G, 'BT-TOT-1-2: $95.50 - Customer blank')]),
 (S + '2-branch.png', 'branch', 'BT-TOT-1 Branch - Invoices tab', [(ROW, G, 'Only BT-TOT-1-3: Balance $40.00')]),
 (S + 'R-aging.png', 'aging', 'A/R Aging Summary as of 12/09/2026 (today), Customer filter: the two BT-TOT-1 customers', [(R1, G, 'BT-TOT-1 Branch - $40.00'), (R2, G, 'BT-TOT-1 Payer - $305.50')]),
 ('Statement-4-p1.png', 'stmt-payer', 'Statement of BT-TOT-1 Payer', [([100, 490, 990, 160], G, 'The BT-TOT-1-1 and BT-TOT-1-2 invoices'), (TD, G, 'Total due $305.50')]),
 ('Statement-5-p1.png', 'stmt-branch', 'Statement of BT-TOT-1 Branch', [([100, 490, 990, 75], G, 'Only the BT-TOT-1-3 invoice'), (TD, G, 'Total due $40.00')])])
R[296838] = ['Passed (tested on the QA site qb1, 10 Dec 2026, Fort Worth Fleet Center).', 'Title: the payer\'s balance matches on its Invoices tab, A/R Aging and statement → Verified/Passed (Screenshots 1, 3, 4)',
 'Step 1: BT-TOT-1-1\'s invoice ($210.00, Customer "BT-TOT-1 Branch") and BT-TOT-1-2\'s ($95.50, Customer blank) are listed: $305.50 together → Verified/Passed (Screenshot 1)',
 'Step 2: only BT-TOT-1-3\'s invoice is listed on "BT-TOT-1 Branch", Balance $40.00 → Verified/Passed (Screenshot 2)',
 'Step 3: A/R Aging shows "BT-TOT-1 Payer" $305.50 and "BT-TOT-1 Branch" $40.00 → Verified/Passed (Screenshot 3)',
 'Step 4: the payer\'s statement lists the BT-TOT-1-1 and BT-TOT-1-2 invoices, total due $305.50 → Verified/Passed (Screenshot 4)', 'Step 5: the branch\'s statement lists only BT-TOT-1-3\'s invoice, total due $40.00 → Verified/Passed (Screenshot 5)']
build(296840, [(S + '1-deposits.png', 'deposits', 'BT-TOT-3 Payer - Deposits tab', [(ROW, G, 'DEP-5079 $50.00 for S12289-20050')]),
 (S + '2-fin.png', 'fin', 'Work order BT-TOT-3 (S12289-20050) - Finance tab', [([2589, 170, 233, 77], G, 'Create Invoice')]),
 (S + '3-created.png', 'created', 'After Create Invoice', [([1980, 401, 428, 120], G, 'INV-S12289-20050 created')]),
 (S + '4-inv.png', 'inv', 'BT-TOT-3 Payer - Invoices tab', [(ROW, G, 'Total $210.00, Balance $160.00, Customer BT-TOT-3 Branch - Partially Paid')]),
 (S + 'R-aging.png', 'aging', 'A/R Aging Summary as of 12/09/2026 (today), Customer filter: the BT-TOT-3 customers', [(R1, G, 'BT-TOT-3 Payer - $160.00; no BT-TOT-3 Branch row')]),
 ('Statement-6-p1.png', 'stmt', 'Statement of BT-TOT-3 Payer', [(TD, G, 'Total due $160.00')])])
R[296840] = ['Passed (tested on the QA site qb1, 10 Dec 2026, Fort Worth Fleet Center).', 'Title: a deposit taken under the payer reduces the payer\'s balance everywhere → Verified/Passed (Screenshots 4-6)',
 'Step 1: the $50.00 deposit for work order BT-TOT-3 is listed on the payer\'s Deposits tab → Verified/Passed (Screenshot 1)',
 'Step 2: the Finance tab shows "Create Invoice" (the deposit is the one in Screenshot 1) → Verified/Passed (Screenshots 1, 2)',
 'Step 3: an invoice for $210.00 is created; the $50.00 deposit is applied and its balance reads $160.00 → Verified/Passed (Screenshots 3, 4)',
 'Step 4: the invoice shows Total $210.00 and Balance $160.00, Customer "BT-TOT-3 Branch" → Verified/Passed (Screenshot 4)',
 'Step 5: A/R Aging shows "BT-TOT-3 Payer" $160.00; "BT-TOT-3 Branch" has no row → Verified/Passed (Screenshot 5)', 'Step 6: the statement shows a balance of $160.00 → Verified/Passed (Screenshot 6)',
 'Note: on the Finance tab the deposit and the balance sit low in the invoice preview, below the part of the page in the pictures; the Deposits and Invoices tabs show them.']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

"""res20b.py — 10 Dec 2026, Bill To run 62 section 20: 296841 Passed (Sales By Customer, rp.mjs with the Customer filter, Fort Worth)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; R = {}
build(296841, [('Screenshot-R-sales.png', 'sales', 'Sales By Customer - Date: This month (today\'s invoices), Location Fort Worth Fleet Center, Customer filter: the two BT-TOT-4 customers',
  [([556, 417, 2290, 96], G, 'BT-TOT-4 Branch (2 invoices) - $250.00'), ([556, 513, 2290, 96], G, 'BT-TOT-4 Payer (1 invoice) - $95.50')])])
R[296841] = ['Passed (tested on the QA site qb1, 10 Dec 2026, Fort Worth Fleet Center).', 'Title: Sales by Customer counts a payer-billed invoice as the work customer\'s sale → Verified/Passed (Screenshot 1)',
 'Step 1: "BT-TOT-4 Branch" shows sales of $250.00 from 2 invoices ($210.00 for BT-TOT-4-1 + $40.00 for BT-TOT-4-3) → Verified/Passed (Screenshot 1)',
 'Step 1: "BT-TOT-4 Payer" shows sales of $95.50 from 1 invoice (BT-TOT-4-2 only) - the $210.00 it owes for the branch\'s work is not counted as its sales → Verified/Passed (Screenshot 1)',
 'Note: the report\'s date choice "This month" was used; these customers\' only invoices are today\'s, so the figures are the same as for today. The three work orders were set up with one labour line each instead of a part line (same totals, no tax), so the amounts sit under "Labor Invoiced"; the test is about which customer gets the sale.']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

"""res7.py — 9 Dec 2026, Bill To run 62 section 7 part A: fix the picture marks (header card box, banner, toolbar) and write results/<item>.txt (Rule 148)
for the passes 296693 296694 296695 296701 309181 309182, judged by eye from the pictures and ev/<item>/facts.json. Then: python3 annotate.py <items>."""
import json
H = 'Passed (tested on the QA site qb1, 9 Dec 2026).'
HC = [48, 160, 470, 330]; CI = [2589, 170, 233, 77]
def setm(item, n, marks, title=None, file=None):
    M = json.load(open(f'ev/{item}/marks.json')); e = next((m for m in M if m['n'] == n), None)
    if e is None: e = {'n': n, 'file': file, 'tag': file.split('-', 2)[-1][:-4], 'title': title, 'marks': []}; M.append(e)
    e['marks'] = [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]
    if title: e['title'] = title
    json.dump(sorted(M, key=lambda m: m['n']), open(f'ev/{item}/marks.json', 'w'), indent=1)
P = '/home/user/Manual-test-Cases/build/bill-to/run62/ev/'
setm(296693, 1, [(HC, 'good', 'No Over Limit badge (bills itself)')])
setm(296693, 2, [(HC, 'good', 'Over Limit badge - BT-S7-8 Payer owes $600.00 over its $500.00 limit')])
setm(296693, 3, [(CI, 'good', 'Create Invoice')])
setm(296693, 4, [([2030, 405, 385, 105], 'good', 'Invoice INV-S12289-19920 created'), ([860, 780, 1745, 95], 'good', 'Only the usual payment window - no over-limit warning'), (CI, 'good', 'New Payment replaces Create Invoice')])
setm(296694, 1, [(HC, 'good', 'Over Limit badge - BT-S7-9 Branch owes $400.00 against $100.00')])
setm(296694, 2, [(HC, 'good', 'No Over Limit badge - BT-S7-9 Payer owes $100.00, under $500.00')])
setm(296695, 1, [([572, 248, 2262, 150], 'good', 'Banner naming BT-S7-12 Payer, with Change Bill To'), (HC, 'good', 'Credit Hold badge (BT-S7-12 Branch is on COD)')])
setm(296695, 2, [([572, 282, 1430, 150], 'good', 'Same banner with Change Bill To'), ([1630, 170, 520, 77], 'good', 'Customer PO'), (CI, 'good', 'Create Invoice disabled'), ([2009, 275, 871, 63], 'good', 'Tooltip')])
setm(296695, 3, [([334, 206, 146, 44], 'good', 'Complete'), ([1580, 164, 1250, 90], 'note', 'Live site - a Complete work order has no Add Deposit')], 'Live site today - Complete work order S1-1787, Finance tab', P + '296695/Screenshot-3-prodcomplete.png')
setm(296695, 4, [([334, 206, 142, 44], 'good', 'Approved'), ([1344, 240, 268, 70], 'note', 'Add Deposit shows only before the work is Complete')], 'Live site today - Approved work order S1-915, Finance tab', P + '296695/Screenshot-4-prodapproved.png')
setm(296701, 1, [([572, 248, 2262, 110], 'good', 'This customer is on Credit Hold! - no Change Bill To')])
setm(296701, 2, [(HC, 'good', 'Still Complete - no invoice'), (CI, 'good', 'Create Invoice still offered')])
setm(296701, 3, [(CI, 'good', 'Create Invoice'), ([2176, 278, 704, 58], 'good', 'Cannot invoice this customer. Customer is on Credit Hold'), (HC, 'good', 'Still Complete - no invoice')])
setm(309181, 1, [(HC, 'good', 'Credit Hold badge (BT-S7-31 Branch is on COD)')])
setm(309181, 2, [(HC, 'good', 'No Credit Hold badge (BT-S7-31 Held Branch is on Credit Hold)')])
setm(309182, 1, [(HC, 'good', 'No Over Limit badge')])
setm(309182, 2, [(HC, 'good', 'Over Limit badge - BT-S7-32 Payer owes $600.00 over $500.00')])
R = {
296693: ['Title: the Over Limit badge measures the payer, and invoicing adds no warning → Verified/Passed (Screenshots 1, 2, 4)',
 'Step 1: work order BT-S7-8-2 (S12289-19921, bills itself) shows no "Over Limit" badge → Verified/Passed (Screenshot 1)',
 'Step 2: work order BT-S7-8-1 (S12289-19920, billed to "BT-S7-8 Payer") shows the "Over Limit" badge - the payer owes $600.00 against its $500.00 limit → Verified/Passed (Screenshot 2)',
 'Step 3: the Finance tab shows "Create Invoice" → Verified/Passed (Screenshot 3)',
 'Step 4: the invoice INV-S12289-19920 is created and only the usual payment window opens - no over-limit warning or window on the way → Verified/Passed (Screenshot 4)'],
296694: ['Title: an over-limit customer shows no Over Limit badge when its payer is under limit → Verified/Passed (Screenshot 2)',
 'Step 1: work order BT-S7-9-2 (S12289-19925, bills itself) shows the "Over Limit" badge - "BT-S7-9 Branch" owes $400.00 against its $100.00 limit → Verified/Passed (Screenshot 1)',
 'Step 2: work order BT-S7-9-1 (S12289-19924, billed to "BT-S7-9 Payer") shows no "Over Limit" badge - the payer owes $100.00, under its $500.00 limit → Verified/Passed (Screenshot 2)'],
296695: ['Title: payer on Credit Hold - banner, Credit Hold badge and a disabled Create Invoice → Verified/Passed (Screenshots 1, 2)',
 'Step 1: the banner under the tab bar reads "Cannot invoice. The Bill To customer, BT-S7-12 Payer, is on Credit Hold" with a "Change Bill To" button → Verified/Passed (Screenshot 1)',
 'Step 1: the header shows a "Credit Hold" badge although "BT-S7-12 Branch" is on COD → Verified/Passed (Screenshot 1)',
 'Step 2: the same banner with "Change Bill To" shows on the Finance tab, and the toolbar still shows Customer PO and "Create Invoice" → Verified/Passed (Screenshot 2)',
 'Step 2: "Create Invoice" is disabled → Verified/Passed (Screenshot 2)',
 'Step 3: the tooltip reads "Cannot invoice. The Bill To customer, BT-S7-12 Payer, is on Credit Hold" → Verified/Passed (Screenshot 2)',
 'Note: the test also lists "Add Deposit" on that toolbar, but a Complete work order never offers "Add Deposit" - not here and not on the live site today (Complete work order: no "Add Deposit", Screenshot 3; Approved work order: "Add Deposit" shows, Screenshot 4). The banner does not hide anything; the test wording needs a look.'],
296701: ['Title: a self-billed customer on Credit Hold keeps its own Credit Hold messages → Verified/Passed (Screenshots 1, 3)',
 'Step 1: the banner reads "This customer is on Credit Hold!" and has no "Change Bill To" button → Verified/Passed (Screenshot 1)',
 'Step 2: the Finance tab shows only the invoice preview, "Create Invoice" is still offered and the work order stays Complete - no invoice → Verified/Passed (Screenshot 2)',
 'Step 3: "Create Invoice" is disabled and shows "Cannot invoice this customer. Customer is on Credit Hold"; no invoice is created and the work order stays Complete → Verified/Passed (Screenshot 3)'],
309181: ['Title: a part sale\'s Credit Hold badge describes its payer → Verified/Passed (Screenshots 1, 2)',
 'Step 1: part sale BT-S7-31-1 (P12289-455, billed to "BT-S7-31 Hold Payer") shows a "Credit Hold" badge although "BT-S7-31 Branch" is on COD → Verified/Passed (Screenshot 1)',
 'Step 2: part sale BT-S7-31-2 (P12289-456, billed to "BT-S7-31 Good Payer") shows no "Credit Hold" badge although "BT-S7-31 Held Branch" is on Credit Hold → Verified/Passed (Screenshot 2)'],
309182: ['Title: a part sale\'s Over Limit badge measures its payer → Verified/Passed (Screenshots 1, 2)',
 'Step 1: part sale BT-S7-32-2 (P12289-458, bills itself) shows no "Over Limit" badge → Verified/Passed (Screenshot 1)',
 'Step 2: part sale BT-S7-32-1 (P12289-457, billed to "BT-S7-32 Payer") shows the "Over Limit" badge - the payer owes $600.00 against its $500.00 limit → Verified/Passed (Screenshot 2)'],
}
for i, L in R.items(): open(f'results/{i}.txt', 'w').write('\n'.join([H] + ['- ' + x for x in L]) + '\n')
print('ok')

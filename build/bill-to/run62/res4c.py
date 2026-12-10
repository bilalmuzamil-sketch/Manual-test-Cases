"""res4c.py — 10 Dec 2026, Bill To run 62 296651 (a Bill To contact picked as Authorizer before invoicing prints as the invoice's authorizer) — Passed. s04b.mjs
(the first attempts failed on MY seed: the work order had no contact, so the Finance tab stayed off — fixed with ensureContact)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'
build(296651, [('Screenshot-2-open.png', 'open', 'Work order BT-S4-10 (S12289-20010)', [([82, 268, 128, 42], G, 'Invoiced')]),
 ('Screenshot-3-card.png', 'card', 'Customer card', [([82, 1136, 396, 72], G, 'Authorizer - BT-S4-10 Bert'), ([82, 1240, 396, 39], G, 'Bill To - BT-S4-10 Payer')]),
 ('Screenshot-4-finance.png', 'finance', 'Finance tab', [([1980, 401, 428, 120], G, 'The invoice')]),
 ('Print-4-p1.png', 'pdf', 'Invoice INV-S12289-20010 - the PDF', [([335, 527, 240, 40], G, 'Authorizer BT-S4-10 Bert')]),
 ('Screenshot-1-pre-au.png', 'pre-au', 'Before invoicing - Authorizer picked on the Customer card', [([82, 1148, 396, 72], G, 'BT-S4-10 Bert picked before the invoice was created')])])
L = ['Passed (tested on the QA site qb1, 10 Dec 2026; "BT-S4-10 Bert" is a contact of the payer "BT-S4-10 Payer", picked as Authorizer before the invoice was created (Screenshot 5)).',
 'Title: a Bill To contact saved as Authorizer prints as the authorizer on the invoice → Verified/Passed (Screenshot 4)',
 'Step 1: work order BT-S4-10 (S12289-20010) opens with status Invoiced → Verified/Passed (Screenshot 1)',
 'Step 2: Authorizer shows "BT-S4-10 Bert" and "Bill To" reads "BT-S4-10 Payer" → Verified/Passed (Screenshot 2)',
 'Step 3: the Finance tab shows the invoice → Verified/Passed (Screenshot 3)',
 'Step 4: the invoice prints "Authorizer BT-S4-10 Bert" → Verified/Passed (Screenshot 4)']
open(f'{D}results/296651.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n'); print('ok')

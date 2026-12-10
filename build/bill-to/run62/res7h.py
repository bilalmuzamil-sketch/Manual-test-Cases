"""res7h.py — 10 Dec 2026, Bill To run 62 296710 (legacy design: the invoice's Bill To block prints no phone) — Passed. Invoice created on screen by s07h;
the PDF printed by p34_print.mjs (legacy design for the print, modern straight after). BT-S7-22 Branch phone 555-0221, Payer 555-0222 (seed07)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'
build(296710, [('Screenshot-2-open.png', 'open', 'Work order BT-S7-22 (S12289-20022)', [([82, 921, 271, 50], G, 'For BT-S7-22 Branch')]),
 ('Screenshot-3-finance.png', 'finance', 'Finance tab', [([2589, 170, 233, 77], G, 'Create Invoice')]),
 ('Screenshot-4-created.png', 'created', 'After clicking Create Invoice', [([572, 251, 2260, 200], G, 'The invoice is created'), ([272, 620, 2400, 380], G, 'The app opens New Customer Payment by itself')]),
 ('Print-4-p1.png', 'pdf', 'Invoice INV-S12289-20022 (legacy design) - the PDF', [([438, 268, 316, 110], G, 'Bill To - BT-S7-22 Payer, BT-S7-22 Payer Road, Calgary - no phone'), ([110, 268, 324, 110], G, 'Customer block - no phone either')]),
 ('Screenshot-1-design-legacy.png', 'design', 'Settings > Settings, Invoice tab - Legacy invoice layout on', [([612, 956, 1251, 64], G, 'Legacy invoice layout - on')])])
L = ['Passed (tested on the QA site qb1, 10 Dec 2026, legacy design on (Screenshot 5); BT-S7-22 Branch has phone 555-0221 and BT-S7-22 Payer 555-0222).',
 'Title: on the legacy design the invoice\'s Bill To block prints no phone → Verified/Passed (Screenshot 4)',
 'Step 1: work order BT-S7-22 (S12289-20022) opens for "BT-S7-22 Branch" → Verified/Passed (Screenshot 1)',
 'Step 2: the Finance tab shows "Create Invoice" → Verified/Passed (Screenshot 2)',
 'Step 3: clicking "Create Invoice" creates invoice INV-S12289-20022 → Verified/Passed (Screenshot 3)',
 'Step 4: the "Bill To" block shows "BT-S7-22 Payer", "BT-S7-22 Payer Road", Calgary → Verified/Passed (Screenshot 4)',
 'Step 4: no phone number in the "Bill To" block - neither 555-0222 (payer) nor 555-0221 (branch) appears anywhere on the invoice → Verified/Passed (Screenshot 4)',
 'Note: right after "Create Invoice" the app opens the "New Customer Payment" window by itself (Screenshot 3), so the print was taken from the Finance tab a few minutes later.',
 'Note: with no province or postal code on file, the legacy Bill To block prints "Calgary," with a trailing comma, while the Customer block prints "Calgary" (Screenshot 4). Not what this test checks; reported to the QA lead, no ticket.']
open(f'{D}results/296710.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n'); print('ok')

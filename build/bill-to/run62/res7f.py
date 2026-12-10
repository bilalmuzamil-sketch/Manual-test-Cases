"""res7f.py — 10 Dec 2026, Bill To run 62 296702 (as staff without Work orders Create & Edit: payer's Credit Hold banner, no Change Bill To) — Passed."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'
build(296702, [('Screenshot-1-banner.png', 'banner', 'Work order BT-S7-20 opened as ZZAUTOTEST BT staff without Work orders Create & Edit', [([606, 267, 2194, 40], G, 'Cannot invoice. The Bill To customer, BT-S7-20 Payer, is on Credit Hold'), ([572, 251, 2260, 72], G, 'No Change Bill To button on the banner')]),
 ('Screenshot-2-card.png', 'card', 'Customer card', [([82, 1347, 396, 78], G, 'Bill To - BT-S7-20 Payer, no list arrow (read-only)')])])
L = ['Passed (tested on the QA site qb1, 10 Dec 2026, signed in as a ZZAUTOTEST staff member whose role has Work orders View but not Work orders Create & Edit).',
 'Title: without Work orders Create & Edit the payer\'s hold banner has no "Change Bill To" → Verified/Passed (Screenshot 1)',
 'Step 1: the banner reads "Cannot invoice. The Bill To customer, BT-S7-20 Payer, is on Credit Hold" → Verified/Passed (Screenshot 1)',
 'Step 1: the banner has no "Change Bill To" button → Verified/Passed (Screenshot 1)',
 'Step 1: the Customer card shows "Bill To" "BT-S7-20 Payer" with no list arrow, read-only → Verified/Passed (Screenshot 2)']
open(f'{D}results/296702.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n'); print('ok')

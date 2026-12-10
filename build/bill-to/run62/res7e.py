"""res7e.py — 10 Dec 2026, Bill To run 62: 296712 Blocked at step 2 — the Work Orders list (List icon, every tab) has no tick boxes and no bar for
selected work orders; the app's own code (qb1 v26.48.3-eb29626, every page script fetched) has no bulk Create Invoice on the Work Orders page. Pictures p20/."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
build(296712, [('p20/All.png', 'list-all', 'Work Orders - List icon, All tab, work order S12289-19930 (BT-S7-24)', [([2296, 162, 200, 76], 'good', 'List view on'), ([60, 380, 2760, 84], 'good', 'Work order BT-S7-24 (S12289-19930) listed')]),
 ('p20/All.png', 'no-tick', 'The same row - nothing to tick', [([60, 300, 180, 170], 'bad', 'No tick box on the row or the header'), ([60, 480, 2760, 60], 'bad', 'No bar for selected work orders')]),
 ('p20/Completed.png', 'completed', 'Completed tab - same: no tick boxes', [([60, 300, 180, 170], 'bad', 'No tick box')])])
L = ['**Blocked at Step 2 (Screenshots 2, 3)** — tested on the QA site qb1, 10 Dec 2026.',
 'Step 1: Work Orders > the List icon: work order BT-S7-24 (S12289-19930) is listed → Verified/Passed (Screenshot 1)',
 '**Step 2: the test needs to tick the work order and use a bar for selected work orders with "Create Invoice". The list has no tick boxes on any tab (All, Estimates, Work Orders, Completed), so there is nothing to tick and no such bar → Blocked (Screenshots 2, 3)**',
 'Step 3: cannot be reached.',
 'The app itself has no "Create Invoice for selected work orders" on the Work Orders page (checked in the app\'s own page files on this build); the only Create Invoice is the one on a single work order.',
 'The PRD rule this test cites (S7-R8) says "The Create Invoice action is disabled with M2 as its tooltip." — it does not mention selecting several work orders. The single work order\'s Create Invoice is covered by tests 296696 to 296698 (ticket SV-14077).',
 'Question for the QA lead: retire this test, or point it at the single work order\'s Create Invoice? No ticket raised.']
open(f'{D}results/296712.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n'); print('ok')

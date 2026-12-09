"""res7b.py — 9 Dec 2026, Bill To run 62 section 7 part B: marks (incl. the second-tab pictures, renumbered in step order) and results/<item>.txt
for 296699 296718 296709 (Passed) and 296703 296716 (Blocked, questions for the QA lead). Judged by eye from the pictures + ev/<item>/facts.json."""
import json, os, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/ev/'
HC = [48, 160, 470, 330]; CI = [2589, 170, 233, 77]
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}{item}/marks.json', 'w'), indent=1)
G, B, N = 'good', 'bad', 'note'
build(296699, [('Tab2-1-edit.png', 'edit', 'Second tab - Edit Customer of BT-S7-16 Payer', [([832, 84, 1216, 1612], G, 'Edit Customer window')]),
 ('Tab2-2-credit-hold.png', 'credit-hold', 'Second tab - Credit Terms set to Credit Hold', [([884, 804, 536, 72], G, 'Credit Terms - Credit Hold')]),
 ('Tab2-3-saved.png', 'saved', 'Second tab - saved', [([72, 462, 420, 80], G, 'Credit term - Credit Hold')]),
 ('Screenshot-1-tab1.png', 'tab1', 'First tab, not reloaded', [(CI, G, 'Create Invoice still enabled'), ([572, 240, 2262, 90], G, 'No Credit Hold banner')]),
 ('Screenshot-2-refused.png', 'refused', 'First tab - Create Invoice clicked', [([1880, 1573, 800, 215], G, 'One error toast with Change Bill To'), (HC, G, 'Still Complete - no invoice')]),
 ('Screenshot-3-reloaded.png', 'reloaded', 'First tab after reload', [([572, 238, 2262, 165], G, 'Banner with Change Bill To'), (CI, G, 'Create Invoice disabled'), (HC, G, 'Still Complete - no invoice')])])
build(296718, [('Screenshot-1-start.png', 'start', 'First tab - Finance tab of BT-REL-4', [(CI, G, 'Create Invoice enabled'), ([572, 240, 2262, 90], G, 'No Credit Hold banner')]),
 ('Tab2-1-edit.png', 'edit', 'Second tab - Edit Customer of BT-REL-4 Solo', [([832, 92, 1216, 1608], G, 'Edit Customer window')]),
 ('Tab2-2-credit-hold.png', 'credit-hold', 'Second tab - Credit Terms set to Credit Hold', [([876, 808, 552, 72], G, 'Credit Terms - Credit Hold')]),
 ('Tab2-3-saved.png', 'saved', 'Second tab - saved', [([72, 452, 420, 80], G, 'Credit term - Credit Hold')]),
 ('Screenshot-2-tab1.png', 'tab1', 'First tab, not reloaded', [(CI, G, 'Create Invoice still enabled'), ([572, 240, 2262, 90], G, 'No Credit Hold banner')]),
 ('Screenshot-3-refused.png', 'refused', 'First tab - Create Invoice clicked', [([1880, 1632, 800, 153], G, 'Cannot invoice this customer. Customer is on Credit Hold'), (HC, G, 'Still Complete - no invoice')]),
 ('Screenshot-4-reloaded.png', 'reloaded', 'First tab after reload', [([572, 240, 2262, 90], G, 'This customer is on Credit Hold! - no Change Bill To'), (CI, G, 'Create Invoice disabled'), (HC, G, 'Still Complete')])])
build(296709, [('Screenshot-1-before.png', 'before', 'Work order BT-S7-21-2 before the hold', [([572, 240, 2262, 90], G, 'No banner'), ([572, 170, 2262, 70], G, 'Tabs and table headings - where they sit')]),
 ('Screenshot-2-edit-3-6.png', 'edit', 'Edit Customer of the second payer', [([832, 88, 1216, 1608], G, 'Edit Customer window'), ([884, 812, 536, 72], G, 'Credit Terms - Credit Hold')]),
 ('Screenshot-3-saved-3-6.png', 'saved', 'Second payer saved', [([60, 154, 460, 700], G, 'Name as saved, Credit term - Credit Hold')]),
 ('Screenshot-4-special.png', 'special', 'Work order BT-S7-21-2 with the banner', [([572, 238, 2262, 165], G, 'Name shows &, quotes, apostrophe, < and > as typed'), ([572, 170, 2262, 70], G, 'Tabs - same left-right place')]),
 ('Screenshot-5-long.png', 'long', 'Work order BT-S7-21-1 (long payer name)', [([572, 238, 2262, 165], G, 'Long name stays inside the banner'), ([2561, 327, 239, 55], G, 'Change Bill To fully visible')])])
build(296703, [('Screenshot-1-edit-1-4.png', 'edit', 'Edit Customer of BT-S7-19 Payer', [([832, 88, 1216, 1612], G, 'Edit Customer window'), ([884, 804, 536, 72], G, 'Credit Terms - Credit Hold')]),
 ('Screenshot-2-saved-1-4.png', 'saved', 'BT-S7-19 Payer saved', [([72, 470, 420, 80], G, 'Credit term - Credit Hold')]),
 ('Screenshot-3-wo3.png', 'wo3', 'Work order BT-S7-19-3 (Complete, control)', [([572, 238, 2262, 165], G, 'Cannot invoice. The Bill To customer, BT-S7-19 Payer, is on Credit Hold')]),
 ('Screenshot-4-wo1.png', 'wo1', 'Work order BT-S7-19-1 (Invoiced)', [(HC, G, 'Invoiced'), ([572, 240, 2262, 90], B, 'No Credit Hold banner at all')]),
 ('../296711/Screenshot-3-prodinvoiced.png', 'prodinvoiced', 'Live site today - invoiced work order S1-764, its customer on Credit Hold', [([50, 164, 460, 106], G, 'Invoiced'), ([572, 240, 2262, 90], N, 'No Credit Hold banner on an invoiced work order today either')]),
 ('../296711/Screenshot-4-prodcomplete.png', 'prodcomplete', 'Live site today - Complete work order S1-1787, same customer', [([574, 254, 2256, 66], G, 'This customer is on Credit Hold!')])])
build(296716, [('Tab2-1-change.png', 'change', 'Second tab - Change Customer window', [([832, 584, 1216, 504], G, 'Change Customer window')]),
 ('Tab2-2-picked.png', 'picked', 'Second tab - BT-S7-28 New picked', [([884, 960, 536, 72], G, 'BT-S7-28 New')]),
 ('Tab2-3-moved.png', 'moved', 'Second tab - after Update Customer', [([72, 900, 420, 80], G, 'Customer - BT-S7-28 New')]),
 ('Screenshot-1-tab1.png', 'tab1', 'First tab, not reloaded', [(CI, G, 'Create Invoice still offered')]),
 ('Screenshot-2-refused.png', 'created', 'First tab - Create Invoice clicked', [([244, 536, 2392, 708], B, 'No error - the invoice is created and the payment window opens')]),
 ('Screenshot-3-reloaded.png', 'reloaded', 'First tab after reload', [(HC, B, 'Invoiced'), ([996, 812, 1408, 208], N, 'Invoice billed to BT-S7-28 New, the current customer')])])
H = 'Passed (tested on the QA site qb1, 9 Dec 2026).'
R = {296699: [H, 'Title: Create Invoice on a page opened before the payer\'s Credit Hold is refused → Verified/Passed (Screenshots 5, 6)',
 'Step 1: in the second tab, the Edit Customer window of "BT-S7-16 Payer" opens → Verified/Passed (Screenshot 1)', 'Step 2: Credit Terms shows Credit Hold → Verified/Passed (Screenshot 2)',
 'Step 3: the window closes and the payer\'s page shows Credit term Credit Hold → Verified/Passed (Screenshot 3)', 'Step 4: the first tab still shows "Create Invoice" enabled and no Credit Hold banner → Verified/Passed (Screenshot 4)',
 'Step 5: one error message shows "Cannot invoice. The Bill To customer, BT-S7-16 Payer, is on Credit Hold" with a "Change Bill To" button; no second message → Verified/Passed (Screenshot 5)',
 'Step 6: after reload no invoice was created (the work order is still Complete), the banner "Cannot invoice. The Bill To customer, BT-S7-16 Payer, is on Credit Hold" shows and "Create Invoice" is disabled → Verified/Passed (Screenshot 6)'],
296718: [H, 'Title: a self-billed customer on Credit Hold is refused an invoice with its own message → Verified/Passed (Screenshots 6, 7)',
 'Step 1: "Create Invoice" is enabled and no Credit Hold banner shows → Verified/Passed (Screenshot 1)', 'Step 2: the customer page of "BT-REL-4 Solo" opens in the second tab → Verified/Passed (Screenshot 2)',
 'Step 3: the Edit Customer window opens → Verified/Passed (Screenshot 2)', 'Step 4: Credit Terms reads Credit Hold → Verified/Passed (Screenshot 3)',
 'Step 5: the window closes and the customer page shows Credit term Credit Hold → Verified/Passed (Screenshot 4)', 'Step 6: the first tab still shows "Create Invoice" enabled and no banner → Verified/Passed (Screenshot 5)',
 'Step 7: invoicing is refused with "Cannot invoice this customer. Customer is on Credit Hold" and no invoice is created → Verified/Passed (Screenshot 6)',
 'Step 8: after reload the work order shows "This customer is on Credit Hold!", is still Complete with no invoice, and has no "Change Bill To" button → Verified/Passed (Screenshot 7)'],
296709: [H + ' Window 1440 pixels wide.', 'Title: the Credit Hold banner keeps long or unusual payer names inside it → Verified/Passed (Screenshots 4, 5)',
 'Step 1: work order BT-S7-21-2 shows no Credit Hold banner → Verified/Passed (Screenshot 1)', 'Step 2: picture taken without a banner → Verified/Passed (Screenshot 1)',
 'Step 3: the second payer\'s customer page opens → Verified/Passed (Screenshot 2)', 'Step 4: the Edit Customer window opens → Verified/Passed (Screenshot 2)', 'Step 5: Credit Terms shows Credit Hold → Verified/Passed (Screenshot 2)',
 'Step 6: the window closes → Verified/Passed (Screenshot 3)',
 'Step 7: the banner names the payer exactly as saved - BT-S7-21 A&B "Fleet" O\'Neil <Parts> & Sons - with &, double quotes, apostrophe, < and > as typed; the tabs and every table heading keep the same left-right place, only moved down by the banner → Verified/Passed (Screenshot 4)',
 'Step 8: the banner reads "Cannot invoice. The Bill To customer, BT-S7-21 NorthernPlainsHeavyTruckandTrailerRepairServicesWest, is on Credit Hold", stays inside the banner, and "Change Bill To" is fully visible → Verified/Passed (Screenshot 5)'],
296703: ['Blocked at Step 6 (Screenshot 4) — tested on the QA site qb1, 9 Dec 2026.',
 'Steps 1 to 4: the payer "BT-S7-19 Payer" is put on Credit Hold and saved → Verified/Passed (Screenshots 1, 2)',
 'Step 5: work order BT-S7-19-3 (Complete) shows "Cannot invoice. The Bill To customer, BT-S7-19 Payer, is on Credit Hold" → Verified/Passed (Screenshot 3)',
 '**Step 6: work order BT-S7-19-1 is Invoiced and shows no Credit Hold banner at all - not "This customer is on Credit Hold!" - and no "Change Bill To" → Blocked (Screenshot 4)**',
 'The live site today shows no Credit Hold banner on an invoiced work order either, while a Complete one shows it (Screenshots 5, 6).',
 'Why Blocked and not Failed: PRD v28 S7-N4 says "Once invoiced, the banner reads as today and shows only when the invoice\'s Bill To is on Credit Hold". "As today" means no banner on an invoiced work order; "shows only when the invoice\'s Bill To is on Credit Hold" (and the 2 Dec change note "an invoiced banner follows the invoice\'s Bill To") reads as the banner showing here. Same question as test 296711.',
 'Waiting for the QA lead\'s decision (asked 9 Dec 2026). No ticket raised.'],
296716: ['Blocked at Step 5 (Screenshot 5) — tested on the QA site qb1, 9 Dec 2026.',
 'Steps 1 to 3: in the second tab Change Customer moves work order BT-S7-28 to "BT-S7-28 New" → Verified/Passed (Screenshots 1, 2, 3)',
 'Step 4: the first tab still shows the Finance tab with "Create Invoice" → Verified/Passed (Screenshot 4)',
 '**Step 5: clicking "Create Invoice" on the old page is not refused - the invoice INV-S12289-19945 is created and the payment window opens → Blocked (Screenshot 5)**',
 'Step 6: after reload the work order is Invoiced; the invoice is billed to "BT-S7-28 New", the customer the work order now has (Screenshot 6).',
 'Why Blocked and not Failed: this test cites the tech plan, rule D20. The tech plan itself is behind a Google sign-in I cannot open. The only readable statement of D20, in Jira SV-13231 (https://shopview.atlassian.net/browse/SV-13231, Board Backlog), says: "A Bill To change while Create Invoice runs: the invoice and its balance land on the current Bill To\'s account (tests cover the re-lock, tech plan D20)." That is what happened here, so the build may be right and the test\'s "refused" may be wrong.',
 'Waiting for the QA lead (asked 9 Dec 2026): a copy of tech plan D20, or his decision. No ticket raised.']}
for i, L in R.items(): open(f'results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

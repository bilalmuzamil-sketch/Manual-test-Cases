"""res8a.py — 10 Dec 2026, Bill To run 62 section 8: results that do not depend on the Remit Payment To block — 296726 (Blocked at step 10:
Change Customer on an invoiced work order), 296735 (Passed), 296727 (Blocked, same), 296728 (Blocked: the app refuses two customers with one name)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
PCU = [85, 258, 503, 135]; PBT = [602, 258, 504, 135]; DLG = [832, 88, 1216, 1612]; CARD = [60, 154, 460, 700]; DOC = [600, 330, 1700, 140]
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G, B, N = 'good', 'bad', 'note'; PRODI = ('prod-invoiced.png', 'prod-invoiced', 'Live site today (v26.48.3-f182ef9) - invoiced work order S1-764', [([48, 824, 464, 404], N, 'Invoiced - no Change Customer button here either')]); PRODC = ('prod-complete.png', 'prod-complete', 'Live site today - Complete work order S1-1787', [([48, 824, 464, 404], G, 'Complete - the Change Customer button is there')])
build(296726, [('Screenshot-1-finance-1.png', 'finance', 'Work order BT-S8-4 - Finance tab', [(DOC, G, 'The invoice')]),
 ('Print-2-p1.png', 'pdf-before', 'The invoice PDF before the rename', [(PCU, G, 'Customer - BT-S8-4 Customer, 100 First Avenue'), (PBT, G, 'Bill To - BT-S8-4 Payer')]),
 ('Screenshot-3-edit-3-7.png', 'edit', 'Edit Customer of BT-S8-4 Customer', [(DLG, G, 'Name BT-S8-4 Renamed, Address 1 200 Second Avenue')]),
 ('Screenshot-4-saved-3-7.png', 'saved', 'After Save', [(CARD, G, 'BT-S8-4 Renamed, 200 Second Avenue')]),
 ('Print-9-p1.png', 'pdf-after', 'The invoice PDF after the rename', [(PCU, G, 'Still BT-S8-4 Customer, 100 First Avenue')]),
 ('Screenshot-5-finance-8.png', 'card', 'Work order BT-S8-4 (Invoiced) - Customer card', [([40, 820, 480, 560], B, 'Invoiced - no Change Customer button (two arrows)')]), PRODI, PRODC])
build(296735, [('Screenshot-1-finance-1.png', 'finance', 'Work order BT-S8-17 - Finance tab', [(DOC, G, 'The estimate')]),
 ('Print-2-p1.png', 'pdf-before', 'The estimate PDF before the change', [(PCU, G, 'Customer - BT-S8-17 Customer, 100 First Avenue')]),
 ('Screenshot-2-cust-3-6.png', 'cust', 'Customer page of BT-S8-17 Customer', [(CARD, G, 'Customer page')]),
 ('Screenshot-3-edit-3-6.png', 'edit', 'Edit Customer', [(DLG, G, 'Address 1 - 200 Second Avenue')]),
 ('Screenshot-4-saved-3-6.png', 'saved', 'After Save', [(CARD, G, '200 Second Avenue saved')]),
 ('Screenshot-5-finance-7.png', 'finance2', 'Work order BT-S8-17 - Finance tab again', [(DOC, G, 'The estimate')]),
 ('Print-8-p1.png', 'pdf-after', 'The estimate PDF after the change', [(PCU, G, 'Customer - 200 Second Avenue now')])])
build(296727, [('Screenshot-1-finance-1.png', 'finance', 'Work order BT-S8-14 - Finance tab', [(DOC, G, 'The invoice')]),
 ('Print-2-p1.png', 'pdf', 'The invoice PDF', [([85, 258, 1021, 135], G, 'One Bill To block - BT-S8-14 Solo, no Customer block')]),
 ('Screenshot-2-card.png', 'card', 'Work order BT-S8-14 (Invoiced) - Customer card', [([40, 820, 480, 560], B, 'Invoiced - no Change Customer button (two arrows)')]), PRODI, PRODC])
build(296728, [('Screenshot-1-cust-rename.png', 'cust', 'Customer page of BT-S8-13 Twin Fleet Payer', [(CARD, G, 'BT-S8-13 Twin Fleet Payer')]),
 ('Screenshot-2-edit-rename.png', 'edit', 'Edit Customer - name changed to BT-S8-13 Twin Fleet', [(DLG, G, 'Name - BT-S8-13 Twin Fleet')]),
 ('Screenshot-3-saved-rename.png', 'refused', 'After Save', [([1880, 1600, 800, 200], B, 'Company with provided name already exists.')])])
PQ = 'The PRD (v28) reads both ways: its summary table says Change Customer on an invoiced document is "As today; the invoice keeps its Bill To", and Story 6 says "Change Customer is available, as today" - but S6-N1 says "Story 6\'s rules apply in every status, Invoiced included".'
R = {296726: ['Blocked at Step 10 (Screenshot 6) — tested on the QA site qb1, 10 Dec 2026.',
 'Steps 1 and 2: the invoice prints "BT-S8-4 Customer" and "100 First Avenue" in the Customer block and "BT-S8-4 Payer" in the Bill To block → Verified/Passed (Screenshots 1, 2)',
 'Steps 3 to 7: the customer is renamed "BT-S8-4 Renamed" with Address 1 "200 Second Avenue" and the page shows both → Verified/Passed (Screenshots 3, 4)',
 'Steps 8 and 9: the invoice still prints "BT-S8-4 Customer" and "100 First Avenue"; the new name and address are not on it → Verified/Passed (Screenshot 5)',
 '**Step 10: the test needs Change Customer (the two arrows) on work order BT-S8-4, which is Invoiced. The app does not offer it on an invoiced work order → Blocked (Screenshot 6)**',
 'The live site today behaves the same: invoiced S1-764 has no Change Customer button, Complete S1-1787 has it (Screenshots 7, 8).', PQ,
 'Waiting for the QA lead\'s decision (asked 9 Dec 2026), the same question as the other invoiced Change Customer tests. No ticket raised.'],
296735: ['Passed (tested on the QA site qb1, 10 Dec 2026).', "Title: an estimate's Customer block shows the customer's current address → Verified/Passed (Screenshot 7)",
 'Step 1: the Finance tab shows the estimate → Verified/Passed (Screenshot 1)', 'Step 2: the Customer block prints "BT-S8-17 Customer" and "100 First Avenue" → Verified/Passed (Screenshot 2)',
 'Step 3: the customer page opens → Verified/Passed (Screenshot 3)', 'Steps 4 and 5: the Edit Customer window opens and Address 1 is changed to "200 Second Avenue" → Verified/Passed (Screenshot 4)',
 'Step 6: the window closes and the customer page shows "200 Second Avenue" → Verified/Passed (Screenshot 5)', 'Step 7: the Finance tab shows the estimate → Verified/Passed (Screenshot 6)',
 'Step 8: the Customer block now prints "200 Second Avenue"; "100 First Avenue" is no longer on the estimate → Verified/Passed (Screenshot 7)'],
296727: ['Blocked at Step 3 (Screenshot 3) — tested on the QA site qb1, 10 Dec 2026.',
 'Steps 1 and 2: the invoice\'s address row has one Bill To block naming "BT-S8-14 Solo" with its address and no Customer block → Verified/Passed (Screenshots 1, 2)',
 '**Step 3: the test needs Change Customer (the two arrows) on work order BT-S8-14, which is Invoiced. The app does not offer it on an invoiced work order → Blocked (Screenshot 3)**',
 'The live site today behaves the same (Screenshots 4, 5).', PQ, 'Waiting for the QA lead\'s decision (asked 9 Dec 2026). No ticket raised.'],
296728: ['Blocked at the preconditions (Screenshot 3) — tested on the QA site qb1, 10 Dec 2026.',
 '**The test needs the payer renamed in Edit Customer to "BT-S8-13 Twin Fleet", the same name as the customer. The app refuses to save it: "Company with provided name already exists." → Blocked (Screenshots 1 to 3)**',
 'So an invoice with the same saved name for the customer and the payer cannot be made through the app; the test describes a state the product does not allow.',
 'Question for the QA lead: keep this test (then it needs another way to reach the state, if one exists), or retire it since the app prevents two customers with one name? No ticket raised.']}
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

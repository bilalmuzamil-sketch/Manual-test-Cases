"""res3c.py — 10 Dec 2026, Bill To run 62 section 3 leftovers: 296638 (Declined work order: Bill To can be changed) Passed; 296631 (reopen a paid work
order onto a new one) Blocked at step 2 — the app has no reopen action: the paid work order's menus offer Audit Log / Timesheets / Print Work Order and,
on the Finance tab, Reverse / Issue Credit; "Split work order" is switched off for invoiced and paid work orders (the app's own code, L0780)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G, B = 'good', 'bad'
build(296638, [('Screenshot-1-declined.png', 'declined', 'Work order BT-S3-17 (S12289-19993)', [([82, 268, 134, 42], G, 'Declined')]),
 ('Screenshot-2-card.png', 'card', 'Customer card', [([82, 1248, 396, 84], G, 'Bill To - This Customer')]),
 ('Screenshot-3-picked.png', 'picked', 'After picking BT-S3-17 Payer', [([82, 1248, 396, 84], G, 'Bill To - BT-S3-17 Payer')])])
build(296631, [('Screenshot-1-paid.png', 'paid', 'Work order BT-S3-10 (S12289-19990)', [([389, 207, 89, 42], G, 'Paid')]),
 ('Screenshot-2-tick.png', 'lines', 'Paid work order - Lines tab', [([580, 270, 1880, 230], B, 'No "Split work order" here - split is switched off on a paid work order')]),
 ('Screenshot-3-menu.png', 'menu', 'The three-dots menu', [([2548, 226, 266, 288], B, 'Audit Log, Timesheets, Print Work Order - no reopen')]),
 ('Screenshot-4-fin-menu.png', 'fin-menu', 'Finance tab - the invoice menu', [([2619, 269, 203, 192], B, 'Reverse, Issue Credit - no reopen')])])
R = {296638: ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: a Declined work order\'s Bill To can still be changed → Verified/Passed (Screenshot 3)',
  'Step 1: work order BT-S3-17 (S12289-19993) shows status Declined → Verified/Passed (Screenshot 1)', 'Step 2: the "Bill To" field reads "This Customer" → Verified/Passed (Screenshot 2)',
  'Step 3: picking "BT-S3-17 Payer" in the list (which offers "BT-S3-17 Shop (this customer)" and "BT-S3-17 Payer") makes the field read "BT-S3-17 Payer", with no error, and the work order keeps it → Verified/Passed (Screenshot 3)'],
 296631: ['**Blocked at Step 2 (Screenshots 2 to 4)** — tested on the QA site qb1, 10 Dec 2026.', 'Step 1: work order BT-S3-10 (S12289-19990) shows status Paid, Bill To "BT-S3-10 Payer" → Verified/Passed (Screenshot 1)',
  '**Step 2: the test needs "the work order\'s reopen action" to reopen the paid work order onto a new one. There is none: the three-dots menu has Audit Log, Timesheets and Print Work Order; the Finance tab\'s invoice menu has Reverse and Issue Credit; the Lines tab offers no "Split work order" on a paid work order → Blocked (Screenshots 2, 3, 4)**',
  'Steps 3 to 7: cannot be reached.', 'The app itself has no reopen-onto-a-new-work-order action on this build (checked in the app\'s own page files): "Split work order" is switched off for invoiced and paid work orders, and Reverse puts the same work order back to Complete.',
  'The PRD rule this test checks (S3-R7) reads: "Splitting a work order or part sale, or reopening a paid work order onto a new one, copies its Bill To to the new one." — it assumes a reopen action that this build does not have.',
  'Question for the QA lead: is there a reopen action we should use (a feature flag, another screen), or should this test be retired? No ticket raised.']}
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

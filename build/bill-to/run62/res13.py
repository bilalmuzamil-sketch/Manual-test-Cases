"""res13.py — 10 Dec 2026, Bill To run 62 section 13 (Work Order Log), from s13a / s11r (296785) / s13l (open-list pictures):
296781 296782 296785 296787 296788 Passed; 296789 Blocked (no Change Customer on an invoiced work order — same open question as 296717)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; R = {}; LOGROW = [290, 928, 2300, 58]
def lst(item, box, text): return ('Screenshot-L1-list.png', 'list', 'The "Bill To" list opened', [(box, G, text)])
build(296781, [('Screenshot-1-card.png', 'card', 'Work order BT-S13-1 - Customer card', [([82, 1252, 396, 84], G, 'Bill To - This Customer')]), lst(296781, [80, 352, 453, 110], '"BT-S13-1 Branch (this customer)" first'),
 ('Screenshot-2-picked.png', 'picked', 'BT-S13-1 Payer picked', [([82, 1252, 396, 84], G, 'Bill To - BT-S13-1 Payer')]),
 ('Screenshot-3-log.png', 'log', 'Work Order Log', [(LOGROW, G, 'Newest: Bill To changed - "Bill To: BT-S13-1 Branch → BT-S13-1 Payer", both names links')]),
 ('Screenshot-4-payer.png', 'payer', 'After clicking "BT-S13-1 Payer" in the entry', [([60, 154, 460, 300], G, 'The customer page of BT-S13-1 Payer')])])
R[296781] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: changing a work order\'s Bill To adds a "Bill To changed" entry with both customers as links → Verified/Passed (Screenshot 4)',
 'Step 1: work order BT-S13-1 opens → Verified/Passed (Screenshot 1)', 'Step 2: the "Bill To" field under Authorizer reads "This Customer" → Verified/Passed (Screenshot 1)',
 'Step 3: the list opens with "BT-S13-1 Branch (this customer)" first → Verified/Passed (Screenshot 2)', 'Step 4: the field reads "BT-S13-1 Payer" → Verified/Passed (Screenshot 3)',
 'Step 5: the newest log entry is "Bill To changed", Details "Bill To: BT-S13-1 Branch → BT-S13-1 Payer"; both names are links → Verified/Passed (Screenshot 4)',
 'Step 6: clicking "BT-S13-1 Payer" opens its customer page → Verified/Passed (Screenshot 5)']
build(296782, [('Screenshot-1-card.png', 'card', 'Part sale BT-S13-2 - Customer card', [([82, 835, 396, 84], G, 'Bill To - This Customer')]), lst(296782, [80, 935, 453, 110], '"BT-S13-2 Branch (this customer)" first'),
 ('Screenshot-2-picked.png', 'picked', 'BT-S13-2 Payer picked', [([82, 835, 396, 84], G, 'Bill To - BT-S13-2 Payer')]),
 ('Screenshot-3-log.png', 'log', 'Part sale log', [(LOGROW, G, 'Newest: Bill To changed - "Bill To: BT-S13-2 Branch → BT-S13-2 Payer", both names links')])])
R[296782] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: changing a part sale\'s Bill To adds a "Bill To changed" entry to its log → Verified/Passed (Screenshot 4)',
 'Step 1: part sale BT-S13-2 opens → Verified/Passed (Screenshot 1)', 'Step 2: the "Bill To" field reads "This Customer" → Verified/Passed (Screenshot 1)',
 'Step 3: the list opens with "BT-S13-2 Branch (this customer)" first → Verified/Passed (Screenshot 2)', 'Step 4: the field reads "BT-S13-2 Payer" → Verified/Passed (Screenshot 3)',
 'Step 5: the newest entry is "Bill To changed", from "BT-S13-2 Branch" to "BT-S13-2 Payer", each a link → Verified/Passed (Screenshot 4)']
build(296785, [('Screenshot-1-log.png', 'log', 'Work order BT-S13-5 - Work Order Log (user without Customers View)', [(LOGROW, G, '"Bill To: BT-S13-5 Branch → BT-S13-5 Payer" - plain text, no links')]),
 ('Screenshot-2-clicked.png', 'clicked', 'After clicking "BT-S13-5 Payer" in the entry', [(LOGROW, G, 'Nothing opened - the log is still showing')])])
R[296785] = ['Passed (tested on the QA site qb1, 10 Dec 2026, signed in as a test user whose role has Work orders Create & Edit, View History Logs and AP/AR, but not Customers → View).', 'Title: without Customers View the "Bill To changed" entry shows the names without links → Verified/Passed (Screenshots 1, 2)',
 'Step 1: work order BT-S13-5 opens → Verified/Passed (Screenshot 1, behind the log)', 'Step 2: the "Bill To changed" entry shows "Bill To:" with "BT-S13-5 Branch" and "BT-S13-5 Payer" → Verified/Passed (Screenshot 1)',
 'Step 2: neither name is a link; clicking "BT-S13-5 Payer" opens nothing → Verified/Passed (Screenshot 2)']
build(296787, [lst(296787, [80, 500, 1095, 110], 'The list opens ("this customer" first, the long names inside it)'),
 ('Screenshot-1-picked1.png', 'picked1', 'First pick - the long name with no spaces', [([82, 1400, 396, 84], G, '"BT-S13-6NorthernPlai..." - ends in "...", inside the card')]),
 ('Screenshot-2-picked2.png', 'picked2', 'Second pick - the symbols customer', [([82, 1400, 396, 84], G, 'The symbols customer')]),
 ('Screenshot-3-log.png', 'log', 'Work Order Log (window 1440 px wide)', [([290, 840, 2300, 200], G, 'Two "Bill To changed" entries; every name a link and inside its Details cell; & " \' < > as typed')])])
R[296787] = ['Passed (tested on the QA site qb1, 10 Dec 2026, window 1440 pixels wide).', 'Title: long and unusual customer names stay inside the Work Order Log Details cell → Verified/Passed (Screenshot 4)',
 'Step 1: work order BT-S13-6 opens → Verified/Passed (Screenshot 2)', 'Step 2: the "Bill To" field reads "This Customer" → Verified/Passed (read on screen before the first pick)',
 'Steps 3 and 5: the list opens → Verified/Passed (Screenshot 1)', 'Step 4: the field shows "BT-S13-6NorthernPlai...", ending in "..." and inside the card → Verified/Passed (Screenshot 2)',
 'Step 6: the field shows the symbols customer\'s name → Verified/Passed (Screenshot 3)',
 'Step 7: the two newest entries are "Bill To changed": newer from "BT-S13-6NorthernPlainsHeavyTruckandTrailerRepairServicesWest" to "BT-S13-6 A&B "Fleet" O\'Neil (1<2) & 3>1 Sons", older from "BT-S13-6 Northern Plains Heavy Truck and Trailer Repair Services West" to the no-space name, each a link → Verified/Passed (Screenshot 4)',
 'Step 7: every name wraps inside its own Details cell; nothing covers the Date column or the row below → Verified/Passed (Screenshot 4)', 'Step 7: & " \' < > show exactly as typed → Verified/Passed (Screenshot 4)']
build(296788, [lst(296788, [80, 352, 453, 110], '"BT-S13-8 Payer" is in the list'),
 ('Screenshot-1-picked.png', 'picked', 'BT-S13-8 Payer picked again', [([82, 1252, 396, 84], G, 'Still BT-S13-8 Payer')]),
 ('Screenshot-2-log.png', 'log', 'Work Order Log', [(LOGROW, G, 'Still exactly one "Bill To changed" entry (BT-S13-8 Branch → BT-S13-8 Payer)')])])
R[296788] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: picking the current Bill To again adds no "Bill To changed" entry → Verified/Passed (Screenshot 3)',
 'Step 1: work order BT-S13-8 opens → Verified/Passed (Screenshot 2)', 'Step 2: the "Bill To" field reads "BT-S13-8 Payer" → Verified/Passed (read on screen before the pick)',
 'Step 3: the list opens and "BT-S13-8 Payer" is in it → Verified/Passed (Screenshot 1)', 'Step 4: the field still reads "BT-S13-8 Payer" → Verified/Passed (Screenshot 2)',
 'Step 5: the log still holds exactly one "Bill To changed" entry, from "BT-S13-8 Branch" to "BT-S13-8 Payer"; step 4 added none → Verified/Passed (Screenshot 3)']
build(296789, [('Screenshot-1-card.png', 'card', 'Work order BT-S13-9 (Invoiced) - Customer card', [([48, 873, 464, 510], G, 'Invoiced - Bill To "BT-S13-9 Payer One", locked; no Change Customer (two arrows)')]),
 ('Prod-invoiced.png', 'prod-inv', 'Production (9 Dec 2026) - invoiced work order S1-764', [([48, 824, 464, 404], G, 'Invoiced - no Change Customer button here either')]),
 ('Prod-complete.png', 'prod-comp', 'Production (9 Dec 2026) - Complete work order S1-1787', [([48, 824, 464, 404], G, 'Complete - the Change Customer button (two arrows) is there')])])
R[296789] = ['**Blocked at Step 3 (Screenshot 1)** — tested on the QA site qb1, 10 Dec 2026.',
 '**Step 3: the test needs Change Customer (the two arrows on the Customer card) on invoiced work order BT-S13-9. The app does not offer Change Customer on an invoiced work order: the button is not on the card → Blocked (Screenshot 1)**',
 'Production behaves the same today: an invoiced work order has no Change Customer button, a Complete one has it (Screenshots 2, 3).',
 'This is the same open question as the other invoiced Change Customer tests (asked 9 Dec 2026): the PRD says Change Customer on an invoiced document is "as today", yet S6-N1 says Story 6 applies "in every status, Invoiced included". Waiting for the QA lead\'s decision; no ticket raised.',
 'Step 1: work order BT-S13-9 opens, Invoiced → Verified/Passed (Screenshot 1)', 'Step 2: the "Bill To" field reads "BT-S13-9 Payer One" and is locked (no list arrow) → Verified/Passed (Screenshot 1)']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

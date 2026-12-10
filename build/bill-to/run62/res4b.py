"""res4b.py — 10 Dec 2026, Bill To run 62 296652 (long and special-character names: Authorizer list, Bill To tooltip, deposit toast). Steps 1-5 hold; step 6:
the end of the payer's one-word name ("...ServicesWest.") runs past the toast's right edge → Failed, ticket HELD (no PRD sentence about long text in a toast —
Rule 140 check 1 not closed; question to the QA lead)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G, B = 'good', 'bad'
build(296652, [('Screenshot-1-open.png', 'open', 'Work order BT-S4-8 (1440 px wide)', [([82, 921, 396, 150], G, 'For BT-S4-8 Northern Plains Heavy Truck and Trailer Repair Services West')]),
 ('Screenshot-2-card.png', 'card', 'Customer card', [([60, 1340, 440, 70], G, 'Bill To - BT-S4-8 O\'Neil & "Fleet" < > N... - as typed, ends in ..., inside the card')]),
 ('Screenshot-3-au-list.png', 'au-list', 'Authorizer list', [([124, 1460, 1720, 380], G, 'No authorizer, the long contact, BT-S4-8 Bert - each line inside its row')]),
 ('Screenshot-4-closed.png', 'closed', 'After Escape', [([82, 1242, 396, 72], G, 'List closed, card in place')]),
 ('Screenshot-5-tooltip.png', 'tooltip', 'Pointer on Bill To', [([0, 1452, 640, 218], G, 'Deposit message, $10.00, the payer\'s name as typed - inside the box')]),
 ('Screenshot-6-toast.png', 'toast', 'After clicking Bill To - the error toast', [([2590, 1540, 170, 70], B, '"...ServicesWest." runs past the toast\'s right edge'), ([2235, 1675, 420, 75], G, 'Open Deposits and Close fully visible')])])
L = ['**Failed at Step 6 (Screenshot 6).** Tested on the QA site qb1, 10 Dec 2026, window 1440 pixels wide; the payer was saved with its full name: BT-S4-8 O\'Neil & "Fleet" < > NorthernPlainsHeavyTruckandTrailerRepairServicesWest.',
 'Title: long and unusual names stay inside the Authorizer list and the deposit toast → Failed (Screenshot 6): the list holds, the toast does not',
 'Step 1: work order BT-S4-8 opens for the long-named customer → Verified/Passed (Screenshot 1)',
 'Step 2: the Bill To field shows the payer\'s name with & " \' < > as typed, ending in "..." inside the card → Verified/Passed (Screenshot 2)',
 'Step 3: the Authorizer list opens without moving the card or the page; "No authorizer", the 36-letter contact with the first customer\'s name under it, then "BT-S4-8 Bert" with the payer\'s name under it, each inside its row → Verified/Passed (Screenshot 3)',
 'Step 4: Escape closes the list; the card stays where it was → Verified/Passed (Screenshot 4)',
 'Step 5: the tooltip shows "This work order has a $10.00 deposit from BT-S4-8 O\'Neil & "Fleet" < > NorthernPlainsHeavyTruckandTrailerRepairServicesWest. ..." inside its box and on screen → Verified/Passed (Screenshot 5)',
 '**Step 6: the red error toast shows the same message with "Open Deposits" and "Close" (both fully visible), but the payer\'s long one-word name is not broken: its end, "...ServicesWe" + "st.", runs past the toast\'s right edge onto the page → Failed (Screenshot 6)**',
 'Fails against: this test\'s Step 6 — "the message stays inside the toast". The PRD (v28, S5-R5) only says the field "shows M1 as an error toast with an \\"Open Deposits\\" button"; it has no sentence about long names inside a toast.',
 'No ticket yet: asked the QA lead whether this layout fault should be filed (the PRD has no line about it).']
open(f'{D}results/296652.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n'); print('ok')

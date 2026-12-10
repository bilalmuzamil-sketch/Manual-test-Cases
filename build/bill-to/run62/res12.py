"""res12.py — 10 Dec 2026, Bill To run 62 section 12 (Deleting a customer that pays for others), from s12a-r2: 296771 296772 296780 383933 383942 Passed."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; R = {}; S = 'Screenshot-'; CONF = [832, 692, 1216, 400]; DC = [832, 608, 1216, 568]; RM = [832, 672, 1216, 440]; DCL = [832, 552, 1216, 672]
PAYS = [60, 980, 460, 120]; EDITDEL = [1228, 1580, 370, 72]
def head(item, payer, n):
    return [(S + '1-page-1.png', 'page', f'Customer page of {payer}', [(PAYS, G, f'"Pays for" {n}')]), (S + '2-edit-2.png', 'edit', 'Edit Customer', [(EDITDEL, G, 'Delete')]),
            (S + '3-confirm-3.png', 'confirm', 'Delete - the Confirmation', [(CONF, G, '"Are you sure you want to delete this company?" - Cancel, Delete')])]
H3 = ['Step 2: Edit Customer opens and "Delete" is offered → Verified/Passed (Screenshot 2)', 'Step 3: a "Confirmation" window asks "Are you sure you want to delete this company?" with "Cancel" and "Delete" → Verified/Passed (Screenshot 3)']
build(296771, head(296771, 'BT-S12-1 Payer', 1) + [(S + '4-after-4.png', 'delete-customer', 'Delete in the Confirmation - the Delete Customer window', [(DC, G, '"This customer is the default Bill To for BT-S12-1 Branch. Remove it from that customer first." - link, Cancel, Remove As Default Bill To')]),
 (S + '5-cancel.png', 'cancel', 'After Cancel', [([832, 80, 1216, 1600], G, 'Delete Customer closed')]), (S + '6-payer.png', 'payer', 'BT-S12-1 Payer again', [(PAYS, G, 'Not deleted - "Pays for" 1')]),
 (S + '7-branch.png', 'branch', 'BT-S12-1 Branch', [([60, 650, 460, 90], G, 'Bill Invoices To BT-S12-1 Payer')])])
R[296771] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: deleting a customer that is a default opens Delete Customer, and Cancel keeps it → Verified/Passed (Screenshots 4, 6)',
 'Step 1: the card shows "Pays for" 1 → Verified/Passed (Screenshot 1)'] + H3 + ['Step 4: a window titled "Delete Customer" reads "This customer is the default Bill To for BT-S12-1 Branch. Remove it from that customer first."; "BT-S12-1 Branch" is a link; buttons "Cancel" and "Remove As Default Bill To" → Verified/Passed (Screenshot 4)',
 'Step 5: Cancel closes the "Delete Customer" window → Verified/Passed (Screenshot 5)', 'Step 6: the page of "BT-S12-1 Payer" opens (not deleted) and still shows "Pays for" 1 → Verified/Passed (Screenshot 6)',
 'Step 7: "BT-S12-1 Branch" still shows "Bill Invoices To" with "BT-S12-1 Payer" → Verified/Passed (Screenshot 7)']
build(296772, head(296772, 'BT-S12-2 Payer', 2) + [(S + '4-after-4.png', 'delete-customer', 'The Delete Customer window', [(DC, G, '"...for BT-S12-2 Alpha Branch, BT-S12-2 Zulu Branch..." - Alpha before Zulu; links in the same order')]),
 (S + '5-remove.png', 'remove', 'Remove As Default Bill To', [(RM, G, '"Remove BT-S12-2 Payer as the default Bill To for 2 customers? Open work orders keep their Bill To." - Cancel, Remove')]),
 (S + '6-back.png', 'back', 'After Remove', [(CONF, G, 'The delete Confirmation shows again')]), (S + '7-cancel.png', 'cancel', 'Cancel in the Confirmation', [([832, 80, 1216, 1600], G, 'Confirmation closed')]),
 (S + '8-payer.png', 'payer', 'BT-S12-2 Payer again', [(PAYS, G, 'Not deleted - no "Pays for" counter')]), (S + '9-alpha.png', 'alpha', 'BT-S12-2 Alpha Branch', [([60, 650, 460, 90], G, 'No "Bill Invoices To" line here')]),
 (S + '10-zulu.png', 'zulu', 'BT-S12-2 Zulu Branch', [([60, 650, 460, 90], G, 'No "Bill Invoices To" line here')])])
R[296772] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: Remove As Default Bill To clears both defaults and returns to the Confirmation → Verified/Passed (Screenshots 6, 8-10)',
 'Step 1: the card shows "Pays for" 2 → Verified/Passed (Screenshot 1)'] + H3 + ['Step 4: "Delete Customer" reads "This customer is the default Bill To for BT-S12-2 Alpha Branch, BT-S12-2 Zulu Branch. Remove it from those customers first." (Alpha before Zulu); the links follow the same order → Verified/Passed (Screenshot 4)',
 'Step 5: "Remove as default Bill To" reads "Remove BT-S12-2 Payer as the default Bill To for 2 customers? Open work orders keep their Bill To." with "Cancel" then "Remove", left to right → Verified/Passed (Screenshot 5)',
 'Step 6: Remove closes it and the delete "Confirmation" shows again → Verified/Passed (Screenshot 6)', 'Step 7: Cancel closes the "Confirmation" → Verified/Passed (Screenshot 7)',
 'Step 8: "BT-S12-2 Payer" was not deleted; its card shows Contacts and Assets and no "Pays for" counter → Verified/Passed (Screenshot 8)',
 'Steps 9-10: "BT-S12-2 Alpha Branch" and "BT-S12-2 Zulu Branch" show no "Bill Invoices To" line → Verified/Passed (Screenshots 9, 10)']
build(296780, head(296780, 'BT-S12-10NorthernPlainsHeavyTruckandTrailerRepairServicesWest', 3) + [(S + '4-after-4.png', 'delete-customer', 'The Delete Customer window (1440 px wide)', [(DCL, G, 'Three names A to Z (symbols customer first), links in the same order; every name inside the window; & " \' < > as typed; both buttons fully visible')]),
 (S + '5-remove.png', 'remove', 'Remove As Default Bill To', [(RM, G, 'The question stays inside the window; Remove and Cancel fully visible')]),
 (S + '6-cancel1.png', 'cancel1', 'Cancel in Remove as default Bill To', [(DCL, G, 'Back to Delete Customer')]), (S + '7-cancel2.png', 'cancel2', 'Cancel in Delete Customer', [([832, 80, 1216, 1600], G, 'Delete Customer closed')]),
 (S + '8-again.png', 'again', 'The payer\'s page again', [(PAYS, G, 'Not deleted - "Pays for" 3')])])
R[296780] = ['Passed (tested on the QA site qb1, 10 Dec 2026, window 1440 pixels wide).', 'Title: long and special-character names stay inside the Delete Customer windows → Verified/Passed (Screenshots 4, 5)',
 'Step 1: the page opens with "Pays for" 3 → Verified/Passed (Screenshot 1)'] + H3 + [
 'Step 4: "Delete Customer" names the three dependents A to Z, comma separated: BT-S12-10 A&B "Fleet" O\'Neil (1<2) & 3>1 Sons, then "BT-S12-10 Northern Plains Heavy Truck and Trailer Repair Services West", then "BT-S12-10 Short Branch"; the links follow the same order → Verified/Passed (Screenshot 4)',
 'Step 4: every name wraps inside the window, nothing runs past its edge or covers another name; & " \' < > show as typed; "Cancel" and "Remove As Default Bill To" are fully visible → Verified/Passed (Screenshot 4)',
 'Step 5: "Remove as default Bill To" reads "Remove BT-S12-10NorthernPlainsHeavyTruckandTrailerRepairServicesWest as the default Bill To for 3 customers? Open work orders keep their Bill To."; the question stays inside and does not cover the buttons; "Remove" and "Cancel" fully visible → Verified/Passed (Screenshot 5)',
 'Step 6: Cancel closes "Remove as default Bill To" → Verified/Passed (Screenshot 6)', 'Step 7: Cancel closes "Delete Customer" → Verified/Passed (Screenshot 7)', 'Step 8: the page opens (not deleted) with "Pays for" 3 - no default was removed → Verified/Passed (Screenshot 8)']
build(383933, head(383933, 'BT-S12-11 Payer', 4) + [(S + '4-after-4.png', 'delete-customer', 'The Delete Customer window', [([832, 520, 1216, 760], G, '"...for BT-S12-11 Alpha Branch, BT-S12-11 Bravo Branch, BT-S12-11 Charlie Branch and 1 more..." - four links Alpha, Bravo, Charlie, Delta')]),
 (S + '5-delta.png', 'delta', 'After clicking "BT-S12-11 Delta Branch"', [([60, 690, 460, 80], G, 'Bill Invoices To BT-S12-11 Payer')])])
R[383933] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: Delete Customer names the first three dependents A to Z and how many more → Verified/Passed (Screenshot 4)',
 'Step 1: the card shows "Pays for" 4 → Verified/Passed (Screenshot 1)'] + H3 + ['Step 4: "Delete Customer" reads "This customer is the default Bill To for BT-S12-11 Alpha Branch, BT-S12-11 Bravo Branch, BT-S12-11 Charlie Branch and 1 more. Remove it from those customers first."; "BT-S12-11 Delta Branch" is not named in the message → Verified/Passed (Screenshot 4)',
 'Step 4: all four are links, in order Alpha, Bravo, Charlie, Delta; buttons "Cancel" and "Remove As Default Bill To" → Verified/Passed (Screenshot 4)',
 'Step 5: clicking "BT-S12-11 Delta Branch" opens its page, showing "Bill Invoices To" with "BT-S12-11 Payer" → Verified/Passed (Screenshot 5)']
build(383942, head(383942, 'BT-S12-12 Payer', 3) + [(S + '4-after-4.png', 'delete-customer', 'The Delete Customer window', [([832, 560, 1216, 680], G, '"...for BT-S12-12 Alpha Branch, BT-S12-12 Bravo Branch, BT-S12-12 Charlie Branch..." - no "and ... more"; three links in the same order')])])
R[383942] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: Delete Customer names all three dependents A to Z when there are three → Verified/Passed (Screenshot 4)',
 'Step 1: the card shows "Pays for" 3 → Verified/Passed (Screenshot 1)'] + H3 + ['Step 4: "Delete Customer" reads "This customer is the default Bill To for BT-S12-12 Alpha Branch, BT-S12-12 Bravo Branch, BT-S12-12 Charlie Branch. Remove it from those customers first." - all three named A to Z, no "and ... more" → Verified/Passed (Screenshot 4)',
 'Step 4: the three links follow the same order; buttons "Cancel" and "Remove As Default Bill To" → Verified/Passed (Screenshot 4)']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

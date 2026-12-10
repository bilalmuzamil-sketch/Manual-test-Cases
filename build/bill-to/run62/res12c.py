"""res12c.py — 10 Dec 2026, Bill To run 62 section 12 restricted users (s12r): 296777 Passed; 296778 Blocked (a user without Customers Create & Edit has no Edit Customer, so Delete cannot be reached)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; S = 'Screenshot-'; R = {}
build(296777, [(S + '1-page.png', 'page', 'Customer page of BT-S12-8 Payer (user without View and Manage AP/AR Data)', [([60, 154, 460, 160], G, 'BT-S12-8 Payer')]),
 (S + '2-edit.png', 'edit', 'Edit Customer', [([1228, 1580, 370, 72], G, 'Delete')]), (S + '3-confirm.png', 'confirm', 'Delete - the Confirmation', [([832, 692, 1216, 400], G, 'Confirmation')]),
 (S + '4-delete-customer.png', 'delete-customer', 'Delete in the Confirmation', [([832, 608, 1216, 568], G, '"This customer is the default Bill To for BT-S12-8 Branch. Remove it from that customer first." - Cancel only')]),
 (S + '5-branch.png', 'branch', 'After clicking "BT-S12-8 Branch"', [([60, 460, 460, 80], G, 'Bill Invoices To BT-S12-8 Payer')])])
R[296777] = ['Passed (tested on the QA site qb1, 10 Dec 2026, signed in as a test user whose role has Customers View and Create & Edit but not View and Manage AP/AR Data).',
 'Title: without AP/AR Data, Delete Customer has no "Remove As Default Bill To" → Verified/Passed (Screenshot 4)',
 'Step 1: the customer page of "BT-S12-8 Payer" opens → Verified/Passed (Screenshot 1)', 'Step 2: Edit Customer opens and "Delete" is offered → Verified/Passed (Screenshot 2)',
 'Step 3: the "Confirmation" window asks "Are you sure you want to delete this company?" → Verified/Passed (Screenshot 3)',
 'Step 4: "Delete Customer" reads "This customer is the default Bill To for BT-S12-8 Branch. Remove it from that customer first."; it has "Cancel" and no "Remove As Default Bill To" → Verified/Passed (Screenshot 4)',
 'Step 5: clicking "BT-S12-8 Branch" opens its page, showing "Bill Invoices To" with "BT-S12-8 Payer" → Verified/Passed (Screenshot 5)']
build(296778, [(S + '1-page.png', 'page', 'Customer page of BT-S12-9 Payer (user without Customers Create & Edit)', [([60, 154, 460, 160], G, 'No edit icon on the customer card')])])
R[296778] = ['**Blocked at Step 2 (Screenshot 1)** — tested on the QA site qb1, 10 Dec 2026, signed in as a test user whose role has Customers View and View and Manage AP/AR Data but not Customers Create & Edit (role "ZZ BT NoCustCE").',
 '**Step 2: the customer card has no edit icon for this user, so "Edit Customer" - and its "Delete" button, the only way to delete a customer - cannot be opened → Blocked (Screenshot 1)**',
 'Step 1: the customer page of "BT-S12-9 Payer" opens → Verified/Passed (Screenshot 1)',
 'The test needs a user who can delete customers without Customers Create & Edit; on this build deleting is only reachable through Edit Customer, which needs Create & Edit, so that user cannot be made. Put to the QA lead: if this is intended, the test cannot run as written; no ticket.']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

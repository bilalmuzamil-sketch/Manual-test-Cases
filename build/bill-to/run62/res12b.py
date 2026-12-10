"""res12b.py — 10 Dec 2026, Bill To run 62 section 12 second batch: 296774 296775 296776 (s12a-776, toast photographed within 1 s) and 296779 (s12c + production pr07) Passed."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; R = {}; S = 'Screenshot-'; CONF = [832, 692, 1216, 400]; DC = [832, 608, 1216, 568]; PAYS = [60, 980, 460, 120]; EDITDEL = [1228, 1580, 370, 72]; TOAST = [1880, 1628, 800, 152]; BTF = [82, 1252, 396, 84]
H3 = ['Step 2: Edit Customer opens and "Delete" is offered → Verified/Passed (Screenshot 2)', 'Step 3: a "Confirmation" window asks "Are you sure you want to delete this company?" with "Cancel" and "Delete" → Verified/Passed (Screenshot 3)']
def head(payer, pays):
    return [(S + '1-page-1.png', 'page', f'Customer page of {payer}', [(PAYS, G, pays)]), (S + '2-edit-2.png', 'edit', 'Edit Customer', [(EDITDEL, G, 'Delete')]),
            (S + '3-confirm-3.png', 'confirm', 'Delete - the Confirmation', [(CONF, G, '"Are you sure you want to delete this company?" - Cancel, Delete')])]
TOASTTXT = 'Error toast "Company with a work order cannot be deleted." - "Please try to resolve this."; no Delete Customer window'
for item, payer, what in [(296774, 'BT-S12-4 Payer', 'a work order'), (296775, 'BT-S12-5 Payer', 'a part sale')]:
    build(item, head(payer, 'No "Pays for" counter') + [(S + '4-quick-4.png', 'toast', 'Within 1 second of Delete in the Confirmation', [(TOAST, G, TOASTTXT)]),
     (S + '5-after-4.png', 'faded', 'About 4 seconds later', [([1880, 1628, 800, 152], G, 'The toast has faded')]), (S + '6-again.png', 'again', f'{payer} again', [([60, 154, 460, 120], G, 'Not deleted')])])
    R[item] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', f'Title: a customer that is the Bill To on {what} cannot be deleted → Verified/Passed (Screenshots 4, 6)',
     f'Step 1: the customer page of "{payer}" opens with no "Pays for" counter → Verified/Passed (Screenshot 1)'] + H3 + [
     'Step 4: an error toast reads "Company with a work order cannot be deleted.", captioned "Please try to resolve this.", and is gone about 4 seconds later; no "Delete Customer" window opens → Verified/Passed (Screenshots 4, 5)',
     f'Step 5: the page of "{payer}" opens - it was not deleted → Verified/Passed (Screenshot 6)', 'Note: the "Confirmation" window stays open behind the toast until Cancel is pressed; the test does not say otherwise.']
build(296776, head('BT-S12-6 Payer', '"Pays for" 1') + [(S + '4-quick-4.png', 'toast', 'Within 1 second of Delete in the Confirmation', [(TOAST, G, TOASTTXT)]),
 (S + '6-wo.png', 'wo', 'Work order BT-S12-6 (S12289-20032) - Customer card', [(BTF, G, 'Bill To - BT-S12-6 Payer')]), (S + '7-self.png', 'self', '"BT-S12-6 Branch (this customer)" picked', [(BTF, G, 'Bill To - This Customer')]),
 (S + '8-page-8.png', 'page2', 'BT-S12-6 Payer again', [(PAYS, G, 'Not deleted - "Pays for" 1')]), (S + '10-confirm-10.png', 'confirm2', 'Delete again - the Confirmation', [(CONF, G, 'The Confirmation shows again')]),
 (S + '12-after-11.png', 'delete-customer', 'Delete in the Confirmation', [(DC, G, '"This customer is the default Bill To for BT-S12-6 Branch. Remove it from that customer first."')])])
R[296776] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: a payer on a work order gets the work order refusal before Delete Customer → Verified/Passed (Screenshots 4, 9)',
 'Step 1: the card shows "Pays for" 1 → Verified/Passed (Screenshot 1)'] + H3 + [
 'Step 4: an error toast reads "Company with a work order cannot be deleted.", captioned "Please try to resolve this.", and fades; no "Delete Customer" window; the customer is not deleted → Verified/Passed (Screenshots 4, 7)',
 'Steps 5-6: work order BT-S12-6 opens; its "Bill To" reads "BT-S12-6 Payer" → Verified/Passed (Screenshot 5)', 'Step 7: after picking "BT-S12-6 Branch (this customer)" the field reads "This Customer" → Verified/Passed (Screenshot 6)',
 'Step 8: the page of "BT-S12-6 Payer" opens - not deleted → Verified/Passed (Screenshot 7)', 'Steps 9-10: Edit Customer opens and the "Confirmation" shows again → Verified/Passed (Screenshot 8)',
 'Step 11: the "Delete Customer" window opens reading "This customer is the default Bill To for BT-S12-6 Branch. Remove it from that customer first." → Verified/Passed (Screenshot 9)']
build(296779, [(S + '1-c-page-1.png', 'page', 'Customer page of BT-S12-7 Payer', [(PAYS, G, 'Contacts 1 - "Pays for" 1')]),
 (S + '2-c-edit-2.png', 'edit', 'Edit Customer - hover on Delete', [(EDITDEL, G, 'Delete greyed out'), ([1000, 1680, 823, 63], G, '"Deletion is not possible because this company has related contacts."')]),
 (S + '3-c-contact-gone.png', 'contact-gone', 'After deleting "BT-S12-7 Contact" (Contacts tab → edit → Delete → Delete)', [(PAYS, G, 'Contacts 0 - "Pays for" 1')]),
 (S + '5-c-edit-8.png', 'edit2', 'Edit Customer again', [(EDITDEL, G, 'Delete - now offered')]), (S + '6-c-confirm-9.png', 'confirm', 'Delete - the Confirmation', [(CONF, G, 'The Confirmation')]),
 (S + '7-c-after-10.png', 'delete-customer', 'Delete in the Confirmation', [(DC, G, '"This customer is the default Bill To for BT-S12-7 Branch. Remove it from that customer first."')]),
 (S + '8-c-not-deleted.png', 'not-deleted', 'After Cancel', [(PAYS, G, 'Not deleted - "Pays for" 1')]),
 ('Prod-delete-greyed.png', 'prod', 'PRODUCTION today (app.shopview.com) - a customer with a contact, asset and work orders', [(EDITDEL, G, 'Delete greyed out here too'), ([900, 1660, 1100, 120], G, 'Tooltip: "...cannot be deleted for the following reasons: ... has related contacts."')])])
R[296779] = ['Passed (tested on the QA site qb1, 10 Dec 2026; production compared the same day).', 'Title: a payer with a contact gets the contact refusal before Delete Customer → Verified/Passed (Screenshots 2, 6)',
 'Step 1: the card shows "Pays for" 1 and one contact → Verified/Passed (Screenshot 1)',
 'Steps 2-4: the app\'s existing refusal for a customer with contacts comes first: in Edit Customer the "Delete" button is greyed out and its tooltip reads "Deletion is not possible because this company has related contacts."; no "Delete Customer" window opens → Verified/Passed (Screenshot 2) - see Note',
 'Step 5: the page opens (not deleted) with "Pays for" 1 → Verified/Passed (Screenshot 3)', 'Step 6: after deleting "BT-S12-7 Contact" the contact count drops to 0 → Verified/Passed (Screenshot 3)',
 'Steps 7-8: Edit Customer opens, "Delete" is now offered, and the "Confirmation" shows → Verified/Passed (Screenshots 4, 5)',
 'Step 9: the "Delete Customer" window opens reading "This customer is the default Bill To for BT-S12-7 Branch. Remove it from that customer first." → Verified/Passed (Screenshot 6)',
 'Step 10: Cancel closes it and the customer is not deleted → Verified/Passed (Screenshot 7)',
 'Note: the test expects the contact refusal after the Confirmation (steps 3-4); the app gives it earlier, by greying out "Delete" with the tooltip above, so the Confirmation never opens while the contact exists. Production does the same today (Screenshot 8), so this is the existing refusal the test asks to record, not a Bill To change.']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')
# 296773 (s12a-r2 steps 1-7 + s12c-773 steps 8-11)
R2 = {}
build(296773, head('BT-S12-3 Payer', '"Pays for" 1') + [(S + '4-after-4.png', 'delete-customer', 'Delete in the Confirmation', [(DC, G, '"This customer is the default Bill To for BT-S12-3 Branch. Remove it from that customer first."')]),
 (S + '5-remove.png', 'remove', 'Remove As Default Bill To', [([832, 672, 1216, 440], G, '"Remove BT-S12-3 Payer as the default Bill To for 1 customer? Open work orders keep their Bill To." - Cancel, Remove')]),
 (S + '6-back.png', 'back', 'After Remove', [(CONF, G, 'The delete Confirmation shows again')]), (S + '7-deleted.png', 'deleted', 'Delete in the Confirmation', [([600, 100, 2230, 500], G, 'Deleted: the app returns to the Customers list; no Delete Customer window')]),
 (S + '1-c-search-payer.png', 'search-payer', 'Customers - search "BT-S12-3 Payer"', [([600, 400, 2230, 300], G, 'No customer found')]),
 (S + '2-c-search-branch.png', 'search-branch', 'Customers - search "BT-S12-3 Branch"', [([600, 400, 2230, 120], G, 'BT-S12-3 Branch found - the search works')]),
 (S + '3-c-branch.png', 'branch', 'BT-S12-3 Branch', [(PAYS, G, 'Contacts and Assets counters'), ([60, 650, 460, 90], G, 'No "Bill Invoices To" line (it would sit above Sales Representative) - it bills itself')])])
R2[296773] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: after Remove As Default Bill To, deleting again removes the payer → Verified/Passed (Screenshots 7, 8)',
 'Step 1: the card shows "Pays for" 1 → Verified/Passed (Screenshot 1)'] + H3 + ['Step 4: "Delete Customer" reads "This customer is the default Bill To for BT-S12-3 Branch. Remove it from that customer first." → Verified/Passed (Screenshot 4)',
 'Step 5: "Remove as default Bill To" reads "Remove BT-S12-3 Payer as the default Bill To for 1 customer? Open work orders keep their Bill To." with "Cancel" then "Remove" → Verified/Passed (Screenshot 5)',
 'Step 6: Remove closes it and the delete "Confirmation" shows again → Verified/Passed (Screenshot 6)', 'Step 7: Delete deletes the customer; no "Delete Customer" window opens → Verified/Passed (Screenshot 7)',
 'Steps 8-9: the Customers list opens; searching "BT-S12-3 Payer" finds nothing → Verified/Passed (Screenshot 8)', 'Step 10: "BT-S12-3 Branch" is found → Verified/Passed (Screenshot 9)',
 'Step 11: its card shows Contacts and Assets counters and no "Bill Invoices To" line → Verified/Passed (Screenshot 10)']
for i, L in R2.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')

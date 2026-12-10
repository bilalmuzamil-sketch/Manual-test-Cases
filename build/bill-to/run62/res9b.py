"""res9b.py — 10 Dec 2026, Bill To run 62 sections 9 and 4, from s09a (del / 747 re-runs) and s04b-644: 296740 296745 296747 296644 Passed."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; R = {}; S = 'Screenshot-'; DLG = [640, 84, 1600, 1616]; ROWS = [690, 444, 1500, 230]; FINV = [2200, 380, 600, 200]
for item, n, wo, aaa_on in [(296740, 'BT-S9-1', 'S12289-20033', False), (296745, 'BT-S9-7', 'S12289-20038', True)]:
    if aaa_on:
        sendtxt = f'Only "Aaa Aaa {n}" (with its email) - ticked; the Billing contact (no email) is not offered; no "{n} Own Contact"'
        step2 = [f'Step 2: the "Sending invoice" window lists "Aaa Aaa {n}" with its email address, ticked, and it is the only ticked contact; the Billing contact (which has no email) is not ticked - it is not offered → Verified/Passed (Screenshot 2)', f'Step 2: "{n} Own Contact" is not listed → Verified/Passed (Screenshot 2)']
    else:
        sendtxt = f'"Aaa Aaa {n}" (not ticked) and "{n} Billing Contact" (ticked), each with its email; no "{n} Own Contact"; "Include \'For Customer\' Attachments" unticked'
        step2 = [f'Step 2: the "Sending invoice" window lists the payer\'s contacts "Aaa Aaa {n}" and "{n} Billing Contact", each with its name and email → Verified/Passed (Screenshot 2)',
                 f'Step 2: the Billing contact is ticked; "Aaa Aaa {n}" is listed but not ticked → Verified/Passed (Screenshot 2)', f'Step 2: "{n} Own Contact" is not listed; "Include \'For Customer\' Attachments in email" is unticked → Verified/Passed (Screenshot 2)']
    build(item, [(S + '1-fin.png', 'fin', f'Work order {n} ({wo}) - Finance tab', [(FINV, G, 'The invoice')]), (S + '2-send-2.png', 'send', 'Sending invoice', [(ROWS, G, sendtxt)]),
     (S + '3-closed-3.png', 'closed', 'Window closed with its X - nothing sent', [(FINV, G, 'Back on the Finance tab, no email sent')]),
     (S + '4-contacts-4.png', 'contacts', f'{n} Payer - Contacts tab', [([616, 498, 2293, 192], G, f'"Aaa Aaa {n}" and the Billing contact')]),
     (S + '5-edit-5.png', 'edit', f'Edit Contact of "Aaa Aaa {n}"', [([1717, 1134, 143, 71], G, 'Delete (then Delete in the Confirmation)')]),
     (S + '6-deleted-5.png', 'deleted', 'After deleting the contact', [([616, 498, 2293, 96], G, f'"Aaa Aaa {n}" gone; the Billing contact kept')])])
    R[item] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', f'Title: the send window offers the Bill To\'s contacts and ticks the right one → Verified/Passed (Screenshot 2)',
               'Step 1: the Finance tab shows the invoice → Verified/Passed (Screenshot 1)'] + step2 + ['Step 3: the window closes with its X; no email is sent → Verified/Passed (Screenshot 3)',
               f'Step 4: the payer\'s page lists the Billing contact and "Aaa Aaa {n}" → Verified/Passed (Screenshot 4)', f'Step 5: after deleting "Aaa Aaa {n}" (Edit Contact → Delete → Delete) the payer\'s contacts still include the Billing contact → Verified/Passed (Screenshots 5, 6)']
build(296747, [(S + '1-fin.png', 'fin', 'Work order BT-S9-9 (S12289-20039) - Finance tab', [(FINV, G, 'The invoice')]),
 (S + '4-send-2.png', 'send', 'Sending invoice - list filled', [(ROWS, G, '"Bella Baker BT-S9-9" ticked; no "BT-S9-9 Own Contact"')])])
R[296747] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: the send window never shows the customer\'s own contacts while it loads → Verified/Passed (Screenshot 2)',
 'Step 1: the Finance tab shows the invoice → Verified/Passed (Screenshot 1)', 'Step 2: when the list has filled, "BT-S9-9 Own Contact" is not listed → Verified/Passed (Screenshot 2)',
 'Step 2: when the list has filled, "Bella Baker BT-S9-9" is listed and ticked → Verified/Passed (Screenshot 2)',
 'Note: the script read the window\'s text the moment it opened: it said "Loading the Bill To\'s contacts..." with no contact listed, then only Bella Baker. That instant is too short for a picture (the test itself says so); the own contact never appeared in any reading.']
build(296644, [(S + '1-open.png', 'open', 'Work order BT-S4-2', [([82, 921, 292, 50], G, 'For BT-S4-2 Customer')]),
 (S + '2-card.png', 'card', 'Customer card', [([82, 1252, 396, 84], G, 'Bill To - BT-S4-2 Payer'), ([82, 1148, 396, 72], G, 'Authorizer - none yet')]),
 (S + '3-list.png', 'list', 'Authorizer list', [([80, 1332, 396, 102], G, '"BT-S4-2 Bert" with "BT-S4-2 Payer" on its second line')]),
 (S + '4-picked.png', 'picked', 'BT-S4-2 Bert picked', [([82, 1148, 396, 72], G, 'Authorizer - BT-S4-2 Bert')]),
 (S + '5-reload.png', 'reload', 'After reloading the page', [([82, 1148, 396, 72], G, 'Authorizer - still BT-S4-2 Bert'), ([82, 1252, 396, 84], G, 'Bill To - still BT-S4-2 Payer')]),
 (S + '6-finance.png', 'finance', 'Finance tab', [([1980, 481, 428, 120], G, 'The estimate')]),
 ('Print-8-p1.png', 'print', 'The estimate PDF (Print)', [([340, 520, 235, 46], G, 'Authorizer BT-S4-2 Bert')])])
R[296644] = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: a payer\'s contact saved as Authorizer prints as the authorizer on the estimate → Verified/Passed (Screenshot 7)',
 'Step 1: work order BT-S4-2 opens for "BT-S4-2 Customer" → Verified/Passed (Screenshot 1)', 'Step 2: the "Bill To" field reads "BT-S4-2 Payer" → Verified/Passed (Screenshot 2)',
 'Step 3: "BT-S4-2 Bert" is in the list with "BT-S4-2 Payer" on its second line → Verified/Passed (Screenshot 3)', 'Step 4: Authorizer shows "BT-S4-2 Bert" → Verified/Passed (Screenshot 4)',
 'Steps 5-6: after a reload the work order opens again; Authorizer still "BT-S4-2 Bert", Bill To still "BT-S4-2 Payer" → Verified/Passed (Screenshot 5)',
 'Step 7: the Finance tab shows the estimate → Verified/Passed (Screenshot 6)', 'Step 8: the estimate shows "Authorizer BT-S4-2 Bert" → Verified/Passed (Screenshot 7)']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

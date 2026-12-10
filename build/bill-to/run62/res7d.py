"""res7d.py — 10 Dec 2026, Bill To run 62 section 7: the New Work Order credit prompts (296707 296708 396666 396668), all Passed. Pictures 1-5 from
s07c (ev/<item>), picture 6 from s07f (wolist/<item>.png: the customer's page, Work Orders tab, Status filter cleared — no work order was created)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
CONF = [832, 664, 1216, 456]; TAB = [600, 176, 260, 48]; LIST = [610, 420, 2210, 200]
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'
C = {296707: ('BT-S7-10 Branch', 'The Bill To customer, BT-S7-10 Hold Payer, is on Credit Hold and the work order will not be able to be invoiced.', 'names the payer BT-S7-10 Hold Payer on Credit Hold, although BT-S7-10 Branch is on COD', 'no'),
     296708: ('BT-S7-11 Branch', 'The Bill To customer, BT-S7-11 Over Payer, is over their credit limit.', 'names the payer BT-S7-11 Over Payer as over its limit, although BT-S7-11 Branch owes nothing', 'no'),
     396666: ('BT-S7-34 Self Hold', 'This customer is on credit hold and the work order will not be able to be invoiced.', 'is about the customer itself; no "The Bill To customer"', 'no'),
     396668: ('BT-S7-36 Self Over', 'This customer is over their credit limit.', 'is about the customer itself; no "The Bill To customer"', 'one')}
for item, (cu, msg, why, wos) in C.items():
    e = f'ev/{item}/'
    build(item, [(e + 'Screenshot-1-new-wo.png', 'new-wo', 'Work Orders > Create Work Order', [([832, 584, 1216, 640], G, 'New Work Order window')]),
     (e + 'Screenshot-2-cust.png', 'cust', 'Customer picked', [([850, 714, 957, 112], G, f'{cu} picked')]),
     (e + 'Screenshot-3-asset.png', 'asset', 'Asset picked', [([850, 826, 957, 112], G, 'Its asset picked')]),
     (e + 'Screenshot-4-submit.png', 'confirm', 'After Save - the confirmation', [(CONF, G, f'Are you sure you want to open a new work order? {msg}')]),
     (e + 'Screenshot-5-cancelled.png', 'cancelled', 'After Cancel', [([0, 0, 2880, 1800], G, 'Confirmation closed')]),
     (f'wolist/{item}.png', 'no-wo', f'Customer page of {cu} - Work Orders tab, Status filter cleared', [(TAB, G, 'Work Orders - ' + ('(1): only the invoiced work order it already had' if wos == 'one' else 'no count: no work order')), (LIST, G, 'No new work order')])])
    L = [f'Passed (tested on the QA site qb1, 10 Dec 2026).',
     f'Title: the New Work Order prompt {why} → Verified/Passed (Screenshot 4)',
     'Step 1: Work Orders > "Create Work Order" opens the New Work Order window → Verified/Passed (Screenshot 1)',
     f'Step 2: "{cu}" is picked → Verified/Passed (Screenshot 2)', 'Step 3: its asset is picked → Verified/Passed (Screenshot 3)',
     f'Step 4: after Save the confirmation reads "Are you sure you want to open a new work order? {msg}" → Verified/Passed (Screenshot 4)',
     f'Step 5: Cancel closes the confirmation, and {cu}\'s page shows ' + ('only the invoiced work order it already had' if wos == 'one' else 'no work order') + ' with the Status filter cleared, so none was created → Verified/Passed (Screenshots 5, 6)']
    if item in (396666, 396668): L.insert(6, 'Step 4: the text does not contain "The Bill To customer" → Verified/Passed (Screenshot 4)')
    open(f'{D}results/{item}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok')

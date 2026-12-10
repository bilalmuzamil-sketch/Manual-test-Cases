"""q1b_build.py — 10 Dec 2026, QA lead ruling Q1 (follow Chris Ward's answer to question 36: an invoiced work order has no Change Customer;
staff reverse the invoice first), the last two of the invoiced Change Customer tests. 296727 gets the same reverse-first route as q1_build.py;
296726 keeps its rename steps 1-9 word for word and its steps 10-13 (Change Customer on the invoiced work order) become one check that the
invoiced work order offers no Change Customer. Writes <item>.q1.json for edit_case.py."""
import json, html, sys
sys.path.insert(0, '.')
import q1_build as q
E_ = q.E_
# 296727 — self-billed, reverse-first
q.build('296727', 'A self-billed invoice stays self-billed: after Reverse and Change Customer the new invoice has one Bill To block for the new customer',
        'BT-S8-14', 'BT-S8-14 Solo', 'This customer', 'BT-S8-14 Other', 'This customer', q.N1, False)
# 296726 — rename, then the invoiced work order has no Change Customer
S = ['Open work order BT-S8-4\'s Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab).',
     'Click the print icon ("Print") on the Finance tab; the invoice\'s PDF opens in a new tab.',
     'Open the customer page of "BT-S8-4 Customer" (Customers in the top menu, then click the name; type it in Search if it is not listed).',
     'Click the edit icon at the top right of the customer card (the "Edit Customer" window opens).',
     'Change the name to "BT-S8-4 Renamed".', 'Change "Address 1" to "200 Second Avenue".', 'Click "Save".',
     'Open work order BT-S8-4\'s Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab).',
     'Click the print icon ("Print") on the Finance tab; the invoice\'s PDF opens in a new tab.',
     'Expand work order BT-S8-4\'s Customer card and look at its top right corner.']
E = [['The Finance tab shows the invoice.'], ['The Customer block prints "BT-S8-4 Customer" and "100 First Avenue"; the Bill To block prints "BT-S8-4 Payer".'],
     ['The customer page opens.'], ['The Edit Customer window opens.'], ['The name field reads "BT-S8-4 Renamed".'], ['"Address 1" reads "200 Second Avenue".'],
     ['The customer\'s page shows "BT-S8-4 Renamed" with "200 Second Avenue".'], ['The Finance tab shows the invoice.'],
     ['The Customer block still prints "BT-S8-4 Customer" and "100 First Avenue"; "BT-S8-4 Renamed" and "200 Second Avenue" are not on the invoice.'],
     [f'No "Change Customer" button (the two arrows) shows while the work order is invoiced, so the issued invoice cannot be moved to another customer. Source: {q.SRC}, {q.N1} {q.Q36}']]
st = '<ol>' + ''.join(f'<li>{E_(s)}</li>' for s in S) + '</ol>'
ex = ''.join(f'<p><strong>Step {n}:</strong></p><ul>' + ''.join(f'<li>{E_(x)}</li>' for x in e) + '</ul>' for n, e in enumerate(E, 1))
ex += '<p></p><p>Steps 10-13 reworded on 12/10/2026 to one check (QA lead decision, 10 Dec 2026: follow Chris Ward\'s answer to question 36).</p><p>Last checked against build v26.48.3-8cd0422 (QA site qb1) on 12/10/2026.</p><p>AUTOMATION: READY</p>'
json.dump({'title': 'An invoice keeps its saved customer name and address after a rename, and cannot be moved to another customer while invoiced', 'steps': st, 'expected': ex, 'n_steps': len(S)}, open('296726.q1.json', 'w'), indent=1)
print('ok')

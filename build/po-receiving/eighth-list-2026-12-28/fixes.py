# My corrections after reading every draft against Ammar's answers.
for k in ('PR-F8-2-34','PR-F8-2-35'):
    for e in C[k]['expected']: e['results']=[r.replace(', as before.','.') for r in e['results']]

# PRD comment 1105920184 (28 Dec, 22:05 UTC), item 114: the PO and the vendor invoice keep the alternate number that was sent.
d=C['PR-F8-2-13']; d['expected'][0]['results'].append('The PO shows part number "PR-F8-2-13-456", the number that was sent.')
d['steps'].append('In ShopView, open vendor invoice "PR-F8-2-13-INV".'); d['expected'].append({'step':4,'results':['Its line shows part number "PR-F8-2-13-456".']})

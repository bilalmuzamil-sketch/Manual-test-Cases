# My corrections after reading every draft against Ammar's answers.
for k in ('PR-F8-2-34','PR-F8-2-35'):
    for e in C[k]['expected']: e['results']=[r.replace(', as before.','.') for r in e['results']]

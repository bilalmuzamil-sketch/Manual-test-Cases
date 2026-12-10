"""res8c.py — 10 Dec 2026, Bill To run 62 section 8, South Dallas ("Location B", Remit To "To this address", which on qb1 saves no remit
on the invoice): 296729 (modern, Passed). 296739 (legacy) is added once its run finishes."""
import json, shutil, sys
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
PCU = [85, 258, 503, 172]; PBT = [602, 258, 504, 172]; ONE = [85, 258, 1021, 172]; DOC = [996, 758, 1413, 33]
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'
R = {}
if '296729' in sys.argv[1:] or len(sys.argv) == 1:
    build(296729, [('Screenshot-1-finance-1.png', 'finance', 'Work order BT-S8-2-1 (South Dallas) - Finance tab', [(DOC, G, 'The invoice')]),
     ('Print-2-p1.png', 'pdf', 'Work order BT-S8-2-1 (modern) - the PDF the print icon opens', [(PCU, G, 'CUSTOMER - BT-S8-2 Customer'), (PBT, G, 'BILL TO - BT-S8-2 Payer; no Remit Payment To box')]),
     ('Screenshot-2-finance-3.png', 'finance2', 'Work order BT-S8-2-2 (South Dallas, bills itself) - Finance tab', [(DOC, G, 'The invoice')]),
     ('Print-4-p1.png', 'pdf2', 'Work order BT-S8-2-2 (modern) - the PDF the print icon opens', [(ONE, G, 'One BILL TO block - BT-S8-2 Solo; no Customer block, no Remit Payment To')])])
    R[296729] = ['Passed (tested on the QA site qb1, 10 Dec 2026; "Location B" = South Dallas Service Center, whose Remit To is "To this address" - the app has no "none" choice, and with it the invoice keeps no Remit To details). Modern design.',
     'Title: with no Remit To, the modern invoice prints no Remit Payment To box → Verified/Passed (Screenshots 2, 4)',
     'Step 1: the Finance tab shows work order BT-S8-2-1\'s invoice → Verified/Passed (Screenshot 1)',
     'Step 2: two separate boxes - "CUSTOMER" with "BT-S8-2 Customer", 200 Bee Street, Calgary, then "BILL TO" with "BT-S8-2 Payer"; no Remit Payment To box → Verified/Passed (Screenshot 2)',
     'Step 3: the Finance tab shows work order BT-S8-2-2\'s invoice → Verified/Passed (Screenshot 3)',
     'Step 4: one Bill To block naming "BT-S8-2 Solo", 2001 Solo Street, Calgary; no Customer block and no Remit Payment To → Verified/Passed (Screenshot 4)']
for i, L in R.items(): open(f'{D}results/{i}.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n')
print('ok', list(R))

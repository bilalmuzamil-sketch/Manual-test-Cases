"""res10a.py — 10 Dec 2026, Bill To run 62 section 10: 296756 (no Customer column on a tab with nothing billed for someone else) — Passed. s10a.mjs."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'
build(296756, [('Screenshot-1-solo.png', 'solo', 'BT-S10-7 Solo - Invoices tab', [([616, 402, 2204, 96], G, 'Date, Type, No., Memo - no Customer header'), ([616, 498, 2204, 200], G, 'S12289-20001 and S12289-20002 only - not S12289-20003')]),
 ('Screenshot-2-payer.png', 'payer', 'BT-S10-7 Payer - Invoices tab', [([616, 402, 2204, 96], G, 'Customer column after No.'), ([616, 498, 2204, 96], G, 'S12289-20003 - Customer BT-S10-7 Solo')])])
L = ['Passed (tested on the QA site qb1, 10 Dec 2026).',
 'Title: no "Customer" column on an Invoices tab with no invoice billed for someone else → Verified/Passed (Screenshot 1)',
 'Step 1: "BT-S10-7 Solo" lists its two self-billed invoices (S12289-20001, S12289-20002); the headers read Date, Type, No., Memo - no "Customer" header → Verified/Passed (Screenshot 1)',
 'Step 1: work order BT-S10-7\'s invoice (S12289-20003, billed to BT-S10-7 Payer) is not listed → Verified/Passed (Screenshot 1)',
 'Step 2: "BT-S10-7 Payer" lists S12289-20003 with a "Customer" column after "No." reading "BT-S10-7 Solo" → Verified/Passed (Screenshot 2)']
open(f'{D}results/296756.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n'); print('ok')

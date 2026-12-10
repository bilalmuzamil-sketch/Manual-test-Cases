"""res3d.py — 10 Dec 2026, Bill To run 62 section 3: 296637 Passed (history mode via Audit Log → snapshot icon; s03b-r2)."""
import json, shutil
D = '/home/user/Manual-test-Cases/build/bill-to/run62/'
def build(item, seq):
    M = []
    for n, (src, tag, title, marks) in enumerate(seq, 1):
        nf = f'{D}ev/{item}/S{n:02d}-{tag}.png'; shutil.copy(f'{D}ev/{item}/{src}', nf)
        M.append({'n': n, 'file': nf, 'tag': tag, 'title': title, 'marks': [{'b': b, 'kind': k, 'text': t} for b, k, t in marks]})
    json.dump(M, open(f'{D}ev/{item}/marks.json', 'w'), indent=1)
G = 'good'; S = 'Screenshot-'; BAN = [60, 1268 - 1268 + 0, 0, 0]
build(296637, [(S + '2-log-hover.png', 'log', 'Work order BT-S3-16-1 (S12289-19991) - Audit Log', [([614, 909, 36, 36], G, 'The clock icon on "Estimate printed" ("View snapshot") opens the earlier version')]),
 (S + '3-history.png', 'history', 'The earlier version in history mode', [([48, 116, 2780, 90], G, '"WO History" - the earlier version (Lines (1))')]),
 (S + '4-card.png', 'card', 'History mode - Customer card', [([82, 1343, 396, 39], G, 'Bill To - BT-S3-16 Payer, shown as plain text (no list arrow)'), ([82, 1249, 116, 30], G, 'Authorizer')]),
 (S + '5-hover.png', 'hover', 'Pointer on the Bill To field', [([82, 1343, 396, 39], G, 'No tooltip')]),
 (S + '6-click.png', 'click', 'After clicking the Bill To field', [([82, 1343, 396, 39], G, 'No list, no error toast; still BT-S3-16 Payer')]),
 ('B-Screenshot-4-card.png', 'solo-card', 'Work order BT-S3-16-2 (self-billed) in history mode - Customer card', [([82, 1249, 116, 30], G, 'Authorizer, and no Bill To field under it')])])
L = ['Passed (tested on the QA site qb1, 10 Dec 2026).', 'Title: in history mode the Bill To is read-only with no lock message → Verified/Passed (Screenshots 3-5)',
 'Step 1: the earlier version of work order BT-S3-16-1 opens in history mode (Audit Log → the clock icon "View snapshot" on the "Estimate printed" entry → "WO History") → Verified/Passed (Screenshots 1, 2)',
 'Step 2: the "Bill To" field under Authorizer reads "BT-S3-16 Payer" → Verified/Passed (Screenshot 3)', 'Step 3: no tooltip shows on hover → Verified/Passed (Screenshot 4)',
 'Step 4: clicking it shows no error toast and no list; it still reads "BT-S3-16 Payer" → Verified/Passed (Screenshot 5)',
 'Step 5: the earlier version of work order BT-S3-16-2 opens in history mode the same way → Verified/Passed (Screenshot 6)', 'Step 6: the card shows Authorizer and no "Bill To" field under it → Verified/Passed (Screenshot 6)']
open(f'{D}results/296637.txt', 'w').write(L[0] + '\n' + '\n'.join('- ' + x for x in L[1:]) + '\n'); print('ok')

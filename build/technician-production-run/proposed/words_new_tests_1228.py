#!/usr/bin/env python3
"""words_new_tests_1228.py — the word proposals of 28 Dec 2026 for nine new Technician Production tests: writes words-new-tests-1228.json (the table) and cases-new-tests-1228.json (the nine tests with the proposed words, for `TP_CASES=… e2e/run.sh`), and stops when an "old" text is not exactly in the test. Changes nothing in the library."""
import json, os, copy
H = os.path.dirname(os.path.abspath(__file__)); C = {c['id']: c for c in json.load(open(f'{H}/../cases.json'))}; W = []; P = {}
O = '/tmp/claude-0/out/'; import glob
def pic(p): r = sorted(glob.glob(O + p)); return r[-1] if r else p
def add(i, sec, old, new, why, seen): W.append(dict(id=i, section=sec, old=old, new=new, why=why, seen=seen))
ONE = 'This work order has one line. The button at the bottom of the "Tech stories" window then reads "Complete All Lines"; there is no "Complete Line".'
for i, n, r in (('10008394', 7, 'a3'), ('10008395', 10, 'a5'), ('10008406', 6, 'a3')): add(i, f'step {n}', 'Click Complete Line.', 'Click "Complete All Lines".', ONE, pic(f'tp-tpn-{r}-*/*{i}*/step-{n - 1}.png'))
a = pic('tp-tpn-a3-*/*10008394*/step-11.png')
add('10008394', 'step 11', 'Click the chevron on the "Unassigned" row.', 'If there is an "Unassigned" row, click its chevron.', 'Until the defect is fixed the line is not under "Unassigned". In a location with no other unassigned line that row is not there, and the tester cannot do the step. In my run the row was there only because of another job.', a)
add('10008394', 'expected 12, "What you should see until defect SV-15130 is fixed"', 'the line and its $200.00 are under "Deleted technician", not under "Unassigned".', 'the line and its $200.00 are under "Deleted technician", not under "Unassigned". There may be no "Unassigned" row at all.', 'The same reason: without it a tester could take the missing row for a new problem (outcome 2).', a)
add('10008395', 'step 14', 'Click the chevron on the TP-S4-45 Ana row.', 'If there is a TP-S4-45 Ana row, click its chevron.', 'Until the defect is fixed there is no such row, so the step cannot be done.', pic('tp-tpn-a5-*/*10008395*/step-13.png'))
add('10008395', 'expected 15, "What you should see until defect SV-15130 is fixed"', 'after "Save & Close" TP-S4-45 Ana is no longer on the line, and', 'after "Save & Close" TP-S4-45 Ana is no longer on the line (Edit Line may still show the name in step 6), and', 'In two of three tries the name was gone in step 6; in the third Edit Line still showed it, although the site had already taken the technician off. The report was wrong all three times. Without these words a tester could take that for a new problem.', pic('tpn-proposed-p3-*/*10008395*/step-6.png'))
R = {'10008397': ('c4', 5), '10008398': ('c4', 8), '10008399': ('c4', 8), '10008400': ('a5', 8), '10008401': ('a6', 13), '10008402': ('a7', 8)}
for i, (r, n) in R.items():
    t = 'TP-S4-' + str(int(i) - 10008350); d = f'tp-tpn-{r}-*/*{i}*/'
    add(i, 'preconditions', f'"{t} Line 1" is marked Complete today.', f'"{t} Line 1" is marked Complete today: click Complete on it, type a short text in Tech Story and click "Complete Line".', 'The line must have its tech story, because then no window opens when it is completed again (see the Complete step below). With two lines on the work order this button reads "Complete Line".', pic('tpn-byhand/line1-complete.png'))
    add(i, 'step 3', 'Set Status to "In Progress".', 'Set Status to "Authorized".', 'The Status list has four choices: Authorization required, Declined, Authorized, Complete. There is no "In Progress". "Authorized" is the one that opens the line again.', pic(d + 'status-list.png'))
    add(i, 'expected 3', 'Status reads "In Progress".', 'Status reads "Authorized".', 'Follows step 3.', pic(d + 'step-3.png'))
    add(i, 'expected 4', f'The window closes and "{t} Line 1" is In Progress.', f'The window closes and "{t} Line 1" reads Approved.', 'After saving, the Status column of the work order reads "Approved" and the Complete button is back.', pic(d + 'step-4.png'))
    s5 = pic(d + f'step-{n}.png'); why = 'The line was finished once, so it already has its tech story. Complete then finishes it at once: no window opens, and there is nothing to type or to click.'
    add(i, f'expected {n}', 'The "Tech stories" window opens.', 'No window opens, because the line already has its tech story. The line reads Complete.', why, s5)
    add(i, f'step {n + 1}', 'Type a short text in Tech Story.', '', why + ' Take the step out; the steps after it move up.', s5)
    add(i, f'expected {n + 1}', 'The text shows.', '', 'Goes out with its step.', s5)
    add(i, f'step {n + 2}', 'Click Complete Line.', '', why + ' Take the step out; the steps after it move up.', s5)
    add(i, f'expected {n + 2}', 'The window closes and the line reads Complete.', '', 'Goes out with its step; the line reading Complete is now checked one step earlier.', s5)
import re
for w in W:
    c = P.setdefault(w['id'], copy.deepcopy(C[w['id']])); m = re.match(r'(step|expected) (\d+)', w['section']); src = C[w['id']]
    if w['section'] == 'preconditions': k = [q for q, p in enumerate(src['pre']) if w['old'] in p]; assert len(k) == 1, w; c['pre'][k[0]] = c['pre'][k[0]].replace(w['old'], w['new']); continue
    n = int(m.group(2))
    if m.group(1) == 'step': assert src['steps'][n - 1] == w['old'], (w, src['steps'][n - 1]); c['steps'][n - 1] = w['new']
    else: L = src['exp'][str(n)]; k = [q for q, p in enumerate(L) if w['old'] in p]; assert len(k) == 1, (w, L); c['exp'][str(n)][k[0]] = c['exp'][str(n)][k[0]].replace(w['old'], w['new'])
for c in P.values():   # steps taken out: the later ones move up
    S, X = [], {}
    for n, st in enumerate(c['steps'], 1):
        if st: S.append(st); X[str(len(S))] = [e for e in c['exp'].get(str(n), []) if e]
    c['steps'], c['exp'] = S, X
extra = f'{H}/words-10008402-setup.json'
if os.path.exists(extra): W += json.load(open(extra))
json.dump(W, open(f'{H}/words-new-tests-1228.json', 'w'), indent=1, ensure_ascii=False); json.dump(list(P.values()), open(f'{H}/cases-new-tests-1228.json', 'w'), indent=1, ensure_ascii=False)
print(len(W), 'places in', len(P), 'tests; pictures missing:', [w['seen'] for w in W if not os.path.exists(w['seen'].split(' ')[0])][:3])

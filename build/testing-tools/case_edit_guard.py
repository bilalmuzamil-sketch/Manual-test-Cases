#!/usr/bin/env python3
"""case_edit_guard.py — Rule 176 (QA lead 25 Dec 2026: "make a rule that you never edit any test case without my approval"): every tool that changes a test case (title, set-up, steps, expected, pictures, fields; TMS or TestRail) asks here first and stops when
that test and that change are not in build/case-edit-approvals.json. An entry is written ONLY after he said yes to the exact old and new words:
  python3 case_edit_guard.py approve --ids 10005625,10005630 --what "<the change, as shown to him>" --words "<his answer, word for word>"
  python3 case_edit_guard.py check 10005625            exit 1 = not approved      ·      python3 case_edit_guard.py --selftest
An approval is for one round: it ends the next day (--until YYYY-MM-DD only when he said so). In a tool:  import case_edit_guard; case_edit_guard.require(case_id, 'title prefix')"""
import datetime, json, os, re, sys
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'case-edit-approvals.json')
def load(): return json.load(open(F)) if os.path.exists(F) else []
def approved(cid, what=None, L=None, today=None):
    t = today or datetime.date.today().isoformat()
    return next((e for e in (load() if L is None else L) if str(cid) in e['ids'] and e['until'] >= t and e['words'].strip()), None)
def ticket_number_only(old, new):
    """QA lead 25 Dec 2026, "A … keep doing it without asking each time. Only the ticket number changes, never the words of the test": the one edit that needs no yes per test = "SV-nnnn - " put in front of a title or taken off"""
    b = lambda s: re.sub(r'^SV-\d+(?:, SV-\d+)* - ', '', s or ''); return bool(new) and b(old) == b(new)
def require(cids, what):
    for c in (cids if isinstance(cids, (list, tuple, set)) else [cids]):
        if not approved(c): sys.exit(f'STOPPED (Rule 176): test C{c} is not changed ({what}). The QA lead has not approved this edit: show him the old and the new words, wait for his yes, then record it with case_edit_guard.py approve.')
def main(a):
    g = lambda n: a[a.index(n) + 1] if n in a else None
    if a and a[0] == '--selftest':
        L = [dict(ids=['5'], what='x', words='yes', date='2026-01-01', until='2026-01-02')]; ok = bool(approved(5, L=L, today='2026-01-02')) and not approved(6, L=L, today='2026-01-01') and not approved(5, L=L, today='2026-01-03') and not approved(5, L=[{**L[0], 'words': ' '}], today='2026-01-01')
        ok &= ticket_number_only('X', 'SV-1 - X') and ticket_number_only('SV-1 - X', 'X') and ticket_number_only('SV-1 - X', 'SV-2, SV-3 - X') and not ticket_number_only('X', 'SV-1 - Y') and not ticket_number_only('Staging - X', 'X')
        print('case_edit_guard self-check', 'ok' if ok else 'FAILED'); return 0 if ok else 1
    if a and a[0] == 'check': bad = [c for c in a[1:] if not approved(c)]; print('not approved:', bad); return 1 if bad else 0
    if a and a[0] == 'approve':
        i, w, s = g('--ids'), g('--what'), g('--words'); assert i and w and s, __doc__
        L = load(); d = datetime.date.today(); L.append(dict(ids=[x.strip().lstrip('C') for x in i.split(',')], what=w, words=s, date=d.isoformat(), until=g('--until') or (d + datetime.timedelta(1)).isoformat())); json.dump(L, open(F, 'w'), indent=1, ensure_ascii=False); print('recorded'); return 0
    print(__doc__); return 2
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""case_edit_guard.py — Rule 176 (QA lead 25 Dec 2026: "make a rule that you never edit any test case without my approval"): every tool that changes a test case (title, set-up, steps, expected, pictures, fields; TMS or TestRail) asks here first and stops when
that test and that change are not in build/case-edit-approvals.json. An entry is written ONLY after he said yes to the exact old and new words:
  python3 case_edit_guard.py lanes "<word>" ["<word>" …]   Rule 177, BEFORE asking him: prints what the writing session's and the build session's present rule files say about these words (screen only, never saved here) and the --read value
  python3 case_edit_guard.py approve --ids 10005625,10005630 --what "<the change, as shown to him>" --words "<his answer, word for word>" --read <value from lanes> --conflict none | "<which session, which rule>" [--ignore "<his words allowing me to ignore that rule>"]
  python3 case_edit_guard.py check 10005625            exit 1 = not approved      ·      python3 case_edit_guard.py --selftest
An approval is for one round: it ends the next day (--until YYYY-MM-DD only when he said so). In a tool:  import case_edit_guard; case_edit_guard.require(case_id, 'title prefix')"""
import datetime, json, os, re, subprocess, sys
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'case-edit-approvals.json')
LANES = {'writing session (1. Create Test Cases/Source verification)': 'claude/slack-session-setup-7v5itm', 'build session (2. Build verification setup)': 'claude/build-verification-setup-aieu36'}
def git(*a):
    r = subprocess.run(['git', '-C', os.path.join(os.path.dirname(F), '..'), *a], capture_output=True, text=True); return r.stdout if r.returncode in (0, 1) else sys.exit('STOPPED (Rule 177): cannot read the other sessions\' rules: ' + r.stderr[-300:])
def heads(): git('fetch', '-q', 'origin', *LANES.values()); return ','.join(git('rev-parse', '--short=9', 'origin/' + b).strip() for b in LANES.values())
def lane_ok(read, now, conflict, ignore):
    """'' = may be recorded, else the reason (Rule 177)"""
    if read != now: return f'the rules of the two sessions were not read as they are now (given {read}, now {now}): run "lanes" again'
    if not (conflict or '').strip(): return 'say --conflict none, or name the session and its rule'
    if conflict.strip().lower() != 'none' and not (ignore or '').strip(): return 'the edit goes against a rule of the other session and he has not said that I may ignore it (--ignore "<his words>")'
    return ''
def load(): return json.load(open(F)) if os.path.exists(F) else []
def approved(cid, what=None, L=None, today=None):
    t = today or datetime.date.today().isoformat()
    return next((e for e in (load() if L is None else L) if str(cid) in e['ids'] and e['until'] >= t and e['words'].strip() and e.get('read')), None)
def ticket_number_only(old, new):
    """QA lead 25 Dec 2026, "A … keep doing it without asking each time. Only the ticket number changes, never the words of the test": the one edit that needs no yes per test = "SV-nnnn - " put in front of a title or taken off"""
    b = lambda s: re.sub(r'^SV-\d+(?:, SV-\d+)* - ', '', s or ''); return bool(new) and b(old) == b(new)
def require(cids, what):
    for c in (cids if isinstance(cids, (list, tuple, set)) else [cids]):
        if not approved(c): sys.exit(f'STOPPED (Rule 176): test C{c} is not changed ({what}). The QA lead has not approved this edit: show him the old and the new words, wait for his yes, then record it with case_edit_guard.py approve.')
def main(a):
    g = lambda n: a[a.index(n) + 1] if n in a else None
    if a and a[0] == '--selftest':
        L = [dict(ids=['5'], what='x', words='yes', date='2026-01-01', until='2026-01-02', read='a,b')]; ok = bool(approved(5, L=L, today='2026-01-02')) and not approved(6, L=L, today='2026-01-01') and not approved(5, L=L, today='2026-01-03') and not approved(5, L=[{**L[0], 'words': ' '}], today='2026-01-01')
        ok &= ticket_number_only('X', 'SV-1 - X') and ticket_number_only('SV-1 - X', 'X') and ticket_number_only('SV-1 - X', 'SV-2, SV-3 - X') and not ticket_number_only('X', 'SV-1 - Y') and not ticket_number_only('Staging - X', 'X')
        ok &= not approved(5, L=[{**L[0], 'read': ''}], today='2026-01-01') and not lane_ok('a,b', 'a,b', 'none', None) and bool(lane_ok('a,b', 'a,c', 'none', None)) and bool(lane_ok('a,b', 'a,b', 'writing session, rule x', None)) and not lane_ok('a,b', 'a,b', 'writing session, rule x', 'yes, ignore it') and bool(lane_ok('a,b', 'a,b', '', 'yes'))
        print('case_edit_guard self-check', 'ok' if ok else 'FAILED'); return 0 if ok else 1
    if a and a[0] == 'check': bad = [c for c in a[1:] if not approved(c)]; print('not approved:', bad); return 1 if bad else 0
    if a and a[0] == 'lanes':
        assert a[1:], __doc__; h = heads()
        for n, b in LANES.items():
            look = lambda w: git('grep', '-n', '-i', '-E', w, 'origin/' + b, '--', 'CLAUDE.md', 'build/rules/RULES-*.md', 'build/skills/*.md').replace('origin/' + b + ':', '').splitlines()
            if not look('precondition'): sys.exit(f'STOPPED: no rule text found in {b}; the look-up is broken, "nothing found" would be false')
            R = look('|'.join(a[1:])); print(f'\n===== {n}: {len(R)} lines' + (' (first 60 shown, use narrower words)' if len(R) > 60 else '')); [print(l[:420]) for l in R[:60]]
        print(f'\nRead the full rule before judging: git show origin/<branch>:<file>. Nothing of it is copied into my rules, skills or learnings.\n--read {h}'); return 0
    if a and a[0] == 'approve':
        i, w, s = g('--ids'), g('--what'), g('--words'); assert i and w and s, __doc__
        why = lane_ok(g('--read'), heads(), g('--conflict'), g('--ignore'))
        if why: sys.exit('STOPPED (Rule 177): ' + why)
        L = load(); d = datetime.date.today(); L.append(dict(ids=[x.strip().lstrip('C') for x in i.split(',')], what=w, words=s, read=g('--read'), conflict=g('--conflict'), ignore=g('--ignore'), date=d.isoformat(), until=g('--until') or (d + datetime.timedelta(1)).isoformat())); json.dump(L, open(F, 'w'), indent=1, ensure_ascii=False); print('recorded'); return 0
    print(__doc__); return 2
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))

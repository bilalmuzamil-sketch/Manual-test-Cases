#!/usr/bin/env python3
"""waiting_on_you.py — Rule 166 (QA lead 2026-12-17): print every OPEN row of build/WAITING-ON-QA-LEAD.md (what I am waiting on him, or on
others, for), so every message to him can end with "Still waiting on you". --check-draft <file> refuses a draft to him that does not carry a
"Still waiting on you" section listing every OPEN row's id (or, with no OPEN row, the words "not waiting on you"). --selftest proves both.
Usage: python3 build/testing-tools/waiting_on_you.py [--project "Bill To"] | --check-draft <draft.md> | --selftest"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REG = os.path.join(ROOT, 'build', 'WAITING-ON-QA-LEAD.md')

def rows(text):
    out = []
    for l in text.splitlines():
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if re.match(r'^[WC]\d+$', c[0]) and len(c) < 8:  # 17 Dec 2026: a merged column made W2 vanish from the list silently — refuse instead
            raise SystemExit(f'BAD ROW {c[0]}: {len(c)} columns, 8 expected (id | opened | project | on | status | what | where asked | closed) — fix build/WAITING-ON-QA-LEAD.md')
        if len(c) >= 8 and re.match(r'^[WC]\d+$', c[0]): out.append(dict(id=c[0], opened=c[1], project=c[2], on=c[3], status=c[4], what=c[5], where=c[6], closed=c[7]))
    return out

def open_rows(text, project=None):
    return [r for r in rows(text) if r['status'].upper() == 'OPEN' and (not project or r['project'] == project)]

def check(draft, reg_text):
    o = open_rows(reg_text); low = draft.lower(); bad = []
    if 'still waiting on you' not in low: bad.append('no "Still waiting on you" section (Rule 166)')
    if not o and 'not waiting on you' not in low and 'nothing' not in low: bad.append('no OPEN rows: say "Nothing — I am not waiting on you for anything."')
    for r in o:
        key = r['what'][:40].lower()
        if r['id'].lower() not in low and key not in low: bad.append(f'OPEN {r["id"]} ({r["what"][:60]}…) is not in the draft')
    return bad

def selftest():
    reg = '| W1 | 2026-12-17 | Bill To | QA lead | OPEN | A new Staging sign-in | chat | |\n| C1 | 2026-12-11 | Bill To | QA lead | CLOSED | old | chat | done |'
    t = [('refuse no section', 'hello', False), ('refuse missing open row', 'Still waiting on you: nothing', False),
         ('accept with the row', 'Still waiting on you:\n1. A new Staging sign-in …', True)]
    ok = True
    for n, d, want in t:
        got = not check(d, reg); print(('PASS ' if got == want else 'FAIL ') + n); ok &= got == want
    e = '| C1 | 2026-12-11 | Bill To | QA lead | CLOSED | old | chat | done |'
    g = not check('Still waiting on you: Nothing — I am not waiting on you for anything.', e); print(('PASS ' if g else 'FAIL ') + 'accept nothing-open'); ok &= g
    return 0 if ok else 1

if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '--selftest': sys.exit(selftest())
    reg = open(REG, encoding='utf-8').read()
    if a and a[0] == '--check-draft':
        bad = check(open(a[1], encoding='utf-8').read(), reg)
        print('OK (Rule 166)' if not bad else 'REFUSED (Rule 166):\n- ' + '\n- '.join(bad)); sys.exit(1 if bad else 0)
    proj = a[a.index('--project') + 1] if '--project' in a else None
    o = open_rows(reg, proj)
    if not o: print('Nothing open — not waiting on the QA lead or anyone else.')
    for r in o: print(f"{r['id']} · {r['project']} · on {r['on']} · since {r['opened']} · {r['what']} · asked: {r['where']}")

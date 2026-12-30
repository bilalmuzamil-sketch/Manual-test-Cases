#!/usr/bin/env python3
"""waiting_on_you.py — Rule 166 (QA lead 2026-12-17): print every OPEN row of build/WAITING-ON-QA-LEAD.md (what I am waiting on him, or on
others, for), so every message to him can end with "Still waiting on you". --check-draft <file> refuses a draft to him that does not carry a
"Still waiting on you" section covering every OPEN row IN WORDS (or, with no OPEN row, the words "not waiting on you"), and refuses the
register's own numbers (W17, C6) anywhere in it: QA lead 2026-12-23, "What is W17 ? never say anthing like this without the context". --selftest proves both.
Since 26 Dec 2026 it also refuses "waiting for a colleague" for a test (a case link with no ticket on that line) whose every way of unblocking is not written down (Rule 157, unblock_gate.py).
Since 29 Dec 2026 it also refuses a draft whose first line is no heading naming the feature (Rule 185).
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

def check(draft, reg_text, ladder=None):
    o = open_rows(reg_text); low = draft.lower(); bad = []
    first = next((l for l in draft.splitlines() if l.strip()), '')
    H = r'#{1,3} (Ship To|Technician Production|[A-Z][^-\n]*?) - \d{1,2} \w+ \d{4}, \d{1,2}:\d\d [AP]M \(Pakistan time\)\s*$'   # 30 Dec 2026: "{{Feature Name}}- {{Time in Pakistan Time Zone}}"
    if not re.match(H, first): bad.append('the first line is not "# <Feature> - <30 December 2026, 2:45 PM> (Pakistan time)" (Rule 185, his format of 30 Dec 2026); now: ' + __import__('subprocess').run(['date', '+%-d %B %Y, %-I:%M %p'], env={'TZ': 'Asia/Karachi', 'LC_ALL': 'C'}, capture_output=True, text=True).stdout.strip())
    for l in draft.splitlines():
        if re.match(r'#{1,3} (Ship To|Technician Production)\b', l) and not re.match(H, l): bad.append('heading without the Pakistan time: ' + l)
    if 'still waiting on you' not in low: bad.append('no "Still waiting on you" section (Rule 166)')
    if not o and 'not waiting on you' not in low and 'nothing' not in low: bad.append('no OPEN rows: say "Nothing — I am not waiting on you for anything."')
    mine = [l for l in draft.splitlines() if not l.lstrip().startswith('>')]   # a quote of his own words is exempt
    for m in sorted(set(re.findall(r'\b[WC]\d{1,3}\b', '\n'.join(mine)))): bad.append(f'"{m}" is my own list number — he cannot know it; say in words what it is (QA lead 23 Dec 2026)')
    sec = re.split(r'(?i)waiting for (?:colleagues|others|dipesh|a colleague)', draft, maxsplit=1)
    if len(sec) > 1:   # Rule 157, 26 Dec 2026: a test waits for a person only after every way was tried and written down
        import unblock_gate
        ids = [i for l in sec[1].splitlines() if '/browse/' not in l for i in re.findall(r'tms\.shopview\.com/cases/(\d+)', l)]
        bad += unblock_gate.check(ids, unblock_gate.load() if ladder is None else ladder)
    have = set(words(draft))
    for r in o:   # present = the row's opening words, or at least 60 % of the words of its first sentence
        w = set(words(re.split(r'(?<=[.?!])\s', r['what'])[0]))
        if r['what'][:40].lower() not in low and (not w or len(w & have) / len(w) < 0.6): bad.append(f'OPEN {r["id"]} ({r["what"][:60]}…) is not in the draft (missing words: {", ".join(sorted(w - have)[:8])})')
    return bad

def words(t): return re.findall(r'[a-z]{4,}', t.lower())

def selftest():
    reg = '| W1 | 2026-12-17 | Bill To | QA lead | OPEN | A new Staging sign-in | chat | |\n| C1 | 2026-12-11 | Bill To | QA lead | CLOSED | old | chat | done |'
    t = [('refuse no section', 'hello', False), ('refuse missing open row', 'Still waiting on you: nothing', False),
         ('accept with the row', 'Still waiting on you:\n1. A new Staging sign-in …', True),
         ('accept the row said in other words', 'Still waiting on you:\n1. I need a sign-in for the Staging site.', True),
         ('refuse my own list number', 'Still waiting on you (W1):\n1. A new Staging sign-in …', False),
         ('accept his own words quoting a number', '> "What is W1?"\nStill waiting on you:\n1. A new Staging sign-in …', True)]
    ok = True
    for n, d, want in t:
        got = not check('# Ship To - 30 December 2026, 2:45 PM (Pakistan time)\n' + d, reg); print(('PASS ' if got == want else 'FAIL ') + n); ok &= got == want
    e = '| C1 | 2026-12-11 | Bill To | QA lead | CLOSED | old | chat | done |'
    g = not check('# Ship To - 30 December 2026, 2:45 PM (Pakistan time)\nStill waiting on you: Nothing — I am not waiting on you for anything.', e); print(('PASS ' if g else 'FAIL ') + 'accept nothing-open'); ok &= g
    N = 'Still waiting on you: Nothing — I am not waiting on you for anything.\n**Waiting for colleagues**\n- Dipesh: '
    for n, d, want in [('refuse a test waiting for a colleague with nothing tried (Rule 157)', N + '[one](https://tms.shopview.com/cases/1)', False), ('accept a test waiting for the fix of a ticket', N + 'https://x/browse/SV-1 for [one](https://tms.shopview.com/cases/1)', True)]:
        got = not check('# Ship To - 30 December 2026, 2:45 PM (Pakistan time)\n' + d, e, {}); print(('PASS ' if got == want else 'FAIL ') + n); ok &= got == want
    g = bool(check('Still waiting on you: Nothing — I am not waiting on you for anything.', e)); print(('PASS ' if g else 'FAIL ') + 'refuse a message without a feature heading (Rule 185)'); ok &= g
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

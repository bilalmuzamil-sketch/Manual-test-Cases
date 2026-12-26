#!/usr/bin/env python3
"""new_qa_gate.py — Rule 171: a test is marked Passed only when a NEW tester, reading only the test, would pass it too.
Reads a draft result (text) and, if given, the run's own notes, and refuses a Passed result that admits something the test does not say
(an extra click, extra data, another record, a ruling, a check only the test browser can do) or whose set-up was refused by the site.
Usage: python3 new_qa_gate.py <case id> <result.txt> [--notes result.json]   exit 0 = may be posted as Passed, 1 = ask the QA lead first.
His yes for one test is recorded with: python3 new_qa_gate.py --approve <case id> "<date, his words>"   (build/new-qa-approved.json)"""
import json, os, re, sys
LED = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'new-qa-approved.json')
TELL = [(r'(the )?(steps?|test|text) do(es)? not say', 'something was done that the test does not say'), (r'the test (says|names|asks|words)\b', 'the test says something else than what was seen'),
        (r'in the test browser only|(?:delayed|slowed|cut|made to fail).{0,60}test browser', 'only the test browser can do this'), (r'QA lead(,| decision| ruling| decided|: pass| \d)|\bruling\b|on the strength of', 'it passes on a decision that is not in the test'),
        (r'(work order|record|address) (that )?a developer prepared|developer prepared for this test', 'it needs a record only a developer can make'), (r'\b(were|was) also\b|so (that tab was opened|the contact was picked|its contact was picked)', 'extra set-up the test does not ask for'),
        (r'longer (street|name) than the test|instead of the test|in this run, not', 'other data than the test names'), (r'seen in a window \d+ pixels', 'a window size the test does not name'), (r'on no screen|no screen shows', 'no screen shows it'), (r'needs? (correcting|updating|aligning)|wording difference', 'the wording is known to be wrong')]
OK_NOTE = re.compile(r'Names on the screenshots|the screenshot shows the printout itself|To see the short moment while the change is saving|(Legacy invoice layout|Require Review Before Completion)"? was switched')   # said in the test's own preconditions
BAD_SETUP = re.compile(r'^(?!step \d)[^:]{2,60}: (4\d\d|5\d\d)\b')
def approved(): return json.load(open(LED)) if os.path.exists(LED) else {}
def check(cid, text, notes=()):
    """list of reasons a Passed result may not be posted (empty = fine). A refused set-up request is never waived by an approval: the test did not run."""
    hard = [f"the set-up was refused by the site: {str(n)[:120]}" for n in notes if BAD_SETUP.search(re.sub(r"\b4\d\d (?=[A-Z][a-z]+ (?:Lane|Road|Street|Avenue|Drive|Way|Court|Boulevard))", "", str(n)))]; why = []
    if not re.match(r'\s*\**Passed', text): return hard and []
    for l in text.split('\n'):
        if OK_NOTE.search(l): continue
        for r, w in TELL:
            if re.search(r, l, re.I): why.append(f'{w}: "{l.strip()[:150]}"'); break
        else:
            if re.match(r'\s*-?\s*\**Note\b', l): why.append(f'a note the test itself does not carry (put it into the test, or leave it out if it changes nothing): "{l.strip()[:150]}"')   # fail closed
    return hard + ([] if str(cid) in approved() else why)
def selftest():
    P = 'Passed - x\n- Step 1: y. → Verified (Screenshot 1)\n'
    good = [('1', P, []), ('1', P + '- Names on the screenshots carry "x1".', ['step 2: server answered 409 to POST']), ('1', 'Failed at step 2\n- Note: any', [])]
    bad = [('1', P + '- Note: "Delete" first asks; it was clicked (the steps do not say it).', []), ('1', P + '- Note: anything else', []), ('1', P + '- QA lead, 7 Dec 2026: pass it', []), ('1', P, ["no charge: 404 {error}"])]
    r = all(not check(*g) for g in good) and all(check(*b) for b in bad); print('selftest', 'OK' if r else 'FAIL'); return 0 if r else 1
def main():
    a = sys.argv[1:]
    if a[:1] == ['--selftest']: return selftest()
    if a[:1] == ['--approve']:
        d = approved(); d[a[1]] = a[2]; json.dump(dict(sorted(d.items())), open(LED, 'w'), indent=1, ensure_ascii=False); print('recorded', a[1]); return 0
    if len(a) < 2: print(__doc__); return 2
    notes = json.load(open(a[a.index('--notes') + 1])).get('notes', []) if '--notes' in a else []; w = check(a[0], open(a[1]).read(), notes)
    if not w: print(f'OK {a[0]}: nothing in the result says a new tester would end differently'); return 0
    print(f'REFUSED {a[0]}: a new tester following only the test would not get this Passed. Ask the QA lead to correct the test first (Rule 171).'); [print('  -', x) for x in w]; return 1
if __name__ == '__main__': sys.exit(main())

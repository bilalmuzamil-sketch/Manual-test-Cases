#!/usr/bin/env python3
"""unblock_gate.py — Rule 157, amended 26 Dec 2026 (QA lead: "must be first attempted to be unblocked by you by any possible means, only after making every effort and using all your means when you are still blocked only then consider it blocked, whether its blocked on a colleague or anything"): a test may be called blocked or "waiting for a colleague" only when build/unblock-ladder.json holds, for that test, what EVERY way gave.
Usage: python3 build/testing-tools/unblock_gate.py <case id> …  (exit 1 = a way was not tried or not written down) · --list the ways · --selftest
Entry: {"10005698": {"blocked_on": "…", "date": "YYYY-MM-DD", "ways": {"known": "…", "code": "…", "data": "…", "own_browser": "…", "site_setting": "…", "other_surface": "…", "second_login": "…", "timing": "…", "instrument": "…"}}}"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); F = os.path.join(ROOT, 'build', 'unblock-ladder.json')
WAYS = {'known': 'recall.py, SITE-FACTS, playbook, tools: already solved?', 'code': "the app's own code at the site's build: what decides it, and EVERY place that writes that state", 'data': 'other or new records, other states, normal actions in an unusual order',
        'own_browser': 'my own browser only: size, stored settings, a changed answer (said openly in the result)', 'site_setting': 'a role, permission or setting, put back afterwards', 'other_surface': 'the screen instead of the call and the other way round, the Public API, another page, another site',
        'second_login': 'a second person or browser', 'timing': 'two actions at the same moment, or one while the other is still being saved', 'instrument': 'proof that my own script or click worked'}
def check(ids, d):
    bad = []
    for i in ids:
        e = d.get(str(i))
        if not e: bad.append(f'{i}: nothing written down; try every way first (unblock_gate.py --list)'); continue
        for w in WAYS:
            t = str(e.get('ways', {}).get(w, '')).strip()
            if len(t) < 15 or re.match(r'(?i)(not tried|todo|tbd|n/?a\b|skipped)', t): bad.append(f'{i}: "{w}" not tried or no result written ({WAYS[w]})')
    return bad
def load(): return json.load(open(F, encoding='utf-8')) if os.path.exists(F) else {}
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] == '--list': print('\n'.join(f'{k}: {v}' for k, v in WAYS.items())); sys.exit(0)
    if a[0] == '--selftest':
        full = {'1': {'ways': {w: 'tried on 26 Dec: refused with 400' for w in WAYS}}}; part = {'1': {'ways': {**full['1']['ways'], 'code': 'not tried because of time'}}}
        r = [('refuse a test with no entry', bool(check(['2'], full))), ('refuse a way not tried', bool(check(['1'], part))), ('accept every way tried', not check(['1'], full))]
        [print(('PASS ' if ok else 'FAIL ') + n) for n, ok in r]; sys.exit(0 if all(x[1] for x in r) else 1)
    b = check(a, load()); print('OK: every way was tried' if not b else 'NOT BLOCKED YET (Rule 157):\n- ' + '\n- '.join(b)); sys.exit(1 if b else 0)

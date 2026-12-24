#!/usr/bin/env python3
"""Fails when an automatic rewrite of test cases drops an expected result (lesson L-36).

  python3 build/testing-tools/lost_checks.py BEFORE.json AFTER.json [--allow allowed.json]

Both files: a list of cases with "key" (or "id") and "expected": [{"step": n, "results": [...]}].
Every result of BEFORE must still be in the same case of AFTER (letters and digits compared).
allowed.json: {"case key": "why the result may go"}. Exit 1 = a result is gone: restore it first."""
import json, re, sys
N = lambda x: re.sub(r'\W+', '', x).lower()
def load(p):
    d = json.load(open(p)); d = d if isinstance(d, list) else list(d.values())
    return {str(c.get('key') or c['id']): [r for e in c['expected'] for r in e['results']] for c in d}
def main():
    a = [x for x in sys.argv[1:] if x != '--allow']
    if len(a) < 2: sys.exit(__doc__)
    old, new = load(a[0]), load(a[1]); allow = json.load(open(a[2])) if len(a) > 2 else {}
    bad = 0
    for k, rs in old.items():
        if k not in new: continue
        have = N(' '.join(new[k])); gone = [r for r in rs if N(r) not in have]
        if gone and k not in allow:
            bad += 1; print(k, 'LOST:', ' ## '.join(gone))
    print(f'{len(old)} cases compared, {bad} with a lost result'); sys.exit(1 if bad else 0)
main()

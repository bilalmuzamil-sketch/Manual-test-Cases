#!/usr/bin/env python3
"""Run both readability gates (check_runnable_cases.audit, check_tester_runnable.scan_case) on SAVED TMS test text. Read-only, no network.
Usage: python3 build/testing-tools/tms_text_gates.py <full-text.json {id: case}> <out.json>
Maps TMS fields (preconditions/steps/expected) to the TestRail names the gates read. Exit 0 = nothing flagged, 1 = flagged."""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_runnable_cases as R, check_tester_runnable as T
d = json.load(open(sys.argv[1])); out = {}; tally = collections.Counter()
for k, c in d.items():
    m = dict(c, custom_preconds=c['preconditions'], custom_steps=c['steps'], custom_expected=c['expected'], custom_steps_separated=None)
    a, s, p = R.audit(m), T.scan_case(m), T.precond_issues(m)
    if a or any(s if isinstance(s, (list, tuple)) else [s]) or p:
        out[k] = {'title': c['title'], 'section': c.get('section_path', ''), 'runnable': a, 'tester_runnable': s, 'preconditions': p}
        for x in (a or []): tally['runnable: ' + str(x)[:60]] += 1
        for x in (p or []): tally['set-up: ' + str(x)[:60]] += 1
        for g in (s if isinstance(s, (list, tuple)) else []):
            for x in (g if isinstance(g, (list, tuple)) else [g] if g else []): tally['wording: ' + str(x)[:60]] += 1
json.dump(out, open(sys.argv[2], 'w'), indent=1, default=str)
print('tests', len(d), '| flagged', len(out)); [print(' ', n, t) for t, n in tally.most_common(25)]
print('flagged per folder', collections.Counter(v['section'].split('/')[-1] for v in out.values()).most_common())
sys.exit(1 if out else 0)

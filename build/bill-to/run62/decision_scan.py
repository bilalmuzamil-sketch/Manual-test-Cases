"""decision_scan.py — 10 Dec 2026, Bill To run 62, Rule 114(d): list every test whose NEWEST result is Passed and whose result text rests on a
decision (the QA lead's, Chris Ward's, or a ruling) rather than on the steps alone. Reads TMS live (run items + newest result). Output:
/tmp/claude-0/decision-scan.json and a short table. Usage: /usr/bin/python3 decision_scan.py"""
import json, re, subprocess, sys
sys.path.insert(0, '../../testing-tools'); import tms_prefix_sweep as t
WORDS = re.compile(r'QA lead|decision|ruling|ruled|Chris Ward|question \d+|accepted|agreed', re.I)
out = []
for it in t.items(62):
    res = t.c(f"/run-items/{it['id']}/results").get('data', [])
    if not res: continue
    r = res[0]
    if r.get('status') not in (1, 'passed', 'Passed') and str(r.get('status_id', r.get('status'))) != '1': continue
    txt = r.get('comment') or ''
    hits = sorted(set(m.group(0) for m in WORDS.finditer(txt)))
    if hits: out.append({'item': it['id'], 'case': it.get('case_id'), 'title': (it.get('title') or it.get('case', {}).get('title') or '')[:90], 'result': r.get('id'), 'hits': hits,
                         'lines': [l.strip()[:220] for l in re.split(r'\n|<br ?/?>|</li>|</p>', txt) if WORDS.search(l)][:4]})
json.dump(out, open('/tmp/claude-0/decision-scan.json', 'w'), indent=1)
print(len(out)); [print(x['item'], x['case'], x['hits'], '|', x['title']) for x in out]

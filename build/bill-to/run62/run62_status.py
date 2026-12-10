"""run62_status.py — 10 Dec 2026: live status of every run 62 test (newest result), counted and listed for everything not Passed.
Usage: /usr/bin/python3 run62_status.py   (reads TMS; writes /tmp/claude-0/run62-status.json)"""
import json, sys
sys.path.insert(0, '../../testing-tools'); import tms_prefix_sweep as t
N = {1: 'Passed', 2: 'Blocked', 3: 'Untested', 4: 'Retest', 5: 'Failed', 6: 'Skipped'}; out = []
for it in t.items(62):
    st = N.get(it.get('current_status'), it.get('current_status'))
    out.append({'item': it['id'], 'status': st, 'title': (it.get('title') or '')[:90]})
json.dump(out, open('/tmp/claude-0/run62-status.json', 'w'), indent=1)
from collections import Counter; print(Counter(str(x['status']) for x in out))
for x in out:
    if str(x['status']) not in ('Passed', 'passed', '1', 'Skipped', 'skipped'): print(x['item'], x['status'], '|', x['title'])

"""fetch66.py — 11 Dec 2026, Rule 153 sweep for Credit Terms run 66: save the live case text (title, preconditions, steps, expected, creator, automation)
and the newest result comment of each test in todo-66.json to case66-<item>.json, and print one line per test. Read-only."""
import json, subprocess, re
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def g(u): return json.loads(subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', B + u], capture_output=True, text=True).stdout or '{}')
inv = {r['item']: r for r in json.load(open('inv-66.json'))['passed_on_answer']}
for it, cid, title in json.load(open('todo-66.json')):
    c = g(f'/cases/{cid}'); c = c.get('data', c)
    out = {'item': it, 'case': cid, 'title': c.get('title'), 'created_by': c.get('created_by'), 'automation_status': c.get('automation_status'), 'pre': c.get('preconditions'), 'steps': c.get('steps'), 'expected': c.get('expected'), 'refs': c.get('refs'), 'comment': inv[it]['comment']}
    json.dump(out, open(f'case66-{it}.json', 'w'), indent=1)
    print(it, cid, 'by', c.get('created_by'), 'auto', c.get('automation_status'), '|', (c.get('title') or '')[:70])

"""Insert the missing 'Click "Add"' step into the four New PO cases, in ALL-DRAFTS and the W8 worker file (kept identical)."""
import json, os
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..')
ADD = {'PR-INV-009': ('Type 1 in "Quantity".', 'The "PR-INV-9 Clamp" line, quantity 1, moves into the parts table below the line fields.'),
       'PR-INV-009-2': ('Type 1 in "Quantity".', 'The "PR-INV-9b Clamp" line, quantity 1, moves into the parts table below the line fields.'),
       'PR-INV-035': ('Type 1.3 in "Quantity".', 'The "PR-INV-35 Coolant" line, quantity 1.3, moves into the parts table below the line fields.'),
       'PR-INV-036': ('Type 1 in "Quantity".', 'The "PR-INV-36 Filter" line, quantity 1, moves into the parts table below the line fields.')}
TZ = ('(location on America/Denver time, computer on Asia/Karachi time', '(location on Mountain Time, America/Edmonton on staging, computer on Asia/Karachi time')
def fix(c):
    after, res = ADD[c['key']]
    assert 'Click "Add".' not in c['steps']
    i = c['steps'].index(after) + 1
    c['steps'].insert(i, 'Click "Add".')
    for b in c['expected']:
        if b['step'] > i: b['step'] += 1
    c['expected'].insert(i, {'step': i + 1, 'results': [res]})
    c['expected'].sort(key=lambda b: b['step'])
    assert [b['step'] for b in c['expected']] == list(range(1, len(c['steps']) + 1)), c['key']
    if c['key'] == 'PR-INV-036':
        c['preconditions'] = [p.replace(*TZ) for p in c['preconditions']]; assert any(TZ[1] in p for p in c['preconditions'])
for f in ('drafts/ALL-DRAFTS-2026-12-21.json', 'drafts/DRAFTS-W8-2026-12-21.json'):
    d = json.load(open(P + '/' + f)); L = d if isinstance(d, list) else d['cases']
    n = 0
    for c in L:
        if c.get('key') in ADD: fix(c); n += 1
    assert n == 4, (f, n)
    json.dump(d, open(P + '/' + f, 'w'), indent=1, ensure_ascii=False); print(f, n)

"""Ship To V1 source check 17 Dec 2026: fetch every live case under folder 10000170 (read only)."""
import json, sys, os
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
t = TMS()
tree = t.tree(1)
def find(nodes, sid):
    for n in nodes:
        if n['id'] == sid: return n
        r = find(n.get('children') or [], sid)
        if r: return r
root = find(tree, 10000170)
secs = []
def walk(n, path):
    p = path + [n['name']]; secs.append((n['id'], ' / '.join(p)))
    for c in n.get('children') or []: walk(c, p)
walk(root, [])
out = []
for sid, path in secs:
    for c in t.cases(1, section_id=sid):
        full = t.case(c['id'])
        full = full.get('data', full)
        full['_path'] = path
        out.append(full)
json.dump(out, open('tms-live-2026-12-17.json', 'w'), indent=1)
print(len(secs), 'sections', len(out), 'cases')

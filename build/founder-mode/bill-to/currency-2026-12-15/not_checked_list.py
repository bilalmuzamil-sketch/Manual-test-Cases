"""List every live FM - Bill To case (folder 10000025 and below) whose text says "Not yet checked against a build" (read only)."""
import json, sys, html, re
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
t = TMS(log_path='/dev/null')
def find(nodes, sid):
    for n in nodes:
        if n['id'] == sid: return n
        r = find(n.get('children') or [], sid)
        if r: return r
secs = []
def walk(n, path):
    secs.append((n['id'], ' / '.join(path + [n['name']])))
    for c in n.get('children') or []: walk(c, path + [n['name']])
walk(find(t.tree(1), 10000025), [])
rows = []
for sid, path in secs:
    for c in t.cases(1, section_id=sid):
        f = t.case(c['id']); f = f.get('data', f)
        txt = html.unescape(re.sub('<[^>]+>', ' ', (f.get('expected') or '') + ' ' + (f.get('preconditions') or '')))
        if 'Not yet checked against a build' in txt:
            m = re.search(r'Not yet checked against a build[^.]*\.?', txt)
            rows.append({'id': f['id'], 'title': f['title'], 'folder': path, 'line': m.group(0).strip(), 'created_by': f.get('created_by'), 'updated_at': f.get('updated_at')})
json.dump(rows, open('not-checked-against-build-2026-12-15.json', 'w'), indent=1)
print(len(rows))
for r in rows: print('C%d https://tms.shopview.com/cases/%d | %s | %s | %s' % (r['id'], r['id'], r['title'], r['folder'].split(' / ', 1)[-1], r['line'][:120]))

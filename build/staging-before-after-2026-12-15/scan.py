"""15 Dec 2026 (QA lead: every case that needs before/after capture on staging must have it): find every TMS folder whose name mentions staging,
read each case, flag before/after comparisons and whether before pictures/data are attached. Read only."""
import json, re, sys, html
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
t = TMS(); tree = t.tree(1); out = []
def walk(n, path):
    p = path + [n['name']]
    if re.search(r'staging', n['name'], re.I):
        for c in t.cases(1, section_id=n['id']):
            f = t.case(c['id']); f = f.get('data', f)
            txt = html.unescape(re.sub('<[^>]+>', ' ', ' '.join(str(f.get(k) or '') for k in ('title', 'preconditions', 'steps', 'expected'))))
            pre = f.get('preconditions') or ''
            out.append({'id': f['id'], 'path': ' / '.join(p), 'title': f['title'], 'created_by': f['created_by'], 'updated_at': f['updated_at'],
                        'before_after': bool(re.search(r'\bbefore\b[^.]{0,80}\b(release|deploy|feature|update)|\bafter the (release|deploy)|compare|unchanged|same as (before|today|production)|as today|before picture|before-and-after|before and after', txt, re.I)),
                        'imgs': len(re.findall(r'<img', pre + (f.get('steps') or '') + (f.get('expected') or ''))),
                        'before_pic_words': bool(re.search(r'before (picture|screenshot|photo)|picture taken before|Attached pictures|before[- ]deploy', txt, re.I))})
    for ch in n.get('children') or []: walk(ch, p)
for n in tree: walk(n, [])
json.dump(out, open('scan-2026-12-15.json', 'w'), indent=1)
from collections import Counter
for path, k in Counter(o['path'] for o in out).items():
    rows = [o for o in out if o['path'] == path]
    print(f"{k:4} | before/after {sum(o['before_after'] for o in rows):3} | with pictures {sum(1 for o in rows if o['imgs']):3} | {path}")

"""10 Dec 2026 - QA lead: build-verify the Accounting Hub tests that relate to Bill To, or were created for Bill To ("no accounting hub
bug related to Bill to should slip into production"). Lists, LIVE from TMS (paged), project 1: (A) every case in the Bill To tree
(folder 10000025 and below) that mentions Accounting Hub or its ledger words; (B) every case ANYWHERE whose folder path names
Accounting Hub and whose text mentions Bill To / bill-to / payer. Prints a summary only (Rule 88) and saves the list to ah/ah-cases.json."""
import sys, re, json
sys.path.insert(0, 'tms'); from tms_client import TMS, flat_tree
t = TMS(); tree = t.tree(1)
paths = {}
def walk(nodes, prefix=''):
    for n in nodes:
        p = (prefix + ' > ' if prefix else '') + n['name']; paths[n['id']] = p; walk(n.get('children') or [], p)
walk(tree)
bt_root = paths.get(10000025); bt_ids = {i for i, p in paths.items() if bt_root and p.startswith(bt_root)}
AH = re.compile(r'accounting\s*hub|general ledger|journal entr|chart of accounts|ledger|A/R|A/P|accounts receivable|accounts payable|batch deposit|accounting event', re.I)
BT = re.compile(r'bill\s*to|bill-to|bill invoices to|payer', re.I)
cases = t.cases(1); print('cases in project', len(cases), '| Bill To folders', len(bt_ids))
ah_folders = {i for i, p in paths.items() if re.search(r'accounting', p, re.I)}
print('folders naming accounting:', len(ah_folders)); [print('  ', i, paths[i]) for i in sorted(ah_folders)][:0]
for i in sorted(ah_folders)[:40]: print('  ', i, paths[i])
out = []
for c in cases:
    sid = c.get('section_id'); txt = ' '.join(str(c.get(k) or '') for k in ('title', 'preconditions', 'steps', 'expected'))
    a = sid in bt_ids and AH.search(txt); b = sid in ah_folders and BT.search(txt)
    if a or b: out.append({'id': c['id'], 'title': c.get('title'), 'folder': paths.get(sid), 'by': c.get('created_by'), 'why': 'A' if a else 'B',
                           'ah_words': sorted(set(m.group(0).lower() for m in AH.finditer(txt)))[:6]})
json.dump(out, open('ah/ah-cases.json', 'w'), indent=1)
print('matches', len(out), '| A (Bill To tree, mentions accounting)', sum(o['why'] == 'A' for o in out), '| B (accounting folder, mentions Bill To)', sum(o['why'] == 'B' for o in out))
from collections import Counter
print('by folder:'); [print('  ', n, f) for f, n in Counter(o['folder'] for o in out).most_common(40)]
print('by creator:', Counter(o['by'] for o in out))

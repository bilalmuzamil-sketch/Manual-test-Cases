# QA lead, 3 Dec 2026, question 3 "Option A": the 10 Public API tests (held "not manually testable") move into their own folder under
# Credit Terms, named so a manual tester can review them and run them if he can.
import json, sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms'))
from tms_client import TMS, flat_tree
t = TMS()
NAME = 'Public API tests — need a request tool (manual testers: review, and run them if you can)'
IDS = [724080, 724081, 724082, 724083, 724084, 724085, 10000151, 10005497, 10005500, 10005501]
def find(nodes):
    for n in nodes:
        if n['id'] == 91454: return n
        r = find(n.get('children') or [])
        if r: return r
root = find(t.tree(1)); ex = [c for c in root.get('children') or [] if c['name'] == NAME]
print('existing', [c['id'] for c in ex])
if ex: sec = ex[0]['id']
else:
    code, d = t.create_section(1, NAME, parent_id=91454, description='Tests that send data into ShopView from other software through the Public API. They need the developers\' Public API documentation and a request tool, so they are held as not manually testable. A manual tester may review them and run them if he has those.'); print('create', code); sec = d['id']
print('section', sec)
log = open('write2-log.jsonl', 'a')
for i in IDS:
    c = t.case(i); assert c['created_by'] != 2 and c['automation_status'] != 3
    if c['section_id'] == sec: print(i, 'already there'); continue
    code, d = t.move_case(i, sec); g = t.case(i)
    print(i, code, 'from', c['section_id'], 'to', g['section_id']); log.write(json.dumps({'case': str(i), 'op': 'move', 'from': c['section_id'], 'to': g['section_id'], 'http': code, 'at': time.strftime('%H:%M:%S', time.gmtime())}) + '\n')

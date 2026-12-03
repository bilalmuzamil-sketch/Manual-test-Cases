# QA lead, 3 Dec 2026: "the tests which you put ON hold (for whatever reasons) make a separate folder for them and move them there and
# name that folder "On-Hold - Unblock them"". Folder under Credit Terms (91454). The Public API folder (10000168, his earlier choice,
# named for manual testers) moves inside it whole, keeping its name. Vladimir's tests and the 3 left "not yet build-verified" stay.
import json, sys, os, time, re, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms'))
from tms_client import TMS
t = TMS(); NAME = 'On-Hold - Unblock them'; API = 10000168
CASES = [724041, 724087, 724092, 724099, 724058, 724059, 724101, 724096, 10005505]
def find(nodes, sid):
    for n in nodes:
        if n['id'] == sid: return n
        r = find(n.get('children') or [], sid)
        if r: return r
root = find(t.tree(1), 91454); ex = [c for c in root.get('children') or [] if c['name'] == NAME]
if ex: sec = ex[0]['id']
else:
    code, d = t.create_section(1, NAME, parent_id=91454, description='Credit Terms tests on hold. Each test\'s last line ("AUTOMATION: HOLD - ...") says what must happen before it can be run.'); print('create', code); sec = d['id']
print('section', sec)
log = open('write2-log.jsonl', 'a')
for i in CASES:
    c = t.case(i); assert c['created_by'] != 2 and c['automation_status'] != 3
    m = re.search(r'AUTOMATION: HOLD[^<]*', c['expected']); assert m, i
    if c['section_id'] == sec: print(i, 'already there'); continue
    code, d = t.move_case(i, sec); g = t.case(i); print(i, code, c['section_id'], '->', g['section_id'])
    log.write(json.dumps({'case': str(i), 'op': 'move-onhold', 'from': c['section_id'], 'to': g['section_id'], 'http': code, 'at': time.strftime('%H:%M:%S', time.gmtime())}) + '\n')
node = find(t.tree(1), API)
parent = None
def par(nodes, sid, p=None):
    for n in nodes:
        if n['id'] == sid: return p
        r = par(n.get('children') or [], sid, n['id'])
        if r is not None: return r
p = par(t.tree(1), API); print('API folder parent', p)
if p != sec:
    code, d = t.call('POST', '/sections/%d/move' % API, {'parent_id': sec}); print('move API folder', code, str(d)[:200])
    print('API folder parent now', par(t.tree(1), API))
    log.write(json.dumps({'case': 'section%d' % API, 'op': 'move-section', 'to': sec, 'http': code, 'at': time.strftime('%H:%M:%S', time.gmtime())}) + '\n')

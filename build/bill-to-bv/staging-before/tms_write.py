# Rule 121 (QA lead, 3 Dec 2026; "Yes, in this pass" 9 Dec 2026): the Bill To release-day tests move from production to staging.
# Only the Preconditions list and the AUTOMATION line change; steps and Expected text stay (Rules 57/114). The "Attached pictures"
# part after the list is kept byte for byte. Vladimir Tomovic's tests (TMS user 2) are never written (Rule 38).
#   python3 tms_write.py plan   -> writes plan.json (current version + new bodies) and prints each new list
#   python3 tms_write.py apply  -> guarded write of plan.json, read back, write-log.jsonl, run 62 entries moved to the new version
import json, sys, os, re, time, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'tms'))
from tms_client import TMS
from texts import PRE, MARK   # per-test plain-text precondition items and markers (texts.py)

def e(s):  # same escaping as the existing case text
    return html.escape(s, quote=False).replace('"', '&#34;').replace("'", '&#039;')

def build(c, items, mark):
    pre = c['preconditions']; i = pre.index('</ul>') + len('</ul>')
    new_pre = '<ul>' + ''.join('<li>%s</li>' % e(x) for x in items) + '</ul>' + pre[i:]
    ex = c['expected']; assert len(re.findall(r'<p>AUTOMATION:[^<]*</p>', ex)) == 1, c['id']
    new_ex = re.sub(r'<p>AUTOMATION:[^<]*</p>', '<p>' + e(mark) + '</p>', ex)
    return new_pre, new_ex

t = TMS(); mode = sys.argv[1]
if mode == 'plan':
    plan = {}
    for k, items in PRE.items():
        if os.environ.get('ONLY') and str(k) not in os.environ['ONLY'].split(','): continue
        c = t.case(k)
        if c['created_by'] == 2 or c['updated_by'] == 2:
            print(k, 'SKIP: Vladimir Tomovic (TMS user 2) - never changed'); continue
        p, x = build(c, items, MARK[k])
        plan[str(k)] = {'version_no': c['version_no'], 'updated_by': c['updated_by'], 'title': c['title'], 'preconditions': p, 'expected': x,
                        'old_preconditions': c['preconditions'], 'old_expected': c['expected']}
        print('=====', k, 'v%d' % c['version_no'], c['title']); print(html.unescape(re.sub(r'</li>', '\n', re.sub(r'<li>', '  - ', p.split('</ul>')[0].replace('<ul>', '')))))
        print('  MARK:', MARK[k])
    json.dump(plan, open(os.path.join(HERE, 'plan.json'), 'w'), indent=1)
elif mode == 'apply':
    plan = json.load(open(os.path.join(HERE, 'plan.json'))); log = open(os.path.join(HERE, 'write-log.jsonl'), 'a'); done = []
    for k, pl in plan.items():
        k = int(k); c = t.case(k)
        if c['created_by'] == 2 or c['updated_by'] == 2 or c['version_no'] != pl['version_no'] or c['updated_by'] != pl['updated_by'] \
           or c['preconditions'] != pl['old_preconditions'] or c['expected'] != pl['old_expected']:
            print(k, 'SKIP: changed since plan (v%d by %d)' % (c['version_no'], c['updated_by']))
            log.write(json.dumps({'case': k, 'op': 'rule121-bill-to-staging', 'http': None, 'result': 'skipped: changed since plan', 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}) + '\n'); continue
        code, d = t.update_case(k, {'preconditions': pl['preconditions'], 'expected': pl['expected']}); g = t.case(k)
        ok = g['preconditions'] == pl['preconditions'] and g['expected'] == pl['expected'] and g['steps'] == c['steps'] and g['title'] == c['title']
        print(k, code, 'v%d' % g['version_no'], 'readback OK' if ok else 'readback DIFF')
        log.write(json.dumps({'case': k, 'op': 'rule121-bill-to-staging', 'http': code, 'version_before': c['version_no'], 'version_after': g['version_no'], 'readback': 'OK' if ok else 'DIFF', 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}) + '\n')
        if ok: done.append(k)
    if done:
        r = t.call('POST', '/runs/62/items/update-version', {'case_ids': done}); print('run 62 update-version', r[0], str(r[1])[:200])
        log.write(json.dumps({'op': 'run62-update-version', 'case_ids': done, 'http': r[0], 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}) + '\n')

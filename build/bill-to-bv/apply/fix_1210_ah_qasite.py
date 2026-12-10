"""10 Dec 2026 - QA lead's answer "b": the Accounting Hub tests made for Bill To become TEST-SITE tests. Ours only (created_by 4):
C10000848, C10000850, C10000851, C10000852. Vladimir Tomovic's C10005190 is NOT touched (Rule 38).
  - title: drop the leading "Staging - "
  - folder: move to "Founder Mode (September 2026) > Bill To > AccountingHub" (10000042)
  - preconditions: remove the line "Accounting module (AccountingHub) not enabled on the QA branch ... will be tested on Staging environment";
    the "On hold:" line says what is true today; "you can sign in to its AccountingHub company in a second tab" becomes the route
    walked today (probes q37/q38/q40/q42 on sv12289).
  - expected: only the AUTOMATION marker's reason (still HOLD). Expected wording, steps and the checked line untouched.
Fenced by tms_results_guard (Rule 125). DRY=1 writes nothing and saves the bodies for check_tester_runnable --bodies."""
import sys, os, json, datetime
sys.path.insert(0, 'tms'); from tms_client import TMS
DRY = os.environ.get('DRY') == '1'; TARGET = 10000042
OLD1 = 'Accounting module (AccountingHub) not enabled on the QA branch (its accounting service is unavailable there), will be tested on Staging environment'
OLD2 = 'On hold: the Accounting module (AccountingHub) is not switched on for the Bill To test site, so this test cannot be run there yet.'
NEW2 = ('On hold: AccountingHub is switched on for the Bill To test site, but on 12/10/2026 nothing from ShopView had reached it yet '
        '(its Customers and Invoices lists were empty), so this test cannot be run there yet.')
OLD3 = 'you can sign in to its AccountingHub company in a second tab.'
NEW3 = ('you open AccountingHub by clicking &#34;ShopHub&#34; at the top left and picking &#34;AccountingHub&#34; (same sign-in; its menu on the left '
        'has &#34;Customers&#34; and &#34;Invoices&#34; under Sales and &#34;All reports&#34; under Reports).')
OLDM = 'AUTOMATION: HOLD - the Accounting module (AccountingHub) is not switched on for this test site'
NEWM = 'AUTOMATION: HOLD - AccountingHub on this test site does not receive anything from ShopView yet'
t = TMS(); log = open('apply/write-log-ah-qasite-2026-12-10.jsonl', 'a'); done = []; bodies = {}
for cid in (10000848, 10000850, 10000851, 10000852):
    c = t.case(cid); assert str(c['created_by']) == '4', (cid, c['created_by']); assert c.get('automation_status') != 3, cid
    p = c['preconditions']; e = c['expected']; ti = c['title']
    assert ti.startswith('Staging - '), ti
    for o in (OLD1, OLD2, OLD3): assert p.count(o) == 1, (cid, o[:40])
    assert e.count(OLDM) == 1, cid
    i = p.index(OLD1); s = p.rfind('<li>', 0, i); en = p.index('</li>', i) + 5
    if s < 0 or p[s:i].strip('<li>') not in ('', '<p>'):  # not a list item of its own -> remove its <p>
        s = p.rfind('<p>', 0, i); en = p.index('</p>', i) + 4
    newp = (p[:s] + p[en:]).replace(OLD2, NEW2).replace(OLD3, NEW3); assert OLD1 not in newp
    new = {'title': ti[len('Staging - '):], 'preconditions': newp, 'expected': e.replace(OLDM, NEWM)}
    bodies[str(cid)] = dict(c, **new)
    if DRY: print(cid, 'DRY ok', repr(p[s:en][:60])); continue
    t.update_case(cid, new); r = t.case(cid)
    ok = all(r[k] == v for k, v in new.items()) and r['steps'] == c['steps']
    mv = t.move_case(cid, TARGET); r2 = t.case(cid); okm = r2.get('section_id') == TARGET
    print(cid, c['version_no'], '->', r2['version_no'], 'fields', ok, 'moved', okm); done += [cid] if ok else []
    log.write(json.dumps({'ts': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'op': 'update_case+move_case', 'case': cid,
                          'fields': 'title, preconditions (3 lines), expected (marker reason only)', 'to_section': TARGET,
                          'readback_ok': ok, 'moved_ok': okm}) + '\n')
json.dump(bodies, open('/tmp/claude-0/s/251706331645/scratchpad/ah-qasite-bodies.json', 'w'))
if done: print('update-version:', t.call('POST', '/runs/62/items/update-version', {'case_ids': done}))

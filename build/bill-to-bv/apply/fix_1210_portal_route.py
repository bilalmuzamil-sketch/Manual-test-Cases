"""10 Dec 2026 - the four staging tests whose contact must "sign in to the customer portal" (C10000832, 833, 834, 839) gain one
precondition line saying HOW a contact gets that sign-in, as walked on staging on 12/10/2026 with our own records only
(customer "Test-SV-12289 Portal Payer", contact "Test-SV-12289 Portal Contact"; probes staging-before/p47, p49, p50, p51).
Only the new line is inserted after the line naming the contact; Steps and Expected untouched. Ours only (created_by 4).
Fenced by tms_results_guard (Rule 125). DRY=1 writes nothing and saves the new bodies for check_tester_runnable --bodies."""
import sys, os, json, datetime
sys.path.insert(0, 'tms'); from tms_client import TMS
DRY = os.environ.get('DRY') == '1'
ROUTE = ('How a contact gets a customer portal sign-in (seen on staging on 12/10/2026): open the customer, click the &#34;Contacts&#34; tab, '
         'click &#34;New Contact&#34;, fill &#34;First Name&#34; and &#34;Last Name&#34; with the contact&#039;s name and &#34;Email&#034; with an email address '
         'you can read{EXTRA}, tick &#34;Customer Portal Access&#34; and click &#34;Save&#34;. Within a few minutes an email &#34;&lt;your shop&gt; has invited you '
         'to their ShopView Customer Portal&#34; arrives at that address. Click &#34;Accept Invitation&#34; in it, click &#34;Accept Invitation&#34; again on the '
         'page that opens, type a password in &#34;Password&#34; and &#34;Confirm password&#34; and click &#34;Register&#34;; the portal opens on &#34;Invoices&#34;. '
         'To sign in later, open the portal&#039;s log-in page and use &#34;Email address&#34;, &#34;Password&#34; and &#34;Log in&#34;.')
ROUTE = ROUTE.replace('&#034;', '&#34;')
EXTRA = {10000834: ' (a different one for each contact, so you can tell which contact an email reached)'}
KEY = 'who can sign in to the customer portal'
t = TMS(); log = open('apply/write-log-portal-route-2026-12-10.jsonl', 'a'); done = []; bodies = {}
for cid in [10000832, 10000833, 10000834, 10000839]:
    c = t.case(cid); assert str(c['created_by']) == '4', (cid, c['created_by'])
    p = c['preconditions']; assert 'How a contact gets a customer portal sign-in' not in p, f'{cid} already has the route'
    last = p.rfind(KEY); assert last >= 0, cid; end = p.index('</li>', last) + len('</li>')
    newp = p[:end] + '<li>' + ROUTE.replace('{EXTRA}', EXTRA.get(cid, '')) + '</li>' + p[end:]
    bodies[str(cid)] = dict(c, preconditions=newp)
    if DRY: print(cid, 'DRY ok, +', len(newp) - len(p), 'chars'); continue
    t.update_case(cid, {'preconditions': newp}); r = t.case(cid)
    ok = r['preconditions'] == newp and r['expected'] == c['expected'] and r['steps'] == c['steps']
    print(cid, c['version_no'], '->', r['version_no'], ok); done += [cid] if ok else []
    log.write(json.dumps({'ts': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'op': 'update_case', 'case': cid,
                          'field': 'preconditions (one line inserted: portal sign-in route)', 'readback_ok': ok}) + '\n')
json.dump(bodies, open('/tmp/claude-0/s/251706331645/scratchpad/portal-route-bodies.json', 'w'))
if done: print('update-version:', t.call('POST', '/runs/62/items/update-version', {'case_ids': done}))

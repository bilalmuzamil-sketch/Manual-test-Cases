"""Bill To 15 Dec 2026: PRD v35 S16-E1 quote correction in 10006520 and 10006521 (QA lead: named set; edit only if not already correct).
Dry run by default (writes authoring/proposals.json for the readiness check); APPLY=1 writes. Rule 142 snapshots are taken outside this script."""
import json, os, sys, re
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
OLD_E1 = ('If the Bill To changes in the few seconds between that check and the charge, the card is charged, ShopView refuses to record the deposit with G3, '
          'and the portal refunds the charge automatically. This window is accepted for this release. The refund sends the emails a refund of that payment sends today: '
          'an online deposit emails the customer and the shop; a card-reader deposit emails only the shop, because it is not linked to a customer contact. '
          'No &#34;payment received&#34; email is sent.')
NEW_E1 = ('If the Bill To changes between that check and the payment going through (seconds for a card; a bank payment can take days to clear), the payment is taken, '
          'ShopView refuses to record the deposit with G3, and the portal refunds it automatically. This window is accepted for this release. '
          'The refund emails only the shop, for online and card-reader deposits alike. A deposit collected in the portal is not linked to a customer contact, '
          'so the customer gets no deposit emails, as today. No &#34;payment received&#34; email is sent.')
V34 = 'Bill To PRD v34 (Confluence page 1003585538, 15 Dec 2026)'
V35 = 'Bill To PRD v35 (Confluence page 1003585538, 15 Dec 2026)'
OLD_WHY = 'because a deposit taken on the card reader is not linked to a customer contact'
NEW_WHY = 'because a deposit collected in the portal is not linked to a customer contact'
t = TMS(log_path='ops-v35-2026-12-15.jsonl')
props, log = {}, []
for cid in (10006520, 10006521):
    c = t.case(cid); c = c.get('data', c)
    e = c['expected']
    n_old = e.count(OLD_E1)
    if n_old != 1:
        # try with a literal quote mark
        alt = OLD_E1.replace('&#34;', '"')
        if e.count(alt) == 1:
            e2 = e.replace(alt, NEW_E1.replace('&#34;', '"'))
        else:
            sys.exit(f'{cid}: old S16-E1 sentence found {n_old} times; stop')
    else:
        e2 = e.replace(OLD_E1, NEW_E1)
    e2 = e2.replace(V34, V35).replace(OLD_WHY, NEW_WHY)
    assert 'v34' not in e2 and 'emails the customer and the shop' not in e2, cid
    c2 = dict(c); c2['expected'] = e2
    props[str(cid)] = {'fields': {k: c2[k] for k in ('title', 'preconditions', 'steps', 'expected')}}
    log.append({'id': cid, 'version_before': c['version_no'], 'updated_at_before': c['updated_at'], 'changed_chars': len(e2) - len(e)})
    if os.environ.get('APPLY') == '1':
        pay = case_payload(**{k: c2[k] for k in ('title','template','preconditions','steps','steps_separated','expected','priority','is_deferred','type','automation_status','automation_type','test_layer','refs')})
        code, _ = t.update_case(cid, pay)
        back = t.case(cid); back = back.get('data', back)
        log[-1].update({'http': code, 'readback_ok': back['expected'] == e2, 'version_after': back['version_no']})
json.dump(props, open('authoring/proposals.json', 'w'), indent=1)
json.dump(log, open('apply-v35-result-2026-12-15.json', 'w'), indent=1)
print(json.dumps(log, indent=1))

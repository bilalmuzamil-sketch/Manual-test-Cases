"""create_v32_cases.py — 12 Dec 2026, QA lead "1. A": two new Bill To tests for PRD v32's new sentences (S6-R3 internal customer + deposit; S16-R2a
portal deposit reference/memo), created in run 62's own sections, then ADDED to run 62 (add-only call; QA lead: "They should be the part of test run too
ensuring that no test result is lost" — checked with run62_snapshot.py before/after). Writes v32new/created.json."""
import json, sys
sys.path.insert(0, '../../testing-tools'); import tms_prefix_sweep as t
A = lambda s: s.replace('&', '&amp;').replace("'", '&#039;').replace('"', '&#34;')
UL = lambda xs: '<ul>' + ''.join(f'<li>{A(x)}</li>' for x in xs) + '</ul>'
OL = lambda xs: '<ol>' + ''.join(f'<li>{A(x)}</li>' for x in xs) + '</ol>'
def EX(steps, tail):
    return ''.join(f'<p><strong>Step {i}:</strong></p>' + UL(e) for i, e in enumerate(steps, 1)) + '<p></p>' + ''.join(f'<p>{A(x)}</p>' for x in tail)
SRC = 'Source: Bill To PRD v32 (Confluence page 1003585538, 11 Dec 2026), '
S6R3 = SRC + 'S6-R3: "The existing deposit block on Change Customer applies only when the change would change the Bill To. While a deposit is held, Change Customer is also refused when the new customer is internal, even if the Bill To stays the same, because the work order would stop being billable."'
S16 = SRC + 'S16-R2a: "On a deposit, the customer\'s portal contacts see the amount, date, method and status, never the reference number or memo."'
cases = [
 {'section': 10000031, 'title': 'With a deposit held, Change Customer to an internal customer is refused', 'refs': 'SV-12308 (S6-R3)', 'automation_type': 2,
  'pre': ["Sign in as a user whose role has 'Work orders → Create & Edit'.",
          'Make sure "Internal Work Orders" is on (click your location name and initials at the top right, then Settings, then the Work Orders tab).',
          'Have three customers created for this test, each with a contact: "BT-S6-30 Old", "BT-S6-30 Payer", and "BT-S6-30 Internal", which is an internal customer (open it, click the edit icon, tick "Internal customer", then Save). For example, the test site has "BT-S6-30 Old 3960", "BT-S6-30 Payer 3960" and "BT-S6-30 Internal 3960".',
          'Have an Approved work order for "BT-S6-30 Old" (work order BT-S6-30) whose Customer card "Bill To" was set to "BT-S6-30 Payer" by picking it in the Bill To field, holding one $10.00 deposit taken on its Finance tab ("Add Deposit", Payment Method Cash, Deposit Amount 10.00, "Record Deposit").'],
  'steps': ['Open work order BT-S6-30 (type its number in the search box at the top of the page and click its row in the results) and look at the Customer card.',
            'Click "Change Customer" (the two arrows at the top right of the Customer card).',
            'In the Change Customer window, pick "BT-S6-30 Internal" in the Customer field.',
            'Click "Update Customer".'],
  'exp': [['The work order opens for "BT-S6-30 Old" and the Customer card\'s "Bill To" reads "BT-S6-30 Payer".'],
          ['The Change Customer window opens.'],
          ['"BT-S6-30 Internal" is picked.'],
          ['The change is refused with an error message: the Customer card still shows "BT-S6-30 Old" as the customer and "Bill To" still reads "BT-S6-30 Payer". ' + S6R3]],
  'tail': ['Last checked against build v26.48.3-8cd0422 (QA site qb1) on 12/12/2026.', 'AUTOMATION: READY']},
 {'section': 10000040, 'title': "Portal: the work's customer sees a deposit without its reference number or memo", 'refs': 'SV-12318 (S16-R2a)', 'automation_type': 1,
  'pre': ['The customer portal release with Bill To support is live, and the shop uses the customer portal.',
          "Sign in as a user whose role has 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data' and can take deposits.",
          'Two customers exist that no other test uses: "BT-S16-9 Fleet", the customer the work is for, with a contact "BT-S16-9 Fleet Contact" who can sign in to the customer portal, and "BT-S16-9 Payer".',
          'Work order BT-S16-9, for "BT-S16-9 Fleet", is Approved, billed to "BT-S16-9 Payer", and holds one deposit taken on its Finance tab: "Add Deposit", Payment Method Check, Deposit Amount 20.00, Reference Number "CHK-1609", Memo "ZZ deposit memo 1609", then "Record Deposit".'],
  'steps': ['Sign in to the customer portal as "BT-S16-9 Fleet Contact".',
            "Open work order BT-S16-9's invoice or estimate in the portal and look at its deposit."],
  'exp': [['The portal opens for "BT-S16-9 Fleet Contact".'],
          ['The deposit shows its amount ($20.00), date, method (Check) and status. Its reference number "CHK-1609" and memo "ZZ deposit memo 1609" are not shown anywhere on the page. ' + S16]],
  'tail': ['Not yet checked against a build: the customer portal release with Bill To support has not shipped (SV-14101, SV-14102, SV-14105).', 'AUTOMATION: HOLD - customer portal Bill To release not built yet; portal labels to be confirmed when it ships']}]
out = []
for c in cases:
    body = {'title': c['title'], 'template': 1, 'priority': 2, 'type': 7, 'automation_status': 1, 'automation_type': c['automation_type'], 'test_layer': 1, 'refs': c['refs'],
            'preconditions': UL(c['pre']), 'steps': OL(c['steps']), 'expected': EX(c['exp'], c['tail'])}
    r = t.c(f"/sections/{c['section']}/cases", 'POST', body); d = r.get('data', r); out.append({'title': c['title'], 'reply': {k: d.get(k) for k in ('id', 'title', 'created_by', 'section_id', 'version_no')} if isinstance(d, dict) else d})
    print(json.dumps(out[-1])[:300])
ids = [o['reply']['id'] for o in out if isinstance(o['reply'], dict) and o['reply'].get('id')]
add = t.c("/runs/62/items", "POST", {"selection": {"mode": "ids", "case_ids": ids}}); print('add to run 62:', json.dumps(add)[:400])
json.dump({'cases': out, 'add': add}, open('v32new/created.json', 'w'), indent=1)

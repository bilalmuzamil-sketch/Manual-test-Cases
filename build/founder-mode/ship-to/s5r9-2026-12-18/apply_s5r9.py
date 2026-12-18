"""Ship To, 18 Dec 2026: one new timing case ST-T8 for S5-R9 (QA lead, 18 Dec: "2. Yes" to adding it to run 70; same named-set
pass as the SV-14445 follow-up: state check "Requirements only", no live-build check). Held on Ship To question 33.
Dry run writes authoring/proposals.json; APPLY=1 runs the readiness and timing gates, creates the case, reads it back and adds it
to run 70 (union only). Rule 142 photos are taken outside this script."""
import json, os, sys, html
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
HERE = os.path.dirname(os.path.abspath(__file__))
SUITE = os.path.join(HERE, '..')
LIVE17 = os.path.join(SUITE, 'currency-2026-12-17', 'tms-live-2026-12-17.json')
PREV = os.path.join(SUITE, 'sv14445-2026-12-18', 'drafts-as-cases.json')
APPLY = os.environ.get('APPLY') == '1'


def e(s): return html.escape(s, quote=False).replace('"', '&#34;').replace("'", '&#039;')
def ul(items): return '<ul>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ul>'
def ol(items): return '<ol>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ol>'
def exp(results, auto, hold=None):
    out = ''.join(f'<p><strong>Step {n}:</strong></p>' + ul(items) for n, items in enumerate(results, 1))
    out += '<p></p>'
    if hold: out += '<p>' + e(hold) + '</p>'
    return out + '<p>' + e(auto) + '</p>'


d = dict(key='ST-T8', section=10000175, refs='SV-13631 (S5-R9 S5-R8 S5-R3), SV-13636 (S10-N3), SV-13635 (S9-R4)',
  title='Picking a saved address right after editing it uses the edited address',
  pre=["Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit', 'Work orders → Create & Edit', "
       "'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.",
       "Work at a location whose own tax rate is 5%; below it is called the location's tax.",
       'Have two taxes created for this test: "ST-T8 PST" at 7% and "ST-T8 HST" at 12%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
       'Have a customer created for this test, "ST-T8 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-T8 Yard" (1808 Water Street, Kelowna, British Columbia V1Y 9P9) with Taxes "ST-T8 PST", used by no other work order or part sale, so an edit saves without asking.',
       'Have an Estimate work order for "ST-T8 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, whose Ship To reads "This customer" (work order ST-T8).',
       'This test needs quick hands: do the steps marked "straight away" one after the other without pausing, within about a second.'],
  steps=['Open work order ST-T8.', 'Expand the Customer card.', 'Click the "Ship To" field.', 'Click the edit icon of "ST-T8 Yard".',
         'Change Address 1 to "2808 Water Street".', 'Change Taxes to "ST-T8 HST".', 'Click "Save".',
         'Straight away, before that save finishes, click the "Ship To" field.', 'Straight away, pick "ST-T8 Yard".',
         'Open the Finance tab.', 'Reload the page.', 'Expand the Customer card.'],
  res=[['Work order ST-T8 opens.'],
       ['The "Ship To" field reads "This customer".'],
       ['The Ship To list shows "ST-T8 Yard" with an edit icon.'],
       ['The "Edit Address" window opens with Address 1 "1808 Water Street" and Taxes "ST-T8 PST".'],
       ['Address 1 reads "2808 Water Street".'],
       ['Taxes reads "ST-T8 HST".'],
       ['The Edit Address window closes without asking about other documents.'],
       ['The Ship To list opens with "ST-T8 Yard" in it.'],
       ['The field reads "ST-T8 Yard" and its hint line reads "2808 Water Street, Kelowna".',
        'A toast reads "Tax changed to ST-T8 HST (12%)."'],
       ['The tax is "ST-T8 HST": $12.00 on $100.00, total $112.00. It is not "ST-T8 PST" ($7.00).'],
       ['Work order ST-T8 opens again.'],
       ['The "Ship To" field still reads "ST-T8 Yard" with the hint line "2808 Water Street, Kelowna": the edited address is the one saved on the work order.',
        'If the work order could not take the edited address, a message said why. The page never shows the edited address while the old street or the old tax is saved with no message.']],
  hold='Waiting on the PO (Ship To question 33): which version of a saved address a work order takes when the address is picked before its edit finishes saving. The results above follow the suggested answer (a).',
  auto='AUTOMATION: HOLD - waiting on the PO (question 33)')
assert len(d['steps']) == len(d['res']) and len(d['title']) <= 80
d['pre_h'], d['steps_h'], d['exp_h'] = ul(d['pre']), ol(d['steps']), exp(d['res'], d['auto'], d['hold'])
drafts = {d['key']: {'fields': {'title': d['title'], 'custom_preconds': d['pre_h'], 'custom_steps': d['steps_h'], 'custom_expected': d['exp_h']}}}
os.makedirs(os.path.join(HERE, 'authoring'), exist_ok=True)
json.dump(drafts, open(os.path.join(HERE, 'authoring', 'proposals.json'), 'w'), indent=1, ensure_ascii=False)
json.dump([dict(id=k, **v['fields']) for k, v in drafts.items()], open(os.path.join(HERE, 'drafts-as-cases.json'), 'w'), indent=1, ensure_ascii=False)
print('draft written:', d['key'], len(d['title']))
if not APPLY: sys.exit('dry run: nothing written')

import tester_readiness_check as R; R.require(HERE)
import subprocess
g = subprocess.run([sys.executable, '/home/user/Manual-test-Cases/build/testing-tools/timing_coverage_check.py', SUITE,
                    '--prd', os.path.join(SUITE, 'sources', 'CONFLUENCE-1044676610-v29-read-2026-12-18.md'),
                    '--tech-plan', os.path.join(SUITE, 'sources', 'TECH-PLAN-Ship-To-2026-12-09.md'),
                    '--cases', LIVE17, '--cases', PREV, '--cases', os.path.join(HERE, 'drafts-as-cases.json')])
if g.returncode: sys.exit('timing coverage check failed: nothing written')

t = TMS(log_path=os.path.join(HERE, 'ops-2026-12-18.jsonl'))
tpl = {c['id']: c for c in json.load(open(LIVE17))}[10005704]
U = lambda s: html.unescape(s or '')
pay = case_payload(**{k: tpl[k] for k in ('template', 'steps_separated', 'priority', 'is_deferred', 'type', 'automation_status', 'automation_type', 'test_layer')},
                   title=d['title'], preconditions=d['pre_h'], steps=d['steps_h'], expected=d['exp_h'], refs=d['refs'])
code, r = t.create_case(d['section'], pay); r = (r or {}).get('data', r) or {}; nid = r.get('id')
diff = ['create failed']
if nid:
    gg = t.case(nid); gg = gg.get('data', gg)
    diff = [f for f, want in (('title', d['title']), ('preconditions', d['pre_h']), ('steps', d['steps_h']), ('expected', d['exp_h']), ('refs', d['refs'])) if U(gg.get(f)) != U(want)]
t.log('verify', nid, code, 'OK' if not diff else 'MISMATCH ' + ','.join(diff))
res = {'new': {'key': d['key'], 'code': code, 'id': nid, 'section': d['section'], 'title': d['title'], 'diff': diff}}
before = {i['case_id'] for i in t.get_all('/runs/70/items')}
if nid and nid not in before:
    c2, _ = t.call('POST', '/runs/70/items', {'selection': {'mode': 'ids', 'case_ids': [nid]}}); t.log('add_run_items', 70, c2, json.dumps([nid])); res['run_add'] = c2
after = {i['case_id'] for i in t.get_all('/runs/70/items')}
res.update(run70_before=len(before), run70_after=len(after), in_run=nid in after, run70_lost=sorted(before - after))
json.dump(res, open(os.path.join(HERE, 'apply-result-2026-12-18.json'), 'w'), indent=1); print(json.dumps(res))

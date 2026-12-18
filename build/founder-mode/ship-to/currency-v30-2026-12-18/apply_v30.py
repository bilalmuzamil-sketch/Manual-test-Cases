"""Ship To, 18 Dec 2026: PRD v30 (Chris Ward's review answers Q7-Q9, text fixes 4-5). QA lead: "Named set (Recommended)", state check
"Requirements only (Recommended)", "No, case writing only (Recommended)". C10005758 rewritten top to bottom (S12-R4 export column shift);
new V30-1 (S8-R5 hand-picked tax not copied), V30-2 (S12-R4 search does not find the Ship To), V30-3 (S10-R7 invoiced document unchanged when
its saved address is deleted). Dry run writes authoring/proposals.json. APPLY=1: readiness and timing gates, stop if 10005758 changed since the
18 Dec read, update + create + read back, add the new cases to run 70 (union only), repoint 10005758's run entry only if it has no result,
re-stamp the folder note. Rule 142 photos are taken outside this script."""
import json, os, sys, html, subprocess
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
HERE = os.path.dirname(os.path.abspath(__file__)); SUITE = os.path.join(HERE, '..')
LIVE = os.path.join(HERE, 'tms-live-2026-12-18.json')
APPLY = os.environ.get('APPLY') == '1'
live = {c['id']: c for c in json.load(open(LIVE))}


def e(s): return html.escape(s, quote=False).replace('"', '&#34;').replace("'", '&#039;')
def ul(items): return '<ul>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ul>'
def ol(items): return '<ol>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ol>'
def exp(results, auto):
    return ''.join(f'<p><strong>Step {n}:</strong></p>' + ul(i) for n, i in enumerate(results, 1)) + '<p></p><p>' + e(auto) + '</p>'


AUTO = 'AUTOMATION: Not available on Build to test Yet - Not yet checked against a build'
FIN = "'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'"
LOC = "Work at a location whose own tax rate is 5%; below it is called the location's tax."

# C10005758: rewritten top to bottom; preconditions keep their attached pictures exactly as they are.
c58 = live[10005758]
REW = {10005758: dict(
  title='The Sales Tax report export has Ship To after Customer, then Labor Total',
  pre=c58['preconditions'],
  steps=ol(['Open Reports → Sales Tax with a date range that includes today.', 'Click "Export".', 'Open the exported file.']),
  exp=exp([['Work order ST-S12-9\'s invoice is listed.'],
           ['A file downloads.'],
           ['A "Ship To" column sits right after the Customer column.',
            '"Labor Total" comes right after "Ship To": every column from Labor Total on has moved one place to the right.',
            'Work order ST-S12-9\'s row reads "Kelowna, British Columbia" under Ship To, and its labor total sits under "Labor Total".']], AUTO))}

NEW = []
NEW.append(dict(key='V30-1', section=10000178, refs='SV-13634 (S8-R5), SV-13635 (S9-N1 S9-R3)',
  title='Splitting a work order with a hand-picked tax gives the new one the Ship To tax',
  pre=[f"Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', {FIN}.", LOC,
       'Have two taxes created for this test: "ST-V30-1 PST" at 7% and "ST-V30-1 HST" at 12%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
       'Have a customer created for this test, "ST-V30-1 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V30-1 Job Site" (3001 Harvey Avenue, Kelowna, British Columbia V1Y 7E1) with Taxes "ST-V30-1 HST".',
       'Have an Estimate work order for "ST-V30-1 Shop" created for this test with two lines, "ST-V30-1 Line One" and "ST-V30-1 Line Two", each with one part sold at $100.00 and no labor, fees, discounts or shop supplies, whose Ship To is "ST-V30-1 Job Site" and whose tax was then changed by hand to "ST-V30-1 PST" (work order ST-V30-1).'],
  steps=['Open work order ST-V30-1.', 'Open the Finance tab.',
         'Split work order ST-V30-1, moving only "ST-V30-1 Line Two" to the new work order.',
         'Open the new work order.', 'Expand the Customer card.', 'Open the Finance tab.',
         "Open work order ST-V30-1's Finance tab."],
  res=[['Work order ST-V30-1 opens.'],
       ['The tax is "ST-V30-1 PST": $14.00 (7% of $200.00), total $214.00.'],
       ['A new work order is created with "ST-V30-1 Line Two" (below it is called work order ST-V30-1-2).'],
       ['Work order ST-V30-1-2 opens.'],
       ['The "Ship To" field reads "ST-V30-1 Job Site".'],
       ['The tax is "ST-V30-1 HST": $12.00 (12% of $100.00), total $112.00. It is not "ST-V30-1 PST".'],
       ['The tax is still "ST-V30-1 PST": $7.00 (7% of the remaining $100.00), total $107.00.']],
  auto=AUTO))

NEW.append(dict(key='V30-2', section=10000182, refs='SV-13638 (S12-R4)',
  title='The Sales Tax report search does not find an invoice by its Ship To city',
  pre=[f"Sign in as a user whose role has 'Customers → View', 'Reports' page access, {FIN}.",
       'Have a customer created for this test, "ST-V30-2 Shop", whose own address is in Kelowna, British Columbia, with a saved Ship To address "ST-V30-2 Yard" at 3002 Main Street, Summerland, British Columbia V0H 1Z0.',
       'Have a work order for "ST-V30-2 Shop" created for this test with Ship To "ST-V30-2 Yard", invoiced today (work order ST-V30-2). Note its invoice number.'],
  steps=['Open Reports → Sales Tax with a date range that includes today.',
         'Type "ST-V30-2 Shop" in the search box.', 'Clear the search box.',
         'Type the invoice number of work order ST-V30-2 in the search box.', 'Clear the search box.',
         'Type "Summerland" in the search box.'],
  res=[['Work order ST-V30-2\'s invoice is listed, reading "Summerland, British Columbia" under Ship To.'],
       ['Work order ST-V30-2\'s invoice is listed: the search finds it by customer name.'],
       ['The full list shows again.'],
       ['Work order ST-V30-2\'s invoice is listed: the search finds it by invoice number.'],
       ['The full list shows again.'],
       ['Work order ST-V30-2\'s invoice is not listed: the search does not look at the Ship To.',
        'If no other invoice matches, the list reads "No record matches the search "Summerland"."']],
  auto=AUTO))

NEW.append(dict(key='V30-3', section=10000180, refs='SV-13636 (S10-R7), SV-13631 (S5-E1), SV-13638 (S12-R1)',
  title='Deleting a saved address leaves an invoiced work order and its invoice unchanged',
  pre=[f"Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit', 'Work orders → Create & Edit', 'View History Logs', {FIN}.", LOC,
       'Have a customer created for this test, "ST-V30-3 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V30-3 Yard" at 3003 Pandosy Street, Kelowna, British Columbia V1Y 1W3, with no Taxes, used by no open work order, estimate or part sale.',
       'Have a work order for "ST-V30-3 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, Ship To "ST-V30-3 Yard", invoiced (tax $5.00, total $105.00) (work order ST-V30-3).'],
  steps=['Open the customer page of "ST-V30-3 Shop".', 'Click "Edit Customer".', 'Click the "Ship To" field.',
         'Click the edit icon of "ST-V30-3 Yard".', 'Click "Delete".', 'Confirm the delete.',
         'Click "Save" in the Edit Customer window.', 'Open work order ST-V30-3.', 'Expand the Customer card.',
         "Open the invoice's PDF.", "Open the Work Order Log from the work order's menu."],
  res=[['The customer page opens.'],
       ['The Edit Customer window opens.'],
       ['The list shows "ST-V30-3 Yard" with an edit icon.'],
       ['The "Edit Address" window opens with a red "Delete" at the bottom left.'],
       ['The confirmation reads "Are you sure you want to delete the Ship To address "ST-V30-3 Yard"? Documents that already use it keep it."'],
       ['"ST-V30-3 Yard" leaves the list.'],
       ['The window closes.'],
       ['Work order ST-V30-3 opens as Invoiced.'],
       ['The "Ship To" field still reads "ST-V30-3 Yard" with "3003 Pandosy Street, Kelowna" under it, read-only.'],
       ['The Ship To box prints "ST-V30-3 Yard" and "3003 Pandosy Street".', 'The tax is still $5.00 and the total $105.00.'],
       ['The newest entry is still the one from when the work order was invoiced.',
        'The delete added no entry: no "Ship To changed" entry and no tax change entry.']],
  auto=AUTO))

drafts = {}
for cid, b in REW.items():
    assert len(b['title']) <= 80
    drafts[str(cid)] = {'fields': {'title': b['title'], 'custom_preconds': b['pre'], 'custom_steps': b['steps'], 'custom_expected': b['exp']}}
for d in NEW:
    assert len(d['steps']) == len(d['res']) and len(d['title']) <= 80, d['key']
    d['pre_h'], d['steps_h'], d['exp_h'] = ul(d['pre']), ol(d['steps']), exp(d['res'], d['auto'])
    drafts[d['key']] = {'fields': {'title': d['title'], 'custom_preconds': d['pre_h'], 'custom_steps': d['steps_h'], 'custom_expected': d['exp_h']}}
os.makedirs(os.path.join(HERE, 'authoring'), exist_ok=True)
json.dump(drafts, open(os.path.join(HERE, 'authoring', 'proposals.json'), 'w'), indent=1, ensure_ascii=False)
json.dump([dict(id=k, **v['fields']) for k, v in drafts.items()], open(os.path.join(HERE, 'drafts-as-cases.json'), 'w'), indent=1, ensure_ascii=False)
print('drafts written:', list(drafts))
if not APPLY: sys.exit('dry run: nothing written')

import tester_readiness_check as R; R.require(HERE)
g = subprocess.run([sys.executable, '/home/user/Manual-test-Cases/build/testing-tools/timing_coverage_check.py', SUITE,
                    '--prd', os.path.join(SUITE, 'sources', 'CONFLUENCE-1044676610-v30-read-2026-12-18.md'),
                    '--tech-plan', os.path.join(SUITE, 'sources', 'TECH-PLAN-Ship-To-2026-12-09.md'),
                    '--cases', LIVE, '--cases', os.path.join(HERE, 'drafts-as-cases.json')], capture_output=True, text=True)
print(g.stdout[-300:])
if g.returncode: sys.exit('timing coverage check failed: nothing written')

t = TMS(log_path=os.path.join(HERE, 'ops-2026-12-18.jsonl'))
U = lambda s: html.unescape(s or '')
for cid in REW:
    x = t.case(cid); x = x.get('data', x)
    if (x['version_no'], x['updated_by'], x['updated_at']) != (live[cid]['version_no'], live[cid]['updated_by'], live[cid]['updated_at']) or x['automation_status'] == 3 or x['created_by'] != 4:
        sys.exit(f'STOP: {cid} changed since the 18 Dec read, automated or not ours')
res = {'cases': {}, 'new': []}
for cid, b in REW.items():
    c = live[cid]
    pay = case_payload(**{k: c[k] for k in ('template', 'steps_separated', 'priority', 'is_deferred', 'type', 'automation_status', 'automation_type', 'test_layer', 'refs')},
                       title=b['title'], preconditions=b['pre'], steps=b['steps'], expected=b['exp'])
    code, _ = t.update_case(cid, pay); x = t.case(cid); x = x.get('data', x)
    diff = [f for f, want in (('title', b['title']), ('preconditions', b['pre']), ('steps', b['steps']), ('expected', b['exp'])) if U(x.get(f)) != U(want)]
    t.log('verify', cid, code, 'OK' if not diff else 'MISMATCH ' + ','.join(diff)); res['cases'][cid] = {'code': code, 'diff': diff, 'version': x['version_no']}
    print(cid, code, diff or 'OK', 'v', x['version_no'])
tpl = live[10005704]
for d in NEW:
    pay = case_payload(**{k: tpl[k] for k in ('template', 'steps_separated', 'priority', 'is_deferred', 'type', 'automation_status', 'automation_type', 'test_layer')},
                       title=d['title'], preconditions=d['pre_h'], steps=d['steps_h'], expected=d['exp_h'], refs=d['refs'])
    code, r = t.create_case(d['section'], pay); r = (r or {}).get('data', r) or {}; nid = r.get('id'); diff = ['create failed']
    if nid:
        x = t.case(nid); x = x.get('data', x)
        diff = [f for f, want in (('title', d['title']), ('preconditions', d['pre_h']), ('steps', d['steps_h']), ('expected', d['exp_h']), ('refs', d['refs'])) if U(x.get(f)) != U(want)]
    t.log('verify', nid, code, 'OK' if not diff else 'MISMATCH ' + ','.join(diff))
    res['new'].append({'key': d['key'], 'code': code, 'id': nid, 'section': d['section'], 'title': d['title'], 'diff': diff}); print(d['key'], code, nid, diff or 'OK')
items = t.get_all('/runs/70/items'); byc = {i.get('case_id'): i for i in items}
ids = [n['id'] for n in res['new'] if n['id']]
add = [i for i in ids if i not in byc]
if add:
    c, _ = t.call('POST', '/runs/70/items', {'selection': {'mode': 'ids', 'case_ids': add}}); t.log('run_add', 70, c, str(add)); res['run_add'] = c
it = byc.get(10005758)
if it is not None and it.get('latest_result') is None and it.get('current_status') == 3:
    c, _ = t.call('POST', '/runs/70/items/update-version', {'case_ids': [10005758]}); t.log('run_update_version', 70, c, '[10005758]'); res['repoint'] = c
else:
    res['repoint'] = 'kept pinned (not in run or has a result)'
note = ("Test cases are current as of 12/18/2026. Before you start testing, check whether the PRD, design or any other source has "
        "changed since then; if it has, update the test cases first.")
c, _ = t.call('PATCH', '/sections/10000170', {'description': note}); t.log('update_section_description', 10000170, c); res['note'] = c
after = {i.get('case_id') for i in t.get_all('/runs/70/items')}
res.update(run70_before=len(byc), run70_after=len(after), new_in_run=all(i in after for i in ids), run70_lost=sorted(set(byc) - after))
json.dump(res, open(os.path.join(HERE, 'apply-result-2026-12-18.json'), 'w'), indent=1); print(json.dumps({k: v for k, v in res.items() if k not in ('new', 'cases')}))

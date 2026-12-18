"""Ship To, 18 Dec 2026: Chris Ward answered Ship To questions 30-33, all (a) (question page 6pyrhr97CW7oxBjhifnAiR, 17:30 UTC), written into
PRD v32 (S5-E3, S5-E4, S5-E5, S11-R9 extended); PRD v31 (Dipesh's tech-plan question) says the portal's invoice page shows the printed invoice.
QA lead: "Named set (Recommended)", state check "Requirements only (Recommended)", "No, case writing only (Recommended)".
Six cases rewritten top to bottom (all ours, run 70 has no results): the five held ones lose the hold line, cite the new rules and take the
PRD v32 wording; C10005777 now expects the Ship To on the portal invoice page. Dry run writes authoring/proposals.json; APPLY=1 runs the
readiness and timing gates, stops if a case changed since the read, updates, reads back, repoints run 70 entries with no result and
re-stamps the folder note. Rule 142 photos are taken outside this script."""
import json, os, sys, html, subprocess
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
HERE = os.path.dirname(os.path.abspath(__file__)); SUITE = os.path.join(HERE, '..')
APPLY = os.environ.get('APPLY') == '1'
live = {int(k): v for k, v in json.load(open(os.path.join(HERE, 'live-6-2026-12-18.json'))).items()}
e = lambda s: html.escape(s, quote=False).replace('"', '&#34;').replace("'", '&#039;')
AUTO = '<p>AUTOMATION: Not available on Build to test Yet - Not yet checked against a build</p>'


def rew(cid, title=None, refs=None, subs=()):
    c = live[cid]; x = c['expected']
    i = x.find('<p>Waiting on the PO')
    if i >= 0: x = x[:i] + AUTO
    elif 'AUTOMATION: Not available on Build to test Yet - Last checked 12/7/2026' in x:
        x = x.replace('<p>AUTOMATION: Not available on Build to test Yet - Last checked 12/7/2026</p>', AUTO)
    for old, new in subs:
        assert e(old) in x, (cid, old); x = x.replace(e(old), e(new))
    assert x.count('AUTOMATION:') == 1 and 'Waiting on the PO' not in x and 'HOLD' not in x, cid
    return dict(title=title or c['title'], refs=refs or c['refs'], pre=c['preconditions'], steps=c['steps'], exp=x)


REW = {
 10006550: rew(10006550, refs='SV-13631 (S5-E3 S5-R3), SV-13635 (S9-R4), SV-13637 (S11)', subs=[
   ('If the invoice cannot be created that way, a message says why. The page never stays as it was with no invoice and no message.',
    'If the Ship To change cannot be saved or the invoice cannot be created, a message says why. The page never stays as it was with no invoice and no message.')]),
 10006551: rew(10006551, refs='SV-13631 (S5-E3 S5-R3), SV-13635 (S9-R4), SV-13637 (S11)', subs=[
   ('If the invoice cannot be created that way, a message says why. The window never closes with no invoice and no message.',
    'If the Ship To change cannot be saved or the invoice cannot be created, a message says why. The window never closes with no invoice and no message.')]),
 10006552: rew(10006552, refs='SV-13631 (S5-E4 S5-R3), SV-13635 (S9-R4)', subs=[
   ('The last toast to show reads "Tax changed to ST-T3 HST (12%)."',
    'A "Tax changed" toast shows for each pick; the last one reads "Tax changed to ST-T3 HST (12%)."')]),
 10006553: rew(10006553, refs='SV-13637 (S11-R9), SV-13631 (S5-R3)'),
 10006557: rew(10006557, refs='SV-13631 (S5-E5 S5-R9 S5-R8 S5-R3), SV-13636 (S10-N3), SV-13635 (S9-R4)'),
 10005777: rew(10005777, title='The portal invoice page shows the printed invoice with its Ship To', refs='SV-13641, SV-13637 (S15-R1 S11-R7)', subs=[
   ('The invoice page shows no Ship To field and no "ST-S15-1 Yard" line.',
    'The invoice page shows the printed invoice, with a Ship To block reading "ST-S15-1 Yard" and "1501 Ellis Street". The page has no Ship To field or column of its own.')]),
}
for b in REW.values(): assert len(b['title']) <= 80
drafts = {str(c): {'fields': {'title': b['title'], 'custom_preconds': b['pre'], 'custom_steps': b['steps'], 'custom_expected': b['exp']}} for c, b in REW.items()}
os.makedirs(os.path.join(HERE, 'authoring'), exist_ok=True)
json.dump(drafts, open(os.path.join(HERE, 'authoring', 'proposals.json'), 'w'), indent=1, ensure_ascii=False)
json.dump([dict(id=k, **v['fields']) for k, v in drafts.items()], open(os.path.join(HERE, 'drafts-as-cases.json'), 'w'), indent=1, ensure_ascii=False)
print('drafts written:', list(drafts))
if not APPLY: sys.exit('dry run: nothing written')

import tester_readiness_check as R; R.require(HERE)
g = subprocess.run([sys.executable, '/home/user/Manual-test-Cases/build/testing-tools/timing_coverage_check.py', SUITE,
                    '--prd', os.path.join(SUITE, 'sources', 'CONFLUENCE-1044676610-v32-read-2026-12-18.md'),
                    '--tech-plan', os.path.join(SUITE, 'sources', 'TECH-PLAN-Ship-To-2026-12-09.md'),
                    '--cases', os.path.join(SUITE, 'currency-v30-2026-12-18', 'tms-live-2026-12-18.json'),
                    '--cases', os.path.join(SUITE, 'currency-v30-2026-12-18', 'drafts-as-cases.json'),
                    '--cases', os.path.join(HERE, 'drafts-as-cases.json')], capture_output=True, text=True)
print(g.stdout[-250:])
if g.returncode: sys.exit('timing coverage check failed: nothing written')
t = TMS(log_path=os.path.join(HERE, 'ops-2026-12-18.jsonl'))
U = lambda s: html.unescape(s or '')
for cid in REW:
    x = t.case(cid); x = x.get('data', x)
    if (x['version_no'], x['updated_at']) != (live[cid]['version_no'], live[cid]['updated_at']) or x['automation_status'] == 3 or x['created_by'] != 4:
        sys.exit(f'STOP: {cid} changed since the read, automated or not ours')
res = {'cases': {}}
for cid, b in REW.items():
    c = live[cid]
    pay = case_payload(**{k: c[k] for k in ('template', 'steps_separated', 'priority', 'is_deferred', 'type', 'automation_status', 'automation_type', 'test_layer')},
                       title=b['title'], preconditions=b['pre'], steps=b['steps'], expected=b['exp'], refs=b['refs'])
    code, _ = t.update_case(cid, pay); x = t.case(cid); x = x.get('data', x)
    diff = [f for f, want in (('title', b['title']), ('preconditions', b['pre']), ('steps', b['steps']), ('expected', b['exp']), ('refs', b['refs'])) if U(x.get(f)) != U(want)]
    t.log('verify', cid, code, 'OK' if not diff else 'MISMATCH ' + ','.join(diff)); res['cases'][cid] = {'code': code, 'diff': diff, 'version': x['version_no']}
    print(cid, code, diff or 'OK', 'v', x['version_no'])
items = t.get_all('/runs/70/items'); byc = {i.get('case_id'): i for i in items}
rp = [c for c in REW if c in byc and byc[c].get('latest_result') is None and byc[c].get('current_status') == 3]
res['not_repointed'] = [c for c in REW if c not in rp]
if rp:
    c, _ = t.call('POST', '/runs/70/items/update-version', {'case_ids': rp}); t.log('run_update_version', 70, c, str(rp)); res['repoint'] = c
note = ("Test cases are current as of 12/18/2026. Before you start testing, check whether the PRD, design or any other source has "
        "changed since then; if it has, update the test cases first.")
c, _ = t.call('PATCH', '/sections/10000170', {'description': note}); t.log('update_section_description', 10000170, c); res['note'] = c
after = {i.get('case_id') for i in t.get_all('/runs/70/items')}
res.update(run70_before=len(byc), run70_after=len(after), run70_lost=sorted(set(byc) - after))
json.dump(res, open(os.path.join(HERE, 'apply-result-2026-12-18.json'), 'w'), indent=1); print(json.dumps({k: v for k, v in res.items() if k != 'cases'}))

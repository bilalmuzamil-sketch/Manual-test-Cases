"""Ship To, 17 Dec 2026: swap the older design pictures (where "Change" sits beside the address) for the 17 Dec ones on 12 more cases.
QA lead, 17 Dec 2026: "OK" to swapping them. 10 cases change only the picture (and its file name where the text names it).
10005805 and 10005877 also say "Change" sits beside / after the address; their wording fix (PRD v27 S2-R2) is written only with TWO=1,
after the QA lead's yes. Reuses the attachment ids uploaded by apply_v28.py (apply-result-2026-12-17.json).
Dry run by default; APPLY=1 writes."""
import json, os, sys, html
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.environ.get('APPLY') == '1'; TWO = os.environ.get('TWO') == '1'
att = json.load(open(os.path.join(HERE, 'apply-result-2026-12-17.json')))['attachments'] if os.path.exists(os.path.join(HERE, 'apply-result-2026-12-17.json')) else {'PAGE': 'NEW-PAGE', 'CH1': 'NEW-CH1', 'CH2': 'NEW-CH2'}
SWAP = [  # old attachment id, old name, key in att, new name
 ('6225', 'st-p02-customer-change-1-new.png', 'CH1', 'st-p02-customer-change-1-new-2026-12-17.png'),
 ('6226', 'st-p02-customer-change-2-new.png', 'CH2', 'st-p02-customer-change-2-new-2026-12-17.png'),
 ('6239', 'st-p02-customer-page-2-after.png', 'PAGE', 'st-p02-customer-page-2-after-2026-12-17.png'),
]
PIC_ONLY = [10005528, 10005529, 10005553, 10005557, 10005559, 10005560, 10005614, 10005636, 10005637, 10005660]
WORDS = {
 10005805: {'steps': [('Click &#34;Change&#34; beside the Ship To address.', 'Click &#34;Change&#34; under the Ship To address.')],
            'expected': [('The card shows the Ship To line with &#34;Change&#34;.', 'The card shows the Ship To address with &#34;Change&#34; on its own line under it.')]},
 10005877: {'preconditions': [('Open the attached pictures st-p02-customer-page-2-after.png, st-p11-dark-window-2-dark.png at 100% zoom beside the screen.',
                               'Open the attached picture st-p02-customer-page-2-after-2026-12-17.png at 100% zoom beside the screen.'),
                              ('<p>st-p11-dark-window-2-dark.png</p><p><img src="/api/v1/attachments/6344" alt="st-p11-dark-window-2-dark.png" /></p>', '')],
            'expected': [('The blue &#34;Change&#34; follows the last word.', 'The blue &#34;Change&#34; shows on its own line under the address, not after its last word.')]},
}
IDS = (list(WORDS) if os.environ.get('ONLY_TWO') == '1' else PIC_ONLY + (list(WORDS) if TWO else []))
RESULT = 'apply-pictures-result-2-2026-12-17.json' if os.environ.get('ONLY_TWO') == '1' else 'apply-pictures-result-2026-12-17.json'
live = {c['id']: c for c in json.load(open(os.path.join(HERE, 'tms-live-2026-12-17.json')))}
def new_fields(c):
    f = {k: c[k] for k in ('title', 'preconditions', 'steps', 'expected')}
    for k, pairs in WORDS.get(c['id'], {}).items():
        for a, b in pairs:
            assert f[k].count(a) == 1, (c['id'], k, a[:50]); f[k] = f[k].replace(a, b)
    n = 0
    for oid, oname, key, nname in SWAP:
        blk = f'<p>{oname}</p><p><img src="/api/v1/attachments/{oid}" alt="{oname}" /></p>'
        if blk in f['preconditions']:
            f['preconditions'] = f['preconditions'].replace(blk, f'<p>{nname}</p><p><img src="/api/v1/attachments/{att[key]}" alt="{nname}" /></p>')
            for k in ('preconditions', 'steps', 'expected'): f[k] = f[k].replace(oname, nname); n += 1
    if c['id'] in (10005529, 10005553):  # the dark-mode pictures still show "Change" after the address; these light-mode cases do not need them
        for oid, oname in (('6344', 'st-p11-dark-window-2-dark.png'), ('6343', 'st-p11-dark-window-1-dark.png')):
            blk = f'<p>{oname}</p><p><img src="/api/v1/attachments/{oid}" alt="{oname}" /></p>'
            assert f['preconditions'].count(blk) == 1, (c['id'], oname); f['preconditions'] = f['preconditions'].replace(blk, '')
    assert n, (c['id'], 'no picture swapped')
    return f
t = TMS(log_path=os.path.join(HERE, 'ops-2026-12-17.jsonl'))
stop = []
for cid in IDS:
    g = t.case(cid); g = g.get('data', g)
    if (g['version_no'], g['updated_by'], g['updated_at']) != (live[cid]['version_no'], live[cid]['updated_by'], live[cid]['updated_at']) or g['automation_status'] == 3 or g['created_by'] != 4:
        stop.append(cid)
if stop: sys.exit(f'STOP: changed since the 17 Dec read, automated or not ours: {stop}')
drafts = {}
for cid in IDS:
    f = new_fields(live[cid]); drafts[str(cid)] = {'fields': {'title': f['title'], 'custom_preconds': f['preconditions'], 'custom_steps': f['steps'], 'custom_expected': f['expected']}}
os.makedirs(os.path.join(HERE, 'authoring-pictures'), exist_ok=True)
os.makedirs(os.path.join(HERE, 'authoring-pictures', 'authoring'), exist_ok=True)
json.dump(drafts, open(os.path.join(HERE, 'authoring-pictures', 'authoring', 'proposals.json'), 'w'), indent=1, ensure_ascii=False)
print('drafts written:', list(drafts))
if not APPLY: sys.exit('dry run: nothing written')
assert not any(str(v).startswith('NEW-') for v in att.values()), 'run apply_v28.py first (attachments not uploaded)'
import tester_readiness_check as R; R.require(os.path.join(HERE, 'authoring-pictures'))
U = lambda s: html.unescape(s or ''); res = {}
for cid in IDS:
    c = live[cid]; f = new_fields(c)
    pay = case_payload(**{k: c[k] for k in ('template','steps_separated','priority','is_deferred','type','automation_status','automation_type','test_layer','refs')}, **f)
    code, _ = t.update_case(cid, pay)
    g = t.case(cid); g = g.get('data', g)
    diff = [k for k in ('title', 'preconditions', 'steps', 'expected') if U(g.get(k)) != U(f[k])] + ([] if U(g.get('refs')) == U(c['refs']) else ['refs'])
    t.log('verify', cid, code, 'OK' if not diff else 'MISMATCH ' + ','.join(diff)); res[cid] = {'code': code, 'diff': diff, 'version': g['version_no']}
    print(cid, code, diff or 'OK', 'v', g['version_no'])
json.dump(res, open(os.path.join(HERE, RESULT), 'w'), indent=1)

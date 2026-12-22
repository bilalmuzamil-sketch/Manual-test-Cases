#!/usr/bin/env python3
"""Ship To 22 Dec 2026: per-case verdicts for all live cases, staging needs and the PRD validation answer ledger."""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
live = json.load(open(os.path.join(HERE, 'tms-live-2026-12-22.json')))
D = json.load(open(os.path.join(HERE, 'DRAFTS-2026-12-22.json')))
L = lambda i: f'https://tms.shopview.com/cases/{i}'
codes_changed_since_v26 = json.load(open(os.path.join(HERE, 'prd-codes-v26-v33.json')))
HOLD_Q = {10005546: 'Q-ST-34', 10005547: 'Q-ST-34'}
WATCH = {
 10005540: 'Step "Click Cancel" follows PRD S1-R11; the window has no Cancel button in the ShopView code. Review sheet text fix row 7 is with Chris Ward. Stays as the PRD says; changes when the PRD does.',
 10005542: 'Same as 10005540 (Edit Customer).', 10005544: 'Same as 10005540 (New Work Order).',
 10006550: 'Follows PRD S5-E3 (click taken and waits). Tech plan revision 9 (via SV-13857) says Create Invoice is busy and takes no click until the pick has saved. Rule 144 question Q-ST-35; case not held.',
 10006551: 'Follows PRD S5-E3. Plan revision 9: the Ship To field is locked while a Create Invoice run holds the page. Q-ST-35; not held.',
 10006552: 'Follows PRD S5-E4. Plan revision 9: the field stays locked until the first pick has saved. Q-ST-35; not held.',
 10006557: 'Follows PRD S5-E5. Plan revision 9: the Edit Address window stays up until the edit has saved. Q-ST-35; not held.',
 10005594: 'Stays not runnable: PRD S3-E1 data cannot exist (plan D23; S6-N2 keeps such main addresses out of the suggestions). SV-13856 verified it on the QA environment only.',
 10005595: 'Not runnable today. Listed in STAGING-NEEDS for a look on staging: whether a customer main address with no Country can still be saved there before Ship To arrives.',
}
GATE_HOLD = {10005551, 10005564, 10005635, 10005658, 10005676, 10005771, 10005779}
out = []
for c in sorted(live, key=lambda x: x['id']):
    i = c['id']; refs = c['refs'] or ''
    codes = sorted(set(re.findall(r'S\d+-[A-Z]+\d+[a-z]?', refs)))
    v = {'id': i, 'link': L(i), 'title': c['title'], 'folder': c['_path'].split('/')[-1].strip(), 'refs': refs,
         'version': c['version_no'], 'last_edit': c['updated_at'], 'editor_user': c['updated_by']}
    if str(i) in D:
        d = D[str(i)]; v.update(verdict='CHANGE', new_title=d['title'], why=d['why'], driving_line=d['driving_line'], move_to=d.get('move_to'))
    elif i in HOLD_Q:
        v.update(verdict='CHANGE (held on a question)', why='Step "Open the Edit Work Order window from the work order\'s menu" has no real path: the developer\'s verify task SV-13855 (21 Dec) says "no screen opens the Edit Work Order window", and the work order menu in the ShopView code has no such item. PRD v33 S1-R11 still names Edit Work Order. Not drafted until the PO says where it opens (or removes it).', question=HOLD_Q[i])
    else:
        why = []
        if i in GATE_HOLD: why.append('Readiness gate lists it (HOLD line in the "Not runnable by a manual tester" folder, made 7 Dec). Accepted as before: the part a tester cannot do is named in its AUTOMATION line (Rule 114).')
        if i in WATCH: why.append(WATCH[i])
        hit = [k for k in codes if k in codes_changed_since_v26['changed'] + codes_changed_since_v26['new']]
        if hit: why.append(f'Codes changed since v26 ({", ".join(hit)}) were judged on 17-18 Dec (currency-2026-12-17, currency-2026-12-18, currency-v30-2026-12-18); unchanged in v33 except S9-N2, which this case does not test beyond Exempt.' if 'S9-N2' in hit else f'Codes changed since v26 ({", ".join(hit)}) were judged on 17-18 Dec (currency-2026-12-17, currency-2026-12-18, currency-v30-2026-12-18); none changed again in v33.')
        if not why: why.append('Requirement text it tests is unchanged since the 15 Dec full check (v26 = v33 for its codes); design files unchanged (hash-identical); its tickets add nothing beyond the PRD.')
        v.update(verdict='CONFIRMED' + (' (watch)' if i in WATCH else ''), why=' '.join(why))
    out.append(v)
for k, d in D.items():
    if d['kind'] == 'NEW':
        out.append({'id': None, 'key': k, 'verdict': 'NEW', 'title': d['title'], 'folder': d['section'], 'refs': d['refs'], 'why': d['why'], 'driving_line': d['driving_line']})
cnt = {}
for v in out: cnt[v['verdict']] = cnt.get(v['verdict'], 0) + 1
json.dump({'suite': 'Ship To (FM), TMS folder 10000170, run 70', 'checked': '2026-12-22', 'prd': 'Confluence 1044676610 v33 (2026-12-21T13:02:02Z, Chris Ward)',
           'counts': cnt, 'live_cases': len(live), 'verdicts': out}, open(os.path.join(HERE, 'VERDICTS-2026-12-22.json'), 'w'), indent=1, ensure_ascii=False)
print(cnt)

# ---- staging needs (Rules 141, 149, 151) ------------------------------------------------------------------------------
COMMON = {'environment': 'staging (feature not there yet on 22 Dec: release 26.52.0 has no Ship To; PR #5170 open, Code Review)',
          'user': 'one staging test user with the permissions named in the case; the same user later runs the "after" side',
          'location': 'one named staging location (same for before and after); write the location, user, app time-zone setting and computer time zone on each picture',
          'deadline': 'before the Ship To PR reaches staging'}
S = [
 dict(case=10005785, records=['customer "ST-REL-1 Shop" (full Canadian address)', 'work order for it, one line at $100.00, invoiced'],
      pictures=['st-rel-1-before-modern.png: that invoice\'s PDF with the organization document design setting on modern', 'st-rel-1-before-legacy.png: the same PDF with the setting on legacy (set it back to modern after)'],
      screen='work order > invoice PDF', note='Compared later with a new identical work order made after Ship To reaches staging.'),
 dict(case=10005786, records=['customer "ST-REL-2 Shop", Taxes "Default Tax Settings"', 'Estimate work order ST-REL-2 with one part sold at $100.00, no labor, fees or shop supplies (left open)'],
      pictures=['st-rel-2-before-finance.png: work order ST-REL-2\'s Finance tab showing tax name, tax amount and total'],
      screen='work order > Finance tab', note='The same work order is opened again after deployment.'),
 dict(case=10005787, records=['work order ST-REL-3 (any customer made for it, e.g. "ST-REL-3 Shop"), left open'],
      pictures=['st-rel-3-before-card.png: ST-REL-3 with the Customer card expanded'], screen='work order > Customer card'),
 dict(case=10005788, records=['customer "ST-REL-4 Shop"'], pictures=[], screen='customer page', note='Record only; no picture needed.'),
 dict(case=10005789, records=['customer "ST-REL-5 Shop" with two invoiced work orders'],
      pictures=['st-rel-5-before-sales-tax.png: Reports > Sales Tax for a fixed date range written on the picture (ending the day it is taken), searched for "ST-REL-5"', 'also save the export file of the same filtered report (column order before release; supports 10005758)'],
      screen='Reports > Sales Tax'),
 dict(case=10005790, records=['invoice ST-REL-6 (a work order for "ST-REL-6 Shop", invoiced)'],
      pictures=['st-rel-6-before-pdf.png: invoice ST-REL-6\'s PDF (and the PDF file itself)'], screen='invoice PDF'),
 dict(case=10005797, records=['customer "ST-REL-13 Shop" with asset "ST-REL-13 Unit"'],
      pictures=['st-rel-13-before-close.png: Edit Asset after typing "ST-REL-13 change" in Notes and clicking the close X (what appears: a confirmation or the window closing); a short screen recording if possible'],
      screen='asset page > Edit Asset'),
 dict(case=10005776, records=['customer "ST-S14-4 Shop"', 'work order for it, one line at $100.00, invoiced and sent to AccountingHub'],
      pictures=['st-s14-4-before-ah.png: that invoice opened in AccountingHub'], screen='AccountingHub invoice',
      note='Staging sends invoices to AccountingHub (SV-12289 comment, 16 Dec: "qb1 and staging are organizations with AccountingHub live").'),
 dict(case=10005772, records=['invoice ST-S13-12 made and sent to QuickBooks from a staging location connected to a QuickBooks company'],
      pictures=['st-s13-12-before-qb.png: invoice ST-S13-12 in QuickBooks'], screen='QuickBooks company > invoice',
      note='Check first that a staging location is connected to a QuickBooks company the tester can open. If none is, this is the one item that needs the QA lead.'),
 dict(case=10005595, records=['(look only) whether New Customer on staging still lets a customer be saved with no Country and a Canadian postal code'],
      pictures=[], screen='New Customer', note='If it can, make "ST-S3-E2 Shop" that way now; the case could then move to the staging folder (copying that main address in Add Address after deployment). If not, the case stays not runnable.'),
]
for s in S:
    s['link'] = L(s['case']); s.update({k: v for k, v in COMMON.items() if k not in s})
json.dump({'suite': 'Ship To (FM)', 'made': '2026-12-22', 'folder': '"To be Run On Staging" does not exist under Ship To (TMS 10000170) yet; create it when the QA lead approves the write (Rule 151)',
           'existing_before_pictures': 'none: no live case carries a staging "before" picture (only design before/after pictures from the design canvas)',
           'why': 'Rule 149: before-and-after pictures on staging, both sides, never production after the release. Rule 151: records made before the release are set up on staging and the case moves to "To be Run On Staging". Rule 141: same user, location, app and computer time zones, both sides screenshotted.',
           'not_needed': {'10006542': 'Print Work Order header: the result is absolute (labels on one line), not a comparison', '10005758': 'export column order is stated absolutely; the before export from 10005789 is kept as backing',
                          '10005870': 'compares with design pictures, not live screens', '10005791-10005796': 'country picker: absolute expected result', '10005540-10005547': 'closing behaviour: absolute expected result'},
           'cases': S}, open(os.path.join(HERE, 'STAGING-NEEDS-2026-12-22.json'), 'w'), indent=1, ensure_ascii=False)
print('staging needs', len(S))

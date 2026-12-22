#!/usr/bin/env python3
"""PO and Receiving, 22 Dec 2026: put the staging seed (staging-seed-2026-12-22/SEED-MANIFEST.*) into the "To be Run On Staging" cases
and apply the QA lead's four choices of 22 Dec 2026 (verbatim):
  PR-S14-48  "Add Work orders → View (Recommended)"
  PR-S15-S18 "Keep it as it is (Recommended)"           -> no change (the manifest gives no sentences; one PO only)
  PR-S15-S20 "Ask Ammar (Recommended)"                   -> held on PO question 118, sign-in fixed for the Parts tab
  PR-S15-S21 / PR-S15-S22 "Just before deployment (Recommended)"
Ready cases get the manifest's Rule 151 sentences: PR-S15-S11, PR-S15-S12, PR-S15-S13, PR-S5-42, PR-S15-S19, PR-S19-12.
PR-INV-097 (added 22 Dec 2026, its staging before pictures now exist): rewritten as a before/after staging case, kept general (QA lead). Edits the DRAFTS-W* sources; then run drafts/merge_drafts.py. Each case is rewritten top to bottom
(Rule 134): the per-part record is CHANGE-LIST-STAGING-CASES-2026-12-22.md. Idempotent (sets whole fields)."""
import os, json, glob
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(H + '/../..')
LOC = 'Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).'
STG = 'Use the staging environment. Do the steps after the feature is deployed to staging; the deployment day plays the release day.'
ORDER_OFF = ("Make sure 'Require Ordering Parts' (Settings → Work Orders) was turned off just before the feature was deployed to staging and "
             "has stayed off since. It stays off until at least 11 days after the deployment day. It is one setting for the whole staging "
             "company, not per location, so it is off for every staging user during that time.")


def signin(user, role, rights, note=''):
    return 'Sign in as the user "%s" (role "%s") whose role has %s%s.' % (user, role, rights, note)


def blk(*rs): return [list(r) if isinstance(r, (list, tuple)) else [r] for r in rs]


EDIT = {}

# ---- PR-S14-48: the user of the before pictures, with Work orders → View
EDIT['PR-S14-48'] = dict(preconditions=[
    signin('PR-S14-48b Tester', 'PR-S14-48b Role',
           "'Part Library and Inventory → View', 'Part Library and Inventory → Create & Edit' and 'Work orders → View'"),
    'Use the staging site for both sides, at the same location (Staging Heavy Duty - 9919) and signed in as the same user ("PR-S14-48b '
    'Tester") as when the "before" screenshots were taken (22 Dec 2026), with the same app time-zone setting (the location\'s time zone, '
    'America/Edmonton, Mountain Time) and the same browser and computer time zone (America/Edmonton).',
    'Have the "before" screenshots attached to this test: they were taken on staging before this feature was deployed there, with the same '
    'records and values named below.',
    'Keep both screenshots (the attached "before" one and one you take of the same screen now) with the test result.',
    'The inventory part "PR-S14-48-AB12", description "PR-S14-48 Seal", was made on staging at Staging Heavy Duty - 9919 on 22 Dec 2026, '
    'before the deployment.',
    'Start on the Parts page (top menu "Parts").'],
    # PRD S14-N3 keeps "today's message, for example ..."; the before picture shows today's message goes on after "at this location."
    step_edits={5: (None, ['A red message saying the part number already exists at this location shows, and the part is not saved.'])})

# ---- PR-S15-S11 / S12 / S13: release-day PO delete
for k, user_rights, note, rec, po in (
    ('PR-S15-S11', "'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → "
                   "Delete', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'", '',
     'On staging, before the feature was deployed there, work order S2-48307 was made for customer "PR-S15-S11 Customer" with one approved '
     'line holding vendor part "PR-S15-S11-A", quantity 2, cost $10.00, ordered from "PR-S15-S11 Vendor" on PO S2-48307, nothing received.',
     'S2-48307'),
    ('PR-S15-S12', "'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → "
                   "Delete', 'Part sales → Create & Edit' and 'See Financial Data'", '; the app also gives it \'Part sales → View\', which it adds with \'Part sales → Create & Edit\'',
     'On staging, before the feature was deployed there, part sale P2-3106 was made for customer "PR-S15-S12 Customer", authorized, with '
     'vendor part "PR-S15-S12-A", quantity 2, cost $10.00, ordered from "PR-S15-S12 Vendor" on PO P2-3106, nothing received.', 'P2-3106'),
    ('PR-S15-S13', "'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → "
                   "Delete' and 'See Financial Data'", '',
     'On staging, before the feature was deployed there, inventory PO I2-1684 was made for "PR-S15-S13 Vendor" with one line '
     '"PR-S15-S13-A", quantity 2, cost $10.00, ordered, nothing received. No inventory part "PR-S15-S13-A" exists at the location, so it '
     'has no Min quantity.', 'I2-1684')):
    EDIT[k] = dict(preconditions=[STG, signin(k + ' Tester', k + ' Role', user_rights, note), LOC,
                                  "Make sure Settings → Work Orders → 'Require Ordering Parts' is on.",
                                  'Have a vendor created for this test, "%s Vendor".' % k, rec],
                   step_edits={1: (None, ['The Purchase Orders list opens and lists PO %s.' % po]), 2: ('Open PO %s.' % po, None)})

# ---- PR-S5-42
EDIT['PR-S5-42'] = dict(preconditions=[
    signin('PR-S5-42 Tester', 'PR-S5-42 Role', "'Vendor and order management → View', 'Vendor and order management → Delete', 'Work orders → "
           "View', 'Work orders → Order parts' and 'See Financial Data'",
           "; the app also gives it 'Vendor and order management → Create & Edit', which it adds with 'Delete'"),
    LOC, "Make sure Settings → Work Orders → 'Require Ordering Parts' is on.",
    'Have a vendor created for this test, "PR-S5-42 Vendor".',
    'On staging, before the feature was deployed there, work order S2-48295 was made for customer "PR-S5-42 Customer" with one approved line '
    'whose PO S2-48295 holds "PR-S5-42 Radiator" (received on vendor invoice "PR-S5-42-1") and "PR-S5-42 Hose" (ordered, not received) from '
    '"PR-S5-42 Vendor"; the PO is still open.',
    'Start on staging, after the feature is deployed, on the detail page of PO S2-48295.'],
    step_edits={7: ('Open work order S2-48295.', None)})

# ---- PR-S15-S19
EDIT['PR-S15-S19'] = dict(preconditions=[
    STG + ' Do the steps at least 11 days after the deployment day.',
    signin('PR-S15-S19 Tester', 'PR-S15-S19 Role', "'Vendor and order management → View', 'Part Library and Inventory → View' and 'See Financial Data'"),
    LOC, 'Have a vendor created for this test, "PR-S15-S19 Vendor".',
    'On staging, before the feature was deployed there (22 Dec 2026), inventory PO I2-1719 was made for "PR-S15-S19 Vendor" with one line '
    '"PR-S15-S19-A", quantity 3, cost $10.00; 1 was received on vendor invoice "PR-S15-S19-INV" with "Receive As Order Fulfilled", so the PO '
    'closed with 2 never received. The PO number is I2-1719.'],
    step_edits={5: ('Search for "I2-1719".', None), 6: ('Type "I2-1719" in the global search box at the top of the page.', None)})

# ---- PR-S15-S21 / S22: ordering turned off just before the deployment
for k, wo, extra in (('PR-S15-S21', 'S2-48460', []), ('PR-S15-S22', 'S2-48461', ["Do the steps 11 days after the deployment day, in the location's time zone (America/Edmonton)."])):
    EDIT[k] = dict(preconditions=[STG] + extra + [
        signin(k + ' Tester', k + ' Role', "'Vendor and order management → View', 'Work orders → View' and 'See Financial Data'"),
        LOC, ORDER_OFF, 'Have a vendor created for this test, "%s Vendor".' % k,
        'On staging, before the feature was deployed there, with \'Require Ordering Parts\' on, work order %s was made for customer "%s Customer" '
        'with one approved line holding vendor part "%s-A" (quantity 1, cost $25.00, vendor "%s Vendor"), not ordered (status "Auth To Order"); '
        'then \'Require Ordering Parts\' was turned off just before the deployment.' % (wo, k, k, k)])

# ---- PR-S15-S20: held on question 118, Parts tab reachable
EDIT['PR-S15-S20'] = dict(preconditions=[
    STG,
    "Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View', 'Work orders → Order parts' and 'See "
    "Financial Data' (the work order's Parts tab needs 'Work orders → Order parts' and 'See Financial Data').",
    LOC, "Make sure Settings → Work Orders → 'Require Ordering Parts' is on.",
    'Have a vendor created for this test, "PR-S15-S20 Vendor".',
    'Before the feature is deployed to staging, have a work order created for this test for customer "PR-S15-S20 Customer" with one approved '
    'line holding "PR-S15-S20-A" (quantity 3, cost $10.00) ordered from "PR-S15-S20 Vendor", 1 received with "Receive as order fulfilled" so '
    'its PO closed, and the work order\'s Parts tab showing the part as "Awaiting" (screenshot attached to this case).'],
    held=True, hold_reason='Waiting on the PO, question 118: today only an inventory PO can be closed as "Receive As Order Fulfilled"; can a '
                           'work-order PO be closed as fulfilled after the release, and does its Awaiting job part then show on the Receive tab?',
    automation='AUTOMATION: HOLD - waiting on the PO (question 118)')

# ---- PR-S19-12: where the Open API key comes from
EDIT['PR-S19-12'] = dict(preconditions=[
    'Have your own Open API key for the test company: open "Settings" from the profile menu, click "Open API" in the left navigation and, on '
    'the "API Keys" tab, click "Create API Key" (Open API is on for the staging organisation).',
    'Have vendor invoice "PRS19-12-INV" from "PR-S19-12 Vendor" (no tax rate) with 1 "PR-S19-12 Filter" at $100.00, freight $15.00 and a '
    'vendor charge "Fuel surcharge" of $5.00 (amount owed $120.00).'])

# ---- PR-INV-097: QuickBooks US bill with no tax, now a before/after staging case (QA lead, 22 Dec 2026: keep it GENERAL; the staging
# location and QuickBooks company names stay in the setup notes only: staging-seed-2026-12-22/SEED-MANIFEST.json, quickbooks_snapshot)
EDIT['PR-INV-097'] = dict(
    title='A US QuickBooks company still gets its bill with no tax, as before',
    folder_path='PO and Receiving > To be Run On Staging',
    preconditions=[
        STG,
        signin('PR-INV-97 Tester', 'PR-INV-97 Role',
               "'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'"),
        'Work at the US location "PR-INV-97 Tester" works at. It is a US location connected to QuickBooks (Settings → QuickBooks shows it '
        'connected).',
        'Make sure every row in the Accounts section of Settings → QuickBooks is mapped for that location (they were mapped for this test on '
        '22 Dec 2026 and left mapped).',
        'Use the staging site for both sides, at the same location (the US location above) and signed in as the same user ("PR-INV-97 Tester") as when the '
        '"before" pictures were taken (22 Dec 2026), with the same app time-zone setting (the location\'s time zone, America/Detroit, '
        'Eastern Time) and the same browser and computer time zone (America/Detroit).',
        'Have the "before" pictures attached to this test: they were taken on staging before this feature was deployed there. They show '
        'vendor invoice "PRINV97-1" (3 "PR-INV-97 Brake Pad" at $40.00, Tax $6.00, Total $126.00) and its bill in QuickBooks ($120.00, no tax).',
        'Keep both screenshots of each screen (the attached "before" one and one you take of the same screen now) with the test result.',
        'The vendor "PR-INV-97 Vendor" (tax Exempt) and the inventory part "PR-INV-97 Brake Pad" (part number PRINV97-BRK, cost $40.00) '
        'were made on staging at that location on 22 Dec 2026, before the deployment. "PR-INV-97 Vendor" also exists in the QuickBooks '
        'company your US location is connected to.',
        'After the deployment, have an inventory PO made for this test for "PR-INV-97 Vendor" with 3 "PR-INV-97 Brake Pad" at $40.00 each '
        '(Total Cost $120.00), ordered, nothing received.',
        'If vendor invoice "PRINV97-2" already exists (from an earlier run), use the next free number (PRINV97-3, PRINV97-4 …) wherever this '
        'test says PRINV97-2.',
        'Have the QuickBooks company your US location is connected to open in a second browser tab, signed in with a QuickBooks user who '
        'can see its bills.',
        'Start on the Parts page (top menu "Parts").'],
    steps=[
        'Click "Purchase Orders" under "Supply Chain" in the left navigation.',
        'Click "Receive" on the row of the PO for "PR-INV-97 Vendor" with Total Cost $120.00.',
        'Type "PRINV97-2" in "Vendor Invoice #".',
        'Type 3 in "Qty received".',
        'Click the "Tax" box under "Subtotal".',
        'Type 6.00 in "Tax".',
        'Click "Receive Parts (1)".',
        'Click "Vendor Invoices" under "Supply Chain" in the left navigation.',
        'Open vendor invoice "PRINV97-2".',
        'In the QuickBooks tab, open "Expenses & Bills" → "Vendors".',
        'Click "PR-INV-97 Vendor".',
        'Click the bill "PRINV97-2" in its Transaction List.',
        'Put the attached "before" pictures side by side with the screens you took.'],
    expected=[
        {'step': 1, 'results': ['The Purchase Orders list opens and shows the PO for "PR-INV-97 Vendor", status "Ordered", Total Cost $120.00, '
                                'with a "Receive" button on its row.']},
        {'step': 2, 'results': ['The receive screen opens for "PR-INV-97 Vendor" with "PR-INV-97 Brake Pad" (PRINV97-BRK), Cost $40.00, Qty '
                                'ordered 3.00.']},
        {'step': 3, 'results': ['"Vendor Invoice #" shows "PRINV97-2".']},
        {'step': 4, 'results': ['The line total and "Subtotal" read $120.00 (3 × $40.00).']},
        {'step': 5, 'results': ['The cursor is in the "Tax" box.']},
        {'step': 6, 'results': ['"Total" reads $126.00 ($120.00 + $6.00 tax).']},
        {'step': 7, 'results': ['A green message says the parts were received.', 'No error message shows.']},
        {'step': 8, 'results': ['The Vendor Invoices list shows "PRINV97-2" for "PR-INV-97 Vendor".']},
        {'step': 9, 'results': ['The vendor invoice shows "PR-INV-97 Brake Pad", Quantity Delivered 3.00, Items cost $120.00, Tax $6.00 and '
                                'Total $126.00.']},
        {'step': 10, 'results': ['The QuickBooks vendor list shows "PR-INV-97 Vendor".']},
        {'step': 11, 'results': ['The vendor page\'s Transaction List shows one Bill "PRINV97-2" for $120.00, besides the Bill "PRINV97-1" '
                                 'for $120.00 from the "before" side.']},
        {'step': 12, 'results': ['Bill "PRINV97-2" opens with one line, "PRINV97-BRK-PR-INV-97 Brake Pad", amount $120.00, and its TAX box '
                                 'not ticked.',
                                 'The bill\'s Total and Balance due read $120.00, not $126.00.',
                                 'No $6.00 tax amount or tax line from ShopView shows on the bill.']},
        {'step': 13, 'results': ['Each ShopView screen matches its "before" picture: the receipt has Tax $6.00 and Total $126.00.',
                                 'The new bill matches the "before" bill "PRINV97-1": one $120.00 line, TAX box not ticked, Total $120.00, '
                                 'no tax from ShopView.']}],
    refs='SV-13730 (S17-R2) PRD Validation Q9',
    basis=['S17-R2',
           'PRD Validation page (PRD Review session), question 9, Ammar Mughamis, 21 Dec 2026: "For US QuickBooks companies we keep '
           'today\'s behaviour: no tax is sent, since US bills have no tax."',
           'staging before pictures 22 Dec 2026 (staging-seed-2026-12-22/PR-INV-097 pictures 04-09, 11-13 as PR-INV-97 Tester, QuickBooks 15-16)'])


def apply(c):
    k = c['key']; e = EDIT[k]; before = json.loads(json.dumps(c))
    for f in ('title', 'folder_path', 'preconditions', 'steps', 'expected', 'refs', 'basis'):
        if f in e: c[f] = e[f]
    for n, (st, rs) in e.get('step_edits', {}).items():
        if st is not None: c['steps'][n - 1] = st
        if rs is not None: c['expected'][n - 1]['results'] = rs
    if 'held' in e: c['held'] = e['held']; c['hold_reason'] = e['hold_reason']
    if 'automation' in e: c['automation'] = e['automation']
    return {f: ('CHANGED' if before.get(f) != c.get(f) else 'CONFIRMED') for f in
            ('title', 'preconditions', 'steps', 'expected', 'automation', 'held', 'hold_reason', 'refs', 'pictures', 'folder_path')}


rec = {}
for f in sorted(glob.glob(P + '/drafts/DRAFTS-W*-2026-12-21.json')):
    raw = open(f).read(); d = json.loads(raw); cs = d if isinstance(d, list) else d.get('drafts', d.get('cases')); n = 0
    for c in cs:
        if c['key'] in EDIT: rec[c['key']] = apply(c); n += 1
    if n: open(f, 'w').write(json.dumps(d, indent=1, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''))
assert set(rec) == set(EDIT), set(EDIT) - set(rec)
RF = H + '/per-part-record-2026-12-22.json'; old = json.load(open(RF)) if os.path.exists(RF) else {}
# a re-run finds the earlier cases already edited (all CONFIRMED); keep their first-pass record, take every new CHANGED record
for k, v in rec.items():
    if k not in old or 'CHANGED' in v.values(): old[k] = v
json.dump(old, open(RF, 'w'), indent=1)
for k, v in rec.items(): print(k, {f: s for f, s in v.items() if s == 'CHANGED'})

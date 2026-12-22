"""PO and Receiving, 22 Dec 2026 — part B: decisions the QA lead approved ("Yes, record Rule 156 and go ahead with all"), plus the
coordinator's two staging cases (PR-INV-093, PR-INV-041-3). Drafts and local files only; nothing is written to TMS or the question page.
Run once from the drafts as committed after the coverage-gap pass; every replacement is asserted. Then run drafts/merge_drafts.py.

Labels and gates from ShopView develop 9bacf397 (labels only, never expected results): Parts left navigation "Supply Chain" group holds
Returns, Purchase Orders, Vendor Invoices, Vendors (PartsLeftMenuNav.vue:98-160); Order parts needs Work orders View (WoSettingsRow.vue:149) and
forces See Financial Data on (PermissionEditor.vue:590-609, SV-8176); Part sales and Invoicing & payments need See Financial Data
(cascade.ts:255-285); role editor label 'Invoicing & payments' (PermissionGrid.vue:214); View History Logs hidden in the role editor
(CrossTogglesSection.vue:52-75); Tasks needs Part Library and Inventory View or Vendor and order management View (PRD S16-R11)."""
import json, os, re, sys, copy
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(H + '/../coverage-gap-fixes'))
from draftlib import Drafts, check, SUITE
from qlib import add_question

D = Drafts(); LOG = {}
SFD = 'See Financial Data'; WOV = 'Work orders → View'; VOMV = 'Vendor and order management → View'
INVV = 'Invoicing & payments → View'; INVCE = 'Invoicing & payments → Create & Edit'

# ------------------------------------------------------------------ helpers (same parsing as case-fixes/edit_drafts_145.py)
BOUNDS = [' at this location', ' at the location', ', but not ', ' but not ', ', and does not have ', ' and does not have ', ', and no ', ' and no ', ', with access', ', and the right', '. ']
def split_signin(si):
    i = si.index('whose role has ') + len('whose role has '); rest = si[i:]
    end = len(rest) - 1 if rest.endswith('.') else len(rest)
    for b in BOUNDS:
        j = rest.find(b)
        if 0 <= j < end: end = j
    seg = rest[:end]
    assert re.fullmatch(r"'[^']+'((, | and )'[^']+')*", seg), ('unparsed', si)
    return si[:i], re.findall(r"'([^']+)'", seg), rest[end:]
def join_perms(ps):
    q = ["'%s'" % p for p in ps]; return q[0] if len(q) == 1 else ', '.join(q[:-1]) + ' and ' + q[-1]
def signin_idx(c):
    ix = [i for i, p in enumerate(c['preconditions']) if 'ign in' in p and 'whose role has' in p]
    assert len(ix) == 1, (c['key'], ix); return ix[0]
def granted(c):
    pre, ps, tail = split_signin(c['preconditions'][signin_idx(c)])
    m = re.search(r'[Tt]he role also has ((?:\'[^\']+\'(?:, | and )?)+)', tail)
    return ps + (re.findall(r"'([^']+)'", m.group(1)) if m else [])
def add_perm(c, perm, why, idx=None, before=None):
    i = signin_idx(c) if idx is None else idx
    pre, ps, tail = split_signin(c['preconditions'][i])
    if perm in ps: return False
    assert perm not in tail, (c['key'], perm, 'excluded')
    ce = perm.replace('→ View', '→ Create & Edit'); area = perm.split(' → ')[0] + ' → '
    same = [k for k, x in enumerate(ps) if x.startswith(area)]
    if perm.endswith('→ View') and ce in ps: ps.insert(ps.index(ce), perm)
    elif perm.endswith('→ View') and same: ps.insert(same[0], perm)
    elif SFD in ps: ps.insert(ps.index(SFD), perm)
    else: ps.append(perm)
    if len(ps) > 2 and re.match(r' and (does not have|no) ', tail): tail = ',' + tail
    c['preconditions'][i] = pre + join_perms(ps) + tail
    L(c, "Sign-in line: added '%s' (%s)." % (perm, why)); return True
def L(c, msg): LOG.setdefault(c['key'], {'changes': []})['changes'].append(msg)
def renum(c): assert [b['step'] for b in c['expected']] == list(range(1, len(c['steps']) + 1)), c['key']
def insert_step(c, after, text, results):
    c['steps'].insert(after, text)
    for b in c['expected']:
        if b['step'] > after: b['step'] += 1
    c['expected'].append({'step': after + 1, 'results': list(results)}); c['expected'].sort(key=lambda b: b['step']); renum(c)
def res(c, n): return [b for b in c['expected'] if b['step'] == n][0]['results']
def hold(c, q, why):
    c['held'] = True; c['hold_reason'] = 'Waiting on the PO, question %d: %s' % (q, why)
    c['automation'] = 'AUTOMATION: HOLD - waiting on the PO (question %d)' % q
    L(c, 'Held on question %d (%s).' % (q, why))
def done(c):
    D.mark_update(c); renum(c); check(c)

NAV = 'Click "%s" under "Supply Chain" in the Parts left navigation (top menu "Parts").'
PATHS = {
 'Open "Parts" → "Vendors" → "Purchase Orders".': NAV % 'Purchase Orders',
 'Open "Parts" → "Vendors" → "Vendor Invoices".': NAV % 'Vendor Invoices',
 'Open "Parts" → "Vendors" → "Returns".': NAV % 'Returns',
 'Open "Parts" and then "Purchase Orders".': NAV % 'Purchase Orders',
 'Open "Parts" and then "Vendor Invoices".': NAV % 'Vendor Invoices',
 'Open "Purchase Orders".': NAV % 'Purchase Orders',
}
def fix_paths(c):
    n = 0
    for i, s in enumerate(c['steps']):
        if s in PATHS:
            c['steps'][i] = PATHS[s]; n += 1
            L(c, 'Step %d: "%s" -> "%s" (the Parts left navigation has no "Vendors" group above these pages; they sit under "Supply Chain", '
                 'PartsLeftMenuNav.vue:98-160; one click, Rule 135).' % (i + 1, s, PATHS[s]))
    return n

# ================================================================== B1: no-See-Financial-Data rules vs the role editor (question 116)
B1 = ['PR-INV-051', 'PR-S6-53', 'PR-S6-78', 'PR-S16-17', 'PR-S16-18', 'PR-S16-34', 'PR-INV-051-2', 'PR-S9-58']
add_question(116, 'Preserve page permissions and financial visibility',
  'Staff without See Financial Data: how can they order, receive or invoice when the role editor turns it on?',
  'The PRD has rules for staff who receive, order or invoice without See Financial Data. Today the role editor turns See Financial Data on whenever "Order parts" is ticked, and "Invoicing & payments" can\'t be on without it. Which is intended?',
  [{'k': 'a', 't': 'The PRD rules are for staff who receive through Vendor and order management › Create & Edit without "Order parts" (and invoice without See Financial Data is not possible). The role editor stays as today, and the tests use roles without "Order parts" (receiving from Tasks, PO detail or the Purchase Orders list, not from the work order\'s Receive button).', 'rec': True,
    'why': 'It keeps today\'s role editor, which already protects money with "Order parts", and every no-See-Financial-Data rule in S16-R5, S6-R20 and S9-R1 can still be tested on Tasks, PO detail and Receive Parts. Only the work order\'s own Receive button and invoicing need See Financial Data, as today.'},
   {'k': 'b', 't': 'The role editor changes so "Order parts" (and invoicing) can be on without See Financial Data, and the PRD lists this in "Changes from today".', 'rec': False},
   {'k': 'c', 't': 'Something else: please say in the note.', 'rec': False}],
  'The PRD says: S16-R5: "Staff with receiving permission can record quantities. Only staff with See Financial Data can see costs, selling prices, margins, taxes and totals. This includes any part cost displayed in Tasks or Receive…". S9-R1: "Staff without See Financial Data receive at the PO\'s cost, as today, so their receipt doesn\'t change an existing price." S6-R20: "Staff with receiving access but without the S6-R19 permissions can save the quantities received." S9-N2: "Invoicing a customer while a part cost is pending shows no supplier cost to staff without See Financial Data…". In today\'s ShopView (the role editor in the code we read, 22 Dec 2026): ticking "Work orders › Order parts" turns "See Financial Data" on and it can\'t be turned off while "Order parts" is ticked (a known ShopView rule, SV-8176), and "Part sales" and "Invoicing & payments" rights are cleared when "See Financial Data" is off. So a role with "Order parts" or "Invoicing & payments" and no "See Financial Data" can\'t be saved. The work order\'s Parts tab and its Receive button need "Order parts". Why it matters: 8 tests check what such staff see and save (receiving from the work order, Tasks money hidden, Receive Later, Quick Receive pricing, invoicing with a pending cost). A tester can\'t make the role they need, so these tests are on hold until you decide.',
  'PRD v146 S16-R5, S16-R6, S9-R1, S6-R20, S9-N2, S16-R14; ShopView role editor (code read 22 Dec 2026)', B1,
  'Added 22 Dec 2026 (approved decision B1, QA lead "Yes, record Rule 156 and go ahead with all").')
WHY116 = 'a role with "Order parts" or invoicing rights but no See Financial Data cannot be saved in today\'s role editor'
for k in B1:
    c = D.get(k); hold(c, 116, WHY116)
    if k != 'PR-INV-051-2':
        g = granted(c)
        if 'Work orders → Order parts' in g and not any(p in g for p in ('Work orders → Create & Edit', 'Work orders → Delete', WOV)) and not any(p.startswith('Work order lines') for p in g):
            add_perm(c, WOV, "'Work orders → Order parts' cannot be ticked while 'Work orders → View' is off (WoSettingsRow.vue:149)")
    done(c)
c = D.get('PR-S6-53'); fix_paths(c); done(c)
c = D.get('PR-S6-78')
n = c['steps'].index('Type "PR-S6-78 Pad" in "Part Number" and choose it from the suggestions.')
c['steps'][n] = 'Type "PR-S6-78 Pad" in "Part Number".'
r = res(c, n + 1); old = list(r)
c['expected'][n]['results'] = ['The suggestions list "PR-S6-78 Pad".']
insert_step(c, n + 1, 'Choose "PR-S6-78 Pad" from the suggestions.', old)
L(c, 'Step %d split in two (Rule 135): type, then choose from the suggestions; the old result moves to the new step %d.' % (n + 1, n + 2))
fix_paths(c); done(c)

# ================================================================== B2: PR-S3-15
c = D.get('PR-S3-15')
old = "Sign in as a user whose role has 'Part Library and Inventory → View', 'Vendor and order management → View' and 'Work orders → Order parts'."
assert c['preconditions'][0] == old
c['preconditions'][0] = "Sign in as a user whose role has 'Part Library and Inventory → View' and 'Vendor and order management → View'."
L(c, "Sign-in line: 'Work orders → Order parts' removed (no step uses it, and with it the role editor turns See Financial Data on, so the role "
     "the case needs could not be saved; approved decision B2).")
fix_paths(c); done(c)

# ================================================================== B3: View History Logs
VHL_PRE = ("Use a role that already has 'View History Logs', for example the built-in Admin role: the role editor no longer shows that switch, "
           "so a role made today cannot be given it.")
for k in ('PR-S15-26', 'PR-INV-003'):
    c = D.get(k); i = signin_idx(c); assert "'View History Logs'" in c['preconditions'][i]
    c['preconditions'].insert(i + 1, VHL_PRE)
    L(c, 'New precondition after the sign-in line: ' + VHL_PRE + ' (approved decision B3; CrossTogglesSection.vue:52-75).')
    fix_paths(c); done(c)

# ================================================================== B4: which-line window on New PO (question 117)
add_question(117, 'Obtain and share the PO reference',
  'On New PO, does "Which line is this part for?" open on "Add" or on "Save & Close"?',
  'On New PO, when the chosen work order has more than one line, does "Which line is this part for?" open when staff click "Add" for the part, or when they click "Save & Close"?',
  [{'k': 'a', 't': 'On "Add": the line is chosen as the part goes into the parts table, so the table shows the line before the PO is saved.', 'rec': True,
    'why': 'Staff then see the line on each part before saving, can change it, and Save & Close doesn\'t open one window per part. Tasks Add Part (S1-R48) also asks when the part is added.'},
   {'k': 'b', 't': 'On "Save & Close", once for each part whose work order has more than one line.', 'rec': False}],
  'The PRD says: S3-R27: "When a chosen work order has more than one line, saving the part opens “Which line is this part for?” (S1-R48), and the part goes on the line staff choose. A work order with one line uses that line." On New PO a part goes into the parts table with "Add", and the PO is saved with "Save & Close", so "saving the part" could mean either click. The design opens the window after "Save & Close". Why it matters: two tests click "Add" and then "Save & Close" and expect the window at one of those clicks (and Cancel in it to keep the New PO window open). They are on hold until you answer. The test for a work order with one line is not held: no window opens on either click.',
  'PRD v146 S3-R27, S1-R48, S3-R13; design master (New PO)', ['PR-S3-07', 'PR-S3-08'],
  'Added 22 Dec 2026 (approved decision B4, QA lead "Yes, record Rule 156 and go ahead with all").')
for k in ('PR-S3-07', 'PR-S3-08'):
    c = D.get(k); hold(c, 117, 'S3-R27 does not say whether the which-line window opens on "Add" or on "Save & Close" in New PO')
    fix_paths(c)
    if k == 'PR-S3-07':
        n = c['steps'].index('Open "Tasks" and the "Receive" tab.')
        c['steps'][n] = 'Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").'
        old = list(res(c, n + 1)); c['expected'][n]['results'] = ['Tasks opens.']
        insert_step(c, n + 1, 'Click the "Receive" tab.', old)
        L(c, 'Step %d "Open "Tasks" and the "Receive" tab." split in two (Rule 135); the old result moves to the new step %d.' % (n + 1, n + 2))
    done(c)
c = D.get('PR-S3-09'); fix_paths(c); done(c)
LOG['PR-S3-09']['changes'].append('Not held on question 117: with one line no window opens on either click (S3-R27 "A work order with one line uses that line").')

# ================================================================== B5: the same faults outside the first set (FIX-LOG-145 §6)
S48 = ('PR-S5-11 PR-S5-12 PR-S5-15 PR-S5-36 PR-S6-53 PR-S6-54 PR-S6-57 PR-S6-70 PR-S6-78 PR-S7-01 PR-S8-03 PR-S8-09 PR-S14-01 PR-S14-04 PR-S14-08 '
       'PR-S14-14 PR-S14-15 PR-S14-19 PR-S14-45 PR-S14-46 PR-S15-02 PR-S15-07 PR-S15-12 PR-S15-19 PR-S15-22 PR-S15-23 PR-S15-27 PR-S15-28 PR-S15-30 '
       'PR-S15-31 PR-S15-36 PR-S15-37 PR-S15-48 PR-S15-51 PR-S15-S03 PR-S15-S04 PR-S15-S05 PR-S15-S10 PR-S15-S11 PR-S15-S15 PR-S16-17 PR-S16-18 '
       'PR-S16-19 PR-S16-34 PR-S17-06 PR-S17-16 PR-S18-02 PR-S18-05').split()
S10 = 'PR-S1-19 PR-S1-65 PR-S3-13 PR-S3-48 PR-S4-03 PR-S6-36 PR-S8-08 PR-S9-58 PR-INV-006-2 PR-INV-014-2'.split()
S9 = 'PR-S14-05 PR-S14-06 PR-S14-07 PR-S14-16 PR-S14-47 PR-INV-041-4 PR-INV-045 PR-INV-060 PR-INV-064-2'.split()
assert len(S48) == 48 and len(S10) == 10 and len(S9) == 9
B5 = set(S48 + S10 + S9)
for c in D.all():
    if any(s in PATHS and s.startswith('Open "Parts" → "Vendors"') for s in c['steps']): B5.add(c['key'])
TASKS_STEP = re.compile(r'\bTasks\b')
for k in sorted(B5):
    c = D.get(k)
    if k in ('PR-S9-58',): continue  # held on 116; adding See Financial Data would remove what it tests
    for i, p in enumerate(c['preconditions']):
        if 'Invoicing and payments' in p:
            c['preconditions'][i] = p.replace('Invoicing and payments', 'Invoicing & payments')
            L(c, "Precondition %d: 'Invoicing and payments' renamed 'Invoicing & payments', the role editor's own label (PermissionGrid.vue:214)." % (i + 1))
    try: i = signin_idx(c)
    except AssertionError: i = None
    if i is not None:
        g = granted(c); tail = split_signin(c['preconditions'][i])[2]
        if 'Work orders → Order parts' in g and not any(p in g for p in ('Work orders → Create & Edit', 'Work orders → Delete', WOV)) and not any(p.startswith('Work order lines') for p in g):
            add_perm(c, WOV, "'Work orders → Order parts' cannot be ticked while 'Work orders → View' is off (WoSettingsRow.vue:149)")
        g = granted(c)
        if k not in B1 and any(p.startswith(('Part sales', 'Invoicing & payments')) for p in g) and SFD not in g and SFD not in tail:
            add_perm(c, SFD, "'Part sales' and 'Invoicing & payments' rights cannot be on without it (cascade.ts:255-285)")
        g = granted(c)
        if TASKS_STEP.search(' '.join(c['steps'])) and not any(p.startswith(('Vendor and order management', 'Part Library and Inventory')) for p in g) \
                and 'Vendor and order management' not in tail:
            add_perm(c, VOMV, 'the steps open Tasks, which needs it or Part Library and Inventory View (PRD S16-R11)')
    fix_paths(c)
    for n, s in enumerate(list(c['steps'])):
        if s in ('Open "Tasks" and the "Auth To Order" tab.', 'Open Tasks and choose the "Drafts" button.'):
            second = 'Click the "Auth To Order" tab.' if 'Auth To Order' in s else 'Click the "Drafts" button.'
            c['steps'][n] = 'Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").'
            old = list(res(c, n + 1)); c['expected'][n]['results'] = ['Tasks opens.']
            insert_step(c, n + 1, second, old)
            L(c, 'Step %d "%s" split in two (Rule 135); the old result moves to the new step %d.' % (n + 1, s, n + 2))
            break
    if k in LOG: done(c)
    else: LOG[k] = {'changes': [], 'unchanged_reason': 'Read by the Rule 134 script checks (roles, labels, paths, bundled steps); nothing to change.'}

# ================================================================== coordinator: PR-INV-093 and PR-INV-041-3
c = D.get('PR-INV-093')
assert c['title'] == 'The message when a waiting part blocks completion reads as before'
c['title'] = 'A part not received stops the work order at Create Invoice, as before'
c['preconditions'] = [
 "Sign in as the user \"PR-INV-93 Tester\" whose role has 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Work orders → Order parts', "
 "'Vendor and order management → View', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data', but not 'Work orders → Receive later'.",
 "Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is on.",
 'Use the staging site for both sides, at the same location and signed in as the same user ("PR-INV-93 Tester") as when the "before" screenshots were taken, with the same app time-zone setting and the same browser and computer time zone.',
 'Have the "before" screenshots attached to this test: they were taken on staging before this feature was deployed there, with the same records and values named below.',
 'Keep both screenshots of each screen (the attached "before" one and one you take of the same screen now) with the test result.',
 'Have a work order created for this test for the customer "PR-INV-93 Customer", with one approved line, its work done, holding the vendor part "PR-INV-93 Pump" (part number PRINV93-PMP, vendor "PR-INV-93 Vendor", quantity 1) ordered on its PO and not received.',
 'The customer\'s contact is set on the work order.',
 'The unit on the work order already has a VIN/Serial #, so no window asks for it.',
]
c['steps'] = ['Open the work order.', 'Click the "Lines" tab.', 'Click "Complete" on the line.',
 'If a "Receive parts" window opened, click its "Missing Details" step, without receiving the part (skip this step if no such window or step shows).',
 'If a "Complete Line" button shows, click it (skip this step if it does not show).',
 'Reload the page.',
 'On the "Lines" tab, click "Create Invoice" (top right, next to "New Line").',
 'Put the attached "before" screenshots side by side with the screens you took.']
c['expected'] = [
 {'step': 1, 'results': ['The work order opens with "PR-INV-93 Pump" not received.']},
 {'step': 2, 'results': ['The Lines tab shows the line with a "Complete" button.']},
 {'step': 3, 'results': ['A window about completing the line opens, or the line completes straight away.', '"PR-INV-93 Pump" is not received.']},
 {'step': 4, 'results': ['The window moves on without receiving the part, and no box asks for the VIN.']},
 {'step': 5, 'results': ['The line is completed.', '"PR-INV-93 Pump" is still not received.']},
 {'step': 6, 'results': ['The work order\'s status at the top is not "Complete".', 'The line shows as complete and "PR-INV-93 Pump" still shows as not received.']},
 {'step': 7, 'results': ['A window about the part waiting to be received opens.', 'The work order is not invoiced.']},
 {'step': 8, 'results': ['Each screen matches its "before" screenshot: the line completes, the work order stops short of "Complete", and the window from "Create Invoice" has the same words, place and buttons.',
                         'The "Missing Details" (VIN) window in the "before" screenshots is not part of the comparison: this unit already has a VIN.']}]
c['automation'] = 'AUTOMATION: Not available on Build to test Yet - Last checked 12/22/2026'
c['basis'] = ['S8-R4', 'RD-v0.82', 'staging before pictures 22 Dec 2026 (staging-before-2026-12-22b, PR-INV-093 pictures 01-09 and 14-16)']
L(c, 'Rewritten top to bottom (Rule 134) from the staging "before" pictures of 22 Dec 2026: the line completes and the block shows only at "Create '
     'Invoice" on the Lines tab (pictures 14-16), so the title, the role (Invoicing & payments View and Create & Edit), the contact and VIN '
     'preconditions, the steps (Missing Details step and Complete Line worded to run with or without the VIN step, reload, Create Invoice) and '
     'the results (only what the tester checks; the words are judged by the before screenshot) changed. Not held on question 112 (it compares with '
     'today, which RD-v0.82 keeps). Pictures 10-13 (Admin) superseded.')
done(c)
c = D.get('PR-INV-041-3')
c['preconditions'].append('The unit on the work order already has a VIN/Serial #, so no window asks for it.')
r = res(c, 4); assert r == ['Whether the work order completes, and every message and choice shown about the unreceived part, match the "before" screenshot.']
r.append('The "Missing Details" (VIN) window in the "before" screenshots is not part of the comparison: this unit already has a VIN.')
r3 = res(c, 3); assert r3 == ['The screen shows what happens when the line is completed.']
r3[0] = 'A message or window about completing the line shows.'
c['automation'] = 'AUTOMATION: Not available on Build to test Yet - Last checked 12/22/2026'
L(c, 'Precondition added: the unit already has a VIN, so no VIN window appears; result 4 says the VIN window in the before screenshots is not '
     'compared; Rule 134: result 3 named what shows instead of "what happens".')
done(c)

D.save()
json.dump(LOG, open(H + '/B-FIX-LOG.json', 'w'), indent=1, ensure_ascii=False)
print('cases logged', len(LOG), 'changed', sum(1 for v in LOG.values() if v['changes'] and not v.get('unchanged_reason')))

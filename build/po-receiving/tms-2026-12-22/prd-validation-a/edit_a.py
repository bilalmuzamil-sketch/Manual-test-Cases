"""PO and Receiving, 22 Dec 2026 — part A: Rule 156. Every answer Ammar Mughamis gave on the PRD Validation page made by the PRD Review session
(https://claude.ai/artifact/C8sYzCrSx6ttkPBh9YvCDn, PRD v146 review; answers q1-q12 read 22 Dec 2026, saved 21 Dec 2026) gets a case; keep-as-today
answers get a case proving the behaviour did not change; cases that contradict an answer are rewritten top to bottom (Rule 134).
The answers are a source (Rule 57); the page itself is another session's work, read for facts only (Rule 118). Drafts only, no TMS write.
Run once from the drafts as committed after part B; every replacement is asserted. Then run drafts/merge_drafts.py."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(H + '/../coverage-gap-fixes'))
from draftlib import Drafts, E, check

D = Drafts(); LOG = {}
AUTO = 'AUTOMATION: Not available on Build to test Yet - Last checked 12/22/2026'
STG = 'PO and Receiving > To be Run On Staging'
F = {'S1': 'PO and Receiving > Gather and follow parts needs', 'S5': 'PO and Receiving > Correct preparation and resolve actual commitments',
     'S13': 'PO and Receiving > Keep one vendor invoice across POs', 'S16': 'PO and Receiving > Preserve page permissions and financial visibility',
     'S17': 'PO and Receiving > Keep QuickBooks bills complete and recoverable', 'S19': 'PO and Receiving > Expose truthful vendor invoice line destinations',
     'INV': 'PO and Receiving > What must not change'}
def PV(n, date='21 Dec 2026'): return 'PRD Validation page (PRD Review session), question %d, Ammar Mughamis, %s' % (n, date)
TASKS = 'Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").'
TASKS_R = 'Tasks opens on the "Requested" tab.'
NAV = 'Click "%s" under "Supply Chain" in the Parts left navigation (top menu "Parts").'
STAGE_PRE = 'Use the staging environment. Do the steps after the feature is deployed to staging; the deployment day plays the release day.'

def log(key, q, op, why):
    LOG.setdefault(key, {'questions': [], 'ops': []}); LOG[key]['questions'].append(q); LOG[key]['ops'].append({'op': op, 'why': why})
def new(c, q, why):
    c.setdefault('automation', AUTO); full = D.add(c); log(c['key'], q, 'create', why); return full
def upd(c, q, why):
    D.mark_update(c); check(c); log(c['key'], q, 'update', why)

# ================================================================== Q3: deleting a PO open on release day (rewrites)
def rel_day_delete(key, kind, part, record_pre, role_extra, tabs_after):
    c = D.get(key)
    c['title'] = {'wo': 'Deleting a release-day PO sends its work-order part back to Auth To Order',
                  'ps': 'Deleting a release-day PO sends its part-sale part back to Auth To Order',
                  'inv': 'Deleting a release-day PO with an inventory line puts nothing on Tasks'}[kind]
    c['preconditions'] = [STAGE_PRE,
        "Sign in as a user whose role has %s." % role_extra,
        'Work at a location you can access, and note its time zone.',
        "Make sure Settings → Work Orders → 'Require Ordering Parts' is on.",
        'Have a vendor created for this test, "%s Vendor".' % key, record_pre]
    c['steps'] = [NAV % 'Purchase Orders', 'Open the PO.', 'Click "⋮" on PO detail.', 'Click "Delete PO".', 'Click "Delete PO" in the confirmation.', TASKS] + tabs_after[0]
    c['expected'] = E(['The Purchase Orders list opens and lists the PO.'], ['PO detail opens.'],
                      ['The menu shows "Expand All Rows", "Collapse All Rows" and "Delete PO".'],
                      ['A confirmation says "1 unreceived line will be removed. Received lines and their vendor invoices stay." with "Cancel" and "Delete PO".'],
                      ['The PO is deleted and is no longer on the list, while the Purchase Orders list itself still shows.'], [TASKS_R], *tabs_after[1])
    c['refs'] = {'wo': 'SV-13718 (S5-R14 S5-R13) SV-13728 (S15-R31 S15-R5) PRD Validation Q3',
                 'ps': 'SV-13718 (S5-R14 S5-R13) SV-13728 (S15-R31 S15-R5) PRD Validation Q3',
                 'inv': 'SV-13718 (S5-R14 S5-R13) SV-13728 (S15-R31 S15-R5) PRD Validation Q3'}[kind]
    c['basis'] = ['S5-R14', 'S5-R13', 'S1-R29', 'S15-R5', PV(3) + ': "Deleting one follows S5-R14 like any PO: job parts go to the tab S1-R29 gives them, and inventory lines leave the PO."',
                  'S15-R31 ("None return to a Tasks tab") is replaced by that answer; the PRD stays locked at v146 and the answer is recorded for QA.']
    c['automation'] = AUTO
    upd(c, 3, 'rewritten top to bottom: S15-R31 said nothing returns to Tasks; Ammar answered that a release-day PO is deleted like any PO (S5-R14)')
rel_day_delete('PR-S15-S11', 'wo', 'PR-S15-S11-A',
    'Before the feature is deployed to staging, have a work order created for this test for customer "PR-S15-S11 Customer" with one approved line holding vendor part "PR-S15-S11-A", quantity 2, cost $10.00, ordered from "PR-S15-S11 Vendor", nothing received.',
    "'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'",
    (['Click the "Auth To Order" tab.', 'Click the "Receive" tab.'],
     [['"PR-S15-S11-A" is listed in the group for "PR-S15-S11 Customer" with quantity 2 and an "Order" button.'],
      ['No "PR-S15-S11-A" row is listed, while the tab itself shows.']]))
rel_day_delete('PR-S15-S12', 'ps', 'PR-S15-S12-A',
    'Before the feature is deployed to staging, have a part sale created for this test for customer "PR-S15-S12 Customer", authorized, with one vendor part "PR-S15-S12-A", quantity 2, cost $10.00, ordered from "PR-S15-S12 Vendor", nothing received.',
    "'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete', 'Part sales → Create & Edit' and 'See Financial Data'",
    (['Click the "Auth To Order" tab.', 'Click the "Receive" tab.'],
     [['"PR-S15-S12-A" is listed in the group for the part sale of "PR-S15-S12 Customer" with quantity 2 and an "Order" button.'],
      ['No "PR-S15-S12-A" row is listed, while the tab itself shows.']]))
rel_day_delete('PR-S15-S13', 'inv', 'PR-S15-S13-A',
    'Before the feature is deployed to staging, have an inventory PO created for this test for "PR-S15-S13 Vendor" with one line "PR-S15-S13-A", quantity 2, cost $10.00, ordered, nothing received. The part has no Min quantity set.',
    "'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete' and 'See Financial Data'",
    (['Click the "Receive" tab.', 'Click the "Inventory" tab.'],
     [['No "PR-S15-S13-A" row is listed, while the tab itself shows.'], ['No "PR-S15-S13-A" row is listed, while the tab itself shows.']]))

c = D.get('PR-S5-42')
c['title'] = 'Release-day PO: Delete PO keeps the received part, rest goes to Auth To Order'
assert len(c['title']) <= 80
c['preconditions'] = [
 "Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Delete', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.",
 'Work at one location on staging.', "Make sure Settings → Work Orders → 'Require Ordering Parts' is on.",
 'Have a vendor created for this test, "PR-S5-42 Vendor".',
 'On staging, before the feature is deployed there, have a work order created for this test for customer "PR-S5-42 Customer" with one approved line whose PO holds "PR-S5-42 Radiator" (received on vendor invoice "PR-S5-42-INV") and "PR-S5-42 Hose" (ordered, not received) from "PR-S5-42 Vendor", still open when the feature is deployed.',
 'Start on staging, after the feature is deployed, on the work order\'s PO detail page.']
c['steps'] = ['Open the PO\'s ⋮ menu.', 'Click "Delete PO".', 'Click "Delete PO" in the confirmation.', TASKS, 'Click the "Auth To Order" tab.', 'Click the "Receive" tab.',
              'Open the work order for "PR-S5-42 Customer".', 'Click the "Parts" tab.']
c['expected'] = E(['The menu shows "Delete PO".'], ['The confirmation reads "1 unreceived line will be removed. Received lines and their vendor invoices stay."'],
                  ['The confirmation closes.'], [TASKS_R], ['"PR-S5-42 Hose" is listed in the work order\'s group with an "Order" button.'],
                  ['"PR-S5-42 Hose" is not listed, while the tab itself shows.'], ['The work order opens.'],
                  ['"PR-S5-42 Radiator" is still received.', '"PR-S5-42 Hose" shows a blue "Order" button, not "Awaiting".'])
c['refs'] = 'SV-13718 (S5-R14) SV-13728 (S15-R31 S15-R5) PRD Validation Q3'
c['basis'] = ['S5-R14', 'S1-R29', 'S15-R5', PV(3), 'S15-R31 replaced by the answer (PRD locked at v146)']
c['automation'] = AUTO
upd(c, 3, 'rewritten top to bottom: expected the hose on no tab (S15-R31); Ammar answered it goes to Auth To Order (S5-R14, S1-R29)')

# ================================================================== Q5: core charge on Edit Vendor Invoice (keeps today)
c = D.get('PR-INV-058')
c['title'] = 'A line\'s core charge can still be corrected on Edit Vendor Invoice'
c['preconditions'] = ["Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.",
 'Make sure the location is connected to neither QuickBooks nor Accounting Hub.',
 'Have vendor invoice PR-INV-58-1 received for this test from "PR-INV-58 Vendor" (no tax rate), unpaid, in an open accounting period, with the line "PR-INV-58 Alternator" (part number PRINV58-ALT, quantity 1, cost $120.00) and its core row (core charge $50.00). Note its total.']
c['steps'] = [NAV % 'Vendor Invoices', 'Click vendor invoice PR-INV-58-1.', 'Click "Edit Vendor Invoice".', 'In the core row of "PR-INV-58 Alternator", change "Core Charge" to 45.00.', 'Click "Save Vendor Invoice".']
c['expected'] = E(['The Vendor Invoices list opens.'], ['The vendor invoice page opens with the alternator and its core row (core charge $50.00).'],
                  ['The page turns into the edit form.', 'The core row of "PR-INV-58 Alternator" has a "Core Charge" box showing 50.00 that can be typed in.'],
                  ['"Core Charge" shows 45.00.'],
                  ['The vendor invoice saves.', 'The core row reads $45.00.', 'The total is $5.00 lower than the total you noted ($50.00 − $45.00).'])
c['refs'] = 'SV-13726 (S13-R16 S9-R18 S13-R61), INV-58, PRD Validation Q5'
c['basis'] = ['S13-R16', 'S9-R18', 'S13-R61', 'INV-58', PV(5) + ': "Matches today: a line that already has a core keeps its Core charge field on Edit Vendor Invoice, with the same correction rules as cost."',
              'S13-R16 ("A line\'s core can\'t be changed after receipt, as today") corrected by that answer; PRD locked at v146']
c['automation'] = AUTO
upd(c, 5, 'rewritten top to bottom: expected the core to be read-only; Ammar answered that the Core charge field stays, with the cost rules (Rule 156 worked example)')
new({'key': 'PR-INV-058-2', 'folder_path': F['INV'], 'title': 'A line with no core gets no Core Charge box on Edit Vendor Invoice',
 'preconditions': ["Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.",
   'Have vendor invoice PR-INV-58b-1 received for this test from "PR-INV-58b Vendor", unpaid, in an open accounting period, with one line "PR-INV-58b Filter" (part number PRINV58B-FLT, quantity 1, cost $20.00) and no core.'],
 'steps': [NAV % 'Vendor Invoices', 'Click vendor invoice PR-INV-58b-1.', 'Click "Edit Vendor Invoice".'],
 'expected': E(['The Vendor Invoices list opens.'], ['The vendor invoice page opens with "PR-INV-58b Filter" and no core row.'],
               ['The page turns into the edit form.', 'No "Core Charge" box and no way to add a core shows for "PR-INV-58b Filter".']),
 'refs': 'SV-13726 (S13-R16), SV-13423, INV-58, PRD Validation Q5', 'basis': ['S13-R16', PV(5) + ': "Adding a core to a line without one stays out of scope (SV-13423)."']},
 5, 'split from PR-INV-058 (Rule 136): the out-of-scope half of the answer')
c = D.get('PR-S13-136')
c['title'] = 'Without See Financial Data, Edit Vendor Invoice shows no core charge to change'
c['preconditions'] = ["Sign in as a user whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit', and not 'See Financial Data'.",
 'Work at one location for the whole test.', 'Have a vendor created for this test, "PR-S13-136 Vendor".',
 'Have vendor invoice "PR-S13-136-INV" from "PR-S13-136 Vendor", unpaid, in an open period, with part "PR-S13-136 Alternator" at $150.00 and its core at $40.00.']
c['steps'] = [NAV % 'Vendor Invoices', 'Open vendor invoice "PR-S13-136-INV".', 'Click "Edit Vendor Invoice".']
c['expected'] = E(['The Vendor Invoices list opens.'], ['The page lists the alternator and its core row, with no money amounts.'],
                  ['No "Core Charge" box and no core amount shows, and no cost box shows for the alternator.'])
c['refs'] = 'SV-13726 (S13-R16 S9-R18) SV-13729 (S16-R5), PRD Validation Q5'
c['basis'] = ['S13-R16', 'S9-R18', 'S16-R5', PV(5) + ': the core charge follows "the same correction rules as cost"; S9-R18 lets only staff with See Financial Data change a cost']
c['automation'] = AUTO
upd(c, 5, 'rewritten top to bottom: expected the core to be locked for everyone; with the answer, the core follows the cost rules, so this case now checks the See Financial Data side (PR-INV-058 checks the correction)')

# ================================================================== Q2: a part partly ordered or partly cancelled
c = D.get('PR-S5-11')
r = c['expected'][2]['results']
assert r == ['"PR-S5-11 Filter" still has quantity 10', 'Its price reads $80.00 (10 × $8.00)', 'Its status reads "Received and Cancelled"'], r
assert c['steps'][2] == 'Open the work order\'s Parts tab.' and c['steps'][3] == 'Open "Tasks".'
c['title'] = 'Cancel with the job still needing them makes the rest its own Auth To Order part'
c['preconditions'][0] = "Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'."
c['steps'] = c['steps'][:2] + ['Open the work order for "PR-S5-11 Customer".', 'Click the "Parts" tab.', TASKS, 'Click the "Auth To Order" tab.']
c['expected'] = c['expected'][:2] + E([], [], ['The work order opens.'],
   ['"PR-S5-11 Filter" shows as two parts: one with 6 received, and one with quantity 4 and a blue "Order" button.',
    'Neither shows the status "Received and Cancelled".', 'Their prices add up to $80.00 (10 × $8.00).'],
   [TASKS_R], ['"PR-S5-11 Filter" is listed in the work order\'s group with quantity 4 and its own "Order" button.'])[2:]
for i, b in enumerate(c['expected']): b['step'] = i + 1
c['refs'] = 'SV-13718 (S5-R6 S5-R5 S5-E2) PRD Validation Q2'
c['basis'] = ['S5-R6', 'S5-R5', 'S5-E2', PV(2) + ': "a Cancel the job still needs (S5-R6) puts the rest on Auth To Order as its own row with its own Order … \'Received and Cancelled\' (S5-R5) is only for units the job no longer needs."']
c['automation'] = AUTO
upd(c, 2, 'rewritten top to bottom: expected one part "Received and Cancelled" while the job still needs the 4; Ammar answered they become their own row with their own Order')
new({'key': 'PR-S1-145', 'folder_path': F['S1'], 'title': 'The rest left on Auth To Order after a smaller order still blocks completion',
 'preconditions': ["Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Work orders → Order parts' and 'See Financial Data', and not 'Work orders → Receive later'.",
   "Make sure Settings → Work Orders → 'Require Ordering Parts' is on.", "Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is on.",
   'Have a vendor created for this test, "PR-S1-145 Vendor".',
   'Have a work order for customer "PR-S1-145 Customer", with the customer\'s contact set and a unit that has a VIN/Serial #, with one approved line, its work done, holding part "PR-S1-145-HOSE" (description "PR-S1-145 Hose", quantity 3, vendor "PR-S1-145 Vendor", cost $25.00, sell price $40.00).',
   'On Tasks › Auth To Order, 2 of the 3 hoses were ordered (Qty changed to 2, then "Order") and those 2 were received on vendor invoice "PR-S1-145-INV"; the third is still on Auth To Order.'],
 'steps': ['Open the work order for "PR-S1-145 Customer".', 'Click the "Parts" tab.', 'Click the "Lines" tab.', 'Click "Complete" on the line.',
           'If a "Complete Line" button shows, click it (skip this step if it does not show).', 'Reload the page.'],
 'expected': E(['The work order opens.'], ['"PR-S1-145 Hose" shows as two parts: 2 received, and 1 with a blue "Order" button.'],
               ['The Lines tab shows the line with a "Complete" button.'], ['A window about completing the line opens, or the line completes.'],
               ['Nothing is received.'], ['The work order\'s status at the top is not "Complete".', 'The hose with the "Order" button is still not received.']),
 'refs': 'SV-13716 (S2-R18) SV-13721 (S8-R4) PRD Validation Q2', 'basis': ['S2-R18', 'S8-R4', 'S1-R39', PV(2) + ': "That row counts as not received for completion."']},
 2, 'new: the answer\'s completion rule had no case')

# ================================================================== Q4: deleting a work order after a part was moved (held on question 35)
MOVE_HOLD = 'Waiting on the PO, question 35: how a part line is moved to another job (S7-R18) is not yet named, so the set-up cannot be made.'
for key, deleted, kept, title in (
    ('PR-S5-65', 'A', 'B', 'Deleting the original job leaves the PO with the moved part'),
    ('PR-S5-66', 'B', 'A', 'Deleting the job a part moved to takes only that part off the old PO')):
    pre = ["Sign in as a user whose role has 'Work orders → View', 'Work orders → Delete', 'Vendor and order management → View' and 'See Financial Data'.",
           'Work at one location for the whole test.', 'Have a vendor created for this test, "%s Vendor".' % key,
           'Have work order "%s Job A" with an approved line holding "%s Filter" (quantity 2, cost $10.00) and "%s Belt" (quantity 1, cost $15.00), both ordered on one PO from "%s Vendor", nothing received. Note the PO number.' % (key, key, key, key),
           'Have open work order "%s Job B", and move 1 "%s Filter" from "%s Job A" to "%s Job B" (it stays on Job A\'s PO).' % (key, key, key, key)]
    if deleted == 'A':
        steps = ['Open work order "%s Job A".' % key, 'Delete the work order.', NAV % 'Purchase Orders', 'Search for the PO number you noted.', 'Open the PO.', 'Open the PO\'s History.']
        exp = E(['The work order opens.'], ['"%s Job A" is deleted with no message blocking it.' % key], ['The Purchase Orders list opens.'],
                ['The PO is still listed.'], ['The PO holds only the 1 "%s Filter" for "%s Job B"; "%s Belt" and Job A\'s other filter are gone.' % (key, key, key)],
                ['The History records that Job A\'s parts came off the PO because its work order was deleted, with who and when.'])
    else:
        steps = ['Open work order "%s Job B".' % key, 'Delete the work order.', NAV % 'Purchase Orders', 'Search for the PO number you noted.', 'Open the PO.', 'Open the PO\'s History.']
        exp = E(['The work order opens and lists the moved "%s Filter".' % key], ['"%s Job B" is deleted with no message blocking it.' % key], ['The Purchase Orders list opens.'],
                ['The PO is still listed.'], ['The PO holds 1 "%s Filter" and 1 "%s Belt" for "%s Job A"; no line is left for a deleted job.' % (key, key, key)],
                ['The History records that the moved filter came off the PO because its work order was deleted, with who and when.'])
    new({'key': key, 'folder_path': F['S5'], 'title': title, 'preconditions': pre, 'steps': steps, 'expected': exp,
         'refs': 'SV-13718 (S5-R7) SV-13720 (S7-R18) PRD Validation Q4', 'held': True, 'hold_reason': MOVE_HOLD,
         'automation': 'AUTOMATION: HOLD - waiting on the PO (question 35)',
         'basis': ['S5-R7', 'S7-R18', PV(4) + ': "Only the deleted job\'s own parts come off. A PO that still holds another job\'s moved parts (S7-R18) stays, and its History records it. Delete Work Order keeps no block (v0.94)."']},
        4, 'new: the answer had no case; held on question 35 like PR-S7-09 (how a line is moved)')

# ================================================================== Q6: POs closed as Fulfilled before release (keeps today; staging)
new({'key': 'PR-S15-S19', 'folder_path': STG, 'title': 'A PO closed short as fulfilled stays off Tasks and never turns Overdue',
 'preconditions': [STAGE_PRE + ' Do the steps at least 11 days after the deployment day.',
   "Sign in as a user whose role has 'Vendor and order management → View', 'Part Library and Inventory → View' and 'See Financial Data'.",
   'Work at a location you can access, and note its time zone.', 'Have a vendor created for this test, "PR-S15-S19 Vendor".',
   'Before the feature is deployed to staging, have an inventory PO created for this test for "PR-S15-S19 Vendor" with one line "PR-S15-S19-A", quantity 3, cost $10.00, 1 received on vendor invoice "PR-S15-S19-INV" with "Receive as order fulfilled", so the PO closed with 2 never received. Note the PO number.'],
 'steps': [TASKS, 'Click the "Receive" tab.', 'Type "PR-S15-S19" in Search.', NAV % 'Purchase Orders', 'Search for the PO number you noted.', 'Type the PO number in the global search box at the top of the page.', 'Open the PO from the results.'],
 'expected': E([TASKS_R], ['The Receive tab opens.'], ['No "PR-S15-S19-A" row is listed.'], ['The Purchase Orders list opens.'], ['The PO is not listed.'],
               ['The search lists the PO.'], ['PO detail opens with "PR-S15-S19-A" ordered 3 and received 1.', 'No "Overdue" pill shows on the line.']),
 'refs': 'SV-13728 (S15-R5 S15-R10 S15-R28) SV-13718 (S5-R12) PRD Validation Q6',
 'basis': ['S15-R5', 'S15-R10', 'S15-R28', 'S5-R12', 'S1-R7', PV(6) + ': "a PO closed as Fulfilled stays closed. It stays off the Receive tab and never turns Overdue. … Open means not Fulfilled."']},
 6, 'new: keep-as-today answer; staging record made before deployment (Rule 151)')
new({'key': 'PR-S15-S20', 'folder_path': STG, 'title': 'A job part still Awaiting on a PO closed as fulfilled shows on the Receive tab',
 'preconditions': [STAGE_PRE,
   "Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'See Financial Data'.",
   'Work at a location you can access.', "Make sure Settings → Work Orders → 'Require Ordering Parts' is on.", 'Have a vendor created for this test, "PR-S15-S20 Vendor".',
   'Before the feature is deployed to staging, have a work order created for this test for customer "PR-S15-S20 Customer" with one approved line holding "PR-S15-S20-A" (quantity 3, cost $10.00) ordered from "PR-S15-S20 Vendor", 1 received with "Receive as order fulfilled" so its PO closed, and the work order\'s Parts tab still showing the part as "Awaiting" (screenshot attached to this case).'],
 'steps': ['Open the work order for "PR-S15-S20 Customer".', 'Click the "Parts" tab.', TASKS, 'Click the "Receive" tab.', 'Type "PR-S15-S20" in Search.'],
 'expected': E(['The work order opens.'], ['"PR-S15-S20-A" still shows as "Awaiting".'], [TASKS_R], ['The Receive tab opens.'],
               ['The work order\'s group is listed with "PR-S15-S20-A".']),
 'refs': 'SV-13728 (S15-R5) SV-13715 (S1-R29) PRD Validation Q6',
 'basis': ['S15-R5', 'S1-R29', PV(6) + ': "A job part that still shows Awaiting shows on the Receive tab under S1-R29, as any Awaiting part does."']},
 6, 'new: the second half of the answer; needs the pre-deployment record and its screenshot on staging')

# ================================================================== Q7: QuickBooks check before Add to Vendor Invoice and Continue Receiving
QB_PRE = 'Make sure the location is connected to QuickBooks (Administration → Integrations → QuickBooks) and you can sign in to that QuickBooks company.'
new({'key': 'PR-S13-137', 'folder_path': F['S13'], 'title': 'Add to Vendor Invoice is refused when QuickBooks shows the bill paid',
 'preconditions': ["Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.",
   'Work at one location for the whole test.', QB_PRE, 'Have a vendor created for this test, "PR-S13-137 Vendor", with no tax rate.',
   'Have vendor invoice "PR-S13-137-INV" from "PR-S13-137 Vendor" for 1 "PR-S13-137 Filter" at $60.00, sent to QuickBooks, unpaid in ShopView and paid in QuickBooks.',
   'Have a placed inventory PO for "PR-S13-137 Vendor" with 1 "PR-S13-137 Belt" at $15.00, nothing received.'],
 'steps': [NAV % 'Purchase Orders', 'Click "Receive" on the row of the PO for "PR-S13-137 Vendor" with the belt.', 'Type "PR-S13-137-INV" in "Vendor Invoice #".',
           'Click "Receive Parts (1)".', 'Click "Add to Vendor Invoice".', NAV % 'Vendor Invoices', 'Type "PR-S13-137-INV" in the search box.'],
 'expected': E(['The Purchase Orders list opens.'], ['Receive Parts opens with "PR-S13-137 Belt".'], ['"Vendor Invoice #" reads "PR-S13-137-INV".'],
               ['The question "Add to vendor invoice" opens.'],
               ['"This vendor invoice is paid in QuickBooks. Remove the payment in QuickBooks first, then try again." shows.', 'Nothing is saved: the belt is not received.'],
               ['The Vendor Invoices list opens.'], ['"PR-S13-137-INV" still reads $60.00 and lists only the filter.']),
 'refs': 'SV-13726 (S13-R64 S13-R4 S13-R10) PRD Validation Q7',
 'basis': ['S13-R64', 'S13-R4', 'S13-R10', '§8 S13-R64 message', PV(7) + ': "Same check, same message. Add to Vendor Invoice and Continue Receiving change the total of a bill that may already be in QuickBooks."']},
 7, 'new: the answer adds Add to Vendor Invoice to the S13-R64 check')
new({'key': 'PR-S13-138', 'folder_path': F['S13'], 'title': 'Continue Receiving is refused when QuickBooks has closed the invoice date',
 'preconditions': ["Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.",
   'Work at one location for the whole test.', QB_PRE, 'Have a vendor created for this test, "PR-S13-138 Vendor", with no tax rate.',
   'Have a placed inventory PO for "PR-S13-138 Vendor" with 2 "PR-S13-138 Radiator" at $200.00, and vendor invoice "PR-S13-138-INV" dated 11/15/2026 with 1 radiator received ($200.00), sent to QuickBooks, unpaid; in QuickBooks the books are closed through 11/30/2026.'],
 'steps': [NAV % 'Vendor Invoices', 'Type "PR-S13-138-INV" in the search box.', 'Click the row\'s "⋮".', 'Click "Continue Receiving".', 'Type 1 in "Qty Received" for the radiator.', 'Click "Receive Parts".'],
 'expected': E(['The Vendor Invoices list opens.'], ['One row shows "PR-S13-138-INV" for $200.00.'], ['The menu lists "Continue Receiving".'],
               ['Receive Parts opens for "PR-S13-138-INV" with 1 radiator still to receive.'], ['"Qty Received" shows 1.'],
               ['"This vendor invoice is in a period closed in QuickBooks. Ask your accountant to reopen it, then try again." shows.', 'Nothing is saved: the invoice still reads $200.00 and 1 radiator is still to receive.']),
 'refs': 'SV-13726 (S13-R64 S13-N3) PRD Validation Q7',
 'basis': ['S13-R64', 'S13-N3', '§8 S13-R64 message', PV(7)]},
 7, 'new: the answer adds Continue Receiving to the S13-R64 check')

# ================================================================== Q8: Delete right checked on the server (PRD as is)
for key, what, title, setup, steps, exp in (
  ('PR-S16-38', 'PO', 'Delete permission removed before confirming: the PO stays',
   'Have a placed inventory PO for "PR-S16-38 Vendor" with 1 "PR-S16-38 Fuse" at $2.00, nothing received.',
   ['As the test user, open the PO for "PR-S16-38 Vendor" from Supply Chain › Purchase Orders.', 'Click "⋮" on PO detail.', 'Click "Delete PO".'],
   [['PO detail opens.'], ['The menu shows "Delete PO".'], ['The Delete PO confirmation opens.']]),
  ('PR-S16-39', 'line', 'Delete permission removed before Remove Item: the PO line stays',
   'Have a placed inventory PO for "PR-S16-39 Vendor" with 1 "PR-S16-39 Fuse" at $2.00 and 1 "PR-S16-39 Relay" at $4.00, nothing received.',
   ['As the test user, open the PO for "PR-S16-39 Vendor" from Supply Chain › Purchase Orders.', 'Click "Remove Item" on the "PR-S16-39 Relay" line.'],
   [['PO detail opens with both lines.'], ['A confirmation to remove "PR-S16-39 Relay" opens.']])):
    n0 = len(steps)
    steps = steps + ['In the admin browser, open Settings → Roles & Permissions.', 'Click the pencil on "%s Role".' % key, 'Untick "Delete" under "Vendor and order management".',
                     'Save the role.', 'As the test user, confirm in the open confirmation.']
    last = (['The message "You do not have permission to perform this action." shows.', 'The PO is still listed with "PR-S16-38 Fuse".'] if what == 'PO' else
            ['The message "You do not have permission to perform this action." shows.', '"PR-S16-39 Relay" is still on the PO.'])
    exp = exp + [['The Roles & Permissions list shows "%s Role".' % key], ['Edit Role opens for "%s Role".' % key], ['"Delete" under "Vendor and order management" is unticked.'], ['The role saves.'], last]
    new({'key': key, 'folder_path': F['S16'], 'title': title,
     'preconditions': ['Have a role created for this test, "%s Role", with \'Vendor and order management → View\', \'Vendor and order management → Create & Edit\' and \'Vendor and order management → Delete\'.' % key,
                       'Sign in as a user who has only the role "%s Role".' % key, 'In a second browser, sign in as an admin who can edit roles in Settings → Roles & Permissions.',
                       'Work at the location where the records below were created.', 'Have a vendor created for this test, "%s Vendor".' % key, setup],
     'steps': steps, 'expected': E(*exp), 'refs': 'SV-13729 (S16-R19 S16-R7 S16-R10) PRD Validation Q8',
     'basis': ['S16-R19', 'S16-R7', 'S16-R10', PV(8) + ': "A, as S16-R7 and S16-R19 already say … the new deletes must check the Delete right on the server too."']},
        8, 'new: the server-side half of the answer, done by hand with two browsers (as PR-S16-30 does for vendor invoices)')

# ================================================================== Q9: tax on QuickBooks bills (US keeps today)
c = D.get('PR-S17-01')
i = [k for k, p in enumerate(c['preconditions']) if p.startswith('Work at a location whose books are in a QuickBooks test company')]; assert len(i) == 1
c['preconditions'][i[0]] = 'Work at a location whose books are in a QuickBooks test company outside the US, for example a Canadian company (Administration › Integrations › QuickBooks shows it connected).'
c['refs'] = 'SV-13730 (S17-R1 S17-R2) PRD Validation Q9'
c['basis'] = list(c.get('basis') or []) + [PV(9) + ': "A outside the US: ShopView sends its own tax on new and updated bills, as S17-R2 says."']
c['automation'] = AUTO
upd(c, 9, 'precondition names a QuickBooks company outside the US: the answer keeps US bills without tax (PR-INV-097)')
new({'key': 'PR-INV-097', 'folder_path': F['INV'], 'title': 'A US QuickBooks company gets its bill with no tax from ShopView',
 'preconditions': ["Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.",
   'Work at a location whose books are in a US QuickBooks test company (Administration › Integrations › QuickBooks shows it connected).',
   'Make sure every account in the Accounts section of Administration › Integrations › QuickBooks is mapped.',
   'Have a vendor created for this test, "PR-INV-97 Vendor", that also exists in the QuickBooks test company.',
   'Have a placed inventory PO for "PR-INV-97 Vendor" with 3 "PR-INV-97 Brake Pad" at $40.00 each, nothing received.', 'Have the QuickBooks test company open in a second browser tab.'],
 'steps': [NAV % 'Purchase Orders', 'Click "Receive" on the row of the PO for "PR-INV-97 Vendor".', 'Type "PRINV97-1" in "Vendor Invoice #".', 'Type 3 in "Qty Received".',
           'Click "Tax".', 'Type 6.00.', 'Click "Receive Parts (1)".', 'In QuickBooks, search for "PRINV97-1".', 'Open the bill.'],
 'expected': E(['The Purchase Orders list opens.'], ['Receive Parts opens with 3 "PR-INV-97 Brake Pad" at $40.00.'], ['"Vendor Invoice #" shows "PRINV97-1".'],
               ['Subtotal reads $120.00 (3 × $40.00).'], ['A tax box opens.'], ['Total reads $126.00 ($120.00 + $6.00 tax).'],
               ['The receipt saves; Vendor Invoices lists "PRINV97-1" for $126.00.'], ['One bill numbered "PRINV97-1" is found, for "PR-INV-97 Vendor".'],
               ['The bill has the part line $120.00 and no tax amount from ShopView.']),
 'refs': 'SV-13730 (S17-R2) PRD Validation Q9',
 'basis': ['S17-R2', PV(9) + ': "For US QuickBooks companies we keep today\'s behaviour: no tax is sent, since US bills have no tax."']},
 9, 'new: keep-as-today answer for US QuickBooks companies (needs a US QuickBooks test company)')

# ================================================================== Q10: Open API vendor invoice total
new({'key': 'PR-S19-12', 'folder_path': F['S19'], 'title': 'API: vendor invoice total is the amount owed, with freight and each charge',
 'preconditions': ['Have Open API access for the test company.',
   'Have vendor invoice "PRS19-12-INV" from "PR-S19-12 Vendor" (no tax rate) with 1 "PR-S19-12 Filter" at $100.00, freight $15.00 and a vendor charge "Fuel surcharge" of $5.00 (amount owed $120.00).'],
 'steps': ['Read vendor invoice "PRS19-12-INV" through the Open API.'],
 'expected': E(['The total is $120.00 ($100.00 + $15.00 + $5.00), the amount owed.', 'The freight $15.00 and the vendor charge "Fuel surcharge" $5.00 are returned as their own amounts.']),
 'refs': 'SV-13732 (S19-R1 S19-R2) SV-13726 (S13-R7) SV-14670 PRD Validation Q10',
 'automation': 'AUTOMATION: HOLD - checked only through the Open API vendor invoice endpoints, which need an API tool rather than a ShopView screen; field names not yet published (SV-14670)',
 'basis': ['S19-R1', 'S19-R2', 'S13-R7', PV(10) + ': "Total stays the amount owed, as it is today. Freight and each vendor charge are returned too, matching S13-R7 and the QuickBooks bill."']},
 10, 'new: the answer had no case')

# ================================================================== Q11: three more ordering paths stay (keeps today)
ROLE_FULL = "Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Work orders → Order parts' and 'See Financial Data'. Note your own name as shown in ShopView."
new({'key': 'PR-INV-098', 'folder_path': F['INV'], 'title': 'Order (n) on the work order still orders a Requested part',
 'preconditions': [ROLE_FULL, "Make sure Settings → Work Orders → 'Require Ordering Parts' is on.", 'Have a vendor created for this test, "PR-INV-98 Vendor".',
   'Have a work order for customer "PR-INV-98 Customer" with one line, not approved, holding part "PR-INV-98-HOSE" (description "PR-INV-98 Hose", quantity 1, vendor "PR-INV-98 Vendor", cost $25.00, no sell price), so it shows as Requested. Set it up with a second user, "PR-INV-98 Advisor".'],
 'steps': ['Open the work order for "PR-INV-98 Customer".', 'Click the "Parts" tab.', 'Tick the "PR-INV-98 Hose" row.', 'Click "Order (1)" in the bar.', TASKS, 'Click the "Receive" tab.', 'Click the "Assignee" chip.', 'Tick your own name.'],
 'expected': E(['The work order opens.'], ['"PR-INV-98 Hose" shows as Requested.'], ['A bar shows "Order (1)".'], ['"PR-INV-98 Hose" now shows "Awaiting" and is on a PO for "PR-INV-98 Vendor".'],
               [TASKS_R], ['The work order\'s group is listed with "PR-INV-98-HOSE".'], ['The Assignee menu opens.'], ['The group with "PR-INV-98-HOSE" is still listed: you are its assignee.']),
 'refs': 'SV-13717 (S4-R3) SV-13715 (S1-R22 S1-R7) PRD Validation Q11',
 'basis': ['S4-R3', 'S1-R22', 'S1-R7', 'RD-v0.82', PV(11) + ': "All three stay as today … Each path counts as an order: the clock starts (S1-R7) and the person acting becomes the assignee (S1-R22)."']},
 11, 'new: path 1 of 3 (the bulk bar\'s Order (n) includes Requested parts)')
new({'key': 'PR-INV-099', 'folder_path': F['INV'], 'title': 'The Complete wizard\'s receive step still orders an unordered part',
 'preconditions': [ROLE_FULL, "Make sure Settings → Work Orders → 'Require Ordering Parts' is on.", "Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is on.",
   'Have a vendor created for this test, "PR-INV-99 Vendor".',
   'Have a work order for customer "PR-INV-99 Customer" with one approved line, its work done, holding part "PR-INV-99 Filter" (quantity 1, vendor "PR-INV-99 Vendor", cost $10.00, sell price $18.00), not ordered (it shows an "Order" button).'],
 'steps': ['Open the work order for "PR-INV-99 Customer".', 'Click "Complete".', 'Click "Receive" in the receive step.', 'Type "PR-INV-99-1" in "Vendor Invoice #".', 'Click "Receive Parts (1)".',
           NAV % 'Purchase Orders', 'Type the work order\'s number in the global search box at the top of the page.', 'Open the work order\'s PO from the results.'],
 'expected': E(['The work order opens with "PR-INV-99 Filter" not ordered.'], ['The Complete work order wizard opens at its receive step, listing "PR-INV-99 Filter".'],
               ['A window titled "Receive Parts" opens with "PR-INV-99 Filter" ticked.'], ['"Vendor Invoice #" reads "PR-INV-99-1".'],
               ['The window closes and the wizard shows again.', '"PR-INV-99 Filter" shows as received.'], ['The Purchase Orders list opens.'],
               ['The search lists the work order\'s PO.'], ['The PO holds "PR-INV-99 Filter" for "PR-INV-99 Vendor", received on "PR-INV-99-1".']),
 'refs': 'SV-13717 (S4-R3) SV-13719 (S6-R25) SV-13721 (S8-R4) PRD Validation Q11',
 'basis': ['S4-R3', 'S6-R25', 'RD-v0.82', PV(11)]},
 11, 'new: path 2 of 3 (the Complete wizard\'s receive step)')
new({'key': 'PR-INV-100', 'folder_path': F['INV'], 'title': 'Completing with receiving not required still orders every unordered vendor part',
 'preconditions': [ROLE_FULL, "Make sure Settings → Work Orders → 'Require Ordering Parts' is on.", "Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is off.",
   'Have a vendor created for this test, "PR-INV-100 Vendor".',
   'Have a work order for customer "PR-INV-100 Customer", with the customer\'s contact set and a unit that has a VIN/Serial #, with one approved line, its work done, holding part "PR-INV-100-PAD" (description "PR-INV-100 Pad", quantity 1, vendor "PR-INV-100 Vendor", cost $30.00, sell price $50.00), not ordered. Set it up with a second user, "PR-INV-100 Advisor".'],
 'steps': ['Open the work order for "PR-INV-100 Customer".', 'Click the "Lines" tab.', 'Click "Complete" on the line.',
           'If a "Complete Line" button shows, click it (skip this step if it does not show).', 'Click the "Parts" tab.', TASKS, 'Click the "Receive" tab.', 'Click the "Assignee" chip.', 'Tick your own name.'],
 'expected': E(['The work order opens.'], ['The Lines tab shows the line with a "Complete" button.'], ['A window about completing the line opens, or the line completes.'],
               ['The line is completed.'], ['"PR-INV-100 Pad" shows "Awaiting": it was ordered.'], [TASKS_R], ['The work order\'s group is listed with "PR-INV-100-PAD".'],
               ['The Assignee menu opens.'], ['The group with "PR-INV-100-PAD" is still listed: you are its assignee.']),
 'refs': 'SV-13717 (S4-R3) SV-13715 (S1-R22) SV-13721 (S8-R4) PRD Validation Q11',
 'basis': ['S4-R3', 'S1-R22', 'RD-v0.82', PV(11)]},
 11, 'new: path 3 of 3 (completion with Require Receiving off)')
new({'key': 'PR-INV-101', 'folder_path': F['INV'], 'title': 'Parts ordered by Order (n) or by completion turn Overdue after 10 days',
 'preconditions': ["Sign in as a user whose role has 'Vendor and order management → View' and 'Work orders → View'.", 'Every record below is at your active location.',
   'Have two work orders, prepared ahead of the test day, 11 calendar days before today, for vendor "PR-INV-101 Vendor": "PR-INV-101 Customer A" whose Requested part "PR-INV-101-HOSE" was ordered with the work order\'s bar "Order (1)", and "PR-INV-101 Customer B" whose unordered part "PR-INV-101-PAD" was ordered by completing the work order with \'Require Receiving Parts Before Completion\' off. Neither part is received.'],
 'steps': [TASKS, 'Click the "Receive" tab.', 'Type "PR-INV-101" in Search.', 'Click "Expand All".'],
 'expected': E([TASKS_R], ['The Receive tab opens.'], ['Both work order groups are listed.'], ['"PR-INV-101-HOSE" shows "Overdue 10 days".', '"PR-INV-101-PAD" shows "Overdue 10 days".']),
 'refs': 'SV-13715 (S1-R7) SV-13717 (S4-R3) PRD Validation Q11',
 'basis': ['S1-R7', 'S4-R3', PV(11) + ': "the clock starts (S1-R7)"']},
 11, 'new: the clock half of the answer for the two paths that leave the part waiting')

# ================================================================== Q12: parts left at Auth To Order with Require Ordering Parts off (staging)
for key, title, extra_pre, steps, exp in (
  ('PR-S15-S21', 'With ordering off, a part left at Auth To Order before release is on Receive', [],
   [TASKS, 'Click the "Receive" tab.', 'Type "PR-S15-S21" in Search.', 'Expand the work order group.'],
   [[TASKS_R], ['The Receive tab opens.'], ['The work order\'s group is listed.'], ['"PR-S15-S21-A" is listed with no "Overdue" pill (its clock starts on the deployment day).']]),
  ('PR-S15-S22', 'With ordering off, a part left at Auth To Order turns Overdue after release',
   ['Do the steps 11 days after the deployment day, in the location\'s time zone.'],
   [TASKS, 'Click the "Receive" tab.', 'Type "PR-S15-S22" in Search.', 'Expand the work order group.'],
   [[TASKS_R], ['The Receive tab opens.'], ['The work order\'s group is listed.'], ['"PR-S15-S22-A" shows "Overdue 10 days".']])):
    new({'key': key, 'folder_path': STG, 'title': title,
     'preconditions': [STAGE_PRE] + extra_pre + ["Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'See Financial Data'.",
        'Work at a location you can access, and note its time zone.', "Make sure Settings → Work Orders → 'Require Ordering Parts' is off.",
        'Have a vendor created for this test, "%s Vendor".' % key,
        'Before the feature is deployed to staging, with \'Require Ordering Parts\' still on, have a work order created for this test for customer "%s Customer" with one approved line holding vendor part "%s-A" (quantity 1, cost $25.00, vendor "%s Vendor"), not ordered (it shows an "Order" button); then \'Require Ordering Parts\' was turned off, still before the deployment.' % (key, key, key)],
     'steps': steps, 'expected': E(*exp), 'refs': 'SV-13715 (S1-R15 S1-R29) SV-13728 (S15-R10 S15-R32) PRD Validation Q12',
     'basis': ['S1-R15', 'S1-R29', 'S15-R10', 'S15-R32', PV(12) + ': "with Require Ordering Parts off, approved parts are on Receive instead of Auth To Order (S1-R29, S1-R15) … Their Overdue clock starts on release day (S15-R10)."']},
        12, 'new: the answer (choice B: the PRD as written) had no case for work-order parts left at Auth To Order')

D.save()
json.dump(LOG, open(H + '/A-CASE-LOG.json', 'w'), indent=1, ensure_ascii=False)
print('logged', len(LOG), 'new', sum(1 for v in LOG.values() if v['ops'][0]['op'] == 'create'))

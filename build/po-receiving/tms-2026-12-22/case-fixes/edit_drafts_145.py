"""PO and Receiving, 22 Dec 2026 (QA lead: "2. Yes" — fix the same gaps in 145 more cases). Drafts only, no TMS write.
Corrects the named set (role 132, add 11, finance 5, parthistory 2, pick 1; 146 keys with the overlap) in ALL-DRAFTS and the worker
DRAFTS-W* file holding the same key, identically, then re-renders those keys in authoring/proposals.json. Writes FIX-LOG-145.json.

Facts from ShopView develop 9bacf397 (labels and gates only, never expected results):
- Parts tab: Order parts + See Financial Data + Work orders View (WorkOrderTabs.vue:30-36).
- Order parts (and Pick parts, Receive later) cannot be ticked while Work orders View is off (WoSettingsRow.vue:149) and turning
  Order parts on forces See Financial Data on (PermissionEditor.vue:590-609, SV-8176).
- See Financial Data off clears Part sales and Invoicing & payments (cascade.ts:255-285), so both need See Financial Data.
- Finance tab: Invoicing & payments View + See Financial Data (WorkOrderTabs.vue:108-110; part sale PartSaleTabs.vue:44-50); a part sale
  page itself needs See Financial Data (routes.ts:760-763). "Create invoice" needs Invoicing & payments Create & Edit + See Financial Data
  (useCreateInvoiceGate.ts:117-120); its label is "Create invoice" (useWorkOrderFinishAction.ts:18).
- Reopen Work Order (Finance tab ⋮ menu) needs Work orders Delete (InvoiceActionBar.vue:823-829); label "Reopen Work Order"
  (closedRecordCopy.ts:13-18).
- Pick needs Pick parts; Receive needs Order parts (PartRequestActionButton.vue:63-90).
- Part History needs View History Logs (V1-BASELINE.md §12; routes.ts:851-858). The role editor hides that toggle today
  (CrossTogglesSection.vue:52-75).
- Tasks needs Part Library and Inventory View or Vendor and order management View (PRD S16-R11); Purchase Orders viewing needs Vendor and
  order management View (PRD S16-R1). The role editor's label is 'Invoicing & payments' (PermissionGrid.vue:214). The Parts left navigation
  has no "Vendors" group: Purchase Orders sits under "Supply Chain" (PartsLeftMenuNav.vue:98-132).
- New PO: PRD S3-R13 keeps today's New Purchase Order window; the design's New PO has "Add" above the parts table ("Please add parts to
  order" when empty), so a typed line is in the PO only after "Add".
"""
import json, os, re, html, copy
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(H + '/../..')
FS = json.load(open(H + '/FIXSETS-145.json'))
FS['add'] = ['PR-S3-02', 'PR-S3-03', 'PR-S3-04', 'PR-S3-06', 'PR-S3-07', 'PR-S3-08', 'PR-S3-09', 'PR-S3-10', 'PR-S3-11', 'PR-S3-52', 'PR-S4-28']
ORDER = ['add', 'finance', 'parthistory', 'pick', 'role']
KEYS = []
for s in ORDER:
    for k in FS[s]:
        if k not in KEYS: KEYS.append(k)
assert len(KEYS) == 146, len(KEYS)

SFD = 'See Financial Data'; WOV = 'Work orders → View'; VOMV = 'Vendor and order management → View'
PLIV = 'Part Library and Inventory → View'; INVV = 'Invoicing & payments → View'; INVCE = 'Invoicing & payments → Create & Edit'
PICK = 'Work orders → Pick parts'; WOD = 'Work orders → Delete'; VHL = 'View History Logs'
ADD_RES = 'moves into the parts table below the line fields.'

# ---------------------------------------------------------------- helpers
BOUNDS = [', but not ', ' but not ', ', and does not have ', ' and does not have ', ', and no ', ' and no ', ', with access', ', and the right', '. ']
def split_signin(si):
    i = si.index('whose role has ') + len('whose role has ')
    rest = si[i:]
    end = len(rest) - 1 if rest.endswith('.') else len(rest)
    for b in BOUNDS:
        j = rest.find(b)
        if 0 <= j < end: end = j
    seg = rest[:end]
    assert re.fullmatch(r"'[^']+'((, | and )'[^']+')*", seg), ('unparsed', si)
    return si[:i], re.findall(r"'([^']+)'", seg), rest[end:]
def join_perms(ps):
    q = ["'%s'" % p for p in ps]
    return q[0] if len(q) == 1 else ', '.join(q[:-1]) + ' and ' + q[-1]
def signin_idx(c):
    ix = [i for i, p in enumerate(c['preconditions']) if 'ign in' in p and 'whose role has' in p]
    assert len(ix) == 1, (c['key'], ix); return ix[0]
def granted(c):
    return split_signin(c['preconditions'][signin_idx(c)])[1]
def excluded_text(c):
    pre, ps, tail = split_signin(c['preconditions'][signin_idx(c)])
    extra = ' '.join(p for p in c['preconditions'] if p.startswith('Make sure the role does not have'))
    return tail + ' ' + extra
def add_perm(c, perm, log, why):
    i = signin_idx(c); pre, ps, tail = split_signin(c['preconditions'][i])
    if perm in ps: return False
    assert perm not in excluded_text(c), (c['key'], perm, 'is excluded')
    # See Financial Data always last; an area's View goes just before that area's Create & Edit; others before See Financial Data
    ce = perm.replace('→ View', '→ Create & Edit')
    area = perm.split(' → ')[0] + ' → '
    same = [i for i, x in enumerate(ps) if x.startswith(area)]
    if perm.endswith('→ View') and ce in ps: ps.insert(ps.index(ce), perm)
    elif perm.endswith('→ View') and same: ps.insert(same[0], perm)  # an area's View leads that area's rights
    elif SFD in ps: ps.insert(ps.index(SFD), perm)
    else: ps.append(perm)
    if len(ps) > 2 and re.match(r' and (does not have|no) ', tail): tail = ',' + tail  # "has 'A', 'B' and 'C', and does not have 'D'"
    c['preconditions'][i] = pre + join_perms(ps) + tail
    log.append("Sign-in line: added '%s' (%s)." % (perm, why)); return True
def relabel_perm(c, old, new, log):
    i = signin_idx(c); s = c['preconditions'][i]
    if old in s:
        c['preconditions'][i] = s.replace(old, new); log.append("Sign-in line: '%s' renamed '%s', the role editor's own label." % (old, new))
def renumber_check(c):
    assert [b['step'] for b in c['expected']] == list(range(1, len(c['steps']) + 1)), (c['key'], [b['step'] for b in c['expected']], len(c['steps']))
def insert_step(c, after, text, results):
    """Insert a new step after step number `after` (0 = first)."""
    c['steps'].insert(after, text)
    for b in c['expected']:
        if b['step'] > after: b['step'] += 1
    c['expected'].append({'step': after + 1, 'results': list(results)}); c['expected'].sort(key=lambda b: b['step'])
    renumber_check(c)
def step_no(c, text):
    n = [i + 1 for i, s in enumerate(c['steps']) if s == text]; assert len(n) == 1, (c['key'], text, n); return n[0]
def res(c, n): return [b for b in c['expected'] if b['step'] == n][0]['results']
def set_res(c, n, results): [b for b in c['expected'] if b['step'] == n][0]['results'] = list(results)
def repl_step(c, old, new, log, why):
    n = step_no(c, old); c['steps'][n - 1] = new; log.append('Step %d: "%s" -> "%s" (%s).' % (n, old, new, why))
def repl_res(c, n, old, new, log, why):
    r = res(c, n); assert r.count(old) == 1, (c['key'], n, old, r); r[r.index(old)] = new
    log.append('Step %d result: "%s" -> "%s" (%s).' % (n, old, new, why))
def add_click(c, after_text, line_res, log):
    n = step_no(c, after_text); insert_step(c, n, 'Click "Add".', [line_res])
    log.append('New step %d \'Click "Add".\' after step %d, with its own result "%s"; later steps renumbered (S3-R13: today\'s New Purchase Order '
               'window; the design\'s New PO has "Add" above the parts table, so the line is in the PO only after "Add").' % (n + 1, n, line_res))
def split_open_parts(c, old, log):
    """'Open the work order and its Parts tab.' -> two steps (Rule 135)."""
    n = step_no(c, old); old_res = res(c, n)
    c['steps'][n - 1] = 'Open the work order.'; set_res(c, n, ['The work order opens.'])
    insert_step(c, n, 'Click the "Parts" tab.', old_res)
    log.append('Step %d "%s" split in two (Rule 135, one action per step): "Open the work order." (result "The work order opens.") and '
               '\'Click the "Parts" tab.\' (keeps the old result); later steps renumbered.' % (n, old))

# ---------------------------------------------------------------- per-case corrections beyond the role line
def fx_S3_02(c, L):
    add_click(c, 'Type 2 in "Quantity".', 'The "PR-S3-2 Hose" line, quantity 2, ' + ADD_RES, L)
    n = step_no(c, 'Click "Cancel".')
    repl_res(c, n, 'The part line still shows "PR-S3-2 Hose" with Quantity 2', 'The parts table still shows "PR-S3-2 Hose" with Quantity 2', L,
             'the line is in the parts table once added')
def fx_S3_03(c, L):
    add_click(c, 'Type 40.00 in the cost box of the line.', 'The "PR-S3-3 Filter" line, quantity 3, cost $40.00, Destination "Inventory", ' + ADD_RES, L)
def fx_S3_04(c, L):
    repl_res(c, 4, 'The row shows "PR-S3-4 Belt"', 'The part line shows "PR-S3-4 Belt"', L, 'plain words: it is the part line, not a table row')
    add_click(c, "Clear the line's Destination box so it is empty.", 'The "PR-S3-4 Belt" line, quantity 1, moves into the parts table with its Destination empty.', L)
    L.append('Judged against S3-R14/S3-R23: the case must save a PO holding a line with no destination, so the line is added with its Destination '
             'cleared (without "Add" the PO would have no parts and the confirmation would open for the wrong reason).')
def fx_row_to_line(c, L, part):
    repl_res(c, 4, 'The row shows "%s"' % part, 'The part line shows "%s"' % part, L, 'plain words: it is the part line, not a table row')
def fx_S3_06(c, L):
    fx_row_to_line(c, L, 'PR-S3-6 Clamp')
    add_click(c, 'In the Destination box, choose the work order for "PR-S3-6 Customer B".',
              'The "PR-S3-6 Clamp" line, quantity 1, moves into the parts table with the work order for "PR-S3-6 Customer B" as its Destination.', L)
    for who in ('B', 'A'):
        n = step_no(c, 'Open the work order for "PR-S3-6 Customer %s".' % who); old = res(c, n)
        set_res(c, n, ['The work order for "PR-S3-6 Customer %s" opens.' % who])
        insert_step(c, n, 'Click the "Parts" tab.', [r.replace('Its Parts tab', 'The Parts tab') for r in old])
        L.append('Step %d "Open the work order for "PR-S3-6 Customer %s"." now has its own result; new step %d \'Click the "Parts" tab.\' carries the '
                 'old result (the result was on the Parts tab with no step to reach it; Rule 135).' % (n, who, n + 1))
def fx_S3_07(c, L):
    fx_row_to_line(c, L, 'PR-S3-7 Hose')
    add_click(c, 'In the Destination box, choose the work order created for this test.',
              'The "PR-S3-7 Hose" line, quantity 1, moves into the parts table with the work order as its Destination.', L)
    split_open_parts(c, 'Open the work order and its Parts tab.', L)
def fx_S3_08(c, L):
    fx_row_to_line(c, L, 'PR-S3-8 Gasket')
    add_click(c, 'In the Destination box, choose the work order created for this test.',
              'The "PR-S3-8 Gasket" line, quantity 1, moves into the parts table with the work order as its Destination.', L)
    n = step_no(c, 'Click "Cancel" in the dialog.')
    repl_res(c, n, 'The "New Purchase Order" window still shows "PR-S3-8 Gasket" with the work order as its Destination',
             'The "New Purchase Order" window is still open and its parts table still shows "PR-S3-8 Gasket" with the work order as its Destination', L,
             'the line is in the parts table once added')
def fx_S3_09(c, L):
    fx_row_to_line(c, L, 'PR-S3-9 Hose')
    add_click(c, 'In the Destination box, choose the work order created for this test.',
              'The "PR-S3-9 Hose" line, quantity 1, moves into the parts table with the work order as its Destination.', L)
    split_open_parts(c, 'Open the work order and its Parts tab.', L)
def fx_S3_10(c, L):
    fx_row_to_line(c, L, 'PR-S3-10 Wiper')
    add_click(c, 'In the Destination box, choose the part sale created for this test.',
              'The "PR-S3-10 Wiper" line, quantity 2, moves into the parts table with the part sale as its Destination.', L)
    add_perm(c, SFD, L, "'Part sales' rights cannot exist without it and a part sale page opens only with it (cascade.ts:255-285, routes.ts:760-763)")
def fx_S3_11(c, L):
    fx_row_to_line(c, L, 'PR-S3-11 Hose')
    add_click(c, 'In the Destination box, choose the work order created for this test.',
              'The "PR-S3-11 Hose" line, quantity 1, moves into the parts table with the work order as its Destination.', L)
def fx_S3_52(c, L):
    repl_step(c, 'Type "PR-S3-52 Hose" in the part number box.', 'In the first part line, type "PR-S3-52 Hose" in the part number box.', L, 'says which box')
    repl_res(c, 5, 'The line shows "PR-S3-52 Hose"', 'Quantity reads 1', L, 'the quantity step\'s result repeated step 4\'s')
    add_click(c, 'Type 1 in "Quantity".', 'The "PR-S3-52 Hose" line, quantity 1, ' + ADD_RES, L)
def fx_S4_28(c, L):
    repl_step(c, 'Type "PR-S4-28 Filter" in the part number box of a new row.', 'In the first part line, type "PR-S4-28 Filter" in the part number box.', L,
              'the New Purchase Order window has a first part line, not a new row')
    repl_res(c, 1, 'The list opens', 'The Purchase Orders list opens', L, 'names the list')
    repl_res(c, 4, 'The row shows "PR-S4-28 Filter"', 'The part line shows "PR-S4-28 Filter"', L, 'plain words')
    repl_res(c, 5, 'The line shows "PR-S4-28 Filter"', 'Quantity reads 1', L, 'the quantity step\'s result repeated step 4\'s')
    add_click(c, 'Type 1 in "Quantity".', 'The "PR-S4-28 Filter" line, quantity 1, ' + ADD_RES, L)
    n = step_no(c, 'Click "Save & Close".')
    old = 'A failure message shows, no "Saved PO" message shows and the window keeps the entries'
    r = res(c, n); assert r == [old], r
    set_res(c, n, ['A failure message shows', 'No "Saved PO" message shows', 'The "New Purchase Order" window keeps the vendor and the "PR-S4-28 Filter" line'])
    L.append('Step %d result: one bullet holding three facts split into three bullets (one observable fact per bullet, Rule 117 fourteenth amendment).' % n)

def fx_finance_tab(c, L):
    if 'Open the Finance tab.' in c['steps']:
        repl_step(c, 'Open the Finance tab.', 'Click the "Finance" tab.', L, "the tab's own label, as a click")
def fx_S11(c, L):
    add_perm(c, INVV, L, 'the work order Finance tab shows only with it and See Financial Data (WorkOrderTabs.vue:108-110)')
    fx_finance_tab(c, L)
def fx_S14_18(c, L):
    add_perm(c, INVV, L, 'the work order Finance tab shows only with it and See Financial Data (WorkOrderTabs.vue:108-110)')
    add_perm(c, WOD, L, 'the Finance tab menu offers "Reopen Work Order" only with it (InvoiceActionBar.vue:823-829)')
    n = step_no(c, 'Reopen the work order from the Finance tab.')
    set_res(c, 2, ['The Finance tab opens on the closed work order and shows a ⋮ menu button.'])
    c['steps'][n - 1] = 'Click the ⋮ menu button on the Finance tab.'; set_res(c, n, ['A menu opens with "Reopen Work Order".'])
    insert_step(c, n, 'Click "Reopen Work Order".', ['A dialog asks to reopen the work order and has a "Reopen Work Order" button.'])
    insert_step(c, n + 1, 'Click "Reopen Work Order" in the dialog.', ['The dialog closes.', 'The work order is open again: it no longer shows as closed.'])
    L.append('Step 2 result rewritten to say what the tester sees ("a way to reopen it" was vague). Step %d "Reopen the work order from the Finance '
             'tab." bundled three actions; now three steps (Rule 135): \'Click the ⋮ menu button on the Finance tab.\', \'Click "Reopen Work Order".\', '
             '\'Click "Reopen Work Order" in the dialog.\', each with its own result (labels: closedRecordCopy.ts:13-18); later steps renumbered.' % n)
def fx_INV_042(c, L):
    relabel_perm(c, 'Invoicing and payments → Create & Edit', INVCE, L)
    add_perm(c, INVV, L, 'the part sale Finance tab shows only with it and See Financial Data (PartSaleTabs.vue:44-50)')
    add_perm(c, SFD, L, 'a part sale page opens only with it, its Finance tab needs it, and Part sales / Invoicing rights cannot exist without it '
             '(routes.ts:760-763, PartSaleTabs.vue:44-50, cascade.ts:255-285)')
    repl_step(c, 'Click "Create Invoice".', 'Click "Create invoice".', L, 'the button\'s own label (useWorkOrderFinishAction.ts:18)')
    repl_res(c, 2, 'The Finance tab opens and "Create Invoice" can be clicked.', 'The Finance tab opens and "Create invoice" can be clicked.', L, 'label')
    n = step_no(c, 'Click "Create invoice".'); r = res(c, n)
    keep = 'The customer invoice is created.'; moved = '"PR-INV-42 Mirror" still shows "Receive": its vendor receipt is still outstanding.'
    assert r == [keep, moved], r
    set_res(c, n, [keep]); insert_step(c, n, 'Click the "Parts" tab.', [moved])
    L.append('Step %d result "%s" was on the Parts tab with no step to reach it; new step %d \'Click the "Parts" tab.\' carries it (Rule 135).' % (n, moved, n + 1))
def fx_S15_26(c, L):
    add_perm(c, PLIV, L, 'steps 8-10 open the Parts Inventory list')
    add_perm(c, VHL, L, 'Part History opens only with it (V1-BASELINE.md §12, routes.ts:851-858)')
    repl_step(c, 'Open "Parts" → "Vendors" → "Purchase Orders".', 'Open the Purchase Orders list (Parts → Purchase Orders).', L,
              'the Parts left navigation has no "Vendors" group; Purchase Orders sits under "Supply Chain" (PartsLeftMenuNav.vue:98-132)')
    repl_res(c, 1, 'The PO is listed.', 'The Purchase Orders list opens and lists the PO for "PR-S15-26 Vendor".', L, 'says which list and which PO')
    repl_res(c, 3, 'The number shows.', '"Vendor Invoice #" reads "PR-S15-26-INV".', L, 'says what the tester sees')
    repl_step(c, 'Open "Parts" → "Inventory".', 'Click "Inventory" in the Parts left navigation.', L, 'the navigation\'s own words, one click')
    repl_step(c, 'Click the clock icon "Part History" on the row.', 'On the "PR-S15-26-A" row, click the "Part History" clock icon.', L, 'names the row')
    n = step_no(c, 'On the "PR-S15-26-A" row, click the "Part History" clock icon.')
    repl_res(c, n, 'Part History lists the receipt of 2.', 'Part History opens for "PR-S15-26-A" and lists the receipt of 2.', L, 'says the window opened')
def fx_INV_003(c, L):
    add_perm(c, VHL, L, 'Part History opens only with it (V1-BASELINE.md §12, routes.ts:851-858)')
def fx_INV_005_2(c, L):
    if not any(p in granted(c) for p in ('Work orders → Create & Edit', 'Work orders → Delete')): add_perm(c, WOV, L, "'Pick parts' cannot be ticked while 'Work orders → View' is off (WoSettingsRow.vue:149)")
    add_perm(c, PICK, L, 'the line\'s "Pick" button shows only with it (PartRequestActionButton.vue:74-81)')
def fx_S1_14(c, L):
    add_perm(c, INVCE, L, '"Create invoice" needs it and See Financial Data (useCreateInvoiceGate.ts:117-120)')
    repl_step(c, 'Create the invoice for the work order ("Create Invoice").', 'Create the invoice for the work order with "Create invoice".', L,
              'the button\'s own label (useWorkOrderFinishAction.ts:18)')
def fx_S8_05(c, L):
    add_perm(c, INVCE, L, '"Create invoice" needs it and See Financial Data (useCreateInvoiceGate.ts:117-120)')
    repl_step(c, 'Create the customer invoice for the work order.', 'Create the customer invoice for the work order with "Create invoice".', L,
              'names the button (useWorkOrderFinishAction.ts:18)')
def fx_split(old):
    return lambda c, L: split_open_parts(c, old, L)
def fx_S16_09(c, L):
    n = step_no(c, 'Choose "Cancel" in the confirmation.'); r = res(c, n)
    a, b = 'The "PR-S16-9 Radiator" row leaves the Receive tab.', 'On the work order the part shows the status "Received and Cancelled".'
    assert r == [a, b], r
    set_res(c, n, [a]); insert_step(c, n, 'Open the work order for "PR-S16-9 Customer".', ['The part "PR-S16-9 Radiator" shows the status "Received and Cancelled".'])
    L.append('Step %d result "%s" was on the work order with no step to open it; new step %d opens the work order and carries it (Rule 135).' % (n, b, n + 1))
def fx_S16_15(c, L):
    add_perm(c, WOV, L, 'the last step opens the work order')
    r = res(c, 2); b = 'The work order "PR-S16-15 Customer" still shows the part as not ordered.'; assert b in r, r
    r.remove(b); insert_step(c, 2, 'Open the work order for "PR-S16-15 Customer".', ['"PR-S16-15 Alternator" still shows "Auth To Order", not "Awaiting".'])
    L.append('Step 2 result "%s" was on the work order with no step to open it; new step 3 opens the work order and says what shows (Rule 135).' % b)
def fx_INV_018(c, L):
    i = signin_idx(c); s = c['preconditions'][i]; old = ', and the right to delete work orders.'
    assert s.endswith(old), s; c['preconditions'][i] = s[:-len(old)] + '.'
    add_perm(c, WOD, L, 'replaces "the right to delete work orders" with the role editor\'s own permission name')
def fx_relabel_inv(c, L):
    relabel_perm(c, 'Invoicing and payments → Create & Edit', INVCE, L)

CUSTOM = {
 'PR-S3-02': fx_S3_02, 'PR-S3-03': fx_S3_03, 'PR-S3-04': fx_S3_04, 'PR-S3-06': fx_S3_06, 'PR-S3-07': fx_S3_07, 'PR-S3-08': fx_S3_08,
 'PR-S3-09': fx_S3_09, 'PR-S3-10': fx_S3_10, 'PR-S3-11': fx_S3_11, 'PR-S3-52': fx_S3_52, 'PR-S4-28': fx_S4_28,
 'PR-S11-17': fx_S11, 'PR-S11-26': fx_S11, 'PR-S11-27': fx_S11, 'PR-S14-18': fx_S14_18, 'PR-INV-042': fx_INV_042,
 'PR-S15-26': fx_S15_26, 'PR-INV-003': fx_INV_003, 'PR-INV-005-2': fx_INV_005_2,
 'PR-S1-14': fx_S1_14, 'PR-S8-05': fx_S8_05,
 'PR-S3-12': fx_split('Open the work order and its Parts tab.'), 'PR-S3-14': fx_split('Open the work order and its Parts tab.'),
 'PR-S3-24': fx_split('Open the work order and its Parts tab.'), 'PR-S3-39': fx_split('Open the work order and its Parts tab.'),
 'PR-S3-42': fx_split('Open the work order and its Parts tab.'), 'PR-S3-47': fx_split('Open the work order and its Parts tab.'),
 'PR-S16-09': fx_S16_09, 'PR-S16-15': fx_S16_15, 'PR-INV-018': fx_INV_018,
 'PR-INV-065-2': fx_relabel_inv, 'PR-INV-066-5': fx_relabel_inv,
}
# Deliberately tests a user WITHOUT See Financial Data while the role has Order parts: that role cannot be saved today. Not changed; for the
# coordinator's decision.
DECISION = {
 'PR-INV-051': "The case tests receiving by a user without 'See Financial Data' whose role has 'Work orders → Order parts' (its Receive button and "
               "the work order Parts tab need Order parts). The role editor forces See Financial Data on with Order parts (PermissionEditor.vue:590-609, "
               "SV-8176), so this role cannot be saved. Becomes a PO question (S9-R1/S16-R5 say staff without See Financial Data can receive).",
 'PR-S3-15': "The case tests the vendor copy for a user without 'See Financial Data' (S16-R5 exception) and its role lists 'Work orders → Order "
             "parts', which no step uses (it only opens a PO and downloads vendor copies). That role cannot be saved (PermissionEditor.vue:590-609). "
             "Recommended: drop 'Work orders → Order parts' from its role (then the state exists and nothing else changes); otherwise a PO question.",
}
NO_ORDER_PARTS = {}  # role-set cases whose sign-in line does not grant Order parts (filled at run time)
STAGING_PICTURES = {'PR-INV-015', 'PR-INV-021', 'PR-INV-041-3', 'PR-INV-054-3', 'PR-INV-093'}

def text_of(c): return ' '.join(c['preconditions'] + c['steps'])
def mentions_tasks(c): return bool(re.search(r'\bTasks\b', text_of(c)))
def mentions_po(c):
    t = text_of(c)
    return bool(re.search(r'Purchase Orders|PO detail|work order\'s PO|PO\'s History|PO\'s ⋮|vendor invoice|Vendor Invoices|Open the PO|the PO from', t))

def fix(c):
    k = c['key']; L = []; L2 = []; sets = [s for s in ORDER if k in FS[s]]
    entry = {'fix_set': '+'.join(sets), 'changes': L, 'other_changes_rule134': L2, 'source_lines': list(c.get('basis') or [])}
    if k in DECISION:
        entry['unchanged_reason'] = DECISION[k]; entry['needs_decision'] = True; return entry
    ps = granted(c); excl = excluded_text(c)
    order_parts = 'Work orders → Order parts' in ps
    # named fixes first (main set changes go to L)
    if 'role' in sets or 'add' in sets:
        if order_parts and SFD not in ps:
            add_perm(c, SFD, L, 'the work order Parts tab and Receive need it with Order parts, and the role editor turns it on with Order parts '
                     '(WorkOrderTabs.vue:30-36, PermissionEditor.vue:590-609, SV-8176)')
        elif not order_parts and 'role' in sets:
            NO_ORDER_PARTS[k] = 'Its sign-in line does not grant \'Work orders → Order parts\' (Order parts appears only in what the role does not have), ' \
                                'so the See Financial Data fix does not apply.'
    if k in CUSTOM:
        target = L if (sets[0] in ('add', 'finance', 'parthistory', 'pick')) else L2
        CUSTOM[k](c, target)
    # Rule 134: the state the product allows / what the steps need
    ps = granted(c)
    if 'Work orders → Order parts' in ps and not any(p.startswith('Work orders → ') and p.split('→ ')[1] in ('View', 'Create & Edit', 'Delete') for p in ps) \
            and not any(p.startswith('Work order lines') for p in ps):
        add_perm(c, WOV, L2, "'Work orders → Order parts' cannot be ticked while 'Work orders → View' is off (WoSettingsRow.vue:149)")
    ps = granted(c)
    has_vom = any(p.startswith('Vendor and order management') for p in ps); has_pli = any(p.startswith('Part Library and Inventory') for p in ps)
    vom_excluded = "'Vendor and order management' rights" in excl or VOMV in excl
    if not has_vom and not vom_excluded:
        if mentions_tasks(c) and not has_pli:
            add_perm(c, VOMV, L2, 'the steps open Tasks, which needs it or Part Library and Inventory View (PRD S16-R11)')
        elif mentions_po(c):
            add_perm(c, VOMV, L2, 'the steps open a PO or the Purchase Orders list, which needs it (PRD S16-R1)')
    ps = granted(c)
    if any(p.startswith('Part sales') for p in ps) and SFD not in ps and SFD not in excl:
        add_perm(c, SFD, L2, "'Part sales' rights cannot exist without it (cascade.ts:255-285)")
    if k in STAGING_PICTURES:
        entry['staging_note'] = ('Before/after case on staging: its tester role on staging was made without See Financial Data (staging-before-2026-12-21/'
                                 'MANIFEST.json permissions list); the role must get See Financial Data and the before pictures be retaken before the TMS write '
                                 '(the coordinator is retaking them, PROJECT-STATE 22 Dec).')
    if not L and not L2:
        entry['unchanged_reason'] = NO_ORDER_PARTS.get(k, 'Read top to bottom against its PRD story; nothing found to change.')
    renumber_check(c)
    return entry

# ---------------------------------------------------------------- run on ALL and every worker file, identically
files = ['drafts/ALL-DRAFTS-2026-12-21.json'] + sorted('drafts/' + f for f in os.listdir(P + '/drafts') if f.startswith('DRAFTS-W') and f.endswith('.json'))
ALLD = json.load(open(P + '/' + files[0])); BY = {c['key']: c for c in ALLD}
LOG = {}; FIXED = {}
for k in KEYS:
    c = BY[k]; before = copy.deepcopy(c); LOG[k] = fix(c); FIXED[k] = c
    LOG[k]['changed'] = c != before
json.dump(ALLD, open(P + '/' + files[0], 'w'), indent=1, ensure_ascii=False)
seen = set()
for f in files[1:]:
    d = json.load(open(P + '/' + f)); L = d if isinstance(d, list) else d['cases']; m = 0
    for i, c in enumerate(L):
        if c.get('key') in FIXED:
            new = {x: copy.deepcopy(FIXED[c['key']][x]) for x in c}  # same fields as the worker copy (no _worker there)
            assert set(new) == set(c), (f, c['key'])
            if new != c: L[i] = new; m += 1
            seen.add(c['key'])
    if m: json.dump(d, open(P + '/' + f, 'w'), indent=1, ensure_ascii=False)
    print(f, m)
assert seen == set(KEYS), set(KEYS) - seen

# ---------------------------------------------------------------- proposals.json re-render for the changed keys
e = lambda s: html.escape(s or '', quote=False)
prop = json.load(open(P + '/authoring/proposals.json')); np = 0
for k, c in FIXED.items():
    if not LOG[k]['changed'] or k not in prop: continue
    f = prop[k]['fields']
    f['title'] = c['title']
    f['custom_preconds'] = '<ul>' + ''.join('<li>%s</li>' % e(p) for p in c['preconditions']) + '</ul>'
    f['custom_steps'] = '<ol>' + ''.join('<li>%s</li>' % e(s) for s in c['steps']) + '</ol>'
    f['custom_expected'] = ''.join('<p>Step %s:</p><ul>' % b['step'] + ''.join('<li>%s</li>' % e(r) for r in b['results']) + '</ul>' for b in c['expected']) \
        + '<p>%s</p>' % e(c['automation'])
    f['refs'] = c['refs']; prop[k]['held'] = c['held']; np += 1
json.dump(prop, open(P + '/authoring/proposals.json', 'w'), indent=1, ensure_ascii=False)
print('proposals re-rendered', np)
json.dump(LOG, open(H + '/FIX-LOG-145.json', 'w'), indent=1, ensure_ascii=False)
print('changed', sum(v['changed'] for v in LOG.values()), 'of', len(LOG))

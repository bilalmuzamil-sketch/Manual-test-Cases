#!/usr/bin/env python3
"""PO and Receiving (epic SV-13714, PRD 943128585 v146), 22 Dec 2026 - Rule 135: one UI action per step.

QA lead, 22 Dec 2026: "1. Yes, split them and write everything". Splits every draft step that bundles two UI actions, in the SOURCE
files the merge reads (drafts/DRAFTS-W*-2026-12-21.json), then the caller re-runs drafts/merge_drafts.py.

Each split step keeps exactly one "Step N:" result block: the result that belonged to the bundled step goes on the step whose action
produces it; an intermediate step gets a short observable result. Expected blocks are renumbered and every "step N" reference in the case
is renumbered too. Titles, preconditions (except step-number references) and quotes are not touched. Labels:
  - Parts navigation: the suite's own wording ('Click "Parts" in the top menu.' / '... in the Parts left navigation.').
  - Settings / Administration: ShopView repository labels (ProfileMenu.vue item "Settings"; AdminLeftMenuNav.vue "Settings",
    "Roles & Permissions", group "Integrations" > "QuickBooks", group "Imports" > "Inventory"; Settings.vue tab "Work Orders").
Idempotent: a second run finds nothing to split.  python3 split_steps.py [--dry]
Writes SPLIT-LOG.json / SPLIT-LOG.md next to this script and updates tms-2026-12-22/NEXT-WRITE-LIST.json."""
import sys, os, re, json, glob, copy

H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); P = os.path.abspath(W + '/../')
DRY = '--dry' in sys.argv

PARTS = ('Click "Parts" in the top menu.', ['The Parts page opens.'])
OPENS = {'Purchase Orders': 'The Purchase Orders list opens.', 'Vendor Invoices': 'The Vendor Invoices list opens.',
         'Inventory': 'The Inventory page opens.', 'Returns': 'The Returns page opens.', 'Vendors': 'The Vendors list opens.',
         'Tasks': 'Tasks opens.', 'Catalog': 'The Catalog page opens.'}
PROFILE = ('Click the profile button at the right end of the top bar.', ['The profile menu opens.'])
SETMENU = ('Click "Settings" in the profile menu.', ['The settings pages open with their left navigation.'])
REPEAT_PREFIX = re.compile(r'^(In browser \d+|In the (?:first|second) tab|In the admin browser)$')
PREFIX = re.compile(r'^((?:In browser \d+|In the (?:first|second) tab|In the admin browser|At the (?:first|second|third) location|'
                    r'As the test user|In your own company|On staging)), (.*)$')


def left(x, sc=False):
    if x == 'Tasks' or sc:
        return ('Click "%s" under "Supply Chain" in the Parts left navigation.' % x, [OPENS.get(x, 'The %s page opens.' % x)])
    return ('Click "%s" in the Parts left navigation.' % x, [OPENS.get(x, 'The %s page opens.' % x)])


def lc(s): return s[0].lower() + s[1:] if s and not s.startswith('"') else s
def uc(s): return s[0].upper() + s[1:]


# ---- explicit bundles: (key, original step text) -> [(new step, results or None = the original results)]
MANUAL = {
    ('PR-S2-32', 'Set Min to 30 and save the part.'): [('Type 30 in "Min".', ['"Min" reads 30.']), ('Save the part.', None)],
    ('PR-S6-08', 'Click the "Group By" chip and choose "Vendor".'): [('Click the "Group By" chip.', ['The Group By choices open.']),
                                                                    ('Choose "Vendor".', None)],
    ('PR-S6-50', 'Type "PR-S6-50 Filter" as the part number and choose it from the suggestions.'): [
        ('Type "PR-S6-50 Filter" as the part number.', ['"PR-S6-50 Filter" is offered in the suggestions.']),
        ('Choose "PR-S6-50 Filter" from the suggestions.', None)],
    ('PR-S6-58', 'Type "PR-S6-58 Hose" as the part number and choose the work order\'s "PR-S6-58 Hose".'): [
        ('Type "PR-S6-58 Hose" as the part number.', ['The work order\'s "PR-S6-58 Hose" is offered in the suggestions.']),
        ('Choose the work order\'s "PR-S6-58 Hose".', None)],
    ('PR-S6-77', 'Type "PR-S6-77 Filter" in "Part Number" and choose it from the suggestions.'): [
        ('Type "PR-S6-77 Filter" in "Part Number".', ['"PR-S6-77 Filter" is offered in the suggestions.']),
        ('Choose "PR-S6-77 Filter" from the suggestions.', None)],
    ('PR-S13-04', 'In QuickBooks, open the bills for "PR-S13-04 Napa" and "PR-S13-04 Fleet".'): [
        ('In QuickBooks, open the bill for "PR-S13-04 Napa".', ['QuickBooks shows a bill numbered "PR-S13-04-123" for "PR-S13-04 Napa" at $300.00.']),
        ('In QuickBooks, open the bill for "PR-S13-04 Fleet".', ['QuickBooks shows a separate bill numbered "PR-S13-04-123" for "PR-S13-04 Fleet" at $160.00.'])],
    ('PR-S16-22', 'Paste the copied address into the browser address bar and open it.'): [
        ('Paste the copied address into the browser address bar.', ['The copied address shows in the address bar.']), ('Press Enter.', None)],
    ('PR-S17-01', 'In QuickBooks, search for "PRS17-1-88501" and open the bill.'): [
        ('In QuickBooks, search for "PRS17-1-88501".', ['Exactly one bill numbered "PRS17-1-88501" is found, for "PR-S17-1 Vendor".']),
        ('Open the bill.', ['The bill shows the part line $120.00 on the mapped parts account, tax $6.00 on the mapped tax account and a total of $126.00.'])],
    ('PR-S17-02', 'In QuickBooks, search for "PRS17-2-88502" and open the bill.'): [
        ('In QuickBooks, search for "PRS17-2-88502".', ['The bill "PRS17-2-88502" is found.']), ('Open the bill.', None)],
    ('PR-S17-03', 'In QuickBooks, search for "7-3-ABCDEFGHIJKLMNOPQ" and open the bill.'): [
        ('In QuickBooks, search for "7-3-ABCDEFGHIJKLMNOPQ".', ['One bill is found with the number "7-3-ABCDEFGHIJKLMNOPQ".']),
        ('Open the bill.', ['The bill "7-3-ABCDEFGHIJKLMNOPQ" is for "PR-S17-3 Vendor", total $14.00.'])],
    ('PR-S17-16', 'In QuickBooks, search for "PRS17-16-88516" and open the bill.'): [
        ('In QuickBooks, search for "PRS17-16-88516".', ['There is one bill "PRS17-16-88516".']),
        ('Open the bill.', ['The bill\'s total is $274.00.', 'Its note lists both PO numbers: the work order PO and the inventory PO.'])],
    ('PR-S17-13', 'Make QuickBooks lose its reply to an export, then retry it.'): [
        ('Make QuickBooks lose its reply to an export.', ['The lost reply is set up.']), ('Retry the export.', None)],
    ('PR-S18-01', 'Type 3 and 1 in "Qty Received".'): [
        ('Type 3 in "Qty Received" for "PR-S18-1 Brake Pad".', ['"Qty Received" for "PR-S18-1 Brake Pad" reads 3.']),
        ('Type 1 in "Qty Received" for "PR-S18-1 Caliper".', None)],
    ('PR-S18-01', 'Click "Tax" and type 7.25.'): [('Click "Tax".', ['The "Tax" box can be typed in.']), ('Type 7.25.', None)],
    ('PR-S18-01', 'In Accounting Hub, open the bills and find "PRS18-1-88601".'): [
        ('In Accounting Hub, open the bills.', ['The Accounting Hub bills list opens.']), ('Find "PRS18-1-88601" in the bills list.', None)],
    ('PR-S18-03', 'Receive the PO with "Vendor Invoice #" "PRS18-3-88603" and choose "Save".'): [
        ('Choose "Receive" on the PO for "PR-S18-3 Vendor".', ['The receive screen opens.']),
        ('Type "PRS18-3-88603" in "Vendor Invoice #".', ['"Vendor Invoice #" shows "PRS18-3-88603".']),
        ('Type 1 in "Qty Received".', ['"Qty Received" reads 1.']),
        ('Choose "Save".', None)],
    ('PR-S18-09', 'Open Tasks and choose the "Drafts" button.'): [('Open "Tasks".', ['Tasks opens.']), ('Choose the "Drafts" button.', None)],
    ('PR-S13-63', 'Type 1 in "Qty Received" for the hose and leave its Cost box blank.'): [
        ('Type 1 in "Qty Received" for the hose.', ['The hose shows "Qty Received" 1.']),
        ('Leave the hose\'s Cost box blank.', ['The hose\'s Cost box shows "Cost missing".'])],
    ('PR-S17-19', 'In the QuickBooks sandbox, open the bills and vendor credits of "PR-S17-19 Vendor".'): [
        ('In the QuickBooks sandbox, open the bills of "PR-S17-19 Vendor".', ['Bill "PRS17-19-LEGACY" still totals $66.00.']),
        ('In the QuickBooks sandbox, open the vendor credits of "PR-S17-19 Vendor".', ['A separate vendor credit of $33.00 exists with "PRS17-19-LEGACY" in its memo.'])],
    ('PR-S18-22', 'In Accounting Hub, open the credit and the original bill.'): [
        ('In Accounting Hub, open the credit.', ['The credit shows −$60.00 on the same stock account as the original line.']),
        ('In Accounting Hub, open the original bill.', ['The original bill still totals $120.00.'])],
    ('PR-S18-29', 'Open the "Receive" tab of Tasks and search "PR-S18-29".'): [
        ('Open "Tasks".', ['Tasks opens.']), ('Click the "Receive" tab.', ['The Receive tab opens.']), ('Search "PR-S18-29".', None)],
    ('PR-INV-060', 'In QuickBooks, open the bill and the credit for this vendor.'): [
        ('In QuickBooks, open the bill for this vendor.', ['In QuickBooks, the bill is closed.']),
        ('In QuickBooks, open the credit for this vendor.', ['In QuickBooks, the credit is closed.'])],
    ('PR-S13-75', 'In QuickBooks, open the bills for both vendors.'): [
        ('In QuickBooks, open the bill for "PR-S13-75 Napa".', ['A bill of $300.00 shows.']),
        ('In QuickBooks, open the bill for "PR-S13-75 Fleet".', ['A separate bill of $160.00 shows.'])],
    ('PR-S1-80', 'Tick both rows.'): [('Tick the row of "PR-S1-80-ROTOR".', ['"PR-S1-80-ROTOR" is ticked.']),
                                      ('Tick the row of "PR-S1-80-PAD".', ['"PR-S1-80-PAD" is ticked.', 'The bar shows.'])],
    ('PR-S3-10', 'Open "Tasks" and the "Receive" tab.'): [('Open "Tasks".', ['Tasks opens.']), ('Click the "Receive" tab.', None)],
    ('PR-S6-72', 'Fill in the line: "Part Number" "PR-S6-72 Pad", "Description" "Brake pad", "Cost" 30.00, "Sell Price" 50.00, "Qty" 1.'): [
        ('Type "PR-S6-72 Pad" in "Part Number".', ['"Part Number" reads "PR-S6-72 Pad".']),
        ('Type "Brake pad" in "Description".', ['"Description" reads "Brake pad".']),
        ('Type 30.00 in "Cost".', ['"Cost" reads 30.00.']), ('Type 50.00 in "Sell Price".', ['"Sell Price" reads 50.00.']),
        ('Type 1 in "Qty".', None)],
    ('PR-S18-18', 'Delete vendor invoice "PRS18-18-88618" with "Delete Vendor Invoice" in its row ⋮ in Supply Chain › Vendor Invoices.'): [
        PARTS, left('Vendor Invoices', True),
        ('Open the ⋮ menu on the row "PRS18-18-88618".', ['The row menu opens and offers "Delete Vendor Invoice".']),
        ('Choose "Delete Vendor Invoice".', None)],
    ('PR-S6-25', 'Open the work order\'s PO from "Parts" and then "Purchase Orders".'): [
        PARTS, left('Purchase Orders'), ('Open the work order\'s PO from the list.', None)],
    ('PR-S13-92', 'Hover over the vendor, invoice number and invoice date fields.'): [
        ('Hover over the vendor field.', ['The vendor field is disabled with the tooltip "A delivery has already been paid. Delete payment before editing."']),
        ('Hover over the invoice number field.', ['The invoice number field is disabled with the tooltip "A delivery has already been paid. Delete payment before editing."']),
        ('Hover over the invoice date field.', ['The invoice date field is disabled with the tooltip "A delivery has already been paid. Delete payment before editing."'])],
    ('PR-S13-93', 'Hover over the vendor, invoice number and invoice date fields.'): [
        ('Hover over the vendor field.', ['The vendor field is disabled with the tooltip "This transaction is in a closed accounting period."']),
        ('Hover over the invoice number field.', ['The invoice number field is disabled with the tooltip "This transaction is in a closed accounting period."']),
        ('Hover over the invoice date field.', ['The invoice date field is disabled with the tooltip "This transaction is in a closed accounting period."'])],
}
# Reviewed by hand and NOT split (one UI action, or a reading/writing-down that is not a UI action, or not safely splittable):
NOT_SPLIT = {
    ('PR-S1-46', 4): 'one UI action (next page); noting the part number is reading, not a UI action (Rule 136 5a)',
    ('PR-S2-29', 5): 'one UI action (open the part); "look under Part Lifecycle" is reading',
    ('PR-S6-11', 5): 'one repeated key (Tab) with writing down; no second control', ('PR-S6-11', 10): 'same as step 5',
    ('PR-S6-82', 5): 'HELD case; the sources do not say whether the split is one control or two fields - splitting would invent a UI; '
                     'left for the PO answer that releases the case',
    ('PR-S8-01', 4): 'precondition-like action done as another user ("complete the job line"); the sources give no click path to split into',
    ('PR-S15-S08', 4): 'one screenshot', ('PR-S13-76', 8): 'one tick',
}

FIELD = re.compile(r'^Fill in the new line: "(?P<pn>[^"]+)", "(?P<desc>[^"]+)", (?P<rest>.*)\.$')


def fill_line(m):
    out = [('Type "%s" in "Part Number".' % m['pn'], ['"Part Number" reads "%s".' % m['pn']]),
           ('Type "%s" in "Description".' % m['desc'], ['"Description" reads "%s".' % m['desc']])]
    for part in [p.strip() for p in m['rest'].split(', ')]:
        k, v = part.split(' ', 1) if not part.startswith('sell price') else ('sell price', part[len('sell price '):])
        if k == 'destination':
            if v.startswith('"'):
                out.append(('Choose %s in "Destination".' % v, ['"Destination" reads %s.' % v]))
            else:
                out.append(('Choose %s in "Destination".' % v, ['"Destination" shows %s.' % v]))
        elif k == 'cost': out.append(('Type %s in "Cost".' % v, ['"Cost" reads %s.' % v]))
        elif k == 'sell price': out.append(('Type %s in "Sell Price".' % v, ['"Sell Price" reads %s.' % v]))
        elif k == 'quantity': out.append(('Type %s in "Qty".' % v, ['"Qty" reads %s.' % v]))
        else: raise ValueError('unknown field ' + part)
    out[-1] = (out[-1][0], None)
    return out


def on_parts(i, c):
    if i == 0: return any('Start on the Parts page' in p for p in c['preconditions'])
    return c['expected'][i - 1]['results'] == ['The Parts page opens.']


def on_tasks(i, c):
    if i == 0: return any(re.search(r'Start on (the )?(Tasks|"Tasks")', p) for p in c['preconditions'])
    prev, pres = c['steps'][i - 1], ' '.join(c['expected'][i - 1]['results'])
    return 'Tasks opens' in pres or bool(re.search(r'Tasks', prev) and re.search(r'\btab\b', prev) and 'Receive tab' in pres)


def nav(i, c, body):
    """Navigation paths -> list of (step, results|None) or None."""
    s = body
    m = (re.fullmatch(r'Open "Parts" and then "([^"]+)"\.', s) or re.fullmatch(r'Go to Parts → ([A-Z][\w ]+)\.', s)
         or re.fullmatch(r'[Oo]pen "Parts" → "([^"]+)"(?: from the left menu)?\.', s))
    if m: return [PARTS, left(m.group(1))]
    if re.fullmatch(r'[Oo]pen the Purchase Orders list \(Parts → Purchase Orders\)\.', s): return [PARTS, left('Purchase Orders')]
    m = re.fullmatch(r'[Oo]pen Supply Chain › (Vendor Invoices|Purchase Orders)\.', s)
    if m: return [PARTS, left(m.group(1), True)]
    m = re.fullmatch(r'[Oo]pen "([^"]+)" in Edit Inventory Part from Parts → Inventory\.', s)
    if m: return [PARTS, left('Inventory'), ('Click "%s" in the Inventory list to open Edit Inventory Part.' % m.group(1), None)]
    m = re.fullmatch(r'[Oo]pen "([^"]+)" (?:from|in) Parts → Inventory\.', s)
    if m: return [PARTS, left('Inventory'), ('Click "%s" in the Inventory list.' % m.group(1), None)]
    m = re.fullmatch(r'([Oo]pen the (?:[\w ]+ )?PO for "[^"]+") from Supply Chain › Purchase Orders\.', s)
    if m: return [PARTS, left('Purchase Orders', True), (uc(m.group(1)) + ' from the list.', None)]
    m = re.fullmatch(r'([Oo]pen (?:the held )?vendor invoice "[^"]+") from Supply Chain › Vendor Invoices\.', s)
    if m: return [PARTS, left('Vendor Invoices', True), (uc(m.group(1)) + ' from the list.', None)]
    m = re.fullmatch(r'(.+) in Supply Chain › Vendor Invoices\.', s)
    if m and not s.startswith('Delete '): return [PARTS, left('Vendor Invoices', True), (uc(m.group(1)) + '.', None)]
    if re.fullmatch(r'[Oo]pen "?Settings"? → "?Work Orders"?\.', s):
        return [PROFILE, SETMENU, ('Click "Settings" in the left navigation.', ['The Settings page opens.']), ('Click the "Work Orders" tab.', None)]
    if re.fullmatch(r'[Oo]pen Settings → Roles & Permissions\.', s):
        return [PROFILE, SETMENU, ('Click "Roles & Permissions" in the left navigation.', None)]
    if re.fullmatch(r'(?:[Oo]pen|[Gg]o to) Administration [›→] Integrations [›→] QuickBooks\.', s):
        return [PROFILE, SETMENU, ('Click "QuickBooks" under "Integrations" in the left navigation.', None)]
    if re.fullmatch(r'[Oo]pen Settings → "Imports" → "Inventory"\.', s):
        return [PROFILE, SETMENU, ('Click "Inventory" under "Imports" in the left navigation.', None)]
    if re.fullmatch(r'(?:Go to Returns → Credits|Open Returns › Credits|Go to "Returns" and open "Credits")\.', s):
        return [PARTS, left('Returns'), ('Open "Credits".', None)]
    m = re.fullmatch(r'[Oo]pen the "([^"]+)" tab (on "Tasks"|of Tasks under Supply Chain)\.', s)
    if m:
        if on_tasks(i, c): return None
        first = 'Open "Tasks".' if m.group(2) == 'on "Tasks"' else 'Open Tasks under Supply Chain.'
        return [(first, ['Tasks opens.']), ('Click the "%s" tab.' % m.group(1), None)]
    return None


def split_step(i, c):
    s = c['steps'][i]; k = c['key']
    if (k, s) in MANUAL: return copy.deepcopy(MANUAL[(k, s)]), 'manual'
    m = FIELD.match(s)
    if m: return fill_line(m), 'fill-in line'
    stag = ''
    body = s
    if s.endswith(' on staging.'): body = s[:-len(' on staging.')] + '.'; stag = 'On staging'
    pm = PREFIX.match(body); prefix = ''
    if pm: prefix, body = pm.group(1), uc(pm.group(2))
    out = nav(i, c, body)
    if not out: return None, None
    if out[0] == PARTS and on_parts(i, c) and not prefix and not stag: out = out[1:]
    pre = prefix or stag
    if pre:
        rep = bool(REPEAT_PREFIX.match(pre))
        out = [((pre + ', ' + lc(t)) if (j == 0 or rep) else t, r) for j, (t, r) in enumerate(out)]
    return out, 'navigation path'


def renumber_refs(text, mp):
    return re.sub(r'\b([Ss]tep) (\d+)\b', lambda m: '%s %d' % (m.group(1), mp.get(int(m.group(2)), int(m.group(2)))), text)


def process(c):
    if c.get('remove') or len(c['steps']) != len(c['expected']): return None
    new_steps, new_exp, changes, mp = [], [], [], {}
    for i, s in enumerate(c['steps']):
        out, why = split_step(i, c)
        orig = c['expected'][i]['results']
        if out and len(out) > 1:
            changes.append({'step': i + 1, 'before': s, 'before_results': orig, 'why': why,
                            'after': [t for t, _ in out], 'after_results': [r if r is not None else orig for _, r in out]})
            for t, r in out:
                new_steps.append(t); new_exp.append(list(r) if r is not None else list(orig))
            mp[i + 1] = len(new_steps)          # a reference to the old step points at the step that carries its result
        else:
            new_steps.append(s); new_exp.append(list(orig)); mp[i + 1] = len(new_steps)
    if not changes: return None
    c['steps'] = [renumber_refs(s, mp) for s in new_steps]
    c['expected'] = [{'step': n + 1, 'results': [renumber_refs(r, mp) for r in rs]} for n, rs in enumerate(new_exp)]
    pre_before = list(c['preconditions'])
    c['preconditions'] = [renumber_refs(p, mp) for p in c['preconditions']]
    if c.get('hold_reason'): c['hold_reason'] = renumber_refs(c['hold_reason'], mp)
    for b, s in zip(c['expected'], c['steps']): assert b['results'], (c['key'], s)
    return {'key': c['key'], 'held': bool(c.get('held')), 'no_manual': bool(c.get('no_manual')), 'changes': changes,
            'steps_before': len(mp), 'steps_after': len(new_steps), 'step_map': mp,
            'parts': {'title': 'CONFIRMED', 'preconditions': 'CHANGED (step reference renumbered)' if pre_before != c['preconditions'] else 'CONFIRMED',
                      'steps': 'CHANGED', 'expected': 'CHANGED (renumbered, one Step N: block per step)', 'automation': 'CONFIRMED',
                      'refs': 'CONFIRMED', 'pictures': 'CONFIRMED', 'folder': 'CONFIRMED'}}


def main():
    log = []
    for f in sorted(glob.glob(P + '/drafts/DRAFTS-W*-2026-12-21.json')):
        raw = open(f).read(); d = json.loads(raw)
        cases = d if isinstance(d, list) else d.get('drafts', d.get('cases'))
        n = 0
        for c in cases:
            r = process(c)
            if r: r['file'] = os.path.basename(f); log.append(r); n += 1
        if n and not DRY:
            out = json.dumps(d, indent=1, ensure_ascii=False) + ('\n' if raw.endswith('\n') else '')
            open(f, 'w').write(out)
        print(os.path.basename(f), 'cases split:', n)
    # NEXT-WRITE-LIST: every split case that exists in TMS is an update with pass "Rule 135 split"
    WL = W + '/NEXT-WRITE-LIST.json'; wl = json.load(open(WL))
    ids = json.load(open(P + '/tms-2026-12-21/write-result-2026-12-21.json'))['cases']
    by = {x['key']: x for x in wl['cases']}
    allc = {}
    for f in sorted(glob.glob(P + '/drafts/DRAFTS-W*-2026-12-21.json')):
        d = json.load(open(f)); cases = d if isinstance(d, list) else d.get('drafts', d.get('cases'))
        allc.update({c['key']: c for c in cases})
    added = []
    for r in log:
        k = r['key']; c = allc[k]
        if k in by:
            if 'Rule 135 split' not in by[k]['passes']: by[k]['passes'].append('Rule 135 split')
            continue
        tid = c.get('tms_id') or ids.get(k)
        if not tid: raise SystemExit('split case %s has no TMS id and is not in the write list' % k)
        e = {'key': k, 'action': 'update', 'tms_id': tid, 'folder_path': c['folder_path'], 'title': c['title'], 'held': bool(c.get('held')),
             'hold_reason': c.get('hold_reason') or None, 'passes': ['Rule 135 split']}
        wl['cases'].append(e); by[k] = e; added.append(k)
    wl['counts'] = {'create': sum(x['action'] == 'create' for x in wl['cases']), 'update': sum(x['action'] == 'update' for x in wl['cases']),
                    'total': len(wl['cases']), 'held': sum(bool(x['held']) for x in wl['cases'])}
    wl['what'] = wl['what'].split(' Rule 135 split (22 Dec 2026):')[0] + (
        ' Rule 135 split (22 Dec 2026): every case whose step bundled two UI actions was split into one action per step '
        '(tms-2026-12-22/split-steps/SPLIT-LOG.md); split cases already in TMS and not otherwise listed were added as updates.')
    if not DRY: json.dump(wl, open(WL, 'w'), indent=1, ensure_ascii=False)
    summ = {'date': '2026-12-22', 'feature_squad': 'PO and Receiving', 'rule': 'Rule 135 (one action per step), QA lead 22 Dec 2026 "1. Yes, split them"',
            'cases_split': len(log), 'steps_split': sum(len(r['changes']) for r in log),
            'by_kind': {k: sum(1 for r in log for ch in r['changes'] if ch['why'] == k) for k in ('navigation path', 'manual', 'fill-in line')},
            'held_cases_split': sum(r['held'] for r in log), 'developer_cases_split': sum(r['no_manual'] for r in log),
            'added_to_write_list': added, 'write_list_counts': wl['counts'],
            'reviewed_not_split': [{'key': k, 'step': s, 'why': w} for (k, s), w in NOT_SPLIT.items()], 'cases': log}
    if not DRY:
        json.dump(summ, open(H + '/SPLIT-LOG.json', 'w'), indent=1, ensure_ascii=False)
        with open(H + '/SPLIT-LOG.md', 'w') as fh:
            fh.write('# PO and Receiving - Rule 135 split log (22 Dec 2026)\n\n')
            fh.write('QA lead, 22 Dec 2026: "1. Yes, split them and write everything". One UI action per step; each step keeps one "Step N:" '
                     'result; the result of a bundled step stays on the step whose action produces it; intermediate steps get a short observable '
                     'result. Nothing else in a case changes except step-number references (Rule 134 per-part record in SPLIT-LOG.json).\n\n')
            fh.write('- Cases split: %d (held %d, developer-only %d); steps split: %d %s\n' % (
                summ['cases_split'], summ['held_cases_split'], summ['developer_cases_split'], summ['steps_split'], summ['by_kind']))
            fh.write('- Added to NEXT-WRITE-LIST.json as updates: %d; write list now %s\n' % (len(added), wl['counts']))
            fh.write('- Coverage (Rule 155): no step and no result was removed; every original result is kept word for word on the step that '
                     'produces it, except where one bundled result described two separate actions and was divided between them (listed below with before/after).\n\n')
            fh.write('## Reviewed by hand and not split\n\n')
            for x in summ['reviewed_not_split']: fh.write('- %s step %s: %s\n' % (x['key'], x['step'], x['why']))
            fh.write('\n## Every case changed (before -> after)\n\n')
            for r in log:
                fh.write('### %s%s (steps %d -> %d)\n\n' % (r['key'], ' [held]' if r['held'] else '', r['steps_before'], r['steps_after']))
                for ch in r['changes']:
                    fh.write('- step %d (%s): `%s` => %s\n' % (ch['step'], ch['why'], ch['before'], ' | '.join(ch['before_results'])))
                    for t, rs in zip(ch['after'], ch['after_results']): fh.write('  - `%s` => %s\n' % (t, ' | '.join(rs)))
                fh.write('\n')
    print('cases split', summ['cases_split'], 'steps', summ['steps_split'], summ['by_kind'], '| added to write list', len(added), '| counts', wl['counts'])


if __name__ == '__main__':
    main()

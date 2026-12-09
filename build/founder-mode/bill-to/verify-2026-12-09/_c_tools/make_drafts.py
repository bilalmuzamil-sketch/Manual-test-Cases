import json, re, html
VF = '/home/user/Manual-test-Cases/build/founder-mode/bill-to/verify-2026-12-09/'
SHOT = 'build/founder-mode/bill-to/verify-2026-12-09/design-current/project/shots/'
d = {c['id']: c for c in json.load(open(VF + 'tms-live-2026-12-09.json'))}
AUTO = 'AUTOMATION: Not available on Build to test Yet - Last checked 12/9/2026'
DESIGN_FOLDER = 'Founder Mode (September 2026) > Bill To > Design — how it looks'
def txt(s): return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()
def parse(c):
    pre = c['preconditions']; body = pre.split('<p><strong>Attached pictures')[0]
    pres = [txt(x) for x in re.findall(r'<li>(.*?)</li>', body, re.S)]
    pics = re.findall(r'alt="([^"]+\.png)"', pre)
    steps = [txt(x) for x in re.findall(r'<li>(.*?)</li>', c['steps'], re.S)]
    exp = []
    for m in re.finditer(r'<strong>Step (\d+):</strong></p><ul>(.*?)</ul>', c['expected'], re.S):
        exp.append({'step': int(m.group(1)), 'results': [txt(x) for x in re.findall(r'<li>(.*?)</li>', m.group(2), re.S)]})
    return pres, steps, exp, pics
drafts = []
def upd(tid, edit, per_part, basis):
    c = d[tid]; pres, steps, exp, pics = parse(c)
    title = c['title']
    title, pres, steps, exp, pics = edit(title, pres, steps, exp, pics)
    drafts.append({'key': f'UPD-{tid}', 'action': 'update', 'tms_id': tid, 'section_id': c['section_id'],
                   'owner_format': 'ours (Bill To shape; created_by 4)', 'title': title, 'preconditions': pres,
                   'steps': steps, 'expected': exp, 'automation': AUTO, 'refs': c['refs'],
                   'pictures': [SHOT + p for p in pics], 'held': False, 'hold_reason': '', 'basis': basis,
                   'per_part': per_part})
def replace_in(lst, old, new):
    i = [k for k, x in enumerate(lst) if old in x]
    assert len(i) == 1, (old, lst)
    lst[i[0]] = lst[i[0]].replace(old, new) if new is not None else lst[i[0]]
    return i[0]
SF_NOTE = ('In the attached after pictures the new column\'s heading reads "Service For". That word is out of date: the heading to expect '
           'is "Customer", as in the results below. Use the pictures for the column\'s place and text style only.')
# 1. 10005401
def e1(title, pres, steps, exp, pics):
    pres.append(SF_NOTE)
    r = exp[1]['results']
    r[0] = 'The column headings read Date, Type, No., Customer, Memo, Total, Balance, Status, Action, in that order. The Customer column sits right after No., where the attached after pictures show the new column.'
    return title, pres, steps, exp, pics
upd(10005401, e1, {'title': 'CONFIRMED', 'preconditions': 'CHANGED (note: the pictures\' heading reads "Service For")', 'steps': 'CONFIRMED',
    'results': 'CHANGED (step 2 bullet 1 no longer says "as in the picture" for the heading words)', 'pictures': 'CONFIRMED (same three)',
    'refs': 'CONFIRMED', 'automation': 'CHANGED (Last checked 12/9/2026)'},
    'PRD v27 S10-R6 ("a "Customer" column naming the customer the work was for"), S10-N1; design GettingPaid board caption "New column after No.: header "Customer" ... Renamed from "Service For""; '
    'the current pictures after-p5-aj-invoices.png, after-p5-valders-invoices-all.png, after-p5-aj-rows-selected.png (changed after 1 Dec 2026) read "Service For". The case follows the PRD; QUESTIONS-C.md question 1.')
# 2. 10005431
def e2(title, pres, steps, exp, pics):
    pres.append(SF_NOTE)
    return title, pres, steps, exp, pics
upd(10005431, e2, {'title': 'CONFIRMED', 'preconditions': 'CHANGED (note: the pictures\' heading reads "Service For")', 'steps': 'CONFIRMED',
    'results': 'CONFIRMED (already say "Customer column")', 'pictures': 'CONFIRMED', 'refs': 'CONFIRMED', 'automation': 'CHANGED (Last checked 12/9/2026)'},
    'PRD v27 S10-R6, S10-N1; tech plan rev 4 section 5 "has_service_customer_rows (ignores search, follows Open only)" (question 20 withdrawn 1 Dec 2026 as settled by it); '
    'current pictures read "Service For": QUESTIONS-C.md question 1.')
# 3. 10005429
def e3(title, pres, steps, exp, pics):
    pres.append('The estimate in the attached after picture still prints an older full-width "SERVICE FOR" strip under its addresses. '
                'That document layout was replaced and is not part of this test: compare only the banner, the "Credit Hold" pill and the Finance toolbar.')
    return title, pres, steps, exp, pics
upd(10005429, e3, {'title': 'CONFIRMED', 'preconditions': 'CHANGED (note: ignore the out-of-date "SERVICE FOR" strip in the picture)', 'steps': 'CONFIRMED',
    'results': 'CONFIRMED (PRD v27 S7-R6 banner place; design caption "The toolbar ... sits where it does in production")', 'pictures': 'CONFIRMED',
    'refs': 'CONFIRMED', 'automation': 'CHANGED (Last checked 12/9/2026)'},
    'PRD v27 S7-R6, S7-R11; design Blocked board "This build Finance" (after-p3-credit-hold-finance.png still shows the "SERVICE FOR" band that design page 4 says was replaced: "The layout replaces the earlier full-width Customer band."); PRD v27 S8-R1/S8-R2 (Customer block, no band).')
# 4. 10005389
def e4(title, pres, steps, exp, pics):
    replace_in(pres, 'Open the attached picture', None)
    k = [i for i, x in enumerate(pres) if x.startswith('Open the attached picture')][0]
    pres[k] = 'Open the attached pictures v6-legacy-invoice-4-paid-by-other-remit.png, after-p4-legacy-postal-together.png, before-p4-legacy-invoice-billed-to-other.png at 100% zoom beside the screen.'
    pres.append('The first picture was made before the address fix: its Customer block prints no comma before the postal code and its Bill To block splits the postal code over two lines. '
                'Use it for the row\'s three blocks and their alignment; use after-p4-legacy-postal-together.png for how the city, province and postal code lines print.')
    r = exp[1]['results']
    r[-1] = ('The Customer block\'s city, province or state and postal or ZIP code print in the same format and with the same commas as the Bill To block\'s, '
             'as in after-p4-legacy-postal-together.png; in both blocks the province or state and the postal or ZIP code sit together on one line.')
    pics.insert(1, 'after-p4-legacy-postal-together.png')
    return title, pres, steps, exp, pics
upd(10005389, e4, {'title': 'CONFIRMED', 'preconditions': 'CHANGED (picture line lists the new picture; note on the older picture)', 'steps': 'CONFIRMED',
    'results': 'CHANGED (step 2 last bullet: format of the city, province and postal code lines, and S8-R3a)', 'pictures': 'CHANGED (after-p4-legacy-postal-together.png added; the other two kept)',
    'refs': 'CONFIRMED (SV-12310, SV-12309 S8-R2 S8-R3 S8-R4 S8-R6 S8-R7 S7-R1)', 'automation': 'CHANGED (Last checked 12/9/2026)'},
    'PRD v27 S8-R3 ("in the same format as the Bill To block"), S8-R3a ("the province or state and the postal or ZIP code stay together on one line"); design ServiceFor board row "Province and postal code never split" (2 Dec 2026): "The Customer block\'s city line now reads like the Bill To\'s"; '
    'v6-legacy-invoice-4-paid-by-other-remit.png (25 Nov) predates that fix.')
# 5-7. reverse warning pictures in title case
TC_NOTE = ('The attached picture shows the buttons as "Open Payments" and "Close", with only the first letters in capitals. Expect them in capitals, as the results say; '
           'use the picture for the window\'s place, its words\' layout and the button styles.')
def e5(title, pres, steps, exp, pics):
    pres.append(TC_NOTE)
    return title, pres, steps, exp, pics
for tid in (10005405, 10005406, 10005408):
    upd(tid, e5, {'title': 'CONFIRMED', 'preconditions': 'CHANGED (note: the picture shows the buttons in title case)', 'steps': 'CONFIRMED',
        'results': 'CONFIRMED (capitals, PRD v27 S11-R6)', 'pictures': 'CONFIRMED', 'refs': 'CONFIRMED', 'automation': 'CHANGED (Last checked 12/9/2026)'},
        'PRD v27 S11-R5, S11-R6 ("The window shows its buttons in capitals, as it does today."), section 8 M6; tech plan rev 4 ("Open Payments" (uppercase); accepted item 12 "Reverse Warning capitals"); '
        'design GettingPaid row "Reversing a paid invoice" pictures in title case. Question 18 was withdrawn 1 Dec 2026 as settled by the PRD (questions-withdrawn-2026-12-01/Q18-row18-verbatim-2026-12-01.json).')
# 8. 10005372
def e8(title, pres, steps, exp, pics):
    k = [i for i, x in enumerate(pres) if x.startswith('Start on the work order page')][0]
    pres.insert(k, 'Know the Counter Sale customer\'s full name (the system customer walk-ins are invoiced to), and make sure no other customer\'s name contains it.')
    replace_in(steps, 'first word of the Counter Sale customer', None)
    steps[-1] = 'Replace the text with the Counter Sale customer\'s full name.'
    return title, pres, steps, exp, pics
upd(10005372, e8, {'title': 'CONFIRMED', 'preconditions': 'CHANGED (Counter Sale full name known; no other customer name contains it, so step 4 has a control)', 'steps': 'CHANGED (step 4 types the full name, not the first word)',
    'results': 'CONFIRMED (PRD v27 S3-R3 "except Counter Sale", S3-R4, S1-N5)', 'pictures': 'CONFIRMED', 'refs': 'CONFIRMED', 'automation': 'CHANGED (Last checked 12/9/2026)'},
    'PRD v27 S3-R3, S3-R4, S1-N5; design Blocked board "Counter Sale not offered": "Typing "Gennadiy" in Bill To leaves only "Buda Truck Repair (this customer)"". '
    'Lesson L-15: the first word of the Counter Sale name (for example "Counter") can match other customers, which would fail the step for the wrong reason.')
# ---- NEW design cases: province and postal code together on the other documents (PRD v27 S8-R3a, S8-R8)
ADDR_C = 'with Address 1 "8237 Brittney Divide Industrial Park Access Road", city "Port Peterchester Heights North", province British Columbia, postal code "P5H 7C4"'
ADDR_P = 'with Address 1 "4100 South Lake Tahoe Boulevard Building C", city "South Lake Tahoe Junction Crossing", state California, ZIP code "96150-1234"'
def res_pc(cust, pay):
    return [f'In the Customer block, "British Columbia" and "P5H 7C4" print together on one line, with no line break inside or between them. Where the address is too long for one line, it breaks before "British Columbia".',
            f'In the Bill To block, "California" and "96150-1234" print together on one line, with no line break inside or between them.']
def new(key, title, pres, steps, exp, pics, refs, basis):
    assert len(title) <= 80 and ';' not in title and title.startswith('Design: ')
    drafts.append({'key': key, 'action': 'create', 'tms_id': None, 'section_id': 10000165, 'folder_path': DESIGN_FOLDER,
                   'owner_format': 'ours (Bill To shape)', 'title': title, 'preconditions': pres, 'steps': steps, 'expected': exp,
                   'automation': AUTO, 'refs': refs, 'pictures': [SHOT + p for p in pics], 'held': False, 'hold_reason': '', 'basis': basis})
BASIS = ('PRD v27 S8-R3a: "In every address block, on both designs, the province or state and the postal or ZIP code stay together on one line; a long address wraps before them, never inside them."; '
         'S8-R8: "The layout applies to the modern and legacy invoice and estimate, the part sale invoice and the batch invoice."; '
         'design ServiceFor board, row "Province and postal code never split": "The same rule covers Remit Payment To, the shop address, estimates, part sales and batch." '
         '(the shop address part is QUESTIONS-C.md question 3; Remit Payment To is covered by 10005478 and 10005479). Gap: only invoices had a case.')
new('NEW-D-88', 'Design: Legacy estimate keeps the province and postal code on one line',
    ['Sign in as a user whose role has \'Work orders → Create & Edit\', \'Invoicing & payments → View\' and \'See Financial Data\'.',
     'Make sure the organization\'s document design setting (the setting that switches invoices and estimates between the modern and legacy layouts) is legacy.',
     f'Have a customer created for this test, "BT-D-88 Customer", {ADDR_C}, and an asset "BT-D-88 Unit".',
     f'Have a customer created for this test, "BT-D-88 Payer", {ADDR_P}.',
     'Have work order BT-D-88 for "BT-D-88 Customer" on "BT-D-88 Unit" with "BT-D-88 Payer" picked as its Bill To, with one approved line, not invoiced, so it has an estimate.',
     'Open the attached picture after-p4-legacy-postal-together.png at 100% zoom beside the screen. It shows an invoice; the estimate\'s address blocks print the same way.'],
    ['Open work order BT-D-88\'s Finance tab.', 'Click the print icon on the Finance tab.'],
    [{'step': 1, 'results': ['The Finance tab shows the estimate.']},
     {'step': 2, 'results': ['The estimate prints "Customer" with "BT-D-88 Customer" on the left and "Bill To" with "BT-D-88 Payer" in the middle.'] + res_pc('BT-D-88 Customer', 'BT-D-88 Payer')}],
    ['after-p4-legacy-postal-together.png'], 'SV-12310 (S8-R3a S8-R3 S8-R8)', BASIS)
new('NEW-D-89', 'Design: Modern part sale invoice keeps the province and postal code on one line',
    ['Sign in as a user whose role has \'Part sales → Create & Edit\', \'Invoicing & payments → View\' and \'See Financial Data\'.',
     'Make sure the organization\'s document design setting (the setting that switches invoices and estimates between the modern and legacy layouts) is modern.',
     f'Have a customer created for this test, "BT-D-89 Customer", {ADDR_C}.',
     f'Have a customer created for this test, "BT-D-89 Payer", {ADDR_P}.',
     'Have part sale BT-D-89 for "BT-D-89 Customer", with no vehicle, with "BT-D-89 Payer" picked as its Bill To, invoiced.',
     'Open the attached pictures after-p4-modern-postal-together.png, v5-modern-partsale-4-paid-by-other-remit.png at 100% zoom beside the screen. The first shows how the lines print; the second shows the part sale\'s address row (its addresses are short, so they do not wrap).'],
    ['Open part sale BT-D-89\'s Finance tab.', 'Click the print icon on the Finance tab.'],
    [{'step': 1, 'results': ['The Finance tab shows the invoice.']},
     {'step': 2, 'results': ['The "CUSTOMER" box names "BT-D-89 Customer" and the "BILL TO" box names "BT-D-89 Payer".'] + res_pc('BT-D-89 Customer', 'BT-D-89 Payer')}],
    ['after-p4-modern-postal-together.png', 'v5-modern-partsale-4-paid-by-other-remit.png'], 'SV-12310 (S8-R3a S8-R3 S8-R8)', BASIS)
new('NEW-D-90', 'Design: Batch invoice keeps the province and postal code on one line',
    ['Sign in as a user whose role has \'Customers → View\', \'View and Manage AP/AR Data\', \'Work orders → Create & Edit\', \'Invoicing & payments → View\' and \'See Financial Data\'.',
     f'Have a customer created for this test, "BT-D-90 Customer", {ADDR_C}, and an asset "BT-D-90 Unit".',
     f'Have a customer created for this test, "BT-D-90 Payer", {ADDR_P}.',
     'Have work order BT-D-90 for "BT-D-90 Customer" on "BT-D-90 Unit" with "BT-D-90 Payer" picked as its Bill To, invoiced and unpaid.',
     'Open the attached picture after-p4-legacy-postal-together.png at 100% zoom beside the screen. It shows a single invoice; the batch invoice\'s address blocks print the same way.'],
    ['Open the customer page of "BT-D-90 Payer".', 'Click its Invoices tab.', 'Tick work order BT-D-90\'s invoice.', 'Print the ticked invoices as one batch invoice.'],
    [{'step': 1, 'results': ['The customer page of "BT-D-90 Payer" opens.']},
     {'step': 2, 'results': ['Work order BT-D-90\'s invoice is listed.']},
     {'step': 3, 'results': ['Work order BT-D-90\'s invoice is ticked.']},
     {'step': 4, 'results': ['The batch invoice\'s page for work order BT-D-90 prints "Customer" with "BT-D-90 Customer" and "Bill To" with "BT-D-90 Payer".'] + res_pc('BT-D-90 Customer', 'BT-D-90 Payer')}],
    ['after-p4-legacy-postal-together.png'], 'SV-12310 (S8-R3a S8-R3 S8-R8)', BASIS)
# ---- self-check
probs = []
for x in drafts:
    if len(x['title']) > 80 or ';' in x['title'] or not x['title'].startswith('Design: '): probs.append((x['key'], 'title'))
    if len(x['steps']) != len(x['expected']) or [e['step'] for e in x['expected']] != list(range(1, len(x['steps']) + 1)): probs.append((x['key'], 'steps vs results'))
    blob = json.dumps(x, ensure_ascii=False)
    if re.search(r'[<>]', ' '.join(x['preconditions'] + x['steps'] + [r for e in x['expected'] for r in e['results']])): probs.append((x['key'], 'angle bracket'))
    if re.search(r'\b1000\d{4}\b', ' '.join(x['preconditions'] + x['steps'] + [r for e in x['expected'] for r in e['results']])): probs.append((x['key'], 'case id in tester text'))
    if re.search(r'(?i)\b(wrong|mistake|error by|fault of|blame)\b', ' '.join(x['preconditions'])): probs.append((x['key'], 'blame word'))
    if any(' and click ' in s or ' then ' in s for s in x['steps']): probs.append((x['key'], 'bundled step'))
    if 'mark this test Blocked' in blob: probs.append((x['key'], 'Blocked line'))
json.dump({'created': '2026-12-09, worker C (Bill To full source verification, scope C: Design — how it looks)',
           'schema': 'see slack-2026-12-08/DRAFTS.json; automation is the last line; pictures are file names in design-current/project/shots',
           'self_check': probs or 'passed: titles <= 80 with "Design: " and no semicolons; steps = result blocks; AUTOMATION last; no angle brackets; no case ids in tester text; no bundled steps; no blame words',
           'new': drafts}, open(VF + 'DRAFTS-C.json', 'w'), indent=1, ensure_ascii=False)
print(len(drafts), probs)

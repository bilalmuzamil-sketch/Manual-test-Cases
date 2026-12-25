#!/usr/bin/env python3
"""new_tester_report.py — Rule 175: the report the QA lead gets EVERY time words are added to tests so that a new tester can run them; he passes it on to the Build verification session.
It compares the text before (JSON files <id>-before*.json with preconditions/steps/expected, the oldest one per test) with the text that is in the TMS library now, says what kind of gap each added line closes and why it stands
where it stands, and whether the present text has been run again and passed (build/corrected-cases.json, Rule 173).
Usage: python3 new_tester_report.py --before <folder> --title "<feature>" --run <TMS run number> --pending "<why not run again yet / where it will be>" --out <file without extension>      → <out>.xlsx and <out>.md
       python3 new_tester_report.py --selftest        KINDS below is also the checklist for finding such gaps in any other suite (it is printed on the sheet "What to add and where")."""
import collections, concurrent.futures as cf, datetime, difflib, glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import corrected_case_gate as G
# (pattern of the added words, short name, how to spot the gap in any test, where the words go and why there, the words)
KINDS = [
 (r'with a complete own address|the taxes "GST" at 5% and "HST BC" at 12%\. Give', 'A record that is named but not complete', 'The test uses a customer, address or tax that is only found or offered when it holds certain data, and does not say which.', 'Preconditions, on the line that has the record made.', 'with a complete own address (street, Kelowna, British Columbia, a postal code); a customer without one is never suggested.'),
 (r'ST-S9-4[56]|"brovander"', 'The same names in two tests', 'Two tests ask for records with the same name, so the second tester finds the records of the first.', 'Everywhere the name is used, in one of the two tests.', 'A name that no other test uses.'),
 (r'ask the QA lead for the work orders of this test', 'Records nobody can make by hand', 'The test needs hundreds of records.', 'Preconditions, on that line: who has them made.', 'Making this many by hand is not practical: ask the QA lead for the work orders of this test, made in bulk with a script.'),
 (r'An administrator makes the records', 'Who prepares the records', 'The test signs in as a limited user, but asks for records or settings that user cannot make.', 'Preconditions, on the sign-in line: the tester needs it before making anything.', 'An administrator makes the records and settings listed below.'),
 (r'needs a contact and an asset before|make one for this customer first if it has none|a contact \(Change Customer lists', 'What a new customer needs first', 'The test asks for a work order for a new customer.', 'Preconditions, on the sign-in line, before the records are listed.', '(A new customer needs a contact and an asset before a work order can be made for it.)'),
 (r'New Line" window opens by itself|New Line window', 'A window that opens by itself', 'Opening or reloading a work order can bring up a window the step does not mention, and it covers the next click.', 'Steps, at the end of the step that opens the work order: that is when it appears. "Each time it opens" matters, it can come back.', 'If a "New Line" window opens by itself, close it with its X, each time it opens.'),
 (r'Tax Labor, Tax Parts and Tax Shop Supplies all on', 'What the tax applies to', 'The test has a tax made, but not what it is charged on, so the amounts can differ.', 'Preconditions, on the line that has the tax made.', 'with Tax Labor, Tax Parts and Tax Shop Supplies all on'),
 (r'One part sold at \$100\.00 on it is enough|\(To invoice (?:it|each)|One line is enough:|Take a part that is in stock', 'How to get a document invoiced', 'The test needs an invoiced document and does not say how: "Create Invoice" stays grey until the work is completed, a part from a vendor must be received first, a part from stock must be picked.', 'Preconditions, on the line that has the document made, as clicks from the empty document to the invoice.', '(To invoice it: on the Lines tab click "New Line", type a Title, type 1 in "Estimated Time", tick "Line Approved" and click "Save & Close". Click "Complete" on the line, write a Tech Story and click "Complete All Lines". On the Finance tab click "Mark Reviewed" if it shows, then "Create Invoice" …)'),
 (r'To make a one-off Ship To', 'How to make an address for one document only', 'The test uses a one-off address without saying how to make one.', 'Preconditions, on the line that names the one-off address.', '(To make a one-off Ship To: on the Customer card click "Ship To", then "Add Address", fill it in, untick "Save to this customer\'s Ship To addresses" and click "Save".)'),
 (r'To leave (?:an|the) invoice unpaid|do not pay and do not click its X', 'How to leave an invoice unpaid', 'The test needs an unpaid invoice, but the app opens a payment window at once and its X removes the invoice.', 'Preconditions, on the line that has the invoice made.', 'When the "New Customer Payment" window opens, do not pay and do not click its X, because the X deletes the invoice. Refresh the page in the browser instead (F5). The invoice stays and is not paid.'),
 (r'to see its list|if its list is closed', 'A list that closes after saving', 'The expected result looks at a list that has closed by then.', 'Steps, in the same step: opening the list again is an action of the tester.', ', then click the "Ship To" field to see its list'),
 (r'Every company has one customer for walk-in sales', 'Which customer is the Counter Sale customer', 'The test names the Counter Sale customer; no screen shows who that is.', 'Preconditions, on the line that names it, with the name on each site.', 'Every company has one customer for walk-in sales, called its Counter Sale customer; no screen marks it. On the QA site it is "…", on Staging "…".'),
 (r'field, then click the edit icon of|Click the bin icon on the row of .* if it can be clicked|then click an empty place|issue "?Issue Credit|click "Issue Credit", type an amount', 'Which control opens the window', 'The step says "edit the address" without saying what to click.', 'Steps, in that step.', 'Click the "Ship To" field, then click the edit icon of "…" in its list.'),
 (r'Remit To|Remit Payment To', 'A setting the printed page depends on', 'The expected page shows a box that only prints when a location setting is right.', 'Preconditions, as its own setting: it must be right before the document is made.', 'Make sure the test location\'s "Remit To" (Settings → Locations, edit icon at the right of the location\'s row) is another location or a custom address, not "To this address"; …'),
 (r'View and Manage AP/AR Data', 'A permission the test needs but does not name', 'The tester signs in with exactly the listed permissions and a tab or button is missing.', 'Preconditions, on the sign-in line, with what it shows.', "The role also needs 'View and Manage AP/AR Data' (it shows the customer's Invoices tab)."),
 (r'role has \'Customers → View\'', 'A permission the test needs but does not name', '', '', ''),
 (r'Change Location|other location', 'How to switch to another location', 'The step says "at the other location" without saying how to get there.', 'Steps, as its own action.', 'Sign in as a user who can reach the other location, click the location name and initials at the top right, then pick the other location under "Change Location".'),
 (r'Open the Finance tab and|its Finance tab|click the edit icon at the top right of the customer card and|Tap the pencil', 'A click that was left out', 'The step uses something that is on another tab or window than the one that is open.', 'Steps, in front of the action that needs it.', 'Open the Finance tab and …'),
]
OTHER = ('Other missing words', 'Read the text as someone who knows only the text: where would you stop, guess or see something else?', 'Preconditions when it must exist or be set before step 1; steps when the tester has to do it at that moment.', 'See the sheet "Every change".')
norm = lambda l: re.sub(r'\s+', ' ', l).strip()
def kinds(old, new):
    k = [n for p, n, *_ in KINDS if len(re.findall(p, new)) > len(re.findall(p, old))]
    return list(dict.fromkeys(k)) or [OTHER[0]]
def lines(h): return G.words(G.plain(h))
def diff(a, b):
    """changed lines as (old, new, position in the new text); a line only counted as new when nothing similar was there"""
    o = []
    for tag, i, i2, j, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'equal': continue
        A, B = a[i:i2], b[j:j2]
        for n in range(max(len(A), len(B))): o.append((A[n] if n < len(A) else '', B[n] if n < len(B) else '', j + n + 1))
    return o
def rows(before, live):
    r = []
    for f, name in (('preconditions', 'Preconditions'), ('steps', 'Steps'), ('expected', 'Expected result')):
        for o, n, k in diff(lines(before.get(f)), lines(live[f])): r.append((f'{name}, line {k}' if f != 'steps' else f'Step {k}', o, n, kinds(o, n)))
    return r
def selftest():
    b = dict(preconditions='<ul><li>Sign in as a user.</li></ul>', steps='<ol><li>Click Save.</li></ol>', expected='<ul><li>Saved.</li></ul><p>Last checked against build v1.</p>')
    n = dict(preconditions='<ul><li>Sign in as a user. An administrator makes the records and settings listed below.</li></ul>', steps='<ol><li>Click Save, then click the "Ship To" field to see its list.</li></ol>', expected='<ul><li>Saved.</li></ul><p>Last checked against build v2.</p>')
    r = rows(b, n); ok = len(r) == 2 and r[0][3] == ['Who prepares the records'] and r[1][0] == 'Step 1' and r[1][3] == ['A list that closes after saving'] and not rows(b, b); print('new_tester_report self-check', 'ok' if ok else 'FAILED'); return 0 if ok else 1
def main(a):
    if a and a[0] == '--selftest': return selftest()
    arg = lambda n, d=None: a[a.index(n) + 1] if n in a else d
    folder, title, run, pend, out = arg('--before'), arg('--title'), arg('--run'), arg('--pending', 'not run again yet'), arg('--out'); assert folder and title and run and out, __doc__
    old = {}
    for f in sorted(glob.glob(f'{folder}/*-before*.json'), key=os.path.getmtime):
        j = json.load(open(f)); i = os.path.basename(f).split('-')[0]
        if i.isdigit() and 'preconditions' in j: old.setdefault(i, j)
    with cf.ThreadPoolExecutor(8) as ex: live = dict(zip(old, ex.map(G.live, old)))
    led = G.load(); R = []; proof = {}
    for i in sorted(old):
        fp, d = live[i]; rr = rows(old[i], d); hit = [x for x in led.get(i, []) if x['text'] == fp]; proof[i] = f"Yes: passed on {hit[-1]['build']}, {hit[-1]['date']}" if hit else 'Not yet: ' + pend
        R += [(i, d['title'], w, o, n, k) for w, o, n, k in rr]
    ids = sorted({r[0] for r in R}); cnt = collections.Counter(k for i in ids for k in {k for r in R if r[0] == i for k in r[5]}); done = sum(proof[i].startswith('Yes') for i in ids); day = datetime.date.today().isoformat(); RUN = f'https://tms.shopview.com/runs/{run}'; URL = 'https://tms.shopview.com/cases/'
    K = []; seen = set()
    for _, n, spot, where, w in KINDS + [('',) + OTHER]:
        if n not in seen and spot: seen.add(n); K.append((n, spot, where, w, cnt.get(n, 0), next((r[0] for r in R if n in r[5]), '')))
    intro = [f'{title}: words added so that a new tester can run the tests', f'Date: {day}. Test run: {RUN}', f'{len(ids)} tests changed, {len(R)} lines. Run again from the new words and passed: {done}. Still to be run again: {len(ids) - done} ({pend}).',
      'What it is: a new tester has only the test text. Where the text left out something he needs, the missing words were added. What the words add is help; the requirement a test checks stays the same.' + (' ' + arg('--note') if '--note' in a else ''),
      'How to use it when a suite is build verified:',
      '1. Have every test read by someone who sees only its text, and note every place where they would stop, guess or see something else. The sheet "What to add and where" lists the gaps found so far and how to spot them.',
      '2. Put the missing words where the tester needs them: in the preconditions when something must exist, be set or be allowed before step 1; in the step when the tester has to do it at that moment. In the expected result only a wrong screen or window name is put right; the requirement itself is never touched.',
      '3. Write what to do as an order, and a warning as "do not …": a true description can be read as the instruction. Carry every added sentence out by hand on the screen, exactly as written; a script that makes the records itself does not prove it.',
      '4. Run the whole test again from its new words, doing only what the text says. It counts only when every step and every expected result still matches.',
      '5. Tests by the owner whose tests are off limits, and tests already marked Automated, are not changed; they are listed for the QA lead.', '6. Give the QA lead this same report for the tests that were changed.']
    from openpyxl import Workbook; from openpyxl.styles import Alignment, Font, PatternFill
    W = Workbook(); s = W.active; s.title = 'Read this first'
    for t in intro: s.append([t])
    s.column_dimensions['A'].width = 130; T = [('What to add and where', ['The gap', 'How to spot it', 'Where the words go, and why there', 'The words', 'Tests changed', 'Example'], K, (32, 50, 50, 70, 10, 14)),
      ('Every change', ['Test', 'Title', 'Where', 'Text before', 'Text now', 'Gap closed'], [(i, t, w, o, n, ', '.join(k)) for i, t, w, o, n, k in R], (14, 42, 20, 60, 70, 34)), ('Run again', ['Test', 'Title', 'Run again from the new words and passed?'], [(i, live[i][1]['title'], proof[i]) for i in ids], (14, 70, 70))]
    for name, head, data, wd in T:
        w = W.create_sheet(name); w.append(head)
        for r in data: w.append([f'C{v}' if str(v).isdigit() and len(str(v)) > 6 else v for v in r])
        for c, x in zip('ABCDEF', wd): w.column_dimensions[c].width = x
        for row in w.iter_rows():
            for c in row:
                lk = c.row > 1 and re.fullmatch(r'C\d{7,}', str(c.value or '')); c.alignment = Alignment(wrap_text=True, vertical='top'); c.font = Font(name='Arial', size=10, bold=c.row == 1, color='0563C1' if lk else '000000', underline='single' if lk else None)
                if lk: c.hyperlink = URL + c.value[1:]
                if c.row == 1: c.fill = PatternFill('solid', fgColor='D9E2F3')
        w.freeze_panes = 'A2'; w.auto_filter.ref = w.dimensions
    for c in s['A']: c.alignment = Alignment(wrap_text=True, vertical='top'); c.font = Font(name='Arial', size=14 if c.row == 1 else 11, bold=c.row in (1, 5))
    W.save(out + '.xlsx'); e = lambda t: str(t).replace('|', '\\|')
    md = ['# ' + intro[0], ''] + [x + '\n' for x in intro[1:]] + ['## What to add and where', '', '| The gap | How to spot it | Where the words go, and why there | The words | Tests changed | Example |', '|---|---|---|---|---|---|'] + [f'| {e(n)} | {e(sp)} | {e(wh)} | {e(w)} | {c} | {f"[C{x}]({URL}{x})" if x else ""} |' for n, sp, wh, w, c, x in K]
    md += ['', '## Every test that was changed', '', '| Test | Title | Where | Gap closed | Run again and passed? |', '|---|---|---|---|---|'] + [f"| [C{i}]({URL}{i}) | {e(live[i][1]['title'])} | {', '.join(dict.fromkeys(r[2] for r in R if r[0] == i))} | {', '.join(dict.fromkeys(k for r in R if r[0] == i for k in r[5]))} | {proof[i]} |" for i in ids]
    open(out + '.md', 'w').write('\n'.join(md) + '\n'); print(len(ids), 'tests,', len(R), 'lines,', done, 'run again and passed'); [print(f'{c:4} {n}') for n, *_, c, _ in K]; return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]) if len(sys.argv) > 1 else (print(__doc__) or 2))

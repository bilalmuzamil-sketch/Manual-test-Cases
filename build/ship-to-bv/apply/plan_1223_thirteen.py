# QA lead, 23 Dec 2026: "3. OK" to "Shall I correct the wording of those 13 tests as recommended in table 2". Every change is an exact replacement that must match once. Walks: w183, w187-w189, w203 (history), w201/w212 (question list), w194-w200 (paid work orders), w211 (over 500), w214-w216 (street tests).
# Also the delete window's title in 7 tests: the app calls it "Delete Address" (label only; the question's text is unchanged). Usage: plan_1223_thirteen.py <plan dir>
import json, sys, re, os; D = os.path.abspath(sys.argv[1]); os.makedirs(D, exist_ok=True); sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); os.chdir('../../bill-to-bv'); from tms_client import TMS
B = 'v26.52.0-4188232 (QA site sv13430)'; CHK = f'<p>Last checked against build {B} on 12/23/2026.</p>'; RDY = '<p>AUTOMATION: READY</p>'; NA = '<p>AUTOMATION: Not available on Build to test Yet - Last checked 12/23/2026</p>'
q = lambda s: s.replace('&', '&amp;').replace('"', '&#34;').replace("'", '&#039;'); TAIL = r'(?:<p>(?:Partly|Last) checked against build [^<]*</p>)?\s*<p>AUTOMATION: [^<]*</p>\s*$'
t = TMS(); P, I = {}, {}
def swap(text, a, b, c, n=1): a = q(a); assert text.count(a) == n, (c, text.count(a), a[:90]); return text.replace(a, q(b))
def add(c, k, step, *results):  # one more step at the end, with its result
    n = k['steps'].count('<li>') + 1; k['steps'] = re.sub(r'</ol>\s*$', f'<li>{q(step)}</li></ol>', k['steps']); assert k['steps'].count('<li>') == n; m = re.search(r'<p></p>' + TAIL, k['expected']); assert m, c
    k['expected'] = k['expected'][:m.start()] + f'<p><strong>Step {n}:</strong></p><ul>' + ''.join(f'<li>{q(r)}</li>' for r in results) + '</ul>' + k['expected'][m.start():]
E = {}
def edit(c, *sw, more=(), tail=CHK + RDY): E[c] = (sw, more, tail)
REV = 'click the clock icon on its earlier version.'; REV2 = 'click the clock icon on its "Reviewed" row (the earlier version).'
DONE = 'with one line that is complete, and the work order itself was set to Complete after the Ship To was set: that makes the earlier version, listed as "Reviewed" in its Audit Log'
edit(10005623, ('preconditions', 'Have an Estimate work order for', 'Have a work order for'), ('preconditions', 'and that has an earlier version to open in history mode (for this test, a line was added after the Ship To was set)', DONE), ('steps', REV, REV2))
edit(10005624, ('preconditions', 'Have an Estimate work order for', 'Have a work order for'), ('preconditions', 'and that has an earlier version to open in history mode (for this test, a line was added after creation)', 'with one line that is complete, and the work order itself was set to Complete: that makes the earlier version, listed as "Reviewed" in its Audit Log'), ('steps', REV, REV2), ('expected', 'The card shows "Bill To" but no "Ship To" field.', 'The card shows no "Ship To" field.'))
edit(10007803, ('preconditions', 'Have an Estimate work order for', 'Have a work order for'), ('preconditions', 'Work order ST-TP-1 has an earlier version to open in history mode (for this test, a line was added after the Ship To was set).', 'Work order ST-TP-1 has one line that is complete, and the work order itself was set to Complete after the Ship To was set: that makes its earlier version, listed as "Reviewed" in its Audit Log.'), ('steps', REV, REV2), ('expected', 'The card shows "Bill To" but no "Ship To" field:', 'The card shows no "Ship To" field:'))
for c, w in ((10007830, 'ST-V35-15'), (10007885, 'ST-TP11-5')):
    sw = [('preconditions', 'Have an Estimate work order for', 'Have a work order for'), ('preconditions', f'After the Ship To was set, a line was added to work order {w}, so it has an earlier version made while the customer had no address.', f'Work order {w} has one line that is complete, and the work order itself was set to Complete after the Ship To was set: that makes an earlier version, listed as "Reviewed" in its Audit Log, while the customer had no address.'), ('steps', 'Click the clock icon on the row for the version made just after the Ship To was set', 'Click the clock icon on the "Reviewed" row')]
    if c == 10007830: sw.append(('expected', 'The card shows "Bill To" but no "Ship To" field:', 'The card shows no "Ship To" field:'))
    edit(c, *sw)
CONF = [('steps', 'Click "Delete" in the Confirmation window.', 'Click "Delete" in the Delete Address window.')]
edit(10005929, *CONF, ('expected', 'A "Confirmation" window opens asking', 'A "Delete Address" window opens asking'), ('expected', 'The list shows "ST-S3-44 Yard" once, with "4344 Lakeshore Road" under it.', 'The list shows "ST-S3-44 Yard" once.'), ('expected', 'The list shows "ST-S3-44 Yard" once, with "4344 Lakeshore Road" under it, and nothing at "344 Bernard Avenue".', 'The list shows "ST-S3-44 Yard" once.'),
     more=[('Click the edit icon of "ST-S3-44 Yard".', 'The Edit Address window opens and Address 1 shows "4344 Lakeshore Road", not "344 Bernard Avenue".')])
edit(10005930, ('expected', 'The list shows "ST-S3-45 Old Yard" at "345 Bernard Avenue" and "ST-S3-45 Yard" at "4345 Lakeshore Road", each once.', 'The list shows "ST-S3-45 Old Yard" and "ST-S3-45 Yard", each once. '),
     more=[('Click the edit icon of "ST-S3-45 Old Yard".', 'The Edit Address window opens and Address 1 shows "345 Bernard Avenue".'), ('Click the close X of the Edit Address window, then click the "Ship To" field.', 'The Ship To list opens.'), ('Click the edit icon of "ST-S3-45 Yard".', 'The Edit Address window opens and Address 1 shows "4345 Lakeshore Road".')])
edit(10005931, *CONF, ('expected', 'A "Confirmation" window opens asking', 'A "Delete Address" window opens asking'), ('expected', 'The list shows one address, "ST-S3-46 Yard", with "4346 Lakeshore Road" under it, and nothing at "346 Bernard Avenue".', 'The list shows one address, "ST-S3-46 Yard".'),
     more=[('Click the edit icon of "ST-S3-46 Yard".', 'The Edit Address window opens and Address 1 shows "4346 Lakeshore Road", not "346 Bernard Avenue".')])
edit(10005932, ('expected', 'The list shows "ST-S7-23 Site" once, at "823 Main Street", and nothing at "723 Main Street".', 'The list shows "ST-S7-23 Site" once.'), more=[('Click the edit icon of "ST-S7-23 Site".', 'The Edit Address window opens and Address 1 shows "823 Main Street", not "723 Main Street".')])
edit(10007850, ('expected', 'The list shows "ST-V36-4 Yard" with "3614 Richter Street": only the saved address changed.', 'The Ship To list opens with "ST-V36-4 Yard" listed.'), more=[('Click the edit icon of "ST-V36-4 Yard".', 'The Edit Address window opens and Address 1 shows "3614 Richter Street": only the saved address changed.')])
edit(10005827, ('expected', 'Under it a bulleted list: "Work order" followed by the work order\'s number, then "Estimate" followed by each estimate\'s number.', 'Under it a bulleted list, in any order: "Work order" followed by the work order\'s number, and "Estimate" followed by each estimate\'s number.'))
edit(10005698, ('expected', 'Work order ST-S8-19 opens as Paid.', 'Work order ST-S8-19 opens as Complete.'))
GONE = 'Delete "ST-S8-27 Gone".'
edit(10006539, tail=f'<p>Partly checked against build {B} on 12/23/2026; not seen on that build: the new work order made from it (a developer has to set work order S13430-21557 to Complete).</p>' + NA)
KEEP = {10005535: 1, 10005617: 1, 10005933: 1, 10005721: 1, 10006562: 1}  # only the window's title; checked line and marker stay
for c in KEEP: edit(c, *CONF, *([('expected', 'A "Confirmation" window opens asking', 'A "Delete Address" window opens asking')] if c == 10005933 else []), tail=None)
for c, (sw, more, tail) in E.items():
    k = t.case(c); assert k['created_by'] == 4 and k['automation_status'] != 3, c; o = {x: k[x] for x in ('preconditions', 'steps', 'expected')}
    for f, a, b in sw: k[f] = swap(k[f], a, b.strip() if b.endswith(' ') else b, c)
    for s, r in more: add(c, k, s, r)
    if c == 10005698:
        k['preconditions'] = re.sub(r'</ul>\s*$', f"<li>{q('On the QA site sv13430 a developer has prepared one: use work order S13430-20950 in place of ST-S8-19. Its customer is Test-SV-13430 Shop A, its Ship To is Test-SV-13430 Hint, and the customer default is Test-SV-13430 Yard. It can be used once.')}</li></ul>", k['preconditions'])
    if c == 10006539:
        L = re.findall(r'<li>.*?</li>', k['preconditions']); j = [i for i, l in enumerate(L) if 'whose status is Complete while its invoice is Paid in full' in l]; assert len(j) == 1
        L[j[0]+1:j[0]+1] = [f"<li>{q(x)}</li>" for x in ['The tax "ST-S8-27 Gone" was deleted in Settings → Taxes while work order ST-S8-27 was still Paid, before the developer set it to Complete. A paid work order does not block the delete; a Complete one does.', 'On the QA site sv13430 use work order S13430-21557 in place of ST-S8-27 (its customer is Test-SV-13430 S27 Shop, its Ship To is Test-SV-13430 S27 Job Site, its deleted tax was Test-SV-13430 S27 Gone). It can be used once.']]
        k['preconditions'] = '<ul>' + ''.join(L) + '</ul>'; S = re.findall(r'<li>.*?</li>', k['steps']); assert q(GONE) in S[1]; k['steps'] = '<ol>' + ''.join(S[:1] + S[2:]) + '</ol>'
        X = re.split(r'(?=<p><strong>Step \d+:</strong></p>)', k['expected']); assert len(X) == 8, len(X); X[1] = f"<p><strong>Step 1:</strong></p><ul><li>{q('Taxes opens and \"ST-S8-27 Gone\" is not listed.')}</li></ul>"; del X[2]
        for i in range(2, len(X)): X[i] = re.sub(r'Step \d+:', f'Step {i}:', X[i], count=1)
        k['expected'] = swap(''.join(X), 'Work order ST-S8-27 opens as Paid.', 'Work order ST-S8-27 opens as Complete.', c)
    if tail: k['expected'], n = re.subn(TAIL, lambda m: tail, k['expected']); assert n == 1, c
    n = k['steps'].count('<li>'); H = [int(x) for x in re.findall(r'<strong>Step (\d+):', k['expected'])]; assert H == list(range(1, n + 1)), (c, n, H)
    P[str(c)] = {x: k[x] for x in o if k[x] != o[x]}; I[str(c)] = {'base_version': k['version_no'], 'updated_by': k['updated_by']}
json.dump(P, open(f'{D}/plan.json', 'w')); json.dump(I, open(f'{D}/plan-info.json', 'w')); print(len(P), 'planned', {c: list(f) for c, f in P.items()})

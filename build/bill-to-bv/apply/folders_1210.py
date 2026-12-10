# QA lead, 10 Dec 2026: Bill To tests that run on staging after the release go in one folder with titles "Staging - <title>";
# held / blocked / retest / skipped tests go in folders named for the reason, each with a plain "why".
# His answers: one folder per reason directly under Bill To (like his "Held on Internal Work Orders - 26.50.0");
# all 24 of Vladimir's may be moved/renamed (wording, steps, expected untouched); held reason = first line in the test + folder
# description (no results written); the 21 Blocked/Retest/Skipped in run 62 moved now, their comments kept.
# Guards: only tests with NO recorded result get any text change (results-bearing ones are only moved); never Automated (status 3);
# Vladimir's (created_by 2) get title prefix / move only; version re-read before each write; read back; run 62 moved to new versions.
import json, os, re, sys, html, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms')); from tms_client import TMS
t = TMS(); ROOT = 10000025; DRY = bool(os.environ.get('DRY'))
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'write-log-folders-2026-12-10.jsonl'), 'a')
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
def log(**r): r['at'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()); LOG.write(json.dumps(r) + '\n'); LOG.flush(); print(r)

STAGING = [10000767, 10000785, 10000846, 10000857, 10000860, 10000877, 10000878, 10000880, 10005180, 10005191, 10005193, 10005194,
           10005354, 10005484, 10005947,                                                     # before/after the release + IBS
           10000832, 10000833, 10000834, 10000837, 10000838, 10000839, 10005345, 10005521, 10005937, 10005938, 10005188]  # customer portal
F = [  # (folder name, plain description, tests, plain first line for held tests or None)
 ('Staging - run after the release',
  'Run these only on staging, and only after Bill To has reached staging. Some compare with values saved on staging before the release '
  '(the test says where they are); the customer portal ones can run only on staging because the portal exists only there.', STAGING, None),
 ('On hold - Accounting module off on the test site',
  'On hold: the Accounting module (AccountingHub) is not switched on for the Bill To test site, so these cannot be run there. Switch it on '
  'there, or run them on staging after Bill To reaches staging.', [10000848, 10000850, 10000851, 10000852, 10005190],
  'On hold: the Accounting module (AccountingHub) is not switched on for the Bill To test site, so this test cannot be run there yet.'),
 ('On hold - cannot be tested by hand',
  'On hold: what these check cannot be seen or done by a person at the screen (they need a developer or an automated check). '
  'A manual tester skips them.', [10000861, 10000864, 10000866, 10000868, 10000871, 10005349, 10005350, 10005179],
  'On hold: what this test checks cannot be seen or done by a person at the screen; it needs a developer or an automated check.'),
 ('On hold - marked not on the build yet',
  "On hold: the test's author (Vladimir) marked these \"not available on the build to test yet\" on 12/1/2026 and they have not been run "
  'since. Ask him whether they can be run now.', [10005189, 10005192, 10005195], None),
 ('Blocked - Change Customer not offered once invoiced',
  'Blocked: each of these needs Change Customer (the two arrows on the Customer card) on a work order that is already invoiced. The app '
  'does not offer Change Customer once a work order is invoiced, so the test cannot go on. The latest result on each test in the Bill To '
  'run says at which step it stopped.', [10005317, 10000722, 10000727, 10000728, 10005322, 10005331, 10005175, 10005341, 10005943,
                                         10005343, 10001759], None),
 ('Blocked - no Credit Hold banner once invoiced',
  'Blocked: these expect a Credit Hold banner on an invoiced work order; the app shows none once a work order is invoiced (it does the '
  'same on the live site). Waiting for a decision on what the banner should do. See the latest result on each test.', [10000748, 10005325], None),
 ('Blocked - payment refused with a different message',
  'Blocked: the payment is refused, but with "Could not find all transactions for payment." instead of the message the test expects. '
  'Waiting for the Product Owner\'s answer (question 37 on the Bill To question sheet). See the latest result on each test.',
  [10000780, 10001737], None),
 ('Blocked - the app has no such action',
  'Blocked: the test needs an action the app does not have (reopening a paid work order onto a new one; creating invoices for several '
  'ticked work orders at once). See the latest result on each test.', [10000673, 10005326], None),
 ('Blocked - waiting for a decision',
  'Blocked: each needs a decision before it can be run or marked (one cites a rule in the tech plan that cannot be opened; one needs two '
  'customers with the same name, which the app refuses). The latest result on each test says what is needed.', [10005330, 10005176], None),
 ('Retest - waiting for the QA lead',
  "Retest: the earlier failure was withdrawn; the QA lead is to decide how the test should be marked. See the test's latest result.",
  [10000628], None),
 ('Skipped - retired, covered by another test',
  "Skipped: retired on the QA lead's decision (10 Dec 2026). It can never run as written and another test that passed covers it.",
  [10000806], None),
]
ids = [k for _, _, ks, _ in F for k in ks]; assert len(ids) == len(set(ids)), 'a test is in two folders'
# who has a result anywhere (any run), from the live survey taken just before
S = json.load(open(sys.argv[1])); has_result = {i['case'] for i in S['items'] if i['results']}
secs = {s['name']: s['id'] for s in (lambda f: f(f, t.tree(1)))(lambda f, ns: [y for n in ns for y in ([n] if n.get('parent_id') == ROOT else []) + f(f, n.get('children') or [])])}
moved = []
for name, desc, ks, line in F:
    if name in secs: sid = secs[name]; print('folder exists', sid, name)
    elif DRY: sid = -1; print('would create folder:', name)
    else:
        code, d = t.create_section(1, name, parent_id=ROOT, description=desc); sid = (d.get('data') or d)['id']
        log(op='create_section', name=name, http=code, section=sid)
    for k in ks:
        c = t.case(k); f = {}
        assert c['automation_status'] != 3, ('Automated', k)
        if name.startswith('Staging - ') and not c['title'].startswith('Staging - '): f['title'] = 'Staging - ' + c['title']
        if line and c['created_by'] != 2 and 'On hold:' not in norm(c['preconditions'])[:20]:
            assert c['preconditions'].startswith('<ul><li>'), k; f['preconditions'] = '<ul><li>' + esc(line) + '</li>' + c['preconditions'][8:]
        if f and k in has_result: print('SKIP text change (has a result):', k, sorted(f)); f = {}
        if DRY: print(k, 'by', c['created_by'], '| from', c['section_id'], '->', name, '|', {x: norm(y)[:110] for x, y in f.items()}); continue
        if f:
            assert t.case(k)['version_no'] == c['version_no']
            code, _ = t.update_case(k, f); g = t.case(k)
            ok = all((g[x] == f[x]) if x == 'title' else norm(g[x]) == norm(f[x]) for x in f)
            log(op='update', case=k, http=code, fields=sorted(f), from_version=c['version_no'], version=g['version_no'], readback='OK' if ok else 'DIFF')
            if k not in has_result: moved.append(k)
        if c['section_id'] != sid:
            code, _ = t.move_case(k, sid); g = t.case(k)
            log(op='move', case=k, http=code, from_section=c['section_id'], to_section=sid, readback='OK' if g['section_id'] == sid else 'DIFF')
if moved and not DRY: print('run62', t.call('POST', '/runs/62/items/update-version', {'case_ids': moved}))

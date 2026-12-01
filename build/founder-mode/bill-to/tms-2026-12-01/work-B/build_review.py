"""Build REVIEW-B.json from the compact drafts file (drafts-*.txt) and the live cases. Read-only on the live file."""
import json, re, html, glob, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LIVE = {c['id']: c for c in json.load(open(os.path.join(ROOT, 'live-cases-2026-12-01.json')))}
B = ["Customer, Bill To and Remit Payment To on invoices and estimates", "Invoice email to the Bill To",
     "Receivables follow the Bill To", "Reverse and invoice again", "Deleting a customer that pays for others",
     "Work Order Log", "Asset Work Orders tab - whole history and Customer filter", "Customer portal",
     "QuickBooks sync", "AccountingHub", "IBS and invoice export",
     "API - Public API Bill To on work orders and invoices", "Release day", "What must not change"]
PREFIX = "Founder Mode (September 2026) > Bill To > "
AUTO_DEFAULT = "AUTOMATION: Not available on Build to test Yet - Last checked 12/1/2026"

def items(h):
    if not h:
        return []
    out = []
    for li in re.findall(r'<li>(.*?)</li>', h, flags=re.S):
        t = html.unescape(re.sub(r'<[^>]+>', '', li)).strip()
        if t:
            out.append(t)
    if not out:
        t = html.unescape(re.sub(r'<[^>]+>', '\n', h))
        out = [x.strip() for x in t.split('\n') if x.strip()]
    return out

BLOCKED = re.compile(r'Blocked', re.I)

def drop_blocked(text):
    # remove every sentence that tells the tester to mark the test Blocked
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z"(])', text)
    keep = [p for p in parts if not BLOCKED.search(p)]
    return ' '.join(keep).strip()

def live_pre(i):
    return [x for x in (drop_blocked(t) for t in items(LIVE[i]['preconditions'])) if x]

def live_steps(i):
    return items(LIVE[i]['steps'])

def live_exp(i):
    """dict old step number -> list of bullet texts (Step N: prefix removed, Blocked sentences removed)"""
    res = {}
    cur = None
    for t in items(LIVE[i]['expected']):
        m = re.match(r'Steps? (\d+)(?:\s*(?:and|,)\s*\d+)*:\s*(.*)$', t)
        if m:
            cur = int(m.group(1))
            body = m.group(2).strip()
            if body:
                res.setdefault(cur, []).append(drop_blocked(body))
            else:
                res.setdefault(cur, [])
        else:
            res.setdefault(cur if cur is not None else 1, []).append(drop_blocked(t))
    return {k: [b for b in v if b] for k, v in res.items()}

def parse(path):
    blocks = []
    cur = None
    sec = None
    for raw in open(path, encoding='utf-8'):
        line = raw.rstrip('\n')
        if line.startswith('@@ '):
            parts = line[3:].split()
            cur = {'id': parts[0], 'verdict': parts[1], 'pre': [], 'steps': [], 'exp': {}, 'wrong': [], 'changed': [],
                   'based': [], 'tags': [], 'notes': []}
            blocks.append(cur)
            sec = None
            continue
        if cur is None or not line.strip():
            continue
        for key in ('TITLE', 'REFS', 'AUTO', 'FOLDER', 'SPLIT_FROM', 'TAGS'):
            if line.startswith(key + ':'):
                val = line[len(key) + 1:].strip()
                if key == 'TAGS':
                    cur['tags'] = val.split()
                else:
                    cur[key.lower()] = val
                sec = None
                break
        else:
            if line in ('PRE:', 'STEPS:', 'EXP:'):
                sec = line[:-1].lower()
                continue
            if line.startswith('+WRONG:'):
                cur['wrong'].append(line[7:].strip()); sec = None; continue
            if line.startswith('+CHANGED:'):
                cur['changed'].append(line[9:].strip()); sec = None; continue
            if line.startswith('+BASED:'):
                cur['based'].append(line[7:].strip()); sec = None; continue
            if line.startswith('+NOTE:'):
                cur['notes'].append(line[6:].strip()); sec = None; continue
            if sec == 'pre':
                cur['pre'].append(line.strip())
            elif sec == 'steps':
                cur['steps'].append(line.strip())
            elif sec == 'exp':
                m = re.match(r'(\d+):\s*(.*)$', line.strip())
                if not m:
                    raise SystemExit('bad EXP line in %s: %r' % (cur['id'], line))
                cur['exp'].setdefault(int(m.group(1)), []).append(m.group(2))
            else:
                raise SystemExit('stray line in %s: %r' % (cur['id'], line))
    return blocks

STD = {
    'blocked': ("The case told the tester to mark it Blocked (\"... mark the test Blocked\").",
                "Removed every such sentence; the preconditions end with the last thing to set up.",
                "Our case standard, Rule 117 fifteenth amendment (QA lead, 26 Oct 2026): \"B -> and never add that line in the future test cases too\"; no case carries \"mark this test Blocked\" or any variant."),
    'title': ("The title was longer than 80 characters, joined two checks, or used a message code a tester does not know.",
              "Shortened the title to one check in the screen's own words, 80 characters or fewer.",
              "Rule 117 requirement 1 and its 7 Oct 2026 amendment: \"Concise title ... at most 80 characters\", \"no specification shorthand\", \"one check per title, no two checks joined by a semicolon\"."),
    'bundle': ("Some steps did two or more things at once (for example open a page and click a button, or pick and save).",
               "Split them so each step is one action with its own result.",
               "Rule 135 (QA lead, 22 Oct 2026): \"A step never bundles two UI actions (two clicks, a click and a save, open-change-save, a click and a reload). Each step is one action ... with exactly one \"Step N:\" result.\""),
    'noresult': ("Some steps had no \"Step N:\" result, so the tester could not tell what to check after them.",
                 "Added a result for every step (or folded a look-only step into the step before it).",
                 "Rule 135: \"Each step is one action in the screen's own words, with exactly one \"Step N:\" result.\""),
    'stepfmt': ("The expected result was not tied to a step (no \"Step N:\").",
                "Put the result under \"Step 1:\".",
                "Rule 117 fourteenth amendment: \"Expected Result: for each step a line \"Step N:\" followed by bullets\"."),
    'split': ("One case checked two separate behaviours (the modern and the legacy layout), so a failure in one hid the other.",
              "Kept the first behaviour in this case (same id) and moved the second to a new case with its own preconditions.",
              "Rule 136 (QA lead, 22 Oct 2026): \"Split a case into 2 to 5 cases when ALL of these hold for every part: (a) the part checks a different behaviour ... (b) it can start from its own preconditions ... (c) no result in it depends on an action done in another part's steps\"."),
    'r141': ("The case compared with production or with a pre-release copy without saying both sides must be seen under the same conditions.",
             "Named the same location, user, app and browser time zone and date range for both sides, one sitting, and screenshots of both.",
             "Rule 141 point 1 (QA lead, 18 Nov 2026): \"Every case that compares before and after, staging and production ... says in its preconditions: the same location, the same user, the same app time-zone setting and browser time zone, the same as-of date or date range, and that the tester opens both sides in the same sitting and screenshots both.\""),
    'r141date': ("A result depended on which day a record falls on (\"today\") without naming the time zone or a control.",
                 "Added a precondition that the app's and the computer's time zones match and the records are made around midday.",
                 "Rule 141 point 2: \"Date and day results name the time zone they are judged in, and include a control record whose day cannot move with the time zone\"."),
    'hold_release': ("The case can only run on production around the Bill To release but had no hold marker, so it would sit in the run as if runnable now.",
                     "Marked it AUTOMATION: HOLD until the release.",
                     "PRD v21 (Confluence 1003585538, 30 Nov 2026), Release day: \"Bill To has no feature flag; it is on for every shop at release.\" A before/after release check cannot run before then; our library holds these cases the same way (PROJECT-STATE: \"9 production around the release\" held)."),
    'design': ("The case asserted how the design looks on a point the PO has not decided yet.",
               "Removed that assertion; the case now checks only what the sources settle.",
               "Rule 126 point 6 and Rule 130 point 5: a design-vs-PRD difference goes to the PO and a design-version case is held until he rules; it is not asserted in a runnable case."),
}

def render_pre(pre):
    return '\n'.join('- ' + p for p in pre)

def render_steps(steps):
    return '\n'.join('%d. %s' % (n, s) for n, s in enumerate(steps, 1))

def render_exp(exp, nsteps, auto):
    out = []
    for n in range(1, nsteps + 1):
        out.append('Step %d:' % n)
        for b in exp.get(n, []):
            out.append('- ' + b)
    out.append('')
    out.append(auto)
    return '\n'.join(out)

def resolve(b):
    lid = int(b['id']) if b['id'].isdigit() else None
    src = lid or (int(b['split_from']) if b.get('split_from') else None)
    # preconditions
    pre = []
    for p in b['pre']:
        if p == '=L':
            pre.extend(live_pre(lid))
        elif p.startswith('=L-'):
            pass
        elif p.startswith('- '):
            pre.append(p[2:])
        else:
            pre.append(p)
    drops = [p[3:] for p in b['pre'] if p.startswith('=L-')]
    if drops:
        pre = [x for x in pre if not any(d in x for d in drops)]
    steps = []
    for s in b['steps']:
        if s == '=L':
            steps.extend(live_steps(lid))
        else:
            steps.append(re.sub(r'^\d+\.\s*', '', s))
    if not steps and lid:
        steps = live_steps(lid)
    le = live_exp(src) if src else {}
    exp = {}
    if not b['exp'] and lid:
        exp = le
    for n, bl in b['exp'].items():
        for x in bl:
            m = re.match(r'=L\s*([\d,]+)$', x)
            if m:
                for k in m.group(1).split(','):
                    exp.setdefault(n, []).extend(le.get(int(k), []))
            else:
                exp.setdefault(n, []).append(x)
    return pre, steps, exp

BUNDLE = re.compile(r"\b(and (?:click|open|pick|tick|save|type|hover|expand|confirm|change|set|enter|clear|reverse|delete|find|look|read|search|invoice|close|resize|switch)\b|, then (?:click|pick|open|save)|then close|; then )", re.I)
VAGUE = re.compile(r'\b(looks native|as described|the same style|as expected|properly|correctly displayed)\b', re.I)

def gates(row, nsteps, exp):
    probs = []
    if len(row['title']) > 80: probs.append('title>80 (%d)' % len(row['title']))
    if ';' in row['title']: probs.append('title semicolon')
    txt = row['preconditions'] + '\n' + row['steps'] + '\n' + row['expected']
    if BLOCKED.search(txt): probs.append('Blocked word')
    for n, s in enumerate(row['steps'].split('\n'), 1):
        if BUNDLE.search(s): probs.append('bundle? step %d: %s' % (n, s[:70]))
    for n in range(1, nsteps + 1):
        if not exp.get(n): probs.append('no result step %d' % n)
    if not row['expected'].rstrip().split('\n')[-1].startswith('AUTOMATION:'): probs.append('no automation line last')
    if re.search(r'\bC\d{5,}\b|\b1000\d{4}\b', txt): probs.append('case id in tester text')
    if VAGUE.search(txt): probs.append('vague look word')
    if row['verdict'] in ('CORRECT', 'NEW') and not row['doc']['based_on']: probs.append('no source')
    return probs

def main():
    files = sorted(glob.glob(os.path.join(HERE, 'drafts-*.txt')))
    blocks = []
    for f in files:
        blocks.extend(parse(f))
    rows = []
    seen = set()
    allprobs = 0
    for b in blocks:
        if b['id'] in seen:
            raise SystemExit('dup ' + b['id'])
        seen.add(b['id'])
        lid = int(b['id']) if b['id'].isdigit() else None
        live = LIVE.get(lid) if lid else None
        if lid and not live:
            raise SystemExit('unknown live id ' + b['id'])
        row = {'tms_id': lid if lid else b['id'],
               'link': ('https://tms.shopview.com/cases/%d' % lid) if lid else None,
               'live_title': live['title'] if live else None,
               'verdict': b['verdict'],
               'folder': (live['folder'] if live else PREFIX + b.get('folder', '?'))}
        if live and b.get('folder'):
            row['proposed_folder'] = PREFIX + b['folder']
        tags = b['tags']
        wrong = [STD[t][0] for t in tags if t in STD] + b['wrong']
        changed = [STD[t][1] for t in tags if t in STD] + b['changed']
        based = [STD[t][2] for t in tags if t in STD] + b['based']
        if b['verdict'] == 'KEEP':
            row['note'] = ' '.join(b['notes']) or 'Right against PRD v21, the design, the tech plan and the tickets; runnable as written.'
            row['doc'] = None
            rows.append(row)
            continue
        if b['verdict'] == 'RETIRE':
            row['doc'] = {'wrong': ' '.join(wrong), 'changed': ' '.join(changed), 'based_on': ' '.join(based)}
            rows.append(row)
            continue
        pre, steps, exp = resolve(b)
        auto = b.get('auto') or AUTO_DEFAULT
        if auto and not auto.startswith('AUTOMATION:'):
            auto = 'AUTOMATION: ' + auto
        row['title'] = b.get('title') or (live['title'] if live else '')
        row['preconditions'] = render_pre(pre)
        row['steps'] = render_steps(steps)
        row['expected'] = render_exp(exp, len(steps), auto)
        row['refs'] = b.get('refs') or (live['refs'] if live else '')
        row['automation'] = auto
        if b.get('split_from'):
            row['split_from'] = int(b['split_from'])
        row['doc'] = {'wrong': ' '.join(wrong), 'changed': ' '.join(changed), 'based_on': ' '.join(based)}
        if b['notes']:
            row['note'] = ' '.join(b['notes'])
        row['gate_problems'] = gates(row, len(steps), exp)
        allprobs += len(row['gate_problems'])
        rows.append(row)
    # coverage of the batch
    batch = [c['id'] for c in LIVE.values() if c['folder'].split(' > ')[-1] in B]
    missing = [i for i in batch if str(i) not in seen]
    extra = [r['tms_id'] for r in rows if isinstance(r['tms_id'], int) and r['tms_id'] not in batch]
    from collections import Counter
    cnt = Counter(r['verdict'] for r in rows)
    print('rows', len(rows), dict(cnt), 'missing', len(missing), missing[:20], 'extra', extra, 'gate problems', allprobs)
    if '--show' in sys.argv:
        for r in rows:
            if r.get('gate_problems'):
                print(r['tms_id'], r['gate_problems'])
    out = {'batch': 'B', 'built': '2026-12-01', 'prd': 'v21 (Confluence 1003585538, 30 Nov 2026)', 'counts': dict(cnt),
           'missing_from_review': missing,
           'suite_wide': ["None of the 231 live cases ends with an AUTOMATION line (our own last TMS versions did not either). Every drafted case here ends with one; for the KEEP cases the QA lead decides whether to add it in the same pass.",
                          "Every live case lost its design pictures in Vladimir's rework (our last versions carried them in the Preconditions). Batch C lists the pictures per case; the QA lead wants them back on every case."],
           'no_manual_case': [
               {"item": "S10-R9 / M5 (a payment that uses another customer's deposit or credit)", "why": "the payment window offers only the paying customer's own deposits and credits, so another customer's cannot be picked on screen (our NO-MANUAL-PROPOSAL S10-08); developer or automated check"},
               {"item": "S16-E1 (Bill To changes in the seconds between the portal's check and the charge)", "why": "a timing race a person cannot cause; already proposed NOT_TESTABLE"},
               {"item": "S12-R5 clause 'open work orders keep their Bill To'", "why": "unreachable from the screens: an open work order billed to the payer makes the delete refuse first (S12-R7, S12-R8), so Remove As Default Bill To is never offered for it"},
               {"item": "S9-R5 loading state", "why": "too fast to see without developer tools; 10005179 corrected to check what a person can see and held for the rest"},
               {"item": "S12 error handling (removing defaults fails), Story 14 options error", "why": "a tester cannot force a server failure (QA lead, 10 Nov 2026)"},
               {"item": "Tech plan digest row 42 (D21: a deposit held by the old payer is not applied after Reverse and invoicing again)", "why": "the only in-release path needs a portal deposit on an invoiced work order after Change Customer, which waits on the open digest question (row 39) and a test card gateway; not drafted"},
               {"item": "Tech plan digest row 66 (Imported keeps only the current owner's imported work orders)", "why": "needs imported work orders already on the environment; a tester cannot create imports"},
               {"item": "Tech plan digest rows 74, 78-84 (internal and portal endpoints, codes and error envelopes)", "why": "not the Public API; a manual tester cannot call them; developer API checks"}],
           'library_losses': "None in batch B's scope. Every library case of Stories 8-14, 16-19, API, release and invariants that has no live twin is covered by one of Vladimir's merged cases (for example S10-02 and S10-03 inside 10000774; S12-03/04/05/06/08 inside 10000794, 10000795, 10000800, 10000805; S14-02/03/05/06/08/09/10 inside 10000813, 10000816, 10000819; API-02/03/05/07/10/12 inside 10000861, 10000864, 10000869, 10000871), or was a held case that is not manual (S9-06, S10-08, S12-14) or settled by PRD v21 (S18-02, question 15 withdrawn).",
           'rows': rows}
    if '--write' in sys.argv:
        json.dump(out, open(os.path.join(ROOT, 'REVIEW-B.json'), 'w'), indent=1, ensure_ascii=False)
        print('written')

if __name__ == '__main__':
    main()

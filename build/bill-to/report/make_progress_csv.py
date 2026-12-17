"""make_progress_csv.py — 16 Dec 2026: where the automated Bill To run on STAGING is now, for the testing-status page (QA lead: "I need the artifact to show
the testing progress on Staging"). Reads the queue's status file (default /tmp/claude-0/stg.status, lines like
`stg-07-invoicing-to-the-bill-to done 10:26  1 failed  36 passed (24.2m)`, `STG1-START 09:19`, `STG1b-START` (queue picked up again after a stop),
`RELDAY-START/DONE`, `STG2-START/DONE`), the section-01 smoke log, and the follow-up list the second queue sources at its end
(/tmp/claude-0/e2e_stg2_extra.sh, read live: every `run <name> …` line is one follow-up step). Writes bill-to-staging-progress.csv: one row per step of
the three parts (first run 01-24 · release-day checks · second run 01-05 with pictures + follow-up checks), status done|running|waiting. A step with a
`done` line is done; the first one in queue order without one, once its part has started, is running. Read-only; never signs in anywhere.
Usage: python3 make_progress_csv.py [status-file]"""
import csv, os, re, sys, datetime as dt

STATUS = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/stg.status'
SMOKE = '/tmp/claude-0/q-stg-smoke01.log'
EXTRA = '/tmp/claude-0/e2e_stg2_extra.sh'
SLUG = {'01': 'saved-default-bill-to', '02': 'bill-invoices-to-in-customer-windows', '03': 'bill-to-on-job-customer-card', '04': 'authorizer-list',
        '05': 'locked-bill-to', '06': 'change-customer', '07': 'invoicing-to-the-bill-to', '08': 'documents-address-row', '09': 'invoice-email',
        '10': 'receivables', '11': 'reverse-and-invoice-again', '12': 'delete-payer', '13': 'work-order-log', '14': 'asset-work-orders-tab',
        '15': 'customer-portal', '16': 'quickbooks', '17': 'accountinghub', '18': 'ibs-and-invoice-export', '19': 'public-api',
        '20': 'totals-and-balances', '22': 'what-must-not-change', '23': 'internal-and-no-charge', '24': 'design'}
NAMES = {'01': 'Saved default Bill To on the customer page', '02': 'Bill Invoices To in New Customer and Edit Customer',
         '03': 'Bill To on the work order and part sale Customer card', '04': 'Authorizer list when someone else pays',
         '05': 'Locked Bill To - invoiced and deposits', '06': 'Change Customer with a Bill To', '07': 'Invoicing to the Bill To',
         '08': 'Customer, Bill To and Remit Payment To on invoices and estimates', '09': 'Invoice email to the Bill To',
         '10': 'Receivables follow the Bill To', '11': 'Reverse and invoice again', '12': 'Deleting a customer that pays for others',
         '13': 'Work Order Log', '14': 'Asset Work Orders tab - whole history and Customer filter', '15': 'Customer portal',
         '16': 'QuickBooks sync', '17': 'AccountingHub', '18': 'IBS and invoice export', '19': 'Public API',
         '20': 'Totals and balances follow the Bill To', '22': 'What must not change', '23': 'Internal and No Charge work orders',
         '24': 'Design - how it looks'}
Q1 = '02 03 04 05 06 07 08 09 10 11 12 13 14 20 22 23 17 18 16 15 19 24'.split()
Q2 = '01 02 03 04 05'.split()

# 17 Dec 2026 fix: the file holds several days; each line's DATE comes from walking the lines from START_DATE and rolling the day over when the clock
# goes back by more than 6 hours (the old code stamped every step with the file's modification day, so 16 Dec steps showed as 17 Dec).
START = dt.date.fromisoformat(os.environ.get('STG_START_DATE', '2026-12-16'))
lines = open(STATUS).read().splitlines() if os.path.exists(STATUS) else []
_day, _prev, DATED = START, None, []
for _ln in lines:
    _m = re.search(r'\b(\d\d):(\d\d)\b', _ln)
    if _m:
        _mins = int(_m[1]) * 60 + int(_m[2])
        if _prev is not None and _mins < _prev - 360: _day += dt.timedelta(days=1)
        _prev = _mins
    DATED.append((_ln, _day))
iso = lambda t: (t if (t and 'T' in t) else (f'{START.isoformat()}T{t}:00Z' if t else ''))
stamp = lambda d, hhmm: f'{d.isoformat()}T{hhmm}:00Z'
marks, done, restarts = {}, {}, {}
qdone = []
later, later_marks = [], {}
for ln, d0 in DATED:
    m = re.match(r'^(STG1|STG2|STG3|RELDAY|INV)([a-z]?)-(START|DONE)\s+(\d\d:\d\d)', ln.strip())
    if m:
        if m[2] and m[3] == 'START': restarts.setdefault(m[1], []).append(stamp(d0, m[4]))   # queue picked up again (e.g. STG1b-START) after a stop
        elif not m[2]: marks[f'{m[1]}-{m[3]}'] = stamp(d0, m[4])
        continue
    m = re.match(r'^(STG\d+)-(START|DONE)\s+(\d\d:\d\d)', ln.strip())
    if m: later_marks[f'{m[1]}-{m[2]}'] = stamp(d0, m[3]); continue
    m = re.match(r'^stg(\d+)[a-z]?(?:-chunk\d+)?\s+(done|stopped)\s+(\d\d:\d\d)(.*)$', ln.strip())   # 17 Dec: queues 34+ write "stg36 done 13:20  3 failed 1 passed" / "stg35-chunk2 done …" / "stg34 stopped …"
    if m:
        later_marks[f'STG{m[1]}-DONE'] = stamp(d0, m[3]); rest = m[4]; f = re.search(r'(\d+) failed', rest); p = re.search(r'(\d+) passed', rest)
        qdone.append({'step': f'5-q{m[1]}-{len(qdone)}', 'stage_order': 5, 'stage': 'Later checks', 'section_no': '', 'section': 'Design checks and re-runs (one queue)' if m[2] == 'done' else 'Queue stopped and replaced',
                      'status': 'done', 'started_at': '', 'finished_at': stamp(d0, m[3]), 'passed': p[1] if p else ('0' if f else ''), 'failed': f[1] if f else ('0' if p else ''), 'minutes': ''})
        continue
    m = re.match(r'^(stg\d*-\S+)\s+done\s+(\d\d:\d\d)(.*)$', ln.strip())
    if m:
        rest = m[3]; f = re.search(r'(\d+) failed', rest); p = re.search(r'(\d+) passed', rest); mi = re.search(r'\(([\d.]+)m\)', rest)
        z = '0' if (p or f) else ''   # no count at all (the step reported none) stays blank rather than a made-up 0
        done[m[1]] = {'finished': stamp(d0, m[2]), 'passed': p[1] if p else z, 'failed': f[1] if f else z, 'minutes': mi[1] if mi else ''}
        if not re.match(r'^stg[23]?-', m[1]): later.append(m[1])

# section 01 ran first on its own as a smoke test, before queue 1 started
if os.path.exists(SMOKE):
    s = re.sub(r'\x1b\[[0-9;]*[A-Za-z]', '', open(SMOKE, errors='replace').read())
    p = re.search(r'^\s+(\d+) passed(?: \(([\d.]+)m\))?', s, re.M); f = re.search(r'^\s+(\d+) failed', s, re.M); t0 = re.match(r'(\d\d:\d\d)', s)
    if p or f:
        done['stg-smoke01'] = {'finished': dt.datetime.fromtimestamp(os.path.getmtime(SMOKE), dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:00Z'),
                               'passed': p[1] if p else '0', 'failed': f[1] if f else '0', 'minutes': (p[2] if p and p[2] else '')}
        marks['SMOKE-START'] = t0[1] if t0 else ''

def label(run):
    """Plain words for a follow-up run name such as stg2-08-heavyduty, stg2-verify-a2, stg2-relday-309188v5b."""
    if 'relday' in run: return 'Release-day check (one test, again)'
    if 'verify' in run: return 'Extra check of earlier results'
    m = re.match(r'stg2-(\d\d)', run)
    return f"{NAMES.get(m[1], 'Section ' + m[1])} (some tests, again)" if m else 'Follow-up check'

rows = []
def stage(order, name, steps, start, restart_key):
    started, running_set = start, False
    for run, no, lab in steps:
        d = done.get(run); status = 'waiting'
        if d: status = 'done'
        elif start and not running_set:
            status, running_set = 'running', True
            started = max([started] + [t for t in restarts.get(restart_key, []) if t >= (started or '')])   # restarted queue: began at the restart
        rows.append({'step': f'{order}-{run}', 'stage_order': order, 'stage': name, 'section_no': no, 'section': lab, 'status': status,
                     'started_at': iso(started) if status in ('done', 'running') else '', 'finished_at': iso(d['finished']) if d else '',
                     'passed': d['passed'] if d else '', 'failed': d['failed'] if d else '', 'minutes': d['minutes'] if d else ''})
        if d: started = d['finished']

stage(1, 'First run', [('stg-smoke01', 1, NAMES['01'])], marks.get('SMOKE-START') or marks.get('STG1-START'), 'STG1')
stage(1, 'First run', [(f'stg-{s}-{SLUG[s]}', int(s), NAMES[s]) for s in Q1], marks.get('STG1-START'), 'STG1')
rows.append({'step': '2-rd', 'stage_order': 2, 'stage': 'Release-day checks', 'section_no': '', 'section': 'Release-day checks (records made before Bill To reached Staging)',
             'status': 'done' if 'RELDAY-DONE' in marks else 'running' if 'RELDAY-START' in marks else 'waiting',
             'started_at': iso(marks.get('RELDAY-START')), 'finished_at': iso(marks.get('RELDAY-DONE')), 'passed': '', 'failed': '', 'minutes': ''})
extra = re.findall(r'(?:^|\s)run\s+(stg2-\S+)', open(EXTRA).read(), re.M) if os.path.exists(EXTRA) else []
steps3 = ([('stg2-relday-309188v5', '', 'Release-day check (one test, again)')] if 'stg2-relday-309188v5' in done else []) + \
         [(f'stg2-{s}-{SLUG[s]}', int(s), NAMES[s]) for s in Q2] + [(r, '', label(r)) for r in extra]
stage(3, 'Second run with pictures', steps3, marks.get('STG2-START'), 'STG2')
if 'STG2-DONE' in marks:   # queue 2 ended: a step it never reached did not run here; queue 3 picks those up again as part 4
    rows = [r for r in rows if not (r['stage_order'] == 3 and r['status'] != 'done')]
STG3 = '/tmp/claude-0/e2e_stg3.sh'
runs4 = re.findall(r'(?:^|\s)run\s+(stg3-\S+)', open(STG3).read(), re.M) if os.path.exists(STG3) else []
if runs4:
    stage(4, 'Follow-up reruns', [(r, '', label(r.replace('stg3-', 'stg2-', 1))) for r in runs4], marks.get('STG3-START'), 'STG3')
    if 'STG3-DONE' in marks:
        rows = [r for r in rows if not (r['stage_order'] == 4 and r['status'] != 'done')]

# 17 Dec 2026: part 5 — every check run after the follow-up reruns (queues STG4 onward, one row per step, in the order they ran), plus the QuickBooks
# tests run by a separate worker (their posted comments in build/bill-to/stg/qb/results/). Plain names from the step name.
def label5(r):
    for k, v in [('sv14207pos', 'Card reader set up for the terminal-payment fix check'), ('sv14207', 'Terminal-payment fix (SV-14207): refusals checked'),
                 ('c10006520', 'Card-reader deposit refunded after the Bill To changed'), ('pnotif', 'Shop payment emails switched on in the portal'),
                 ('readerrefund', 'Comparison: a card-reader deposit refunded by hand'), ('verify-remit', 'Remit To on new invoices (checked again)'),
                 ('relday', 'Release-day check (again)'), ('c10006526', 'Three refund tests after the Bill To changed (online, card reader, refund in person)'), ('portal-seed', 'Portal test customers and contacts made on Staging')]:
        if k in r: return v
    m = re.search(r'-(\d\d)(?:-|$)', r); return f"{NAMES.get(m[1], 'Section ' + m[1])} (some tests, again)" if m else 'Follow-up check'
seen = set()
for r in later:
    if r in seen: continue
    seen.add(r); d = done[r]
    rows.append({'step': f'5-{r}', 'stage_order': 5, 'stage': 'Later checks', 'section_no': '', 'section': label5(r), 'status': 'done', 'started_at': '',
                 'finished_at': d['finished'], 'passed': d['passed'], 'failed': d['failed'], 'minutes': d['minutes']})
for k, t in sorted(later_marks.items()):
    q = k.rsplit('-', 1)[0]
    if k.endswith('START') and f'{q}-DONE' not in later_marks:
        rows.append({'step': f'5-{q}-running', 'stage_order': 5, 'stage': 'Later checks', 'section_no': '', 'section': 'Check running now', 'status': 'running',
                     'started_at': t, 'finished_at': '', 'passed': '', 'failed': '', 'minutes': ''})
rows.extend(qdone)
QBR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'stg', 'qb', 'results')
if os.path.isdir(QBR):
    fs = [os.path.join(QBR, f) for f in os.listdir(QBR) if f.endswith('.txt')]
    if fs:
        rows.append({'step': '5-quickbooks-worker', 'stage_order': 5, 'stage': 'Later checks', 'section_no': 16, 'section': 'QuickBooks sync (all tests, by a separate worker)',
                     'status': 'done', 'started_at': '', 'finished_at': dt.datetime.fromtimestamp(max(map(os.path.getmtime, fs)), dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:00Z'),
                     'passed': str(len(fs)), 'failed': '0', 'minutes': ''})
rows5 = sorted([r for r in rows if r['stage_order'] == 5], key=lambda r: r['finished_at'] or r['started_at']); rows = [r for r in rows if r['stage_order'] != 5] + rows5
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bill-to-staging-progress.csv')
with open(out, 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
from collections import Counter
print(out, len(rows), Counter((r['stage_order'], r['status']) for r in rows), 'markers:', sorted(marks))

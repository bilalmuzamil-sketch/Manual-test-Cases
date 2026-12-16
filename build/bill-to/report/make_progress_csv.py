"""make_progress_csv.py — 16 Dec 2026: where the automated Bill To run on STAGING is now, for the testing-status page (QA lead: "I need the artifact to show
the testing progress on Staging"). Reads the queue's status file (default /tmp/claude-0/stg.status, lines like
`stg-07-invoicing-to-the-bill-to done 10:26  1 failed  36 passed (24.2m)`, `STG1-START 09:19`, `RELDAY-START/DONE`, `STG2-START/DONE`) plus the
section-01 smoke log, and writes bill-to-staging-progress.csv: one row per step of the three stages (first run 01-24 · release-day checks ·
second run 01-05 with pictures), status done|running|waiting. A section with a `done` line is done; the first one in queue order without one,
once its stage has started, is running. Read-only; never signs in anywhere. Usage: python3 make_progress_csv.py [status-file]"""
import csv, os, re, sys, datetime as dt

STATUS = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/stg.status'
SMOKE = '/tmp/claude-0/q-stg-smoke01.log'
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

day = dt.datetime.fromtimestamp(os.path.getmtime(STATUS), dt.timezone.utc).date() if os.path.exists(STATUS) else dt.datetime.now(dt.timezone.utc).date()
iso = lambda hhmm: f'{day.isoformat()}T{hhmm}:00Z' if hhmm else ''
lines = open(STATUS).read().splitlines() if os.path.exists(STATUS) else []
marks, done, restarts = {}, {}, {}
for ln in lines:
    m = re.match(r'^(STG1|STG2|RELDAY)([a-z]?)-(START|DONE)\s+(\d\d:\d\d)', ln.strip())
    if m:
        if m[2] and m[3] == 'START': restarts.setdefault(m[1], []).append(m[4])   # queue picked up again (e.g. STG1b-START) after a stop
        elif not m[2] or m[3] == 'DONE' and m[1] != 'STG1': marks.setdefault(f'{m[1]}-{m[3]}', m[4])
        if m[1] == 'STG1' and m[3] == 'DONE' and not m[2]: marks['STG1-DONE'] = m[4]
        continue
    m = re.match(r'^(stg2?)-(\d\d)(-c\d+)?\S*\s+done\s+(\d\d:\d\d)(.*)$', ln.strip())
    if m:
        rest = m[5]; f = re.search(r'(\d+) failed', rest); p = re.search(r'(\d+) passed', rest); mi = re.search(r'\(([\d.]+)m\)', rest)
        key = (m[1], m[2] + (m[3] or ''))
        z = '0' if (p or f) else ''   # no count at all (the section reported none) stays blank rather than a made-up 0
        done[key] = {'finished': m[4], 'passed': p[1] if p else z, 'failed': f[1] if f else z, 'minutes': mi[1] if mi else ''}

rows = []
def stage(order, name, steps, key, start):
    started, running_set = start, False
    for sec, label in steps:
        d = done.get((key, sec)); status = 'waiting'
        if d: status = 'done'
        elif start and not running_set: status, running_set = 'running', True
        if status == 'running':   # a queue restarted after a stop: the running section began at the latest restart, not at the last finish
            started = max([started] + [t for t in restarts.get({'stg': 'STG1', 'stg2': 'STG2'}[key], []) if t >= (started or '')])
        rows.append({'step': f'{order}-{sec}', 'stage_order': order, 'stage': name, 'section_no': int(sec[:2]), 'section': label, 'status': status,
                     'started_at': iso(started) if status in ('done', 'running') else '', 'finished_at': iso(d['finished']) if d else '',
                     'passed': d['passed'] if d else '', 'failed': d['failed'] if d else '', 'minutes': d['minutes'] if d else ''})
        if d: started = d['finished']

# section 01 ran first on its own as a smoke test, before queue 1 started
if os.path.exists(SMOKE):
    s = re.sub(r'\x1b\[[0-9;]*[A-Za-z]', '', open(SMOKE, errors='replace').read())
    p = re.search(r'^\s+(\d+) passed(?: \(([\d.]+)m\))?', s, re.M); f = re.search(r'^\s+(\d+) failed', s, re.M)
    t0 = re.match(r'(\d\d:\d\d)', s)
    if p or f:
        fin = dt.datetime.fromtimestamp(os.path.getmtime(SMOKE), dt.timezone.utc).strftime('%H:%M')
        done[('stg', '01')] = {'finished': fin, 'passed': p[1] if p else '0', 'failed': f[1] if f else '0', 'minutes': (p[2] if p and p[2] else '')}
        marks.setdefault('SMOKE-START', t0[1] if t0 else '')
stage(1, 'First run', [('01', NAMES['01'])], 'stg', marks.get('SMOKE-START') or marks.get('STG1-START'))
rows[-1]['status'] = 'done' if ('stg', '01') in done else rows[-1]['status']
stage(1, 'First run', [(s, NAMES[s]) for s in Q1], 'stg', marks.get('STG1-START'))
rd = {'step': '2-rd', 'stage_order': 2, 'stage': 'Release-day checks', 'section_no': '', 'section': 'Release-day checks (records made before Bill To reached Staging)',
      'status': 'done' if 'RELDAY-DONE' in marks else 'running' if 'RELDAY-START' in marks else 'waiting',
      'started_at': iso(marks.get('RELDAY-START')), 'finished_at': iso(marks.get('RELDAY-DONE')), 'passed': '', 'failed': '', 'minutes': ''}
rows.append(rd)
stage(3, 'Second run with pictures', [(s, NAMES[s]) for s in Q2] + [('06-c10005322', NAMES['06'] + ' (one test)')], 'stg2', marks.get('STG2-START'))
if 'STG2-DONE' in marks:
    for r in rows:
        if r['stage_order'] == 3 and r['status'] != 'done': r['status'] = 'done'

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bill-to-staging-progress.csv')
with open(out, 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
from collections import Counter
print(out, len(rows), Counter((r['stage_order'], r['status']) for r in rows), 'markers:', sorted(marks))

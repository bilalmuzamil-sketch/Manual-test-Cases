"""make_final_progress_csv.py — 19 Dec 2026: where the Bill To FINAL PASS (Rule 168 TMS Evidence Run) is now, for its status page.
Reads /tmp/claude-0/final.status (lines from stg/final/final_queue.sh: `final-<file> START HH:MM`, `final-<file> done HH:MM N passed M failed`;
release-day: `final-rd START/done`; other tools: `final3-<name> START/done`) and /tmp/claude-0/final-part3.txt (one `name|what it covers` per line, the
Part 3 steps in order; may grow). Writes bill-to-final-progress.csv with the same columns as bill-to-staging-progress.csv. Read-only; signs in nowhere.
Usage: python3 make_final_progress_csv.py [status-file]"""
import csv, os, re, sys, datetime as dt
NAMES = {'01': 'Saved default Bill To on the customer page', '02': 'Bill Invoices To in New Customer and Edit Customer',
         '03': 'Bill To on the work order and part sale Customer card', '04': 'Authorizer list when someone else pays',
         '05': 'Locked Bill To - invoiced and deposits', '06': 'Change Customer with a Bill To', '07': 'Invoicing to the Bill To',
         '08': 'Customer, Bill To and Remit Payment To on invoices and estimates', '09': 'Invoice email to the Bill To',
         '10': 'Receivables follow the Bill To', '11': 'Reverse and invoice again', '12': 'Deleting a customer that pays for others',
         '13': 'Work Order Log', '14': 'Asset Work Orders tab - whole history and Customer filter', '15': 'Customer portal',
         '16': 'QuickBooks sync', '17': 'AccountingHub', '18': 'IBS and invoice export', '19': 'Public API',
         '20': 'Totals and balances follow the Bill To', '22': 'What must not change', '23': 'Internal and No Charge work orders',
         '24': 'Design - how it looks'}
NAMES['08b'] = 'Remit To this address'
STATUS = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/final.status'
P3 = '/tmp/claude-0/final-part3.txt'
FILES = ('01-saved-default-bill-to 02-bill-invoices-to-in-customer-windows 03-bill-to-on-job-customer-card 04-authorizer-list 05-locked-bill-to '
         '06-change-customer 07-invoicing-to-the-bill-to 08-documents-address-row 08b-remit-to-this-address 09-invoice-email 10-receivables '
         '11-reverse-and-invoice-again 12-delete-payer 13-work-order-log 14-asset-work-orders-tab 20-totals-and-balances 22-what-must-not-change '
         '23-internal-and-no-charge 17-accountinghub 18-ibs-and-invoice-export 16-quickbooks 15-customer-portal 19-public-api 24-design').split()
lines = open(STATUS).read().splitlines() if os.path.exists(STATUS) else []
day = dt.datetime.now(dt.timezone.utc).date()
def iso(hm):
    # the status lines carry HH:MM only; the final pass started 19 Dec 2026 — a time earlier than the previous line's is the next day
    return hm
stamps = []; d = dt.date(2026, 12, 19); prev = None
for ln in lines:
    m = re.search(r'\b(\d\d):(\d\d)\b', ln)
    if m:
        t = (int(m.group(1)), int(m.group(2)))
        if prev and t < prev: d += dt.timedelta(days=1)
        prev = t; stamps.append((ln, f'{d.isoformat()}T{t[0]:02d}:{t[1]:02d}:00Z'))
    else: stamps.append((ln, ''))
def find(key, word):
    hit = [(ln, ts) for ln, ts in stamps if ln.startswith(key + ' ' + word)]
    return hit[-1] if hit else (None, '')
rows = []
def add(step, order, stage, no, sec, key):
    dl, dts = find(key, 'done'); sl, sts = find(key, 'START')
    status = 'done' if dl else ('running' if sl else 'waiting')
    p = re.search(r'(\d+) passed', dl or ''); f = re.search(r'(\d+) failed', dl or '')
    mins = ''
    if sts and dts: mins = round((dt.datetime.fromisoformat(dts[:-1]) - dt.datetime.fromisoformat(sts[:-1])).total_seconds() / 60, 1)
    rows.append({'step': step, 'stage_order': order, 'stage': stage, 'section_no': no, 'section': sec, 'status': status, 'started_at': sts,
                 'finished_at': dts, 'passed': p.group(1) if p else ('0' if dl else ''), 'failed': f.group(1) if f else ('0' if dl else ''), 'minutes': mins})
for fl in FILES:
    no = fl.split('-')[0]; add('1-' + fl, 1, 'Automated tests', no.lstrip('0') or '0', NAMES.get(no, 'Remit To this address' if no == '08b' else fl), 'final-' + fl)
add('2-rd', 2, 'Release-day checks', '', 'Release-day checks', 'final-rd')
if os.path.exists(P3):
    for ln in open(P3).read().splitlines():
        if '|' in ln:
            name, what = ln.split('|', 1); add('3-' + name.strip(), 3, 'Tests run with other tools', '', what.strip(), 'final3-' + name.strip())
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bill-to-final-progress.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
from collections import Counter
print('bill-to-final-progress.csv', len(rows), Counter(r['status'] for r in rows))

"""make_status_csv.py — 11 Dec 2026: snapshot of Bill To run 62 for the testing-status page (QA lead: "the easiest version for everyone",
Skipped left out). Reads TMS live (run items + newest result), writes bill-to-run62-status.csv: one row per test that is not Skipped."""
import json, re, sys, csv, html, datetime
sys.path.insert(0, '../../testing-tools'); import tms_prefix_sweep as t
N = {1: 'Passed', 2: 'Blocked', 3: 'Untested', 4: 'Retest', 5: 'Failed', 6: 'Skipped'}
TK = {'SV-14092': 'QA Complete', 'SV-14093': 'QA Complete', 'SV-14101': 'In Progress', 'SV-14102': 'In Progress', 'SV-14103': 'Ready to Fix', 'SV-14105': 'Ready to Fix'}  # read live 14 Dec 2026 14:20 UTC (SV-14101/14102 In Progress)
items = t.items(62); rows = []
for it in items:
    st = N.get(it.get('current_status'), str(it.get('current_status')))
    if st == 'Skipped': continue
    title = it.get('title') or ''; m = re.match(r'^\s*(SV-\d+)(?:\s*,\s*SV-\d+)*\s*-\s+', title); ticket = m.group(1) if m else ''
    clean = title[m.end():] if m else title
    if st == 'Failed' and not ticket:
        com = ' '.join((r.get('comment') or '') for r in t.c(f"/run-items/{it['id']}/results").get('data', [])[:1]); f = re.search(r'Follow the status here\W+\S*?(SV-\d+)', html.unescape(com)); ticket = f.group(1) if f else ''
    staging = clean.startswith('Staging - ')
    if st == 'Passed': state, wait = 'Passed', ''
    elif st == 'Untested' and staging: state, wait = 'Waiting for Staging', 'Bill To to reach Staging'
    elif st == 'Untested': state, wait = 'Waiting for the portal release', 'The customer portal part of Bill To to be built (SV-12318)'  # 12 Dec: new S16-R2a test
    elif st == 'Failed': state, wait = 'Failed', 'Developer fix (' + ticket + ')'
    elif st == 'Blocked' and it['id'] in (296922, 296923, 296925): state, wait = 'Blocked', 'Reverse is blocked on paid invoices since Accounting Hub went live (14 Dec)'
    elif st == 'Blocked' and ticket: state, wait = 'Blocked', 'Developer fix (' + ticket + ')'  # 14 Dec: the v33 portal tests 587676/587677 wait on SV-14105
    elif st == 'Blocked': state, wait = 'Blocked', 'Cannot run as written (needs Change Customer on an invoiced job)'
    else: state, wait = st, ''
    sec = re.sub(r'^\s*\d+\s*[—\-·.]?\s*', '', it.get('section_name') or '')
    rows.append({'test': it['id'], 'case': it.get('case_id'), 'area': sec or 'Other', 'title': clean.replace('Staging - ', '', 1) if staging else clean,
                 'site': 'Staging' if staging else 'Test site', 'state': state, 'waiting_on': wait, 'ticket': ticket, 'ticket_status': TK.get(ticket, '')})
with open('bill-to-run62-status.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
from collections import Counter
print(len(rows), Counter(r['state'] for r in rows)); print(Counter(r['area'] for r in rows).most_common(30))

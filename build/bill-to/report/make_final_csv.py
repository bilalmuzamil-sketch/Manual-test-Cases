"""make_final_csv.py — 19 Dec 2026: FINAL PASS copy of make_staging_csv.py (Rule 168 TMS Evidence Run). A test counts once its newest result was posted
after the final pass started (FINAL_START, default 2026-12-19T13:45) AND its comment says "Final pass". Writes bill-to-final-status.csv.
Original header follows. make_staging_csv.py — 16 Dec 2026: Bill To run 62 on STAGING for the testing-status page (QA lead: "The artifact should be updated separately for Staging.
Primarily NOW it should show the updates from staging Only"). Reads TMS live. A test counts as tested on Staging only when its newest result was posted
after Bill To reached Staging (16 Dec 2026 09:15 UTC) AND that result's comment names Staging; everything else is "Not yet run on Staging".
Writes bill-to-staging-status.csv (one row per test that is not Skipped). Usage: python3 make_staging_csv.py"""
import re, sys, csv, html
sys.path.insert(0, '../../testing-tools'); import tms_prefix_sweep as t
import os
START = os.environ.get('FINAL_START', '2026-12-19T13:45')
N = {1: 'Passed', 2: 'Blocked', 3: 'Untested', 4: 'Retest', 5: 'Failed', 6: 'Skipped'}
items = t.items(62); rows = []
# Not run on Staging by the QA lead's decision (17 Dec 2026: "if that has been tested on the QA branch and it passed the test then no need to run it on staging"):
# 296631 / case 10000673 (old paid work order needs a developer-prepared record; Passed on the QA site 11 Dec, TMS 94117). QA lead, same day: "consider that test in TMS
# as passed too" → counted as Passed with its QA-site date; the page's note says it passed on the QA site.
RELDAY_SPENT = {296851, 309188}  # 20 Dec: release-day records used up on 16 Dec; their 16 Dec Staging pass counts (17 Dec decision W4)
NOT_ON_STAGING = {296631, 587677}  # 587677 / 10006522 (ShopView taken offline by a developer, Passed on the QA site 15 Dec, TMS 99530): same shape, handled as the 17 Dec ruling (Rule 164)
for it in items:
    if it.get('current_status') == 6: continue
    title = it.get('title') or ''; m = re.match(r'^\s*(SV-\d+)(?:\s*,\s*SV-\d+)*\s*-\s+', title); clean = title[m.end():] if m else title
    release = clean.startswith('Staging - '); clean = clean.replace('Staging - ', '', 1)
    lr = it.get('latest_result') or {}; state, when, ticket = 'Not yet run on Staging', '', ''
    if (lr.get('created_at') or '') >= START:
        res = t.c(f"/run-items/{it['id']}/results").get('data', [])
        top = next((r for r in res if r.get('id') == lr.get('id')), res[0] if res else {})
        com = html.unescape(re.sub(r'<[^>]+>', ' ', top.get('comment') or ''))
        if re.search(r'\bFinal pass\b', com, re.I) and re.search(r'\bStaging\b', com):
            state = {1: 'Passed on Staging', 5: 'Failed on Staging', 2: 'Blocked on Staging', 4: 'Retest on Staging'}.get(lr.get('status'), 'Not yet run on Staging')
            when = lr['created_at'][:16].replace('T', ' ') + ' UTC'
            f = re.search(r'Follow the status here\W+\S*?(SV-\d+)', com) or re.search(r'\b(SV-\d{4,6})\b', com)
            ticket = (m.group(1) if m else '') or (f.group(1) if f and state != 'Passed on Staging' else '')
    # 20 Dec 2026: the two release-day tests whose pre-release records were used up by their 16 Dec Staging run cannot be run again (no record dated
    # before the release can be made after it). Their 16 Dec Staging pass counts (QA lead's 17 Dec decision, W4; Rule 164) — shown as that, with its date.
    if it['id'] in RELDAY_SPENT and it.get('current_status') == 1 and state == 'Not yet run on Staging':
        state, when = 'Passed on Staging', (lr.get('created_at') or '')[:16].replace('T', ' ') + ' UTC (release day; cannot be run again)'
    if it['id'] in NOT_ON_STAGING and it.get('current_status') == 1: state, when = 'Passed on Staging', (lr.get('created_at') or '')[:16].replace('T', ' ') + ' UTC (QA site)'
    sec = re.sub(r'^\s*\d+\s*[—\-·.]?\s*', '', it.get('section_name') or '')
    rows.append({'test': it['id'], 'case': it.get('case_id'), 'area': sec or 'Other', 'title': clean, 'kind': 'Release-day check' if release else 'Bill To check',
                 'state': state, 'tested_at': when, 'ticket': ticket})
with open('bill-to-final-status.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
from collections import Counter
print(len(rows), Counter(r['state'] for r in rows), Counter(r['kind'] for r in rows))

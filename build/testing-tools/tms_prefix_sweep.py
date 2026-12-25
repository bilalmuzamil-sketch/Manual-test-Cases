#!/usr/bin/env python3
"""tms_prefix_sweep.py — RULE 133 for TMS (tms.shopview.com): every Failed / Blocked / Retest test whose result names a ticket carries
"SV-nnnnn - " at the start of its case title; a test that is Passed has NO prefix. Untested and retired/Skipped (status 6) tests are left exactly as they are. QA lead 20 Oct 2026, repeated
10 Dec 2026: "any test which is less than passed based on a ticket MUST have a title prefix with their Story defect number".

  python3 build/testing-tools/tms_prefix_sweep.py --run 62 --dry-run     list what would change, write nothing
  python3 build/testing-tools/tms_prefix_sweep.py --run 62               apply (title only, read back, run item refreshed to the new case version)

Where the ticket comes from (same as prefix_ticket_titles.py for TestRail): the test's newest results, newest first, up to and including the
newest result in its CURRENT status — the result's `defects` field and every SV-nnnnn in the comment ("Follow the status here <link>").
ONLY the `defects` field and the "Follow the status here <link>" line count — a ticket merely MENTIONED in the comment (background, a closed
not-a-bug ticket, a source quote) is NOT the ticket the test rests on (10 Dec 2026: three such mentions in run 62 would have been prefixed
wrongly). Mentions on non-passed tests with no counted ticket are listed at the end as "check by hand", never written.
Several keys → "SV-a, SV-b - <title>". An existing "SV-… - " prefix is replaced, never stacked.
Never touched: Vladimir Tomovic's cases (TMS user 2; TestRail user 1 — Rule 38) and cases flagged automated (automation_status 3) unless
--include-automated (then tell Vlad, Rules 65/71). The Expected field is never sent (Rule 114); the tool checks it is unchanged after.
Token: /tmp/tms/token (never committed). Log: build/testing-tools/logs/tms_prefix_sweep-<run>-<utc>.json
"""
import argparse, datetime, json, os, re, subprocess, sys, time
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.popen('git rev-parse --show-toplevel').read().strip(), 'build/testing-tools')); import case_edit_guard
B = 'https://tms.shopview.com/api/v1'; KEY = re.compile(r'\bSV-\d{3,6}\b'); PFX = re.compile(r'^\s*SV-\d{3,6}(?:\s*,\s*SV-\d{3,6})*\s*-\s+')
NONPASS = {2: 'blocked', 4: 'retest', 5: 'failed'}; VLADIMIR = {2}
FOLLOW = re.compile(r'Follow the status here\W+(?:https?://\S*?/browse/)?(SV-\d{3,6})'); MENTIONED = {}
T = open('/tmp/tms/token').read().strip()
def c(path, method='GET', body=None):
    a = ['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json']
    if body is not None: a += ['-X', method, '-H', 'Content-Type: application/json', '--data', json.dumps(body)]
    r = subprocess.run(a + [B + path], capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
def items(run):
    out, pg = [], 1
    while True:
        d = c(f'/runs/{run}/items?per_page=250&page={pg}'); x = d.get('data', []); out += x
        if len(out) >= d.get('meta', {}).get('total', 0) or not x: return out
        pg += 1
def tickets(iid, status):
    res = c(f'/run-items/{iid}/results').get('data', []); keys = []
    for r in res:  # newest first
        for k in KEY.findall(json.dumps(r.get('defects') or '')) + FOLLOW.findall(r.get('comment') or ''):
            if k not in keys: keys.append(k)
        for k in KEY.findall(r.get('comment') or ''):
            if k not in keys and k not in MENTIONED.setdefault(iid, []): MENTIONED[iid].append(k)
        if r.get('status') == status: break
    return keys
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--run', type=int, required=True); ap.add_argument('--dry-run', action='store_true'); ap.add_argument('--include-automated', action='store_true')
    a = ap.parse_args(); log = []; changed = 0
    for it in items(a.run):
        st, cid, title = it['current_status'], it['case_id'], it['title']; base = PFX.sub('', title)
        want = base
        if st in NONPASS:
            ks = tickets(it['id'], st)
            if ks: want = f"{', '.join(sorted(ks, key=lambda k: int(k[3:])))} - {base}"
        if st in NONPASS and want == base and MENTIONED.get(it['id']): print(json.dumps({'check_by_hand': it['id'], 'status': NONPASS[st], 'mentions': MENTIONED[it['id']], 'title': title})[:300])
        if st not in NONPASS and st != 1: continue  # untested / retired (6) / other: never touched, either way
        if want == title: continue
        cs = c(f'/cases/{cid}'); cs = cs.get('data', cs); row = {'item': it['id'], 'case': cid, 'status': NONPASS.get(st, st), 'from': title, 'to': want}
        if cs.get('created_by') in VLADIMIR: row['skip'] = 'Vladimir (Rule 38)'
        elif cs.get('automation_status') == 3 and not a.include_automated: row['skip'] = 'automated - needs the QA lead (Rule 71)'
        elif cs.get('title') != title and PFX.sub('', cs.get('title', '')) != base: row['skip'] = 'case title changed since the run pinned it - check by hand'
        elif not a.dry_run:
            case_edit_guard.ticket_number_only(cs.get('title'), want) or case_edit_guard.require(cid, 'title'); exp = cs.get('expected'); p = c(f'/cases/{cid}', 'PATCH', {'title': want}); p = p.get('data', p)
            uv = c(f'/runs/{a.run}/items/update-version', 'POST', {'case_ids': [cid]}); cs2 = c(f'/cases/{cid}'); cs2 = cs2.get('data', cs2)
            row.update(read_back=cs2.get('title'), ok=cs2.get('title') == want, expected_unchanged=cs2.get('expected') == exp, update_version=str(uv)[:80]); changed += row['ok']; time.sleep(0.5)
        log.append(row); print(json.dumps(row, ensure_ascii=False)[:400])
    os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logs'), exist_ok=True)
    fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logs', f"tms_prefix_sweep-{a.run}-{datetime.datetime.utcnow():%Y%m%dT%H%M%SZ}.json")
    json.dump(log, open(fn, 'w'), indent=1, ensure_ascii=False); print(f'{len(log)} to change, {changed} changed{" (dry run)" if a.dry_run else ""}; log {fn}')
if __name__ == '__main__': main()

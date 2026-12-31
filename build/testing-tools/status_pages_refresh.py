#!/usr/bin/env python3
"""status_pages_refresh.py — the refresh of the two status pages (Ship To, Technician Production) in three short steps: read Jira + TMS, upload what changed, write the datasets (QA lead 30 Dec 2026: Technician Production every 10 hours).
  1. status_pages_refresh.py read tp|sh        reads the run and Jira again into the page's CSV files; prints which files differ from the last publish and what changed (upload only those, with mcp upload_asset, shared_live "org" for tp; see SLUG)
  2. status_pages_refresh.py stamp tp|sh status.csv=<opaque_id> tickets.csv=<opaque_id> all-defects.csv=<opaque_id>   puts the new file addresses and the time into docs/*.json; then db_write_files op set datasets/<name> with ifVersion (without the claude-artifacts tools, 31 Dec 2026: Artifact publish with asset:true + url for each CSV, then ArtifactData batch with file_path and if_version) (db_get gives it) and commit
  3. after that nothing else: no message to the QA lead when only the hour changed; a changed number or ticket status is told to him in two lines"""
import csv, datetime, json, os, subprocess, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = {'tp': ('technician-production-run/final', ['python3', 'make_final_csv.py'], '8eb8422f-85da-4d4a-853e-4132360e0b09', 'org'), 'sh': ('ship-to/report/final', ['bash', 'refresh.sh'], 'b43696f0-658f-46a2-9ffa-d1b5e0ec7659', '?')}
if len(sys.argv) < 3 or sys.argv[1] not in ('read', 'stamp') or sys.argv[2] not in P: sys.exit(__doc__)
d, cmd, slug, shared = P[sys.argv[2]]; os.chdir(f'{B}/{d}'); F = {'status.csv': ('tests', 'case', 'state'), 'tickets.csv': ('tickets', 'ticket', 'status'), 'all-defects.csv': ('alldefects', 'ticket', 'status')}
rows = lambda f: list(csv.DictReader(open(f)))
if sys.argv[1] == 'read':
    old = {f: rows(f) for f in F}; r = subprocess.run(cmd, capture_output=True, text=True); print(r.stdout[-900:], r.stderr[-300:]); print('SLUG', slug, 'shared', shared)
    if r.returncode: sys.exit('NOT refreshed: do not publish')
    cut = lambda L: [{k: v for k, v in x.items() if k != 'read_at'} for x in L]
    for f, (ds, key, st) in F.items():
        new = rows(f); o = {x[key]: x for x in old[f]}; ch = [f"{x[key]}: {o[x[key]][st] if x[key] in o else 'new'} -> {x[st]}" for x in new if x[key] not in o or o[x[key]][st] != x[st]] + [f'{k}: gone' for k in o if k not in {x[key] for x in new}]
        print(f, 'UPLOAD' if cut(new) != cut(old[f]) or f == 'all-defects.csv' else 'same', os.path.abspath(f), '->', 'datasets/' + ds, '|', '; '.join(ch[:12]) or 'no status changed')   # all-defects.csv always: it carries the hour Jira was read
else:
    at = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:00Z')
    for a in sys.argv[3:]:
        f, u = a.split('='); p = f'docs/{F[f][0]}.json'; j = json.load(open(p)); j['source'] = {**j['source'], 'url': '/_blob/' + u}; j['updated'] = {**j.get('updated', {}), 'at': at}; json.dump(j, open(p, 'w'), indent=1); print('datasets/' + F[f][0], os.path.abspath(p))

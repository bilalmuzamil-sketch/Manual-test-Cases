"""proof_summary.py — 17 Dec 2026: turns the proof passes (/tmp/claude-0/proof/<pass>.json, Playwright JSON reporter) into handover/PROOF.md:
per test, the result of every pass and its time; tests that failed in any pass are listed first with the first line of their error
(scrubbed: no e-mail addresses, cut to 160 characters). Usage: python3 handover/proof_summary.py"""
import json, glob, os, re, datetime
D = '/tmp/claude-0/proof'; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'PROOF.md')
order = ['h1', 'h2', 'h3', 'headed']; passes = sorted((os.path.basename(f)[:-5] for f in glob.glob(f'{D}/*.json')), key=lambda p: (order.index(p) if p in order else 99, p))
rows = {}
def walk(s, file):
    for sp in s.get('specs', []):
        for t in sp.get('tests', []):
            r = (t.get('results') or [{}])[-1]; st = r.get('status', t.get('status', '?')); err = ((r.get('error') or {}).get('message') or '').strip().splitlines()
            e = re.sub(r'\x1b\[[0-9;]*m', '', err[0] if err else ''); e = re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+', '<email>', e)[:160]
            rows.setdefault(sp['title'], {'file': file})[P] = (st, round((r.get('duration') or 0) / 1000), e)
    for c in s.get('suites', []): walk(c, file)
for P in passes:
    try: j = json.load(open(f'{D}/{P}.json'))
    except Exception: continue
    for s in j.get('suites', []): walk(s, s.get('file', s.get('title', '')))
bad = {k: v for k, v in rows.items() if any(v.get(p, ('',))[0] not in ('passed', 'skipped') for p in passes if p in v)}
L = [f'# Hand-over proof — Bill To suite on Staging ({len(rows)} tests)', '', f'Updated {datetime.datetime.utcnow():%Y-%m-%d %H:%M} UTC from passes: {", ".join(passes) or "none yet"}. '
     'Each pass = the whole hand-over set (`playwright.handover.config.ts`), one worker, no retries; `headed` runs with the browser on screen (Xvfb).', '']
for p in passes:
    c = {}
    for v in rows.values():
        if p in v: c[v[p][0]] = c.get(v[p][0], 0) + 1
    L.append(f'- **{p}**: ' + ', '.join(f'{n} {k}' for k, n in sorted(c.items())))
L += ['', f'## Failed in at least one pass ({len(bad)})', '', '| Test | File | ' + ' | '.join(passes) + ' | First error |', '|---|---|' + '---|' * len(passes) + '---|']
for k, v in sorted(bad.items()):
    e = next((v[p][2] for p in passes if p in v and v[p][2]), '')
    L.append(f'| {k} | {v["file"]} | ' + ' | '.join((v[p][0] if p in v else '-') for p in passes) + f' | {e.replace("|", "/")} |')
L += ['', '## Every test', '', '| Test | ' + ' | '.join(f'{p} (s)' for p in passes) + ' |', '|---|' + '---|' * len(passes)]
for k, v in sorted(rows.items()): L.append(f'| {k} | ' + ' | '.join((f'{v[p][0]} {v[p][1]}' if p in v else '-') for p in passes) + ' |')
open(OUT, 'w').write('\n'.join(L) + '\n'); print(OUT, len(rows), 'tests,', len(bad), 'failed somewhere')

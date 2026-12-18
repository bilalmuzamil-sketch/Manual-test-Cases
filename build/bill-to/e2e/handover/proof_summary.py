"""proof_summary.py — 17 Dec 2026: turns the proof passes (/tmp/claude-0/proof/<pass>.json, Playwright JSON reporter) into handover/PROOF.md:
per test, the result of every pass and its time; tests that failed in any pass are listed first with the first line of their error
(scrubbed: no e-mail addresses, cut to 160 characters). Usage: python3 handover/proof_summary.py"""
import json, glob, os, re, datetime
D = '/tmp/claude-0/proof'; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'PROOF.md')
# 18 Dec 2026: the container restarted twice in one night and killed passes part-way. A pass may now be run in PARTS — "h3", "h3b", "h3c" (resumed
# after a restart) or "headed-07" (one file per part) — and every part is counted under its pass (later parts win for a test run twice). A part
# that was killed has no JSON: its log is read instead (a test counts as passed only when the NEXT test started and no failure block names it;
# the test running at the kill is left out).
def base(p): m = re.match(r'^(h\d+|headed\d*|fix\d+)(?:[a-z]|-.+)?$', p); return m.group(1) if m else p
order = ['h1', 'h2', 'h3', 'headed', 'h4']
parts = sorted({os.path.basename(f)[:-5] for f in glob.glob(f'{D}/*.json')} | {os.path.basename(f)[:-4] for f in glob.glob(f'{D}/*.log') if re.match(r'^(h\d+|headed)', os.path.basename(f))})
passes = sorted({base(p) for p in parts}, key=lambda p: (order.index(p) if p in order else 99, p))
rows = {}
def from_log(part, P):
    try: t = re.sub(r'\x1b\[[0-9;]*[A-Za-z]', '', open(f'{D}/{part}.log', errors='replace').read())
    except Exception: return
    started = [(m.group(1), m.group(2)) for m in re.finditer(r'^\[\d+/\d+\] (tests/[^:]+):\d+:\d+ › .* › ([^›\n]+?)\s*$', t, re.M)]
    failed = {m.group(1).strip() for m in re.finditer(r'^\s+\d+\) tests/[^\n]* › ([^›\n]+?)\s*$', t, re.M)}
    for f, title in started[:-1]:
        title = title.strip(); rows.setdefault(title, {'file': f.split('/')[-1]})[P] = ('failed' if title in failed else 'passed', 0, 'see log' if title in failed else '')
def walk(s, file):
    for sp in s.get('specs', []):
        for t in sp.get('tests', []):
            r = (t.get('results') or [{}])[-1]; st = r.get('status', t.get('status', '?')); err = ((r.get('error') or {}).get('message') or '').strip().splitlines()
            e = re.sub(r'\x1b\[[0-9;]*m', '', err[0] if err else ''); e = re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+', '<email>', e)[:160]
            rows.setdefault(sp['title'], {'file': file})[P] = (st, round((r.get('duration') or 0) / 1000), e)
    for c in s.get('suites', []): walk(c, file)
for part in parts:
    P = base(part)
    try: j = json.load(open(f'{D}/{part}.json'))
    except Exception: from_log(part, P); continue
    for s in j.get('suites', []): walk(s, s.get('file', s.get('title', '')))
bad = {k: v for k, v in rows.items() if any(v.get(p, ('',))[0] not in ('passed', 'skipped') for p in passes if p in v)}
L = [f'# Hand-over proof — Bill To suite on Staging ({len(rows)} tests)', '', f'Updated {datetime.datetime.utcnow():%Y-%m-%d %H:%M} UTC from passes: {", ".join(passes) or "none yet"} (parts: {", ".join(parts)}). '
     'Each pass = the whole hand-over set (`playwright.handover.config.ts`), one worker, no retries; `headed` runs with the browser on screen (Xvfb). '
     'A pass cut by a container restart is resumed from the file it stopped in (h3b, h3c …); a time of 0 s means the result was read from the log.', '']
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

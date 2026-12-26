"""sheet_staging.py — contact sheets to look at before posting: for each verified test of a section its annotated pictures side by side (made by post_run70.py --dry), 6 tests a sheet. Usage: python3 sheet_staging.py <section> → /tmp/claude-0/shipto/sheet-<section>-<n>.jpg"""
import glob, json, re, subprocess, sys, os
s = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); ids = [c['id'] for c in json.load(open(f'{H}/../e2e/cases/{s}.json'))]; rows = []; led = json.load(open(f'{H}/results/posted-staging.json'))
for o in glob.glob(f'/tmp/claude-0/shipto/sheet-{s}-*.jpg'): os.remove(o)
seen = {json.load(open(f))['id'] for f in glob.glob(f'/tmp/claude-0/out/st-g*/*/result.json')}
for i in ids:
    P = sorted(glob.glob(f'/tmp/claude-0/st-pics/{i}-Screenshot-*.png'), key=lambda p: int(re.search(r'-(\d+)\.png', p).group(1)))
    if i in seen and i not in led and P and os.path.getmtime(P[0]) > os.path.getmtime(f'{H}/snap-70-staging-start.json'): rows.append((i, P[-5:]))
n = 0
for k in range(0, len(rows), 6):
    R = []
    for i, P in rows[k:k + 6]:
        o = f'/tmp/claude-0/shipto/row-{i}.jpg'; subprocess.run(['montage', '-label', '', *P, '-tile', '5x1', '-geometry', '620x400+3+3', '-title', i, o]); R.append(o)
    subprocess.run(['convert', *R, '-append', f'/tmp/claude-0/shipto/sheet-{s}-{n}.jpg']); n += 1
print(len(rows), 'tests', n, 'sheets')

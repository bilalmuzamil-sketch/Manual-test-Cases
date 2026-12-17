"""annot.py — 17 Dec 2026, Bill To run 62 QuickBooks tests on Staging: turn one test's raw pictures into numbered, annotated result pictures.
Usage: /usr/bin/python3 annot.py <item> <plan.json>
plan.json = [[<source picture number>, "<step label, e.g. Step 3>", "<what the picture shows>"], …] in RESULT order; result picture k gets the title
"Screenshot k · <step label> · <what it shows>" and the boxes the runner recorded for that source picture (marks.json: green = as expected, red = not).
Sources: /tmp/claude-0/stgqb/ev/<item>/ (Screenshot-N-*.png at 2x, QB-N-*.png at 1x — QuickBooks pictures show the QA lead's account, never committed).
Output: /tmp/claude-0/stgqb/post/<item>/Screenshot-<k>.png; prints the list in order (for r16_post.py)."""
import json, os, subprocess, sys
item, plan = sys.argv[1], json.load(open(sys.argv[2]))
src = f'/tmp/claude-0/stgqb/ev/{item}/'; out = f'/tmp/claude-0/stgqb/post/{item}/'; os.makedirs(out, exist_ok=True)
marks = {m['n']: m for m in json.load(open(src + 'marks.json'))}
files = []
for k, (n, step, what) in enumerate(plan, 1):
    m = marks[n]; f = m['file']; sc = m.get('scale', 1)
    args = ['/usr/bin/python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../testing-tools/annotate_v2.py'), f, f'{out}Screenshot-{k}.png', '--title', f'Screenshot {k} · {step} · {what}', '--scale', str(sc)]
    for x in m.get('marks', []):
        if x.get('b') and x['b'][2] > 0 and x['b'][3] > 0: args += ['--mark', f"{','.join(str(v) for v in x['b'])}:{'bad' if x.get('kind') == 'bad' else 'good'}:{x['text']}"]
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode: print('ANNOTATE FAILED', n, r.stderr[-300:]); sys.exit(1)
    files.append(f'{out}Screenshot-{k}.png')
print(' '.join(files))

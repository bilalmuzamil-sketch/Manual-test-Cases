"""design_post_final.py — 19 Dec 2026: copy of design_post.py for the FINAL PASS on Staging (35 design tests re-run in soft mode 22:54–23:26 UTC,
# 19 Dec 2026: the final-pass copy always posts with --again (a final-pass result goes on top of the first pass's; post_one ledger would refuse otherwise).
BT_SOFT=1, build v26.50.3-daab6c1). Pictures go to ev/final-design-1219/<case>/, the result text to ../stg/final/design-results/<item>.txt, first line
"Passed - Final pass on Staging (app.staging.shopview.com), build … - 19 Dec 2026, …". Status "hold" (not judged, re-run needed) writes the draft
but never posts. Run with --dry only unless the go-ahead to post is given.
Original description follows: post ONE hand-judged Bill To design test (soft-mode run on Staging, queue 35) into TMS run 62.
Input: a JSON file {"item": 296872, "case": "10005355", "status": "passed|failed", "core": "<what the test checks, plain>",
 "steps": [{"n": 1, "text": "<what was seen>", "verdict": "Verified|Failed", "pic": "<png>", "banner": "<what the picture shows>"}],
 "notes": ["<plain note>", …], "when": "about 12:35 UTC"}
Optional "against": what it was judged against (17 Dec: tests reworded under a ruling); "again": true re-posts over an earlier result (post_one --again).
Pictures get banners "Screenshot k: Step n - <banner>" (annotate_v2.py, --scale 2) into ev/stg-design-1217/<case>/; the comment follows Rule 148
("Step N: … → Verified (Screenshot k)"); posting + read-back is post_one.py. Usage: /usr/bin/python3 design_post.py <spec.json> [--dry]"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(HERE, '../../testing-tools/annotate_v2.py')
S = json.load(open(sys.argv[1])); DRY = '--dry' in sys.argv; BUILD = 'v26.50.3-daab6c1'  # 19 Dec: final-pass soft re-run; read from app-version= in /tmp/claude-0/final/design-soft.log (35 of 35 lines)
out = os.path.join(HERE, 'ev/final-design-1219', S['case']); os.makedirs(out, exist_ok=True)
from PIL import Image
def scale_of(p):  # phone/test-end pictures are taken at 1x, step pictures at 2x (17 Dec: a 1x picture annotated at 2 came out tiny)
    return '1' if Image.open(p).size[0] < 1200 else '2'
pics, seen, lines = [], {}, []
for st in S['steps']:
    if st['pic'] not in seen:
        k = len(pics) + 1; dst = os.path.join(out, f"Screenshot-{k}-step-{st['n']}.png")
        r = subprocess.run(['/usr/bin/python3', A, st['pic'], dst, '--title', f"Screenshot {k}: Step {st['n']} - {st['banner']}", '--scale', scale_of(st['pic'])], capture_output=True, text=True)
        if r.returncode: sys.exit('annotate failed: ' + r.stderr[-300:])
        seen[st['pic']] = k; pics.append(dst)
    lines.append(f"- Step {st['n']}: {st['text']} → {st['verdict']} (Screenshot {seen[st['pic']]})")
head = ('Passed' if S['status'] == 'passed' else 'Not judged yet - needs a re-run (see the notes)' if S['status'] == 'hold' else 'Failed at ' + ', '.join(f"Step {s['n']} (Screenshot {seen[s['pic']]})" for s in S['steps'] if s['verdict'] == 'Failed') + '.') + \
       f" - Final pass on Staging (app.staging.shopview.com), build {BUILD} - 19 Dec 2026, {S.get('when', '')}, run by the automated test (every step pictured), judged by hand against {S.get('against', "this test's own design pictures")}."
body = '\n'.join([head, f"- What the test checks: {S['core']}."] + lines + [f"- Note: {n}" for n in S.get('notes', [])])
RD = os.path.join(HERE, '../stg/final/design-results'); os.makedirs(RD, exist_ok=True); txt = os.path.join(RD, f"{S['item']}.txt"); open(txt, 'w').write(body + '\n'); print(body)
if not DRY and S['status'] == 'hold': sys.exit('status "hold": not posted - re-run the test first (see notes)')
if not DRY:
    r = subprocess.run(['/usr/bin/python3', os.path.join(HERE, 'post_one.py'), str(S['item']), S['status'], BUILD, txt] + pics + ['--again'], capture_output=True, text=True); print(r.stdout.strip() or r.stderr[-400:])

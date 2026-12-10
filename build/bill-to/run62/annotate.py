"""annotate.py — 9 Dec 2026, Bill To run 62: turn ev/<item>/marks.json into annotated pictures (annotate_v2.py, --scale 2) named Screenshot-N-<tag>.png
in ev/<item>/out/, banner "Screenshot N: <title>". Usage: python3 annotate.py <item> [<item> …]"""
import json, subprocess, sys, os
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../testing-tools/annotate_v2.py')
for it in sys.argv[1:]:
    d = f'ev/{it}/'; M = json.load(open(d + 'marks.json')); os.makedirs(d + 'out', exist_ok=True)
    for m in M:
        out = d + 'out/' + os.path.basename(m['file']); args = ['python3', A, m['file'], out, '--title', f"Screenshot {m['n']}: {m['title']}", '--scale', str(m.get('scale', 2))]  # QuickBooks pictures (section 16) are taken at 1x
        for k in m['marks']:
            if k.get('b'): args += ['--mark', '%d,%d,%d,%d:%s:%s' % (*k['b'], k['kind'], k['text'].replace(':', ' -'))]
        r = subprocess.run(args, capture_output=True, text=True, env={**os.environ, 'PYTHONPATH': '/tmp/pylib'})
        if r.returncode: print('ERR', out, r.stderr[-300:])
    print(it, len(M), 'pictures')

"""ev_pics.py — 20 Dec 2026, final pass: annotated pictures from an evidence folder's marks.json (as run62/annotate.py, any folder):
banner "Screenshot k: <title>", k in the order given. Usage: /usr/bin/python3 ev_pics.py <evdir> <outdir> <n1> [<n2> …]  (n = the marks.json picture numbers)"""
import json, os, subprocess, sys
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../testing-tools/annotate_v2.py')
ev, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True); M = {m['n']: m for m in json.load(open(os.path.join(ev, 'marks.json')))}
for k, n in enumerate(sys.argv[3:], 1):
    m = M[int(n)]; dst = os.path.join(out, f'Screenshot-{k}.png'); args = ['/usr/bin/python3', A, m['file'], dst, '--title', f"Screenshot {k}: {m['title']}", '--scale', str(m.get('scale', 2))]
    for x in m['marks']:
        if x.get('b') and not x.get('missing'): args += ['--mark', '%d,%d,%d,%d:%s:%s' % (*x['b'], x['kind'], x['text'].replace(':', ' -'))]
    r = subprocess.run(args, capture_output=True, text=True)
    print(dst, 'ERR ' + r.stderr[-200:] if r.returncode else 'ok')

"""fetch_chunks.py — 10 Dec 2026 (L0780 method, saved as a tool): download every JS chunk the qb1 web app serves into /tmp/claude-0/qb1js/
(index.html → /js/index.<hash>.js → chunk names found inside fetched chunks, repeated until nothing new), so a control/route can be found with grep.
Usage: /usr/bin/python3 fetch_chunks.py [site]   then   grep -l "<text>" /tmp/claude-0/qb1js/*.js"""
import re, sys, os, subprocess, concurrent.futures as cf
SITE = sys.argv[1] if len(sys.argv) > 1 else 'https://qb1.qa.shopview.com'; OUT = os.environ.get('OUTJS', '/tmp/claude-0/qb1js'); os.makedirs(OUT, exist_ok=True)
def get(u): return subprocess.run(['curl', '-s', '--max-time', '30', '--cacert', '/root/.ccr/ca-bundle.crt', u], capture_output=True, text=True).stdout
html = get(SITE + '/'); seen = set(); todo = set(re.findall(r'/(?:js|assets)/[\w.\-]+\.js', html))
for rnd in range(8):
    todo -= seen
    if not todo: break
    with cf.ThreadPoolExecutor(16) as ex:
        res = dict(zip(todo, ex.map(lambda p: get(SITE + p), todo)))
    seen |= todo; new = set()
    for p, t in res.items():
        open(os.path.join(OUT, p.rsplit('/', 1)[1]), 'w').write(t)
        new |= {('/' + d + '/' + n) for d, n in re.findall(r'["\'/](js|assets)/([\w.\-]+\.js)', t)}
        new |= {('/js/' + n) for n in re.findall(r'["\']\.?/?([\w\-]+\.[0-9a-f]{6,}\.js)["\']', t)}
    todo = new; print('round', rnd, 'fetched', len(res), 'total', len(seen))

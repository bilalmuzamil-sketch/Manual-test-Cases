"""fetch_design_pics.py — downloads the pictures attached to the design tests (section 18) from TMS to /tmp/claude-0/shipto/design/<case id>/ so a run's screenshots can be judged beside them (Rule 148). Usage: python3 fetch_design_pics.py [case ids] (none = all design tests)."""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com'; D = '/tmp/claude-0/shipto/design'
H = os.path.dirname(os.path.abspath(__file__)); os.makedirs(D, exist_ok=True)
def one(c):
    i = c['id']; j = subprocess.run(['curl', '-s', '-m', '60', '-H', f'Authorization: Bearer {T}', f'{B}/api/v1/cases/{i}'], capture_output=True, text=True).stdout; s = json.dumps(json.loads(j)); os.makedirs(f'{D}/{i}', exist_ok=True); n = 0
    for u, a in re.findall(r'src=\\"(/api/v1/attachments/\d+)\\" alt=\\"([^"\\]+)', s):
        f = f'{D}/{i}/{os.path.basename(a)}'
        if not os.path.exists(f) or os.path.getsize(f) < 500: subprocess.run(['curl', '-s', '-L', '-m', '60', '-H', f'Authorization: Bearer {T}', '-o', f, B + u])
        n += os.path.getsize(f) > 500
    return i, n
with ThreadPoolExecutor(5) as ex: r = list(ex.map(one, [{'id': i} for i in sys.argv[1:]] or json.load(open(f'{H}/../e2e/cases/18.json'))))
print(sum(n for _, n in r), 'pictures for', len(r), 'tests; none for', [i for i, n in r if not n])

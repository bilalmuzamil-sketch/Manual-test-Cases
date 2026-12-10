"""live_status.py — 10 Dec 2026, Bill To run 62: read every run item's CURRENT status live from TMS (paged) and print per section: counts and the
item ids still untested (status 3 = Untested in this TMS). Usage: python3 live_status.py [section-number]"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
T = open('/tmp/tms/token').read().strip(); items = json.load(open('items.json'))
def get(x):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', 'Authorization: Bearer ' + T, 'https://tms.shopview.com/api/v1/run-items/%d' % x['id']], capture_output=True, text=True)
    try: return x['id'], json.loads(r.stdout).get('current_status')
    except Exception: return x['id'], None
with ThreadPoolExecutor(8) as ex: st = dict(ex.map(get, items))
json.dump(st, open('/tmp/claude-0/live_status.json', 'w'))
order = []; by = {}
for x in sorted(items, key=lambda x: x['display_order']):
    s = x['section_name']
    if s not in by: by[s] = []; order.append(s)
    by[s].append(x['id'])
N = {1: 'P', 2: 'B', 3: 'U', 4: 'R', 5: 'F'}
for n, s in enumerate(order, 1):
    if len(sys.argv) > 1 and str(n) not in sys.argv[1:]: continue
    c = {}; [c.__setitem__(N.get(st[i], st[i]), c.get(N.get(st[i], st[i]), 0) + 1) for i in by[s]]
    print('%02d %-55s %s  untested: %s' % (n, s[:55], c, [i for i in by[s] if st[i] == 3]))

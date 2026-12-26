"""fetch_run90.py — Technician Production, TMS run 90: read the whole run live (items + case text) and write items.json and one plain-text sheet per section (sections/NN-name.txt). Reads only. Raw bodies: /tmp/claude-0/tp/bodies. Copied from ship-to/run70/fetch_run70.py."""
import collections, time, concurrent.futures as cf, html, json, os, re, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__))); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
RAW = '/tmp/claude-0/tp/bodies'; os.makedirs(RAW, exist_ok=True); os.makedirs('sections', exist_ok=True)
ST = {1: 'Passed', 2: 'Blocked', 3: 'Untested', 4: 'Retest', 5: 'Failed', 6: 'Skipped'}
def g(p):
    for k in range(9):
        r = subprocess.run(['curl', '-s', '--max-time', '40', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json', B + p], capture_output=True, text=True)
        try:
            d = json.loads(r.stdout)
            if 'data' in d or 'id' in d: return d
        except Exception: pass
        time.sleep(2 + 3 * k)
    raise SystemExit('TMS did not answer ' + p)
def f(s): return re.sub(r'\n\s*\n+', '\n', re.sub(r'[ \t]+', ' ', html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<img[^>]*>', '[img]', re.sub(r'<li[^>]*>', '\n - ', re.sub(r'</(p|ul|ol|h\d)>|<br ?/?>', '\n', s or ''))))))).strip()
if __name__ == '__main__':
    items, n = [], 1
    while True:
        d = g(f'/runs/90/items?per_page=200&page={n}')['data']; items += d; n += 1
        if len(d) < 200: break
    def body(i): d = g(f"/cases/{i['case_id']}"); d = d.get('data', d); json.dump(d, open(f"{RAW}/{i['case_id']}.json", 'w')); return d
    with cf.ThreadPoolExecutor(8) as ex: C = dict(zip([i['case_id'] for i in items], ex.map(body, items)))
    json.dump([{k: i.get(k) for k in ('id', 'case_id', 'case_version_id', 'title', 'section_id', 'section_name', 'refs', 'assigned_to', 'current_status')} for i in items], open('items.json', 'w'), indent=0)
    S = collections.OrderedDict()
    for i in items: S.setdefault(i['section_name'], []).append(i)
    for n, (k, v) in enumerate(S.items(), 1):
        o = []
        for i in v:
            c = C[i['case_id']]; o.append(f"##### {i['case_id']} [{ST.get(i['current_status'])}] {i['title']}   ({i['refs']})\nPRE:\n{f(c['preconditions'])}\nSTEPS:\n{f(c['steps'])}\nEXPECTED:\n{f(c['expected'])}\n")
        open(f"sections/{n:02d}-{re.sub('[^A-Za-z0-9]+', '-', k)[:40]}.txt", 'w').write('\n'.join(o)); print(n, k, len(v), sum(map(len, o)))

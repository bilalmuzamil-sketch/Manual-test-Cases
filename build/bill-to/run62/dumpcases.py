"""dumpcases.py — 10 Dec 2026: save the live text of run 62 items to /tmp/claude-0/cases-<tag>.json and print a short view (title + steps head).
Usage: /usr/bin/python3 dumpcases.py <tag> <item> [<item> …]"""
import json, subprocess, sys, re, html
T = open('/tmp/tms/token').read().strip(); tag, ids = sys.argv[1], [int(x) for x in sys.argv[2:]]
items = {i['id']: i for i in json.load(open('items.json'))}; out = {}
clean = lambda s: html.unescape(re.sub('<[^>]+>', ' ', s or '')).strip()
for it in ids:
    cid = items[it]['case_id']
    for _ in range(6):  # 10 Dec 2026: TMS answers 429 when called in a burst — wait and retry
        r = subprocess.run(['curl', '-s', '-H', f'Authorization: Bearer {T}', f'https://tms.shopview.com/api/v1/cases/{cid}'], capture_output=True, text=True)
        d = json.loads(r.stdout); d = d.get('data', d)
        if 'preconditions' in d: break
        __import__('time').sleep(3)
    out[it] = {'case': cid, 'title': d['title'], 'pre': clean(d['preconditions']), 'steps': clean(d['steps']), 'exp': clean(d['expected']), 'refs': d.get('refs')}
json.dump(out, open(f'/tmp/claude-0/cases-{tag}.json', 'w'), indent=1)
for k, v in out.items(): print(k, v['case'], v['title'], '|', v['refs']); print('   STEPS:', v['steps'][:240])

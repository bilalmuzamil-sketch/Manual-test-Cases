"""post_one.py — 17 Dec 2026: post ONE hand-judged Bill To result into TMS run 62 with its annotated pictures, then read it back (comment identical,
attachment count = pictures sent, status). Ledger: results/stg-1216/relday/posted.json (refuses to post an item twice unless --again).
Comment text = results/stg-1217/<item>.txt (Rules 122/148/154 shape: first line status + where/when, then "Step N: … → Verified (Screenshot N)").
Usage: /usr/bin/python3 post_one.py <run_item> <passed|failed|blocked|retest> <build> <comment.txt> <pic1.png> [pic2.png …] [--again]"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); LEDGER = os.path.join(HERE, 'results/stg-1216/relday/posted.json')
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; ST = {'passed': 1, 'blocked': 2, 'retest': 4, 'failed': 5}
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '90', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
args = [a for a in sys.argv[1:] if a != '--again']; item, st, build, txt, pics = args[0], args[1], args[2], args[3], args[4:]
L = json.load(open(LEDGER)); assert '--again' in sys.argv or item not in L, f'{item} already posted ({L.get(item, {}).get("result")})'
assert all(os.path.exists(p) for p in pics) and pics, 'a picture is missing'
body = open(txt).read().strip()
j = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'status': ST[st], 'comment': body, 'version': build}), f'{B}/run-items/{item}/results'])
j = j.get('data', j); assert 'id' in j, f'POST failed: {str(j)[:300]}'
att = [c(['-X', 'POST', '-F', f'file=@{p};type=image/png', f'{B}/results/{j["id"]}/attachments']) for p in pics]
rs = c([f'{B}/run-items/{item}/results']); rs = rs.get('data', rs); me = [r for r in rs if r.get('id') == j['id']] if isinstance(rs, list) else []
rb = {'comment_same': bool(me) and (me[0].get('comment') or '').strip() == body, 'attachments': len((me[0].get('attachments') or [])) if me else None, 'sent': len(pics), 'status': me[0].get('status') if me else None}
L[item] = {'result': j['id'], 'status': st, 'build': build, 'pictures': len(pics), 'readback': rb, 'text': os.path.relpath(os.path.abspath(txt), os.path.join(HERE, '../..'))}
json.dump(L, open(LEDGER, 'w'), indent=1); print(json.dumps({'item': item, 'result': j['id'], **rb}))

"""r16_post.py — 16 Dec 2026, Bill To release day on Staging: post ONE result into TMS run 62 and read it back (Rules 113/122/130/138/148).
Usage: python3 r16_post.py <run item> <passed|failed|blocked> <comment.txt> <build> pic1.png [pic2.png …]
- POST /run-items/<item>/results {status, comment, version}; then each picture in order to /results/<id>/attachments.
- Read back: the item's results list must hold this result with the same comment and as many attachments as pictures sent.
- Ledger build/bill-to/run62/results/stg-1216/relday/posted.json (item → result id, status, pictures, read-back) stops double posting; --again to override.
A Failed result with a Jira ticket goes through run62/tms_failed.py instead (this tool posts no ticket and changes no case)."""
import json, os, subprocess, sys
ST = {'passed': 1, 'blocked': 2, 'failed': 5}
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LEDGER = os.path.join(ROOT, 'bill-to/run62/results/stg-1216/relday/posted.json')
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '90', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
args = [a for a in sys.argv[1:] if a != '--again']; again = '--again' in sys.argv
item, st, txtf, build, pics = args[0], args[1].lower(), args[2], args[3], args[4:]
body = open(txtf).read().strip(); assert pics and all(os.path.exists(p) for p in pics), 'every result carries its pictures (Rules 130/138)'
led = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}
if item in led and not again: print('already posted', item, led[item]); sys.exit(0)
j = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'status': ST[st], 'comment': body, 'version': build}), f'{B}/run-items/{item}/results'])
j = j.get('data', j)
if 'id' not in j: print('POST FAILED', item, str(j)[:300]); sys.exit(1)
att = [c(['-X', 'POST', '-F', f'file=@{p};type=image/png', f'{B}/results/{j["id"]}/attachments']).get('data', {}) for p in pics]
rb = c([f'{B}/run-items/{item}/results']); rows = rb.get('data', [])
me = next((r for r in rows if r.get('id') == j['id']), {})
ok = {'comment_same': (me.get('comment') or '').strip() == body, 'attachments': len(me.get('attachments') or []), 'sent': len(pics), 'status': me.get('status')}
led[item] = {'result': j['id'], 'status': st, 'build': build, 'pictures': len(pics), 'readback': ok, 'text': os.path.relpath(txtf, ROOT)}
os.makedirs(os.path.dirname(LEDGER), exist_ok=True); json.dump(led, open(LEDGER, 'w'), indent=1)
print(json.dumps({'item': item, 'result': j['id'], **ok}))

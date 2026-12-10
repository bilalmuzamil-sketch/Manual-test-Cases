"""tms_plain_result.py — 9 Dec 2026: post a Passed/Blocked/Failed result whose comment is EXACTLY a given plain-text file (no tool-added lines), plus pictures.
QA lead 9 Dec: "I want the results to be simple and human understandable just by reading them by a layman or a manual QA tester." TMS has no
result-edit route (PATCH/PUT /results/<id> → 404), so a clearer comment is posted as a NEW result on top. Usage:
  python3 tms_plain_result.py <run_item_id> <passed|blocked|failed|retest> <comment.txt> <version> pic1.png [pic2.png …]"""
import json, subprocess, sys
ST = {'passed': 1, 'blocked': 2, 'retest': 4, 'failed': 5, 'skipped': 6}  # 6 = Skipped: a test retired on the QA lead's decision (10 Dec 2026)
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
iid, st, txt, ver, pics = sys.argv[1], sys.argv[2].lower(), open(sys.argv[3]).read().strip(), sys.argv[4], sys.argv[5:]
assert pics, 'pictures required (Rule 130/138)'
j = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'status': ST[st], 'comment': txt, 'version': ver}), f'{B}/run-items/{iid}/results'])
att = [c(['-X', 'POST', '-F', f'file=@{f};type=image/png', f'{B}/results/{j["id"]}/attachments']).get('id') for f in pics] if 'id' in j else []
print(json.dumps({'result': j.get('id'), 'status': j.get('status'), 'attachments': att, 'err': None if 'id' in j else j})[:400])

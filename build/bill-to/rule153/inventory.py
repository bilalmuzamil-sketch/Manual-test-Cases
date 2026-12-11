"""inventory.py — 11 Dec 2026, Rule 153 sweep: for a TMS run, read every item's newest result and list the Passed ones whose comment rests on an
answer / ruling / decision (QA lead, Chris / question sheet, developer, technical plan). Prints a summary; writes rule153/inv-<run>.json."""
import json, subprocess, sys, re, concurrent.futures as cf
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def g(u):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json', B + u], capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {}
run = sys.argv[1]; items = []
for pg in range(1, 30):
    j = g(f'/runs/{run}/items?page={pg}&per_page=100'); d = j.get('data', j if isinstance(j, list) else [])
    if not d: break
    items += d
KEY = re.compile(r"decision|question sheet|question \d+|Chris|ruling|Dipesh|technical plan|tech plan|\bD\d{1,2}\b|QA lead|answer", re.I)
def one(it):
    rs = g(f"/run-items/{it['id']}/results"); rs = rs.get('data', rs if isinstance(rs, list) else [])
    if not rs: return None
    last = sorted(rs, key=lambda r: r.get('id', 0))[-1]; c = last.get('comment') or ''
    return {'item': it['id'], 'case': it.get('case_id'), 'title': it.get('title'), 'status': last.get('status'), 'result': last.get('id'), 'hits': sorted(set(m.group(0) for m in KEY.finditer(c)))[:8], 'created_by_vlad': None, 'comment': c}
with cf.ThreadPoolExecutor(8) as ex: res = [r for r in ex.map(one, items) if r]
passed = [r for r in res if r['status'] == 1 and r['hits']]
json.dump({'run': run, 'items': len(items), 'with_results': len(res), 'passed_on_answer': passed}, open(f'inv-{run}.json', 'w'), indent=1)
print(run, 'items', len(items), 'results', len(res), 'passed-with-answer-words', len(passed))
for r in passed: print(r['item'], r['case'], '|', (r['title'] or '')[:70], '|', ','.join(r['hits']))

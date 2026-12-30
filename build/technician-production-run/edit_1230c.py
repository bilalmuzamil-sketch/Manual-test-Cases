#!/usr/bin/env python3
"""edit_1230c.py — 30 Dec 2026, QA lead "Yes": 10008816 step 14 (4000), 10008828 (Labor Rate chip in place of Unassigned + Clocked lines only, set-up line 6), 10008809 step 7 (Wait 15 minutes). Also puts the new words into final/cases.json (= what the scripts read). Usage: python3 edit_1230c.py [--apply]"""
import html, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{H}/../testing-tools'); import case_edit_guard
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; Q = '&#34;'
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True).stdout; j = json.loads(r) if r.strip() else {}; return j.get('data', j) if isinstance(j, dict) else j
def one(t, a, b):
    if t.count(a) != 1: sys.exit(f'found {t.count(a)} times, nothing changed: {a}')
    return t.replace(a, b)
li = lambda s: '<li>' + s.replace('"', Q) + '</li>'; N = {}
d = {i: c('GET', f'/cases/{i}') for i in ('10008816', '10008828', '10008809')}
N['10008816'] = {'expected': one(d['10008816']['expected'], 'Jobs in the Totals row reads 4,000.', 'Jobs in the Totals row reads 4000.')}
x = d['10008828']; old = ''.join(map(li, ['Click the Technician chip.', 'Click "Select all" to untick every technician.', 'Tick Unassigned.', 'Press Escape to close the panel.', 'Click the Lines chip.', 'Click "Clocked lines only".', 'Press Escape to close the panel.'])); new = ''.join(map(li, ['Click the Labor Rate chip.', 'Click "Select all" to untick every labor rate.', 'Tick Bear Tracks.', 'Press Escape to close the panel.']))
E = x['expected']; a = E.index('<p><strong>Step 11:</strong></p>'); b = E.index('<p><strong>Step 17:</strong></p>'); st = lambda k, s: f'<p><strong>Step {k}:</strong></p><ul>{li(s)}</ul>'
tail = re.sub(r'Step (1[7-9]|2[0-5]):', lambda m: f'Step {int(m[1]) - 3}:', E[b:])
N['10008828'] = {'preconditions': one(x['preconditions'], li('Lines without a technician are never clocked, so "Unassigned" together with "Clocked lines only" gives no rows on any date.'), li('In March 2026 no line of these two locations uses the labor rate "Bear Tracks", so with only that rate ticked the table is empty.')), 'steps': one(x['steps'], old, new), 'expected': E[:a] + st(11, 'The Labor Rate panel opens.') + st(12, 'No labor rate is selected.') + st(13, 'Only Bear Tracks is selected.') + tail}
N['10008809'] = {'steps': one(d['10008809']['steps'], '<li>Open the address of the test site with /reports/technician-production at its end.</li>', '<li>Wait 15 minutes, then open the address of the test site with /reports/technician-production at its end.</li>')}
def lines(h): h = re.sub(r'(?i)<li[^>]*>', '\n', h); h = re.sub(r'(?i)</?(p|ol|ul|div|br|hr)[^>]*>', '\n', h); return [l.strip() for l in html.unescape(re.sub(r'<[^>]+>', '', h)).split('\n') if l.strip()]
C = json.load(open(f'{H}/final/cases.json'))
for i, n in N.items():
    if '--apply' in sys.argv:
        case_edit_guard.require(i, 'words of W122'); assert d[i]['created_by'] != 2 and d[i]['automation_status'] != 3
        json.dump(d[i], open(f'{H}/edits-1230/{i}-before-c.json', 'w'), indent=1); c('PATCH', f'/cases/{i}', n); print(str(c('POST', '/runs/90/items/update-version', {'case_ids': [int(i)]}))[:100]); z = c('GET', f'/cases/{i}'); print(i, 'read back', all(html.unescape(z[k]) == html.unescape(v) for k, v in {**{k: d[i][k] for k in ('title', 'preconditions', 'steps', 'expected', 'refs')}, **n}.items()), z['version_no'])
    k = next(q for q in C if q['id'] == i)
    if 'preconditions' in n: k['pre'] = lines(n['preconditions'])
    if 'steps' in n: k['steps'] = lines(n['steps'])
    if 'expected' in n:
        k['exp'] = {}; cur = None
        for l in lines(n['expected']):
            m = re.match(r'Step (\d+):$', l)
            if m: cur = m[1]; k['exp'][cur] = []
            elif cur and not l.startswith('AUTOMATION'): k['exp'][cur].append(l)
    print(i, len(k['steps']), len(k['exp']), k['exp'].get('14'), k['steps'][6:18] if i == '10008828' else k['steps'][6])
if '--apply' in sys.argv: json.dump(C, open(f'{H}/final/cases.json', 'w'), ensure_ascii=False, indent=0)

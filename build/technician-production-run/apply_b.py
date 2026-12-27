#!/usr/bin/env python3
"""apply_b.py — 27 Dec 2026, QA lead "yes to all, write the new words and file both defects": writes the texts of proposed/cases_b.json into the test library (title, set-up, steps, results), keeps everything else of the test (pictures, Last checked, AUTOMATION), puts run 90 on the new version and reads back.
  python3 apply_b.py --only id,id            shows the differences between the library now and the new text (writes nothing)
  --file cases_c.json                        another file of proposed/ (27 Dec 08:35 UTC table)
  python3 apply_b.py --only id,id --apply    writes, only with his recorded yes (Rule 176); before-texts in edits-1227/"""
import difflib, html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); GO = '--apply' in sys.argv; only = sys.argv[sys.argv.index('--only') + 1].split(','); F = sys.argv[sys.argv.index('--file') + 1] if '--file' in sys.argv else 'cases_b.json'; sys.argv = [sys.argv[0], '--only', 'none']; sys.path.insert(0, H); sys.path.insert(0, H + '/../testing-tools'); import case_edit_guard, subprocess
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; N = {c['id']: c for c in json.load(open(H + '/proposed/' + F))}
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True).stdout; return json.loads(r) if r.strip() else {}
def case(i): d = c('GET', f'/cases/{i}'); return d.get('data', d)
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;'); li = lambda L: ''.join(f'<li>{esc(x)}</li>' for x in L)
def plain(h): return [html.unescape(re.sub(r'<[^>]+>', '', p)).strip() for p in re.split(r'</li>|</p>', h) if re.sub(r'<[^>]+>', '', p).strip()]
bad = 0
for i in only:
    n, d = N[i], case(i); pre, steps, exp = d['preconditions'], d['steps'], d['expected']
    m = re.match(r'<ul>(.*?)</ul>', pre, re.S); m2 = re.fullmatch(r'<ol>(.*)</ol>', steps.strip(), re.S); k = exp.rfind('</ul>') + 5; assert m and m2 and exp.startswith('<p><strong>Step 1:'), i
    assert '<ul>' not in m.group(1) and re.match(r'(<p></p>)?<p>Last checked', exp[k:]), (i, exp[k:][:80])
    nv = {'title': n['title'] if n['title'] != re.sub(r'^SV-\d+ - ', '', d['title']) else d['title'], 'preconditions': '<ul>' + li(n['pre']) + '</ul>' + pre[m.end():], 'steps': '<ol>' + li(n['steps']) + '</ol>', 'expected': ''.join(f'<p><strong>Step {s}:</strong></p><ul>{li(n["exp"][str(s)])}</ul>' for s in range(1, len(n['steps']) + 1)) + exp[k:]}
    print('##', i, d['title'], '' if nv['title'] == d['title'] else '=> ' + nv['title'])
    for f in ('preconditions', 'steps', 'expected'):
        for l in difflib.unified_diff(plain(d[f]), plain(nv[f]), lineterm='', n=0):
            if l[0] in '+-' and l[:3] not in ('+++', '---'): print('  ', f[:4], l[:230])
    if not GO: continue
    if d['created_by'] == 2 or d['automation_status'] == 3: print(i, 'HELD (author or automated)'); bad += 1; continue
    case_edit_guard.require(i, 'wording of 27 Dec, ' + F); json.dump({x: d.get(x) for x in ('id', 'title', 'section_id', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{H}/edits-1227/{i}-before{"-b" if os.path.exists(f"{H}/edits-1227/{i}-before.json") else ""}.json', 'w'), indent=1)
    c('PATCH', f'/cases/{i}', nv); c('POST', '/runs/90/items/update-version', {'case_ids': [int(i)]}); z = case(i); ok = all(html.unescape(z[x]) == html.unescape(nv[x]) for x in nv) and z['preconditions'].count('<img') == pre.count('<img'); bad += not ok; print(i, 'WRITTEN, read back equal' if ok else 'READ BACK DIFFERS', 'v', z['version_no'])
sys.exit(bool(bad))

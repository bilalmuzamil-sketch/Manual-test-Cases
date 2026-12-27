#!/usr/bin/env python3
"""edit_1227.py — 27 Dec 2026, QA lead "1. Ok" to the wording table of 27 Dec, for the nine tests whose new words fit the rules of the writing and build sessions (the others go back to him: two actions in one step, "For example:", a title).
  python3 edit_1227.py            shows whether each old text is found exactly once and writes proposed/cases.json (the same tests with the new words) for the run BEFORE the library is touched (Rule 173)
  python3 edit_1227.py --apply    writes them (only with his recorded yes, Rule 176), puts run 90 on the new version, reads back"""
import html, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; sys.path.insert(0, H + '/../testing-tools'); import case_edit_guard; GO = '--apply' in sys.argv; ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
os.makedirs(H + '/proposed', exist_ok=True); os.makedirs(H + '/edits-1227', exist_ok=True)
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True).stdout; return json.loads(r) if r.strip() else {}
def case(i): d = c('GET', f'/cases/{i}'); return d.get('data', d)
# (test, field, old words, new words); field+ = a new bullet after the bullet that holds the old words
E = [('10006259', 'expected', '$95.00 (2 × $50.00 plus $5.00 less $10.00)', '$90.00 (2 × $50.00, plus 2 × $5.00, less 2 × $10.00)'), ('10006259', 'expected', 'still reads Parts Earned $95.00 on Completed', 'still reads Parts Earned $90.00 on Completed'), ('10006259', 'expected', 'Parts Invoiced reads $95.00', 'Parts Invoiced reads $90.00'),
     ('10006310', 'expected', 'Billed Labor Rate $100.00/hr', 'Billed Labor Rate $100.00'), ('10006450', 'expected', 'with the ShopView logo', "with the shop's logo"),
     ('10006468', 'expected', 'Each long technician name stays on one line inside its cell, cut with three dots; no name runs over the next column or the next row.', 'Each long technician name stays on one line and covers no other text; it may use the empty cells beside it.'),
     ('10006469', 'preconditions', 'heavy duty fleet rate with a long name', 'heavy duty fleet rate long'), ('10006382', 'preconditions+', '"TP-S9-3 Line 1" is marked Complete today.', 'Work order 1 is invoiced, with a date in last month as the Invoice Date.'),
     ('10006407', 'steps', 'Click My Timesheets.', 'Click Timesheets.'), ('10006465', 'steps', 'Click My Timesheets.', 'Click Timesheets.'),
     ('10008090', 'expected', 'the entry reads 2.00 hours', 'the entry reads 1.99 or 2.00 hours'), ('10008090', 'expected', 'reads Clocked Hrs 2.00', 'reads Clocked Hrs 1.99 or 2.00')]
esc = lambda s: s.replace('&', '&amp;').replace('"', '&#34;').replace("'", '&#039;'); C = json.load(open(H + '/cases.json')); K = {x['id']: x for x in C}; out = []
for i in dict.fromkeys(e[0] for e in E):
    if ONLY and i not in ONLY: continue
    d = case(i); nv = {}; ok = True; k = json.loads(json.dumps(K[i]))
    for _, fl, old, new in [e for e in E if e[0] == i]:
        g = fl.rstrip('+'); t = nv.get(g, d[g]); hit = next((o for o in (esc(old), old, html.escape(old, quote=False), old.replace('"', '&#34;')) if t.count(o) == 1), None)
        if not hit: print(i, g, 'NOT FOUND ONCE |', old[:80]); ok = False; continue
        if fl.endswith('+'): e = t.index('</li>', t.index(hit)) + 5; nv[g] = t[:e] + '<li>' + esc(new) + '</li>' + t[e:]; n = next(n for n, p in enumerate(k['pre']) if old in p); k['pre'].insert(n + 1, new)
        else: nv[g] = t.replace(hit, esc(new)); s = json.dumps(k['pre' if g == 'preconditions' else 'exp' if g == 'expected' else 'steps'], ensure_ascii=False); q = lambda z: json.dumps(z, ensure_ascii=False)[1:-1]; assert s.count(q(old)) == 1, (i, old, s.count(q(old))); k['pre' if g == 'preconditions' else 'exp' if g == 'expected' else 'steps'] = json.loads(s.replace(q(old), q(new)))
    print(i, 'ready' if ok else 'STOP', list(nv)); out.append(k)
    if not (ok and GO): continue
    if d['created_by'] == 2 or d['automation_status'] == 3: print(i, 'HELD (author or automated)'); continue
    case_edit_guard.require(i, 'wording of 27 Dec'); json.dump({x: d.get(x) for x in ('id', 'title', 'section_id', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{H}/edits-1227/{i}-before.json', 'w'), indent=1)
    c('PATCH', f'/cases/{i}', nv); c('POST', '/runs/90/items/update-version', {'case_ids': [int(i)]}); z = case(i); print(i, 'done' if all(html.unescape(z[x]) == html.unescape(nv.get(x, d[x])) for x in ('title', 'preconditions', 'steps', 'expected')) else 'READ BACK DIFFERS', 'v', z['version_no'])
if not GO: json.dump(out, open(H + '/proposed/cases.json', 'w'), indent=1, ensure_ascii=False)

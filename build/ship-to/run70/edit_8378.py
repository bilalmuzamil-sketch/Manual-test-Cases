#!/usr/bin/env python3
"""edit_8378.py — 28 Dec 2026, QA lead "yes, change step 7 of test 10008378 to the proposed words" (W83): one line of the Expected result, exactly as shown to him; before-text in edits-1228/. --apply writes, only after the new words were run and passed (Rule 173)."""
import html, json, os, re, sys
GO = '--apply' in sys.argv; H = os.path.dirname(os.path.abspath(__file__)); src = open(f'{H}/edit_newline_1226.py').read(); sys.argv = [f'{H}/edit_newline_1226.py']; exec(src.split("S = ' If a")[0].replace("__file__", "'" + f'{H}/edit_newline_1226.py' + "'")); O = f'{H}/edits-1228'; os.makedirs(O, exist_ok=True)
OLD = 'The log has no tax change entry from the reopening and no entry about the deleted tax.'; NEW = 'The log has no tax change entry from the reopening and no other entry about the deleted tax. (The older entry "Tax overridden", from making the work order, is still there.)'
i = '10008378'; d = case(i); p = d['expected']; q = NEW.replace('"', '&#34;') if '&#34;' in p else NEW.replace('"', '&quot;') if '&quot;' in p else NEW
print(d['title'], 'author', d['created_by'], 'automation', d['automation_status'], 'found', p.count(OLD), 'version', d.get('version_no'))
if p.count(OLD) != 1: sys.exit(html.unescape(p))
nv = p.replace(OLD, q)
if not GO: print(re.sub(r'\s+', ' ', html.unescape(nv))[-1500:]); sys.exit()
if d['created_by'] == 2 or d['automation_status'] == 3: sys.exit('held')
case_edit_guard.require(i, 'Expected step 7')
json.dump({x: d.get(x) for x in ('id', 'title', 'section_id', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{O}/{i}-before.json', 'w'), indent=1); c('PATCH', f'/cases/{i}', {'expected': nv}); c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = case(i)
print('done' if html.unescape(z['expected']) == html.unescape(nv) and all(z[x] == d[x] for x in ('title', 'steps', 'preconditions')) else 'READ BACK DIFFERS')

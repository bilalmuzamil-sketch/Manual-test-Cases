#!/usr/bin/env python3
"""edit_remit_1228.py — 28 Dec 2026, QA lead "1. A" (W79): one set-up line about the location's "Remit To" field: added after the "Legacy invoice layout" line in nine printing tests, in place of the old Remit To line in six design tests; exactly as shown to him; before-texts in edits-1228/. --apply writes."""
import html, json, os, re, sys
GO = '--apply' in sys.argv; H = os.path.dirname(os.path.abspath(__file__)); src = open(f'{H}/edit_newline_1226.py').read(); sys.argv = [f'{H}/edit_newline_1226.py']; exec(src.split("S = ' If a")[0].replace("__file__", "'" + f'{H}/edit_newline_1226.py' + "'")); O = f'{H}/edits-1228'; os.makedirs(O, exist_ok=True)
LINE = 'Make sure the location you work at has another location picked in its "Remit To" field, not "To this address": click your location name and initials at the top right, then Settings, then Locations in the left menu, then the edit icon at the right of that location. Only then do printed documents show "Remit Payment To".'
OLD = 'Make sure the test location has a Remit To address set.'; ADD = '10005727 10005729 10005730 10005731 10005733 10005735 10005746 10005936 10005867'.split(); REP = '10005858 10005859 10005860 10005861 10005866 10005870'.split()
for i in ADD + REP:
    d = case(i); p = d['preconditions']; q = LINE.replace('"', '&#34;') if '&#34;' in p else LINE.replace('"', '&quot;') if '&quot;' in p else LINE
    if i in REP: n = p.count(OLD); nv = p.replace(OLD, q)
    else:
        m = re.findall(r'<li>(?:(?!</li>).)*Legacy invoice layout(?:(?!</li>).)*</li>', p, re.S); n = len(m); nv = p
        if n == 1: t = m[0]; inner = re.sub(r'^<li>|</li>$', '', t); w = ('<li><p>' + q + '</p></li>') if inner.strip().startswith('<p>') else '<li>' + q + '</li>'; nv = p.replace(t, t + ('\n' if '</li>\n<li>' in p else '') + w)
    print(i, d['title'][:60], 'author', d['created_by'], 'automation', d['automation_status'], 'found', n)
    if n != 1 or LINE in html.unescape(p): print('   SKIP', p[:600]); continue
    if not GO: print('   ', re.sub(r'\s+', ' ', nv[max(0, nv.index(q) - 160):nv.index(q) + len(q) + 60])) if i in ('10005727', '10005867', '10005858') else None
    elif d['created_by'] != 2 and d['automation_status'] != 3:
        case_edit_guard.require(i, 'the set-up line shown to him')
        json.dump({x: d.get(x) for x in ('id', 'title', 'section_id', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{O}/{i}-before.json', 'w'), indent=1); c('PATCH', f'/cases/{i}', {'preconditions': nv}); c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = case(i)
        print('   done' if html.unescape(z['preconditions']) == html.unescape(nv) and all(z[x] == d[x] for x in ('title', 'steps', 'expected')) else '   READ BACK DIFFERS')

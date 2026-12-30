#!/usr/bin/env python3
"""edit_1230.py — 30 Dec 2026, his "1. A 2. A 3. a": the approved words of 10006468 (expected of step 2), 10008621 (step 8) and 10008396 (steps with Block request URL). Changes only these, brings run 90 to the new wording, reads everything back. Usage: edit_1230.py [--dry]"""
import html, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../testing-tools'); import case_edit_guard as g, tms_prefix_sweep as t
def one(s, a, b): assert s.count(a) == 1, (s.count(a), a); return s.replace(a, b)
def longname(d): d['expected'] = one(d['expected'], '<li>Each long technician name stays on one line, is cut with three dots where it does not fit in the Technician column, and covers no other text.</li>', '<li>Each long technician name stays on one line and covers no other text. It may use the empty cells beside it, and is cut with three dots where there is no more room.</li>')
def grey(d): d['steps'] = one(d['steps'], '<li>Click &#34;Download Summary (CSV)&#34;.</li>', '<li>Click &#34;Download Summary (CSV)&#34;. If it is grey, wait until it can be clicked, then click it at once.</li>')
def block(d):
    p = d['preconditions']
    for a in ('<li>This location and &#34;Fort Worth Fleet Center&#34; have two full years of finished work, so a download of both takes about 8 seconds.</li>', '<li>Be ready to turn off your computer&#039;s internet connection quickly (for example the Wi-Fi switch).</li>', '<li>The hours on My Timesheets wait until a running download of the report is finished. Steps 12 to 14 use that time, so do them quickly. If Completed Hours already shows figures in step 13, start again from step 1.</li>'): p = one(p, a, '')
    d['preconditions'] = one(p, 'If the page opens on other dates in step 13,', 'If the page opens on other dates in step 1,')
    S = ['Open My Timesheets.', 'Press F12 and click Network.', 'Reload the page.', 'Type &#34;individual-production-hours&#34; in the Filter box.', 'Right-click the line that shows and choose &#34;Block request URL&#34;.', 'Reload the page and look at the card at once.', 'Unblock it and reload the page.']
    d['steps'] = '<ol>' + ''.join(f'<li>{x}</li>' for x in S) + '</ol>'; e = d['expected']; a, b, m = '<li>The card shows Clocked Hours with WO Hours 0.50 or more.</li>', e.index('<p><strong>Step 14:</strong></p>'), e.index('<p><strong>Step 15:</strong></p>'); assert a in e
    tail = e[e.index('<p></p><p>Last checked'):]; d['expected'] = f'<p><strong>Step 1:</strong></p><ul>{a}</ul>' + e[b:m].replace('Step 14:', 'Step 6:') + tail
K = ('title', 'preconditions', 'steps', 'expected', 'refs', 'automation_status', 'priority'); os.makedirs(H + '/edits-1230', exist_ok=True)
for I, f in ((10006468, longname), (10008621, grey), (10008396, block)):
    g.require(I, 'approved words of 30 Dec'); case = lambda: (lambda d: d.get('data', d))(t.c(f'/cases/{I}')); d = case(); n0 = {k: d.get(k) for k in K}; n = dict(n0); f(n); ch = {k: n[k] for k in K if n[k] != n0[k]}
    if '--dry' in sys.argv: print(I, *(f'\n  {k}: {html.unescape(v)}' for k, v in ch.items())); continue
    item = [x for x in t.items(90) if x['case_id'] == I][0]; res = lambda: [r['id'] for r in t.c(f"/run-items/{item['id']}/results")['data']]; r0 = res()
    json.dump({'id': I, 'version_no': d['version_no'], **n0}, open(f'{H}/edits-1230/{I}-before.json', 'w'), indent=1)
    t.c(f'/cases/{I}', 'PATCH', ch); t.c('/runs/90/items/update-version', 'POST', {'case_ids': [I]}); m = case(); j = [x for x in t.items(90) if x['case_id'] == I][0]
    print(I, 'words as approved:', all(html.unescape(m[k]) == html.unescape(n[k]) for k in ch), '| nothing else changed:', all(m.get(k) == d.get(k) for k in K if k not in ch), '| version', d['version_no'], '->', m['version_no'], '| run newest:', j.get('is_latest_version'), '| status', item['current_status'], '->', j['current_status'], '| results kept:', r0 == res())

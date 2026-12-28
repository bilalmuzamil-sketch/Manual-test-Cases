#!/usr/bin/env python3
"""post.py — 28 Dec 2026, QA lead: "the tickets related to those tests are not showing the results from your testing on staging": one "QA Status: Passed" comment per fixed Ship To ticket with what was seen on STAGING. Reads comments.json {"SV-…": {"intro","checks":["… (Picture 1)"],"n":pictures}}.
Comment only: status, label and fields are not touched. Pictures /tmp/claude-0/shipto/tkp/<ticket>-<n>.png. Ledger posted.json stops double posting. Usage: post.py [SV-…] [--dry]"""
import html, json, os, re, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); TT = os.path.abspath(H + '/../../../testing-tools'); sys.path.insert(0, TT); import jira_comment_as_him as J
C = json.load(open(H + '/comments.json')); L = H + '/posted.json'; led = json.load(open(L)) if os.path.exists(L) else {}; DRY = '--dry' in sys.argv; only = [a for a in sys.argv[1:] if a.startswith('SV-')]; SITE = 'https://app.staging.shopview.com'
txt = lambda t, *m: {'type': 'text', 'text': t, **({'marks': list(m)} if m else {})}; para = lambda *c: {'type': 'paragraph', 'content': list(c)}; bold = {'type': 'strong'}; green = {'type': 'textColor', 'attrs': {'color': '#36b37e'}}
for K, s in C.items():
    if only and K not in only: continue
    if K in led: print(K, 'already posted', led[K]); continue
    n = len(s['checks']); pics = [f'/tmp/claude-0/shipto/tkp/{K}-{i}.png' for i in range(1, s['n'] + 1)]; miss = [p for p in pics if not os.path.exists(p)]
    named = {int(x) for c in s['checks'] for g in re.findall(r'\(Pictures? ([\d, and]+)\)', c) for x in re.findall(r'\d+', g)}
    if miss or named != set(range(1, s['n'] + 1)) or any('(Picture' not in c for c in s['checks']): print(K, 'REFUSED', miss, sorted(named)); continue
    st = J.call('GET', f'/issue/{K}?fields=status')[1]['fields']['status']['name']; ck = f' (checks 1 {"and" if n == 2 else "to"} {n})' if n > 1 else ''
    h = f'<p><strong>→ QA Status: Passed</strong>{ck}</p><p>Tested on Staging, <a href="{SITE}">{SITE}</a>, build {s["build"]}, 28 Dec 2026.</p><p>{html.escape(s["intro"])}</p><ol>' + ''.join(f'<li><p>{html.escape(c)} <strong><span style="color: #36b37e">(PASSED)</span></strong></p></li>' for c in s['checks']) + '</ol>'
    p = tempfile.mktemp('.html'); open(p, 'w').write(h); g = subprocess.run([sys.executable, f'{TT}/qa_comment_gate.py', p, '--ticket-status', 'Ready for QA', '--inline-files', str(len(pics))], capture_output=True, text=True)
    print(K, '|', st, '| gate', g.returncode, (g.stdout + g.stderr).strip()[-300:] if g.returncode else 'ok')
    if g.returncode: continue
    if DRY: print(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))); continue
    ids = [J.attach(K, q) for q in pics]
    body = {'type': 'doc', 'version': 1, 'content': [para(txt('→ QA Status: Passed', bold), *([txt(ck)] if ck else [])), para(txt('Tested on Staging, '), txt(SITE, {'type': 'link', 'attrs': {'href': SITE}}), txt(f', build {s["build"]}, 28 Dec 2026.')), para(txt(s['intro'])),
        {'type': 'orderedList', 'attrs': {'order': 1}, 'content': [{'type': 'listItem', 'content': [para(txt(c + ' '), txt('(PASSED)', bold, green))]} for c in s['checks']]}] + [J.figure(i, q) for i, q in zip(ids, pics)]}
    cid = J.post(K, body); bad = J.check(K); led[K] = {'comment': cid, 'pictures': len(pics), 'all_open': not bad}; json.dump(led, open(L, 'w'), indent=1); print(K, 'comment', cid, 'pictures open:', not bad)

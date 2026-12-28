#!/usr/bin/env python3
"""comment_15078.py — 28 Dec 2026: the "QA Status: Passed" comment on SV-15078 with its four pictures (Rules 154, 155), through the QA lead's own Jira key. NOTE = file with the last paragraph. --post writes; without it only the gate runs."""
import os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(H + '/../../testing-tools'); sys.path.insert(0, R); import jira_comment_as_him as J
K = 'SV-15078'; T = lambda s, *m: {'type': 'text', 'text': s, **({'marks': list(m)} if m else {})}; B = {'type': 'strong'}; G = {'type': 'textColor', 'attrs': {'color': '#36b37e'}}; U = 'https://sv15078.qa.shopview.com'
P = lambda *c: {'type': 'paragraph', 'content': list(c)}; PASS = T(' (PASSED)', B, G); D = '/tmp/claude-0/sv15078/'; PICS = [D + f'{n}.png' for n in (4, 1, 2, 3)]; NOTE = open(D + 'note.txt').read().strip().split('\n')
CH = ['Speed: with 600 taxes a customer save takes about 0.4 seconds, the same as with 150. Work orders, vendors, locations and invoices do not get slower with more taxes either. Staging without this change needed 2.9 to 5.0 seconds with 163 taxes today, and 51.6 seconds with 578. (Picture 1)',
 'Ship To tax on a work order: it cannot be deleted while the work order is open, can be deleted after invoicing, is in use again after the invoice is reversed, and is free again when paid. (Picture 2)',
 'Ship To tax on estimates (also declined ones), part sales, one-off addresses, two jobs with one deleted, and closed and reopened No Charge and Internal jobs: the trash icon is right.',
 'Tax used by a customer, vendor or location, also at another location: it cannot be deleted. With two users it stays in use until the last one lets go. (Picture 3)',
 'Default tax moved to another one: the old one can be deleted, the new one cannot.',
 'Every tax at the end: the app refused to delete all 32 taxes in use and deleted all 576 that were free.',
 'Last updated date, read through the public API: it changes only for a tax whose state changed, or that was edited.',
 'Another organization: its taxes and their dates do not change.',
 'Ship To on a work order changed from a 5% to a 12% address: tax, total and log entries are right, and no error shows. (Picture 4)']
def doc(media): return {'type': 'doc', 'version': 1, 'content': [P(T('→ QA Status: Passed', B), T(f' (checks 1 to {len(CH)})')), P(T('Tested on '), T(U, {'type': 'link', 'attrs': {'href': U}}), T(', build v26.52.4-865b3b4, 28 Dec 2026, with up to 608 taxes.')),
    {'type': 'orderedList', 'attrs': {'order': 1}, 'content': [{'type': 'listItem', 'content': [P(T(c), PASS)]} for c in CH]}] + [P(T(n)) for n in NOTE if n.strip()] + media}
draft = '<p><strong>→ QA Status: Passed</strong> (checks 1 to %d)</p><p>Tested on <a href="%s">%s</a>, build v26.52.4-865b3b4, 28 Dec 2026.</p><ol>%s</ol>%s' % (len(CH), U, U, ''.join(f'<li>{c} <strong><span style="color: #36b37e">(PASSED)</span></strong></li>' for c in CH), ''.join(f'<p>{n}</p>' for n in NOTE)); open(D + 'draft.html', 'w').write(draft)
st = J.call('GET', f'/issue/{K}?fields=status')[1]['fields']['status']['name']; g = subprocess.run([sys.executable, R + '/qa_comment_gate.py', D + 'draft.html', '--ticket-status', st, '--inline-files', str(len(PICS))], capture_output=True, text=True); print(st, g.stdout.strip()[-400:])
if g.returncode == 0 and '--post' in sys.argv: print('posted', J.post(K, doc([J.figure(J.attach(K, p), p) for p in PICS]))); print('broken pictures:', J.check(K))

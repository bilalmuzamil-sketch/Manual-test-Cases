#!/usr/bin/env python3
"""edit_tests_b.py — 24 Dec 2026, Ship To run 70: the four tests the QA lead named ("yes, correct the wording of those four tests", 24 Dec = 114(c)): 10007889, 10007890, 10005760, 10005915. Each change is an exact replacement that must match once; Vladimir's (1) and Automated (3) cases
are refused; the run item moves to the new version and the case is read back. Usage: python3 edit_tests_b.py [--apply] [ids…] (without --apply: shows what would change)"""
import json, subprocess, sys, html
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.popen('git rev-parse --show-toplevel').read().strip(), 'build/testing-tools')); import case_edit_guard
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; AP = '--apply' in sys.argv; ONLY = [a for a in sys.argv[1:] if a.isdigit()]
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
q = lambda s: s.replace('"', '&#34;').replace("'", '&#039;').replace(' + ', ' &#43; ')
LC = '<p>Last checked against'
def dec(t): return (LC, f'<p>{q(t)}</p>' + LC)   # one short dated line of what was decided, above the "Last checked" line
E = {}
NP = 'A new saved address is never the default until it is picked.'
ONE = 'Chris Ward, SV-11116, 5 Nov 2026: "When the payment and the credit or refund land in the same month, nothing changes from what is built today: one row, net GST, icon."'
OLD = '<p>Partly checked against build v26.52.0-4188232 (QA site sv13430) on 12/23/2026; not on that build yet: Address 2 counting as part of the address, so that two suites in one building are two addresses.</p><p>AUTOMATION: Not available on Build to test Yet - Last checked 12/23/2026</p>'
NOW = 'Last checked against build v26.52.2-901dfd2 (QA site sv13430) on 12/24/2026.'; WAS = 'Last checked against build v26.50.4-8e20e02 (QA site sv13430) on 12/23/2026.'
E['10007889'] = {'expected': [('The window closes and the "Ship To" field reads "ST-V37-1 Suite 200".', f'The window closes and the "Ship To" field still reads "This customer": "{NP}" (S1-R10)'), (OLD, f'<p>{NOW}</p><p>AUTOMATION: READY</p>')]}
E['10007890'] = {'expected': [('The window closes: with no Address 2 it is another address, and the "Ship To" field reads "ST-V37-2 Copy".', f'The window closes: with no Address 2 it is another address. The "Ship To" field still reads "This customer": "{NP}" (S1-R10)'), (OLD, f'<p>{NOW}</p><p>AUTOMATION: READY</p>')]}
S1 = 'and pick "Today", then "Apply".'
E['10005760'] = {'preconditions': [('invoiced on an earlier day than today, so its invoice date is outside', 'invoiced and paid in full on an earlier day than today, so its invoice date and its payment date are outside'), ("Have a credit issued today from work order ST-S12-11's invoice, so the earlier invoice has a credit applied today.", 'Give a goodwill credit on that invoice today: on the customer\'s Invoices tab switch "Open only" off, tick the invoice and click "Issue Credit". Untick "Parts are being returned", type 20.00 in Amount, pick "Issue Refund", pick "Cash" in Payment Method, type a Reason and click "Issue Refund". A credit for returned parts makes no row in this report.')],
 'steps': [(S1, S1 + ' Type the invoice number of work order ST-S12-11 in Search.')],
 'expected': [('The credit row for the same invoice number is still blank under Ship To.', 'It is the only row for that invoice, with the tax already reduced by the credit. ' + ONE), (WAS, NOW)]}
E['10005915'] = {'preconditions': [('invoiced on an earlier day than today, with a credit issued from its invoice on an earlier day than today (work order ST-S12-13).', 'invoiced and partly paid ($50.00, Cash) on an earlier day than today (work order ST-S12-13). To do it all today, type yesterday\'s date in "Payment Date" of the "New Customer Payment" window.'), ('Have that credit reversed today, so the earlier invoice has a credit reversed today.', 'Have the rest of that invoice settled with a goodwill credit, also with an earlier day as Payment Date: on the customer\'s Invoices tab click "Issue Credit", type the open balance in Amount, pick "Issue Store Credit", type a Reason and click "Issue Credit"; then tick the invoice, click "New Payment", tick the credit and click "Make Payment". A credit for returned parts makes no row in this report.</li><li>Reverse that credit today: on the customer\'s Payments tab click the red bin of the $0.00 payment, type a Reason and click "Reverse".')],
 'steps': [(S1, S1 + ' Type the invoice number of work order ST-S12-13 in Search.')],
 'expected': [('The credit rows for the same invoice number are blank under Ship To.', 'It is the only row for that invoice, with its full tax, because the credit was given and reversed inside the same dates. ' + ONE), (WAS, NOW)]}
for i, ch in E.items():
    if not i.isdigit(): continue   # '-first' = applied 02:36 UTC, kept as the record
    if ONLY and i not in ONLY: continue
    d = c('GET', f'/cases/{i}'); d = d.get('data', d); assert d['created_by'] != 1 and d['automation_status'] != 3, (i, 'held')
    body = {'title': ch['title']} if ch.get('title') else {}; bad = []
    for f in ('preconditions', 'steps', 'expected'):
        if f not in ch: continue
        t = d[f]
        for a, b in ch[f]:
            a2, b2 = (a, b) if a in (LC, OLD) else (q(a), q(b).replace('&#34;>', '">')); n = t.count(a2)
            if n != 1: bad.append((f, n, a[:70])); continue
            t = t.replace(a2, b2)
        body[f] = t
    if bad: print(i, 'NOT CHANGED — text not found once:', bad); continue
    if not AP: print(i, 'ok', list(body)); continue
    json.dump({k: d.get(k) for k in ('id', 'title', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'/home/user/Manual-test-Cases/build/ship-to/run70/edits-1224/{i}-before.json', 'w'), indent=1)
    case_edit_guard.require(i, 'case text'); p = c('PATCH', f'/cases/{i}', body); u = c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = c('GET', f'/cases/{i}'); z = z.get('data', z)
    print(i, 'v', d['version_no'], '→', z.get('version_no'), 'read back', all(html.unescape(z.get(k) or '') == html.unescape(v) for k, v in body.items()), '| run', str(u)[:100])

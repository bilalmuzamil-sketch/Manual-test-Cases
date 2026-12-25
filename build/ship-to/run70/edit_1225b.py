#!/usr/bin/env python3
"""edit_1225b.py — 25 Dec 2026, gaps a fresh reader found in the corrected tests (Rule 173 clause 4), beyond what the QA lead approved: PROPOSAL ONLY until he says yes (--apply).
Each entry = (field, old words, new words). Usage: python3 edit_1225b.py            dry: writes edits-1225/proposed-b.json for proposed_cases.py
                                                   python3 edit_1225b.py --apply    after his yes and a passed literal run"""
import html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); A = '--apply' in sys.argv
src = open(f'{H}/edit_1225.py').read().split('NL = ')[0]; E = type(sys)('E'); E.__file__ = f'{H}/edit_1225.py'; exec(compile(src, 'edit_1225.py', 'exec'), E.__dict__)   # its helpers c(), case(), q() only
OTHER = ('Sign in as a user who can reach the other location.', 'Sign in as a user who can reach the other location, click the location name and initials at the top right, then pick the other location under "Change Location".')
BULK = ('The work orders are made in bulk with the script named in this feature\'s setup notes, not by hand.', 'Making this many by hand is not practical: ask the QA lead for the work orders of this test, made in bulk with a script.')
REMIT = 'Make sure the test location\'s "Remit To" (Settings → Locations, edit icon at the right of the location\'s row) is another location or a custom address, not "To this address"; with "To this address" the app prints no "Remit Payment To".'
CH = {**{i: [('preconditions+', '', REMIT)] for i in ('10005727', '10005729', '10005731', '10005733', '10005735', '10005746', '10005936', '10005867')}, **{i: [('preconditions', 'Make sure the test location has a Remit To address set.', REMIT)] for i in ('10005858', '10005859', '10005860', '10005861', '10005866', '10005870')},
      **{i: [('preconditions', "and 'See Financial Data'.", "and 'See Financial Data'. The role also needs 'View and Manage AP/AR Data' (it shows the customer's Invoices tab).")] for i in ('10005763', '10005764', '10005765', '10007832', '10007833', '10007834', '10005790')},
      # 10005790 also needs a way to the printout: the number on the Invoices tab opens the work order's Finance tab, the print icon there opens the PDF (seen on Staging 25 Dec)
      '10005593': [('steps', 'Look at the Customer card at the left of the page (on a computer it is already open).', "Tap the pencil at the top right of the box with the work order's number; the Customer card opens below it.")],
      '10005829': [('steps', 'close it with its X, each time it opens.', "close it with its X, each time it opens. Then tap the pencil at the top right of the box with the work order's number; the Customer card opens below it."), ('steps', "Tap the pencil at the top right of the box with the work order's number, then tap the ", 'Tap the ')],
      '10005538': [('steps', 'In the Ship To list, click the edit icon of "ST-S1-13 Yard".', 'Click the "Ship To" field, then click the edit icon of "ST-S1-13 Yard" in its list.')],
      '10005539': [('steps', 'In the Ship To list, click the edit icon of "ST-S1-14 Yard".', 'Click the "Ship To" field, then click the edit icon of "ST-S1-14 Yard" in its list.')],
      '10005723': [('steps', *OTHER)], '10007900': [('steps', *OTHER), ('preconditions', *BULK)], **{i: [('preconditions', *BULK)] for i in ('10007850', '10007851', '10007899', '10007901')},
      '10005637': [('preconditions', 'MARSHALLINGYARD&\'"# at 702', 'MARSHALLINGYARD&\'"#" (its last four characters are &, \', " and #) at 702')]}
CH['10006542'] = [('expected', 'The long customer name and the long address wrap beside their label, under themselves, with nothing cut off.', 'The long customer name wraps beside its label, under itself, with nothing cut off.')]   # without a Ship To the printout shows no address
CH['10005790'] = CH['10005790'] + [('steps', 'Open the PDF of invoice INV-S2-48475.', 'Click "S2-48475" on that row (its Finance tab opens), then the print icon ("Print"); the PDF of invoice INV-S2-48475 opens in a new tab.')]
ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
P = {}
for i, L in CH.items():
    if ONLY and i not in ONLY: continue
    d = E.case(i)
    if i == '10005829' and 'each time it opens' not in d['steps']: print(i, 'waits for correction 3 to be written first'); continue
    assert d['created_by'] != 2 and d['automation_status'] != 3, i; ch = {}
    for k, a, b in L:
        if k.endswith('+'): ch[k[:-1]] = d[k[:-1]].replace('</li>', ' ' + E.q(b) + '</li>', 1); continue   # at the end of the sign-in line (the location matters before any invoice is made, and the script counts lines)
        t = ch.get(k, d[k]); n = [v for v in (E.q(a), a, html.escape(a)) if t.count(v) == 1]; assert n, (i, k, a, re.sub('<[^>]+>', ' ', t)[-900:]); ch[k] = t.replace(n[0], E.q(b))
    P[i] = {k: ch.get(k, d[k]) for k in ('preconditions', 'steps', 'expected')}; print(i, d['title'][:70])
    for k, a, b in L: print('   was:', a or '(nothing)', '\n   now:', b)
    if A:
        f = f'{H}/edits-1225/{i}-before-b.json'
        if not os.path.exists(f): json.dump({k: d.get(k) for k in ('id', 'title', 'preconditions', 'steps', 'expected', 'version_no')}, open(f, 'w'), indent=1)
        E.c('PATCH', f'/cases/{i}', ch); E.c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = E.case(i); print('   read back', all(html.unescape(z[k]) == html.unescape(v) for k, v in P[i].items()))
if not A: json.dump(P, open(f'{H}/edits-1225/proposed-b.json', 'w'), indent=1); print(len(P), 'tests proposed')

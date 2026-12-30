#!/usr/bin/env python3
"""fixed_values_propose.py — read only: from /tmp/claude-0/st/run70-text.json (fixed_values.py) makes the exact old and new words for Ship To tests that type a fixed street, city, postal code, name of a person, reason or VIN (Rule 180: general words + one example, the result names what was typed). Values the set-up also uses, values under test, and names of the test's own records stay. Writes proposed/fixed-values-1230.json {id,title,auto,changes:[{part,no,old,new}],kept:[…],rest:[…]}. Changes no test. 30 Dec 2026."""
import collections, json, os, re, sys
R = json.load(open('/tmp/claude-0/st/run70-text.json')); O = []; H = os.path.dirname(os.path.abspath(__file__))
ST = [(r'^Type "([^"]+)" in Address 1\.$', 'street', 'Type a street address in Address 1 (for example "{}").'), (r'^Change Address 1 to "([^"]+)"\.$', 'street', 'Change Address 1 to another street address (for example "{}").'),
      (r'^Type "([^"]+)" in City\.$', 'city', 'Type a city in City (for example "{}").'), (r'^Change City to "([^"]+)"\.$', 'city', 'Change City to another city (for example "{}").'),
      (r'^Type "([^"]+)" in ZIP/Postal Code\.$', 'code', 'Type a postal code in ZIP/Postal Code (for example "{}").'), (r'^Change ZIP/Postal Code to "([^"]+)"\.$', 'code', 'Change ZIP/Postal Code to another postal code (for example "{}").'),
      (r'^Type "([^"]+)" in Address 2\.$', 'second line', 'Type a unit or suite in Address 2 (for example "{}").'), (r'^Type "([^"]+)" in Reason\.$', 'reason', 'Type a reason in Reason (for example "{}").'), (r'^Type the reason "([^"]+)"\.$', 'reason', 'Type a reason (for example "{}").'),
      (r'^Change the VIN to "([^"]+)"\.$', 'VIN', 'Change the VIN to one that no asset has yet (for example "{}").'), (r'^Type "([^"]+)" in Notes\.$', 'note', 'Type a note in Notes (for example "{}").')]
W = {'street': 'the street address you typed', 'city': 'the city you typed', 'code': 'the code you typed', 'second line': 'the unit or suite you typed', 'VIN': 'the VIN you typed', 'reason': 'the reason you typed', 'note': 'the note you typed'}
US = re.compile(r'^\d{5}(-\d{4})?$')
for r in R:
    V = []; pre = ' '.join(r['pre']); ch = []; kept = []
    for i, l in enumerate(r['steps'], 1):
        for p, k, n in ST:
            m = re.match(p, l)
            if m: V.append([k, i, m[1], l, n]); break
    if not V: continue
    typed = collections.Counter(v[2] for v in V); low = collections.Counter(re.sub(r'[\s-]', '', x).lower() for x in {v[2] for v in V if v[0] != 'city'}); seen = {}
    if any(v[0] != 'reason' and (v[2] == v[2].lower() and re.search('[a-z]', v[2]) or v[0] == 'city' and v[2].isupper()) for v in V) or max(low.values(), default=0) > 1:   # the way of writing is what is tested
        O.append({'id': r['id'], 'title': r['title'], 'auto': r['auto'], 'changes': [], 'kept': [{'no': v[1], 'line': v[3], 'why': 'the test is about how the address is written (capitals, spaces)'} for v in V], 'rest': []}); continue
    for k, i, s, l, n in V:
        why = ''
        if k != 'city' and s.lower() in pre.lower(): why = 'the set-up uses the same value, both must match'
        elif k == 'code' and re.search(r'accepted|format|leading zero|red border|not valid|invalid|capital', ' '.join(e for e in r['exp'] if s in e or 'ZIP' in e)): why = 'the test is about how this code is written'
        elif typed[s] > 1 and k in ('street', 'code', 'second line'): why = 'the same value is typed again on purpose'
        if why: kept.append({'no': i, 'line': l, 'why': why}); continue
        if k == 'code' and US.match(s): n = n.replace('a postal code', 'a ZIP code').replace('another postal code', 'another ZIP code')
        if k in seen and l.startswith('Type'): n = {'street': 'Type another street address in Address 1 (for example "{}").', 'code': n.replace('Type a ', 'Type another '), 'city': 'Type the same city in City again (for example "{}").' if s in seen[k] else 'Type another city in City (for example "{}").'}.get(k, n)
        seen.setdefault(k, []).append(s)
        v = n.format(s if k not in ('reason', 'note') else re.sub(r'^(ST-\S+|ZZAUTOTEST) ', '', s)); ch.append({'part': 'step', 'no': i, 'old': l, 'new': v, 'kind': k, 'value': s})
    C = {c['value']: c['kind'] for c in ch}; st = [c['value'] for c in ch if c['kind'] == 'street']; ci = [c['value'] for c in ch if c['kind'] == 'city']
    for x in [c for c in ch if c['kind'] in ('street', 'code') and sum(c['value'] in q for q in r['steps']) > 1]: kept.append({'no': x['no'], 'line': x['old'], 'why': 'the same value is typed again on purpose'}); ch.remove(x)
    HOLD = {10005574: 'nobody can run this test, its set-up says so', 10005579: 'the test is about how a nine-digit code is written', 10005590: 'the address must be a real one that Google suggests', 10008132: 'the address must be a real one that Google suggests', 10008134: 'the address must be a real one in Quebec that Google suggests'}   # found while running the new words, 30 Dec 2026
    for x in [c for c in ch if r['id'] in HOLD or (r['id'] == 10005576 and c['kind'] == 'code')]: kept.append({'no': x['no'], 'line': x['old'], 'why': HOLD.get(r['id'], 'the step corrects a code of the wrong shape')}); ch.remove(x)
    if any(re.search('Address 1|ZIP', k['line']) for k in kept):   # an address that is compared stays whole
        for x in [c for c in ch if c['kind'] in ('city', 'second line')]: kept.append({'no': x['no'], 'line': x['old'], 'why': 'it belongs to an address that must match the set-up'}); ch.remove(x)
    C = {c['value']: c['kind'] for c in ch}; st = [c['value'] for c in ch if c['kind'] == 'street']; ci = [c['value'] for c in ch if c['kind'] == 'city']; N = collections.Counter(C.values())
    for i, l in enumerate(r['exp'], 1):
        n = l
        for a in st:
            for b in ci: n = n.replace(f'"{a}, {b}"', 'the street address and the city you typed')
        for a, k in C.items():
            if k == 'reason' or k == 'note' or a not in n: continue
            if k == 'city': n = re.sub(rf'^City (shows|reads) "{re.escape(a)}"', r'City \1 the city you typed', n); n = re.sub(rf'"{re.escape(a)}, (BC|ON|AB|QC|NT|WA)([^"]*)"', r'the city you typed and "\1\2"', n); n = n.replace(f' · {a}, ', ' · [the city you typed], '); continue
            n = n.replace(f'"{a}"', W[k])
            if k == 'street': n = re.sub(rf'"{re.escape(a)}, Kelowna"', 'the street address you typed and "Kelowna"', n)
            if k in ('street', 'code') and '→' in n or ' · ' in n: n = n.replace(a, {'street': '[the street you typed]', 'code': '[the code you typed]'}.get(k, a))
            if k == 'street': n = n.replace(f' at {a} ', ' at the street address you typed ')
        n = n.replace('with the hint line the street', 'with a hint line that reads the street').replace('with grey the city', 'with, in grey, the city')
        if len(st) == 2 and f'"{st[1]}", not "{st[0]}"' in l: n = l.replace(f'"{st[1]}", not "{st[0]}"', 'the second street address you typed, not the first one')
        elif n != l and N['street'] > 1 and 'the street address' in n: n = re.sub('the street address( and the city)? you typed', lambda m: {st[0]: 'the first street address you typed', st[-1]: 'the second street address you typed'}[next(a for a in st if a in l)] if len(st) == 2 and sum(a in l for a in st) == 1 else 'CHECK', n)
        if n != l: ch.append({'part': 'result', 'no': i, 'old': l, 'new': n})
    rest = [e for i, e in enumerate(r['exp'], 1) for a, k in C.items() if (k != 'city' and a in next((c['new'] for c in ch if c['part'] == 'result' and c['no'] == i), e)) or (k == 'city' and re.search(rf'(?<!ST-)(^|[", ·]){re.escape(a)}[",. ·]', next((c['new'] for c in ch if c['part'] == 'result' and c['no'] == i), e)))]
    later = [l for l in r['steps'] for a, k in C.items() if k != 'city' and a in l and not any(c['old'] == l for c in ch)]
    O.append({'id': r['id'], 'title': r['title'], 'auto': r['auto'], 'changes': ch, 'kept': kept, 'rest': list(dict.fromkeys(rest)) + later})
json.dump(O, open(f'{H}/../proposed-fixed-values-1230.json', 'w'), ensure_ascii=False, indent=1)
print(len(O), 'tests; with changes', sum(bool(o['changes']) for o in O), '; only kept', sum(not o['changes'] for o in O), '; look by hand', sum(bool(o['rest']) for o in O)); print(collections.Counter(k['why'] for o in O for k in o['kept']))
if '-v' in sys.argv:
    for o in O:
        if o['rest']: print(o['id'], '|', ' ¦ '.join(o['rest'])[:330])

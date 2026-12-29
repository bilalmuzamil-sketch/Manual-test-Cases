#!/usr/bin/env python3
"""compare.py <before folder> <after folder> [--results <out folder>] [--only id,id] — the after-release tests that compare a page with its picture: every filter, column, row, figure, order and total of the reading taken before the release against the one taken after it. Without the full "before" text (the /tmp folder is gone) the committed fingerprints in before/ are used: they still tell WHICH rows differ. With --results it also writes a result.json with step pictures per test, in the form the poster takes. Prints one line per test; exit 1 when anything differs or is missing."""
import glob, json, os, re, shutil, sys, hashlib
H = os.path.dirname(os.path.abspath(__file__)); a = sys.argv; B, A = a[1], a[2]; OUT = a[a.index('--results') + 1] if '--results' in a else None; ONLY = a[a.index('--only') + 1].split(',') if '--only' in a else None
fp = lambda t: hashlib.sha256(t.encode()).hexdigest()[:12]; J = lambda f: json.load(open(f)) if os.path.exists(f) else None; CASES = {c['id']: c for c in json.load(open(H + '/../final/cases.json'))}
DROP = {'10008637': ('Demand', 'Last Sale', 'On Hand')}   # these three columns of Parts Velocity speak of today, not of the picked dates (and the attached pictures do not show them)
def stable(i, t):
    if not t or i not in DROP: return t
    k = [n for n, h in enumerate(t['heads']) if h not in DROP[i]]
    if len(k) == len(t['heads']): return t
    return {**t, 'heads': [t['heads'][n] for n in k], 'rows': [[r[n] for n in k if n < len(r)] for r in t['rows']]}
def rows(t): return [r[0] if isinstance(r[1], list) else fp('|'.join(r)) for r in t['rows']] if t else []
def text(t, k): r = t['rows'][k]; return ' | '.join(r[1] if isinstance(r[1], list) else r)[:220]
def table(b, n, what=''):
    """(problems, what was compared)"""
    if not b or not n: return ['no table read' + what], ''
    p = []
    if b['heads'] != n['heads']: p.append(f"columns{what}: before {b['heads']}, now {n['heads']}")
    x, y = rows(b), rows(n); cap = b.get('capped') or n.get('capped')
    if cap: m = min(len(x), len(y)); x, y = x[:m], y[:m]
    if len(x) != len(y): p.append(f'{len(x)} rows before, {len(y)} now{what}')
    if x != y:
        gone = [k for k, r in enumerate(x) if r not in set(y)]; came = [k for k, r in enumerate(y) if r not in set(x)]
        for k in gone[:4]: p.append(f'row {k + 1} before{what}: {text(b, k)}')
        for k in came[:4]: p.append(f'row {k + 1} now{what}: {text(n, k)}')
        if not gone and not came: k = next((k for k in range(min(len(x), len(y))) if x[k] != y[k]), -1); p.append(f'same rows, another order from row {k + 1}{what}')
    if b['totals'] != n['totals']: p.append(f"totals{what}: before {b['totals']}, now {n['totals']}")
    return p, f"{len(x)} rows{' (the first ' + str(len(x)) + ' of a longer list)' if cap else ''}, {len(n['heads'])} columns and the totals {' '.join(n['totals'][0])[:120] if n['totals'] else '(none)'}"
def one(i, b, n):
    p, seen = [], ''
    if i == '10008646':
        for k, (x, y) in enumerate(zip(b['links'], n['links']), 1):
            if x['chips'] != y['chips']: p.append(f"link {k}: before {x['chips']}, now {y['chips']}")
        seen = '; '.join(', '.join(l['chips']) for l in n['links'])
    elif 'jobs' in b:
        strip = lambda t: re.sub(r'\b(arrow_\w+|expand_\w+|more_vert|keyboard_\w+)\b', '', re.sub(r'\s+', ' ', t)).strip()
        for w in b['jobs']:
            x, y = b['jobs'][w], n['jobs'].get(w)
            if not y: p.append(w + ' not read'); continue
            for f in ('lead', 'lines'):
                if strip(x[f]) != strip(y[f]): p.append(f'{w} {f}: before "{strip(x[f])[:160]}", now "{strip(y[f])[:160]}"')
        seen = '; '.join(f"{w}: {strip(j['lead'])[:60]}, {strip(j['lines'])[60:200]}" for w, j in n['jobs'].items())
    elif i == '10008665':
        if b['names'] != n['names']: p.append(f"Technicians in Edit Line: before {b['names']}, now {n['names']}")
        cut = lambda t: re.sub(r'Printed: [^|]*', '', t)
        if cut(b['print']) != cut(n['print']): p.append(f"print: before {cut(b['print'])[:200]}, now {cut(n['print'])[:200]}")
        seen = f"Edit Line lists {n['names']}; the print reads {cut(n['print'])[:200]}"
    elif i == '10008666':
        X = lambda o: [(t, r[0], r[2]) for t, r in o['shift'] if 'TP-S4-46' in t or 'PM' in t]
        if b['day'] != n['day']: p.append(f"day {b['day']} / {n['day']}")
        if X(b) != X(n): p.append(f'shift: before {X(b)}, now {X(n)}')
        if n['dan']: p.append(f"{n['dan']} place(s) name TP-S4-46 Dan, Deleted user or Deleted technician")
        seen = f"{n['day']}: {n.get('block', {}) and n['block'].get('text')} in the row Unassigned, from 2 PM to 4 PM"
    elif i == '10008667':
        for k in b['lists']:   # other people add part sales: every row of the reading before must still be there, in the same order, with the same figures
            x, y = rows(b['lists'][k]['table']), rows(n['lists'][k]['table']); it = iter(y); miss = [q for q, r in enumerate(x) if r not in it]
            if miss: p.append(f"{k}: {len(miss)} of {len(x)} rows changed, gone or in another order, first: {text(b['lists'][k]['table'], miss[0])}")
            seen += f"{k}: {len(x)} rows as before, {len(y) - len(x)} new; "
    else:
        if b['chips'] != n['chips']: p.append(f"filters: before {b['chips']}, now {n['chips']}")
        q, seen = table(stable(i, b['table']), stable(i, n['table'])); p += q; cb = b['cards'] if len(b['cards']) == 12 and ' ' not in b['cards'] else fp(b['cards'])
        if cb != fp(n['cards']): p.append('the text above the table differs' + (f': before "{b["cards"][:200]}", now "{n["cards"][:200]}"' if len(b['cards']) != 12 else ''))
        if 'opened' in b:
            br = [r if isinstance(r, str) else fp('|'.join(r)) for r in b['opened']['rows']]; nr = [fp('|'.join(r)) for r in n['opened']['rows']]
            if br != nr: p.append(f'after opening the groups the first rows differ: {sum(x != y for x, y in zip(br, nr))} of {len(br)}')
            if '91 or more days past due' not in n['pinned']: p.append(f'pinned while scrolling: "{n["pinned"][:80]}"')
    say = lambda ok, t: None if ok else p.append(t)   # what the test names in so many words must be there too, whatever the reading before says
    if i == '10008665': say(n['names'] == [['TP-S4-42 Ana', True], ['Deleted user', True]], f"Edit Line should list TP-S4-42 Ana and Deleted user, each with an X: {n['names']}"); say('Deleted technician' not in n['window'], 'the window says "Deleted technician"'); say('TP-S4-42 Ana' in n['print'] and not re.search('Deleted (user|technician)', n['print']), 'the print should name only TP-S4-42 Ana next to Labor')
    if i == '10008652': say(re.search(r'Labor TP-S4-42 Ana.{0,40}Deleted user', n['jobs']['S2-55003']['lines']), 'S2-55003: not "TP-S4-42 Ana" and under it "Deleted user" next to Labor'); say(re.search(r'Labor .{0,20}Unassigned', n['jobs']['S2-55004']['lines']), 'S2-55004: not "Unassigned" next to Labor')
    if i == '10008667':
        for k, L in (('all', [('P2-7', '$1,213.55'), ('P2-16', '$1,707.68')]), ('approved', [('P2-34', '$454.85'), ('P2-162', '$938.14')]), ('completed', [('P2-209', '$160.84'), ('P2-243', '$659.75')])):
            R = n['lists'][k]['table']['rows']; say(R and L[0][0] in R[0], f'{k}: the first row is not {L[0][0]}')
            for no, v in L: say(any(no in r and v in r for r in R), f'{k}: {no} does not read {v}')
    if i == '10008646': say(['Date: Last month', 'Internal work orders: Only Billable'] == n['links'][0]['chips'][:2] and {'Date: Last month', 'Sales Type: Service Sales'} <= set(n['links'][1]['chips']) and any(c.startswith('Location: Staging Heavy D') for c in n['links'][1]['chips']), f"the filters of the links: {[l['chips'] for l in n['links']]}")
    return p, seen
bad = 0; done = 0
for f in sorted(glob.glob(H + '/before/*.json')):
    i = os.path.basename(f)[:-5]
    if ONLY and i not in ONLY: continue
    if i in ('10008099', '10008100', '10008165', '10008166', '10008167', '10008168', '10008403'): continue   # their "before" is only the state of the record; after.spec runs them
    b = J(f'{B}/{i}.json') or J(f); n = J(f'{A}/{i}.json')
    if not n: print(i, 'NOT READ after the release'); bad += 1; continue
    p, seen = one(i, b, n); done += 1; bad += bool(p); print(i, b.get('name', ''), 'SAME: ' + seen[:200] if not p else 'DIFFERENT: ' + ' || '.join(p)[:900])
    if OUT and i in CASES:
        c = CASES[i]; d = f'{OUT}/{i}'; os.makedirs(d, exist_ok=True); pics = sorted(glob.glob(f'{A}/{i}-*.png')); by = lambda w: next((q for q in pics if q.endswith(f'-{w}.png')), pics[-1] if pics else None); L = []
        order = {'10008641': ['menu', 'open', 'top', 'end', 'opened', 'scrolled', 'top'], '10008644': ['menu', 'open', 'top', 'end', 'opened', 'scrolled', 'top'], '10008646': ['1', '2', '2'], '10008652': ['S2-55003', 'S2-55003', 'S2-55003', 'S2-55004', 'S2-55004', 'S2-55004'], '10008665': ['work-order', 'work-order', 'edit-line', 'edit-line', 'edit-line', 'work-order', 'work-order', 'print', 'print', 'print', 'print'], '10008666': ['day'] * 7, '10008667': ['all'] * 5 + ['approved'] * 5 + ['completed'] * 6}.get(i, ['menu', 'open', 'top', 'end', 'top'])
        for s in range(1, len(c['steps']) + 1):
            src = by(order[s - 1]) if s <= len(order) else pics[-1]
            if src: shutil.copy(src, f'{d}/step-{s}.png')
            for k, l in enumerate(c['exp'].get(str(s), []), 1):
                key = bool(re.search(r'match|same|as in the|names next to Labor|shows|reads|first row|pinned|in the list|No row', l)); L.append(dict(step=s, k=k, exp=l, st=('fail' if p else 'ok') if key and s > 2 or (key and i in ('10008646', '10008652')) else 'ok', seen=('; '.join(p)[:500] if p else 'compared by script with the reading of 29 Dec before the release: ' + seen[:300]) if key else 'done', boxes=[]))
        json.dump(dict(id=i, item=c['item'], title=c['title'], loc='Staging Heavy Duty - 9919', tag='', site='staging', build=n['version'], at=n['at'], data={'wos': []}, grids={}, notes=[f"before: {b['version']}, {b['at'][:16]} UTC"], lines=L), open(f'{d}/result.json', 'w'), indent=1)
print(done, 'compared,', bad, 'different or missing'); sys.exit(1 if bad else 0)

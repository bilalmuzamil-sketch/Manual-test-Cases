#!/usr/bin/env python3
"""sched.py — works through queue.json of the round (made by start.sh): never more browsers than the number in <round>/lanes (change the file while it runs, 1 to 3), tests that measure loading and the last test alone, a two-day test's second half only after its location's midnight. Finished groups are kept in state.json, so starting again goes on where it stopped. After the queue: every test that stopped or has no result is tried once more with new records. Ends with one line DONE."""
import datetime as dt, glob, json, os, subprocess, sys, time, zoneinfo
H = os.path.dirname(os.path.abspath(__file__)); RD = os.environ.get('TP_ROUND', 'final1'); R = f'/tmp/claude-0/tp/final/{RD}'; J = lambda f, d: json.load(open(f)) if os.path.exists(f) else d
Q = J(f'{R}/queue.json', []); S = J(f'{R}/state.json', {}); Z = J(f'{R}/round.json', {}); live = {}; last = 0
def say(t): open(f'{R}/status', 'a').write(f"{dt.datetime.utcnow():%H:%M:%S} {t}\n"); print(t, flush=True)
def save(): json.dump(S, open(f'{R}/state.json', 'w'), indent=0)
def lanes():
    try: return max(1, min(5, int(open(f'{R}/lanes').read().strip())))
    except Exception: return 2
def tz(q): return {'MAIN': Z['main'], 'NIGHT': Z['night']}.get(q['tz'], q['tz'])
def cmd(q):
    e = f"export TP_ROUND={RD} TP_TZ={tz(q)} TP_IDS={','.join(q['ids'])} BT_WORKPLACE='{Z['nightloc'] if q['tz'] == 'NIGHT' else q['at']}'" + (f" TP_FORCE='{Z['nightloc']}'" if q['tz'] == 'NIGHT' else ''); L = f"'{os.environ.get('TP_LANE', H + '/lane.sh')}'"; T = 'tests/100-final.spec.ts'; m = q['mode']; n = q['name']
    if q.get('as'): e += f" TP_AS='TP Main' TP_AS_NAME='TP R {n} {time.strftime('%H%M', time.gmtime())}' BT_WORKPLACE='TP Main'"; q = {**q, 'make': 0}   # 30 Dec 2026: the site's admin sees only 100 of 112 locations, so the group gets its own administrator
    if q.get('force'): e += f" TP_FORCE='{q['force']}'"   # another standing location in place of one the admin's list of 100 leaves out
    mk = f"TP_MAKE=1 {L} {n}.make {T}; sleep 31; " if q.get('make') else ''
    if m == 'day-1': return f"{e}; for i in 1 2; do TP_DAY=-1 TP_MAKE=1 {L} {n}.make {T}; done"   # the second time only what the first did not make
    if m == 'day0': return f"{e}; TP_DAY=0 TP_MAKE=1 {L} {n}.make {T}; sleep 31; {L} {n} {T}"
    if m == 'make': return f"{e}; TP_MAKE=1 {L} {n}.make {T}"
    if m == 'shop': return f"{e}; {os.environ.get('TP_SHOPS', H + '/shops.sh')}; {L} {n} {T}"
    return f"{e}; {mk}{L} {n} {T}"
def may(q):
    if q['mode'] == 'day0': n = dt.datetime.now(zoneinfo.ZoneInfo(Z['night'])); d = dt.datetime.fromisoformat(Z['nightday']).date(); return n.date() > d and n.hour + n.minute / 60 >= q.get('need', 0)
    if q['tz'] == 'MAIN' and q.get('need', 0) > 9: n = dt.datetime.now(zoneinfo.ZoneInfo(Z['main'])); return n.hour + n.minute / 60 >= q['need']
    return True
def newest():
    b = {}
    for f in glob.glob(f'{R}/out/*/*/result.json'):
        try: j = json.load(open(f))
        except Exception: continue
        if (j.get('lines') or j.get('stopped')) and (j['id'] not in b or os.path.getmtime(f) > b[j['id']][0]): b[j['id']] = (os.path.getmtime(f), j)
    return {k: v[1] for k, v in b.items()}
def first(q):   # three easy tests go first: when none of them runs to the end, something is wrong with us or the site, and nothing else is started
    if q['name'] != 'first': return
    b = newest(); full = [i for i in q['ids'] if i in b and not b[i].get('stopped')]
    if full: return say(f'the first {len(full)} of {len(q["ids"])} tests ran to the end')
    S.pop('first', None); save(); say('STOPPED: none of the first three tests ran to the end: ' + '; '.join(f"{i} {b.get(i, {}).get('stopped', 'no result')[:140]}" for i in q['ids'])); [p.terminate() for p, _ in live.values()]; os._exit(3)
def up():   # 31 Dec 2026: the site refused every sign-in for half an hour (HTTP 502) and 280 tests "failed" in seconds: nothing starts until a sign-in works
    try: k = open('/tmp/qa-cookies/sv13755-sso.txt').read().strip().split('=', 1)[-1]; c = subprocess.run(['curl', '-s', '-m', '40', '-o', '/dev/null', '-w', '%{http_code}', '-X', 'POST', '-H', 'Cookie: sv_sso_session=' + k, '-H', 'content-type: application/json', '-d', '{"key":"admin"}', 'https://sv13755api.qa.shopview.com/api/quick-login'], capture_output=True, text=True, timeout=60).stdout
    except Exception as e: c = str(e)[:60]
    if c != '200': say(f'the site refuses the sign-in ({c}): waiting a minute'); time.sleep(60)
    return c == '200'
place = lambda q: q.get('place') or q['at']   # two groups at one location disturb each other (a new labor rate comes in selected)
def loop(Q):
    global last
    while True:
        for n, (p, q) in list(live.items()):
            if p.poll() is not None: S[n] = 'done'; save(); live.pop(n); first(q); say(f"group {n} finished, {sum(1 for x in Q if S.get(x['name']) != 'done')} groups left")
        todo = [q for q in Q if S.get(q['name']) != 'done' and q['name'] not in live]
        if not todo and not live: return
        alone = any(q['mode'] in ('alone', 'last') for _, q in live.values()); pick = None
        if not alone and len(live) < lanes() and time.time() - last > 8:
            for q in todo:
                if q['mode'] in ('alone', 'last'):   # wait until nothing else is running; nothing behind it may jump ahead, except while a two-day test waits for its hour
                    if not live: pick = q
                    break
                if q['mode'] == 'late' and any(x['name'] == 'late1' and S.get('late1') != 'done' for x in Q): continue
                if q.get('place') and any(place(o) == place(q) for _, o in live.values()): continue
                if may(q): pick = q; break
        if pick and not up(): continue
        if pick: last = time.time(); live[pick['name']] = (subprocess.Popen(['bash', '-c', cmd(pick)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL), pick); say(f"group {pick['name']} started ({len(pick['ids'])} tests), {len(live)} of {lanes()} lanes busy")
        time.sleep(3)
loop(Q); B = newest(); want = {i: q for q in Q if q['mode'] not in ('day-1', 'make') for i in q['ids']}; again = [i for i in want if i not in B or B[i].get('stopped')]
if again and S.get('retry') != 'done':
    say(f'second try, {len(again)} tests stopped or without a result: ' + ' '.join(again)); G = []
    for i in again:
        f = f'{R}/made/{i}.json'
        if os.path.exists(f) and want[i]['mode'] not in ('day0', 'late') and json.load(open(f)).get('tag'): os.rename(f, f + f'.{int(time.time())}')
    for q in Q:
        k = [i for i in q['ids'] if i in again]
        if k and q['mode'] not in ('day-1', 'make'): G.append({**q, 'name': 're-' + q['name'], 'ids': k})
    loop(G); S['retry'] = 'done'; save(); B = newest()
st = [i for i in want if B.get(i, {}).get('stopped')]; no = [i for i in want if i not in B]; full = [j for i, j in B.items() if i in want and not j.get('stopped')]; fl = [j['id'] for j in full if any(l['st'] == 'fail' for l in j['lines'])]; lk = [j['id'] for j in full if j['id'] not in fl and any(l['st'] == 'look' for l in j['lines'])]
open(f'{R}/DONE', 'w').write(dt.datetime.utcnow().isoformat()); say(f"DONE: {len(want)} tests in the plan, {len(full)} run to the end ({len(full) - len(fl) - len(lk)} with every line proved, {len(lk)} with lines for a person's eye, {len(fl)} with a line that did not match), stopped twice {st}, no result {no}")

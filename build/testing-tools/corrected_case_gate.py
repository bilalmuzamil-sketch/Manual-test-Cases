#!/usr/bin/env python3
"""corrected_case_gate.py — Rule 173: a corrected or edited test counts only when the text that is NOW in the library is the text that was run again and passed.
The ledger build/corrected-cases.json keeps, per test, a fingerprint of the words that were run (preconditions + steps + expected; the "Last checked", "Based on" and source lines are left out).
  record from script results:  corrected_case_gate.py record --results "<glob of result.json>" --build <version>     [--looked id,id = its unsure lines were judged on the pictures]     (only a full pass counts; a result that did not run literally is refused)
  record a test run by hand:   corrected_case_gate.py record --hand <case id> --build <version> --evidence "<what was done, pictures>"
  before saying "corrected":   corrected_case_gate.py --check <id> [<id> …]        exit 0 = every test's present text was run and passed; 1 = names those that were not
  self-check, no network:      corrected_case_gate.py --selftest"""
import concurrent.futures as cf, datetime, glob, hashlib, html, json, os, re, subprocess, sys
WPR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'words-proved.json'); LED = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'corrected-cases.json'); B = 'https://tms.shopview.com/api/v1'
SKIP = re.compile(r'^(Decision \d|Last checked|Partly checked|Not yet checked|AUTOMATION|Source|Based on|Not checked|Steps? \d+(?: (?:and|to|-) \d+)?:?$|\[img\]|Attached pictures|[\w.\-]+\.(?:png|jpg|pdf)$)')
def words(lines): return [re.sub(r'\s+', ' ', l).strip() for l in lines if l.strip() and not SKIP.match(l.strip())]
def plain(h): return [html.unescape(re.sub(r'<[^>]+>', '', p)) for p in re.split(r'</li>|</p>|</h\d>|<br\s*/?>|<ul>|<ol>|<li>|<p>', h or '')]
def finger(pre, steps, exp): return hashlib.sha256('\n'.join(words(pre) + ['#'] + words(steps) + ['#'] + words(exp)).encode()).hexdigest()[:20]
def live(i):
    T = open('/tmp/tms/token').read().strip(); r = subprocess.run(['curl', '-s', '-m', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json', f'{B}/cases/{i}'], capture_output=True, text=True).stdout
    d = json.loads(r); d = d.get('data', d); return finger(plain(d['preconditions']), plain(d['steps']), plain(d['expected'])), d
def of_result(j): t = j['text']; return finger(t['pre'], t['steps'], [l for k in sorted(t['exp'], key=int) for l in t['exp'][k]])
def why_not(j, looked=()):
    """why a script result does not prove the text (empty = it does)"""
    if j.get('stopped'): return 'stopped: ' + j['stopped'][:80]
    if 'text' not in j: return 'the result does not carry the text that was run'
    if not j.get('literal'): return 'not run literally (the script may have helped)'
    pr = json.load(open(WPR)) if os.path.exists(WPR) else {}; sk = [k for k in j.get('skipped') or [] if not any(e['site'] == j.get('site') for e in pr.get(k, []))]
    if sk: return 'the script made the records itself; these added words were never carried out by hand on ' + str(j.get('site')) + ': ' + ', '.join(sk)
    n = [x for x in j.get('notes') or [] if 'does NOT mention' in str(x) or 'no step so far mentions' in str(x)]
    if n: return str(n[0])[:140]
    if len(j['lines']) < sum(len(v) for v in j['text']['exp'].values()): return 'not every expected line was reached'
    unsure = [l for l in j['lines'] if l['st'] in ('look', 'doubt')]
    if unsure and j.get('id') not in looked: return f"step {unsure[0]['step']} must be looked at on its picture first (then add the id to --looked): {unsure[0]['exp'][:80]}"
    bad = [l for l in j['lines'] if l['st'] == 'fail']; return f"step {bad[0]['step']} did not match: {bad[0]['exp'][:80]}" if bad else ''
def load(): return json.load(open(LED)) if os.path.exists(LED) else {}
def main(a):
    led = load(); today = datetime.date.today().isoformat()
    if a[0] == '--selftest':
        ok = finger(['A'], ['B "x".'], ['C']) == finger(plain('<ul><li>A</li></ul>'), plain('<ol><li>B &#34;x&#34;.</li></ol>'), plain('<p><strong>Step 1:</strong></p><ul><li>C</li></ul><p>Last checked against build v1.</p>'))
        ok &= finger(['A'], ['B'], ['C']) != finger(['A'], ['B, then D'], ['C']); r = dict(text=dict(pre=['A'], steps=['B'], exp={'1': ['C']}), literal=True, notes=[], lines=[dict(step=1, st='ok', exp='C')])
        ok &= why_not(r) == '' and bool(why_not({**r, 'literal': False})) and bool(why_not({**r, 'notes': ['step 1: the step does NOT mention it']})) and bool(why_not({**r, 'lines': [dict(step=1, st='fail', exp='C')]})) and bool(why_not({**r, 'lines': []})) and bool(why_not({**r, 'skipped': ['no such words'], 'site': 'x'})) and bool(why_not({**r, 'id': '7', 'lines': [dict(step=1, st='doubt', exp='C')]})) and why_not({**r, 'id': '7', 'lines': [dict(step=1, st='doubt', exp='C')]}, ['7']) == ''
        print('corrected_case_gate self-check', 'ok' if ok else 'FAILED'); return 0 if ok else 1
    if a[0] == 'record':
        arg = lambda n: a[a.index(n) + 1] if n in a else None; b = arg('--build'); assert b, '--build is needed'; n = 0
        if arg('--hand'):
            i = arg('--hand'); ev = arg('--evidence'); assert ev, '--evidence is needed'; led.setdefault(i, []).append(dict(text=live(i)[0], date=today, build=b, by='hand', evidence=ev)); n = 1
        else:
            best = {}
            for f in glob.glob(arg('--results')):
                j = json.load(open(f)); m = os.path.getmtime(f)
                if j['id'] not in best or m > best[j['id']][0]: best[j['id']] = (m, j, f)
            for i, (m, j, f) in sorted(best.items()):
                w = why_not(j, (arg('--looked') or '').split(','))
                if w: print(i, 'NOT recorded:', w); continue
                led.setdefault(i, []).append(dict(text=of_result(j), date=today, build=b, by='script', evidence=f.split('/out/')[-1])); n += 1
        json.dump(led, open(LED, 'w'), indent=1); print(n, 'recorded'); return 0
    ids = [x for x in a if x.isdigit()]; bad = 0
    with cf.ThreadPoolExecutor(6) as ex: res = dict(zip(ids, ex.map(live, ids)))
    for i in ids:
        fp = res[i][0]; hit = [r for r in led.get(i, []) if r['text'] == fp]
        if not hit: bad += 1; print(f"C{i} NOT PROVED: {'the text changed after the last run' if led.get(i) else 'never run again after an edit'} — {res[i][1]['title'][:80]}")
    print(f'{len(ids) - bad} of {len(ids)} tests: the present text was run again and passed'); return 1 if bad else 0
if __name__ == '__main__':
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1:]))

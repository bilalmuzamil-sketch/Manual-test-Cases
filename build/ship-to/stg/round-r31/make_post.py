#!/usr/bin/env python3
"""make_post.py — makes the scripts that fill in and judge the results of round r31 out of the proven ones of r30: run70/{qb_fill,release_day,judge_design}_r31.py, r31_pairs.py, r31_hand.py. Only the round's own names change, and only the tests of lists.json are taken. The r30 files stay as they are.
Usage: make_post.py            writes them into run70/ (post.sh prepare does this)
       make_post.py <folder>   writes them there instead, to look at"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(H + '/../../run70') + '/'; OUT = (sys.argv[1].rstrip('/') + '/') if len(sys.argv) > 1 else R; ALL = [i for v in json.load(open(H + '/lists.json'))['groups'].values() for i in v['tests']]
def make(name, *subs):
    t = open(R + name).read(); t = t.replace('r30', 'r31').replace('sg30', 'sg31').replace('c30', 'c31').replace('grel30', 'grel31').replace('new30', 'new31').replace('release-day-us30', 'release-day-us31').replace('release-day-ca30', 'release-day-ca31').replace('-us30', '-us31')
    for a, b in subs: assert t.count(a) == 1, (name, a, t.count(a)); t = t.replace(a, b)
    n = name.replace('r30', 'r31'); assert not re.search(r'(?<=[A-Za-z])30(?=[^0-9.])', t), (name, re.findall(r'.{20}[A-Za-z]30[^0-9.].{10}', t)); compile(t, n, 'exec'); open(OUT + n, 'w').write(t); os.chmod(OUT + n, 0o755); print('made', OUT + n)
make('qb_fill_r30.py')
make('release_day_r30.py')
make('r30_pairs.py', ("('10005787', '2'), ", ''))   # 10005787 is not in this round
make('judge_design_r30.py', ("json.load(open(H + '/../stg/run-lists.json'))['design']:", f"{[i for i in json.load(open(H + '/../run-lists.json'))['design'] if i in ALL]}:"))
W = '10005776 10005785 10005786 10005789 10005790 10005797 10005777 10005778 10005779 10005772 10007845'; assert all(i in ALL for i in W.split())
t = open(R + 'r30_hand.py').read(); w = re.search(r"^W = '([\d ]+)'", t, re.M).group(1)
make('r30_hand.py', (f"W = '{w}'", f"W = '{W}'"),
     ("j = json.load(open(f'{H}/hand/stg-{c}.json'));", "j = json.load(open(f'{H}/hand/stg-{c}.json')) if c != '10005785' else old85();"),
     ("for c in W:\n", """def old85():   # the wording and marks of the last round, with this round's invoice number and pictures
    j = json.loads(open(f'{H}/hand/r3' + '0-10005785.json').read().replace('/rd/c3' + '0/', '/rd/c31/')); lg = open('/tmp/claude-0/st-rd3110005785.log', errors='replace').read(); n = re.findall(r'NEW work order 10005785 (S\\d-\\d+)', lg)[-1]
    j['lines'] = [re.sub(r'new invoice INV-S\\d-\\d+', 'new invoice INV-' + n, x) for x in j['lines']]; j['lines'][0] = re.sub(r', \\d+ Dec 2026(, \\d\\d:\\d\\d UTC)?', ', 26 Dec 2026', j['lines'][0]); return j
for c in W:
"""))

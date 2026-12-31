#!/usr/bin/env python3
"""make_post.py — makes the scripts that fill in and judge the results of round r35 out of the proven ones of r30: run70/{qb_fill,release_day,judge_design}_r35.py, r35_pairs.py, r35_hand.py. Only the round's own names change, and only the tests of lists.json are taken. The r30 files stay as they are.
Usage: make_post.py            writes them into run70/ (post.sh prepare does this)
       make_post.py <folder>   writes them there instead, to look at"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(H + '/../../run70') + '/'; OUT = (sys.argv[1].rstrip('/') + '/') if len(sys.argv) > 1 else R; ALL = [i for v in json.load(open(H + '/lists.json'))['groups'].values() for i in v['tests']]
def make(name, *subs):
    t = open(R + name).read(); t = t.replace('r30', 'r35').replace('sg30', 'sg35').replace('c30', 'c35').replace('grel30', 'grel35').replace('new30', 'new35').replace('release-day-us30', 'release-day-us35').replace('release-day-ca30', 'release-day-ca35').replace('-us30', '-us35')
    for a, b in subs: assert t.count(a) == 1, (name, a, t.count(a)); t = t.replace(a, b)
    n = name.replace('r30', 'r35'); assert not re.search(r'(?<=[A-Za-z])30(?=[^0-9.])', t), (name, re.findall(r'.{20}[A-Za-z]30[^0-9.].{10}', t)); compile(t, n, 'exec'); open(OUT + n, 'w').write(t); os.chmod(OUT + n, 0o755); print('made', OUT + n)
make('qb_fill_r30.py')
make('release_day_r30.py')

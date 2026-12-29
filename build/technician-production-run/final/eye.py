#!/usr/bin/env python3
"""eye.py — final/EYE.md: every expected line of the round that no rule can prove (a person looks at the picture), by test id, from dry.json; and the tests whose script runs for the first time (firstrun.json)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); d = json.load(open(H + '/dry.json')); f = json.load(open(H + '/firstrun.json')); k = {i: v for i, v in d.items() if v['look']}
o = ['# Lines a person judges from the picture', '', f"{sum(len(v['look']) for v in k.values())} lines in {len(k)} tests: {' '.join(sorted(k))}", '', f'{len(f)} tests have a script that has never run on the site; the poster holds them until their pictures were looked at once and the id is in final/cleared.json: {" ".join(f)}', '']
for i in sorted(k): o += [f"## {i} {k[i]['title']} ({k[i]['area'].split(':')[0]})"] + [f'- Step {s}: {l}' for s, l in k[i]['look']] + ['']
open(H + '/EYE.md', 'w').write('\n'.join(o)); print(o[2][:60], '|', len(f), 'first runs |', len(set(k) | set(f)), 'tests in either list')
import collections; print(collections.Counter(v['area'].split(':')[0].split(' — ')[0] for v in k.values()))

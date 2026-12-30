#!/usr/bin/env python3
"""build_page.py — makes fixed-values/index.html: every old and new wording of the Ship To fixed-value proposal (ship-to/proposed-fixed-values-1230.json) for the QA lead to read and approve. Changes no test. 30 Dec 2026."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); O = json.load(open(f'{H}/../proposed-fixed-values-1230.json'))
A = [{'i': o['id'], 't': o['title'], 'c': [[c['part'], c['no'] if c['part'] == 'step' else 0, c['old'], c['new']] for c in o['changes']]} for o in O if o['changes'] and o['auto'] != 3]
M = [o for o in O if o['changes'] and o['auto'] == 3]; K = {}
for o in O:
    if not o['changes']: K.setdefault(o['kept'][0]['why'], []).append([o['id'], o['title']])
n = lambda p: sum(c[0] == p for a in A for c in a['c'])
page = open(f'{H}/template.html').read()
for k, v in {'@TESTS@': len(A), '@STEPS@': n('step'), '@RESULTS@': n('result'), '@AUTO@': len(M), '@KEEP@': sum(map(len, K.values())), '@DATA@': json.dumps(A, ensure_ascii=False).replace('<', '\\u003c'), '@KEPT@': json.dumps(K, ensure_ascii=False).replace('<', '\\u003c'), '@AUTOLIST@': json.dumps([[o['id'], o['title']] for o in M], ensure_ascii=False).replace('<', '\\u003c')}.items(): page = page.replace(k, str(v))
open(f'{H}/index.html', 'w').write(page); print(len(A), n('step'), n('result'), len(M), {k: len(v) for k, v in K.items()}, len(page))

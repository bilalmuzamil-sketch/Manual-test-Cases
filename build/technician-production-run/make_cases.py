#!/usr/bin/env python3
"""make_cases.py — turns sections/*.txt of run 90 into cases.json for the runner: id, item, title, section, refs, pre[], steps[], exp{step: [lines]}."""
import glob, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); it = {str(i['case_id']): i for i in json.load(open(H + '/items.json'))}; out = []
def lines(b): return [re.sub(r'^\s*[-•*]\s*', '', l).strip() for l in b.split('\n') if l.strip() and l.strip() not in ('Attached pictures', '[img]', '- [img]') and not re.match(r'^[-\s]*[\w.-]+\.png$', l.strip())]
for f in sorted(glob.glob(H + '/sections/*.txt')):
    sec = os.path.basename(f)[:2]
    for c in re.split(r'(?=^##### )', open(f).read(), flags=re.M):
        m = re.match(r'##### (\d+) \[([^\]]*)\] (.*?)   \((.*)\)\n', c)
        if not m: continue
        pics = re.findall(r'^[-\s]*([\w.-]+\.png)$', c, re.M); body = c[m.end():]; pre, rest = body.split('STEPS:', 1); steps, exp = rest.split('EXPECTED:', 1)
        exp = re.split(r'\nLast checked|\nAUTOMATION|\nSource', exp)[0]; E = {}
        for l in lines(exp):
            s = re.match(r'Step (\d+):$', l)
            if s: k = s.group(1); E[k] = []
            else: E.setdefault(k if E else '1', []).append(l)
        out.append(dict(id=m.group(1), item=str(it[m.group(1)]['id']), title=m.group(3), section=sec, refs=m.group(4), pre=lines(pre.replace('PRE:', '')), steps=lines(steps), exp=E, pics=pics))
json.dump(out, open(H + '/cases.json', 'w'), indent=0, ensure_ascii=False); print(len(out), 'tests', sum(len(c['steps']) for c in out), 'steps', sum(sum(map(len, c['exp'].values())) for c in out), 'expected lines')

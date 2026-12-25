"""proposed_cases.py — put proposed test texts (edits-1225/proposed.json) into e2e/cases/*.json, so that the runner follows the corrected wording BEFORE it is written to the test library (Rule 173). Usage: python3 proposed_cases.py [proposed.json]"""
import glob, html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(sys.argv[1] if len(sys.argv) > 1 else f'{H}/edits-1225/proposed.json')); n = 0
txt = lambda h: html.unescape(re.sub(r'<[^>]+>', '', h)).strip(); lis = lambda h: [txt(x) for x in re.findall(r'<li>(.*?)</li>', h, re.S)]
def exp(h):
    o = {}
    for a, b in re.findall(r'<p><strong>Steps? (\d+)[^<]*</strong></p>(.*?)(?=<p><strong>Step|<p></p>|<p>(?:Based on|Last checked|Decision|AUTOMATION)|$)', h, re.S): o[a] = lis(b)
    return o
for f in sorted(glob.glob(f'{H}/../e2e/cases/*.json')):
    C = json.load(open(f)); ch = 0
    for c in C:
        if c['id'] in P:
            s, e = lis(P[c['id']]['steps']), exp(P[c['id']]['expected'])
            if len(s) < len(c['steps']) or sum(map(len, e.values())) < sum(map(len, c['exp'].values())): sys.exit(f"{c['id']}: text not read whole: steps {len(s)}/{len(c['steps'])}, lines {sum(map(len, e.values()))}/{sum(map(len, c['exp'].values()))}")
            c['steps'], c['exp'] = s, e; ch += 1; n += 1
            if 'preconditions' in P[c['id']]:
                p = [x for x in lis(P[c['id']]['preconditions']) if not re.match(r'^[\w.\-]+\.(png|jpg|pdf)$', x)]; assert len(c['pre']) - 1 <= len(p) <= len(c['pre']) + 1, (c['id'], len(p), len(c['pre'])); c['pre'] = p
    if ch: json.dump(C, open(f, 'w'), indent=1, ensure_ascii=False)
print(n, 'tests take the proposed text')

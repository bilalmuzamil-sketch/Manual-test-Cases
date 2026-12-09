# Every quoted label in Preconditions and Steps of every case, checked against the text captured on the test site (probe/c*/ *.txt + probe stdout logs).
import json, re, html, glob, collections, sys
B = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'tms/bodies-v1.json'))
corpus = '\n'.join(open(f, errors='ignore').read() for f in glob.glob('probe/q*/*.txt') + glob.glob('probe/logs/*.log') + glob.glob('probe/logs-*.txt') + glob.glob('qbo/z*/*.txt') + glob.glob('probe/extra/*.txt'))
norm = lambda s: re.sub(r'\s+', ' ', s.replace('’', "'")).strip().lower()
C = norm(corpus)
def lines(h):
    h = re.sub(r'<(br|/p|/li|hr)[^>]*>', '\n', h or ''); return html.unescape(re.sub(r'<[^>]+>', '', h))
miss = collections.defaultdict(set)
for k, c in B.items():
    for f in ('preconditions', 'steps'):
        for q in re.findall(r'"([^"\n]{1,70})"', lines(c[f])):
            if q in ('⋯',) or re.match(r'^(BT-|bt-|Test-)', q): continue
            if norm(q) not in C: miss[q].add(k)
for q, ks in sorted(miss.items(), key=lambda x: -len(x[1])): print(len(ks), '|', q, '|', ' '.join(sorted(ks))[:120])

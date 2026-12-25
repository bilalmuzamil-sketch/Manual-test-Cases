# Run 90's note made true again, then the whole suite read back: marker counts, stale lines, broken markup.
import sys, re, collections, html; sys.path.insert(0, '../../bill-to-bv/tms'); from concurrent.futures import ThreadPoolExecutor as P; from tms_client import TMS; t = TMS()
d = t.ok('GET', '/runs/90')['description']; n = d.replace('No test is on hold.', '6 tests of this run are on hold until the test site has what they need (C10006217, C10006255, C10006269, C10006303, C10006326, C10008098); each says what releases it.').replace('7 tests of the suite are not in this run', '6 tests of the suite are not in this run').replace('and 3 need a very large amount of data (C10006222, C10006320, C10006378)', 'C10006320 needs a timing no person can take by eye and C10006378 needs a very large amount of data')
if n != d: print('note', t.call('PATCH', '/runs/90', {'description': n})[0]); r = t.ok('GET', '/runs/90'); print(r['description'] == n, r['include_all'], r['assigned_to'])
SEC = set(range(10000216, 10000230)) | {10000232}; ids = sorted(c['id'] for c in t.get_all('/projects/1/cases') if c['section_id'] in SEC)
with P(4) as p: C = list(p.map(t.case, ids))
T = lambda s: html.unescape(re.sub('<[^>]+>', ' ', s or '')); K = collections.defaultdict(list)
for c in C:
    m = re.findall(r'AUTOMATION: (READY|HOLD|Not available)', c['expected']); K[m[0] if len(m) == 1 else 'BAD'].append(c['id'])
    for f in ('preconditions', 'steps', 'expected'):
        x = c[f] or ''
        for tag in ('ol', 'ul', 'li', 'p'):
            if len(re.findall(f'<{tag}[ >]', x)) != x.count(f'</{tag}>'): print('MARKUP', c['id'], f, tag)
        if re.search(r'Clock In in the top bar, then in Reports|quantity -1|organization-wide labor rate', T(c['preconditions'])) and f == 'steps': print('OLD WORDS', c['id'], c['title'])
    if len(re.findall('Last checked against build', c['expected'])) != 1: print('NO CHECK LINE', c['id'], re.findall('AUTOMATION: (.{0,70})', T(c['expected'])))
    if len(re.findall('<li>', c['steps'])) != len(re.findall('Step [0-9]+:', c['expected'])): print('STEP COUNT', c['id'])
print({k: len(v) for k, v in K.items()}, 'hold', K['HOLD'], 'not', K['Not available'], 'bad', K['BAD'], 'total', len(C)); open('/tmp/claude-0/s/251706331645/scratchpad/techprod/ids.txt', 'w').write(' '.join(map(str, ids)))

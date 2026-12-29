#!/usr/bin/env python3
"""Ship To, 29 Dec 2026. QA lead: "Yes" to (a) the wording fixes in 22 named tests and (b) the last-checked line on 159 tests.
Without --apply it only shows. Every write is one update per test, read back, and nothing but the named line(s) and the ending may differ."""
import sys, os, json, html, re, difflib
sys.path.insert(0, 'build/bill-to-bv/tms'); OUT = sys.argv[1]; APPLY = '--apply' in sys.argv
S = json.load(open('build/ship-to-bv/seen-on-staging-2026-12-29.json')); W = json.load(open('build/ship-to-bv/walked-not-written.json'))
FIVE = [10005536, 10005673, 10007806, 10007807, 10007829]
ids = lambda x: [int(i) for i in x]
TODAY = sorted(set(ids(S['new']) + ids(S['reworded_seen']) + FIVE)); D28 = sorted(set(ids(W)) - set(TODAY)); both = set(ids(W)) & set(TODAY)
TAX = [10007805, 10007806, 10007807, 10007820, 10007821, 10007829]; ADR = [10005536, 10005673, 10005722, 10007814]; V43 = list(range(10008370, 10008380)); CAT = [10008371, 10008376, 10008377]
WORD = TAX + ADR + V43 + [10005593, 10005637]
os.environ['SHIPTO_WRONG'] = ';'.join('%d: wording cannot be followed on the screen, QA lead yes 29 Dec 2026' % i for i in WORD)
os.environ['SHIP_TO_1229'] = ','.join(map(str, sorted(set(TODAY) | set(D28))))
from tms_client import TMS, no_ending
def one(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a)); return s.replace(a, b)
def words(i, c):
    p, s = c['preconditions'], c['steps']
    if i in ADR: s = one(s, 'in the Confirmation window.', 'in the Delete Address window.')
    if i == 10005593:
        m = re.search(r'<li>(?:<p>)?Look at the Customer card at the left of the page[^<]*', s); assert m, 'step 2'; pre = re.match(r'<li>(?:<p>)?', m.group(0)).group(0)
        s = one(s, m.group(0), pre + "Tap the pencil at the top right of the box with the work order's number, then look at the Customer card.")
    if i == 10005637:
        m = re.search(r'MARSHALLINGYARD.{1,40}?# at 702', p); assert m, 'quote'; p = one(p, m.group(0), m.group(0).replace('# at 702', '#%s at 702' % ('&#34;' if '&#34;' in p else '&quot;' if '&quot;' in p else '"')))
    if i in TAX:
        s, n = re.subn(r'([Oo]pen Settings (?:→|&rarr;) Taxes)( \([^)]*\))?\.', lambda m: m.group(1) + (m.group(2) or '') + ' and reload the page.', s); assert n in (1, 2), n
    if i in V43:
        q = lambda t: t if t in p else html.escape(t, quote=True).replace('&quot;', '&#34;')
        p = one(p, q('mark the line Complete; then click "Close Work Order".'), q('click "Approve" on the line, then "Complete" (fill in the tech story and the mileage if it asks); on the Finance tab click "Mark Reviewed", then "Close Work Order".'))
        if i in CAT: p = one(p, q('(it applies to the whole organization; turn it off again after the test if it was off).'), q('(it applies to the whole organization; turn it off again after the test if it was off), and pick a category in "Default Internal Category" there.'))
    return p, s
END = {i: ('v26.52.4-487fd3d (staging)', '12/29/2026') for i in TODAY}
SITE = {i: W[str(i)] for i in D28}
for i in D28: END[i] = (SITE[i]['build'] + ' (QA site sv13755)', SITE[i]['date'])
t = TMS(); keep = {}; bad = 0; plain = lambda x: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(x or '')))
ALL = sorted(set(END) | set(WORD)); print('tests', len(ALL), 'last line', len(END), 'today', len(TODAY), '28 Dec', len(D28), 'in both lists', len(both), 'wording', len(WORD), 'wording without last line', sorted(set(WORD) - set(END)))
only = []; PART = next((x[7:] for x in sys.argv if x.startswith('--part=')), None)
if PART: a, b = map(int, PART.split('/')); only = ALL[a::b]
for i in ([] if '--version' in sys.argv else ALL):
    if only and i not in only: continue
    c = t.case(i); assert c['created_by'] == 4 and c['automation_status'] != 3, i
    if c['updated_at'] >= '2026-12-29T06:00': print(i, 'already changed today', c['version_no'], c['updated_at']); continue
    if i in D28 and c['version_no'] != SITE[i]['version']: print(i, 'CHANGED SINCE I LOOKED', c['version_no'], SITE[i]['version']); bad += 1; continue
    f = {}
    if i in WORD:
        p, s = words(i, c)
        if p != c['preconditions']: f['preconditions'] = p
        if s != c['steps']: f['steps'] = s
        assert f, i
    old = re.search(r'<p>(AUTOMATION:[^<]*)</p>\s*$', c['expected']).group(1); mark = '<p>%s</p>' % ('AUTOMATION: READY' if i in D28 or i in map(int, S['new']) else old)  # a mark that already says something else stays
    if i in END: f['expected'] = no_ending(c['expected']) + '<p></p><p>Last checked against build %s on %s.</p>%s' % (END[i] + (mark,))
    keep[i] = {'old': c, 'new': f}
    if not APPLY:
        if i in WORD:
            for k in ('preconditions', 'steps'):
                if k in f:
                    for d in difflib.ndiff(re.split(r'(?<=</li>)', c[k]), re.split(r'(?<=</li>)', f[k])):
                        if d[0] == '+': print(i, k[:4], plain(d)[2:][-420:])
        m = re.search(r'AUTOMATION:[^<]*', html.unescape(c['expected'])).group(0)
        if m != 'AUTOMATION: READY' and i not in D28 and i not in S['new'] and str(i) not in map(str, S['new']): print(i, 'MARK NOW', m)
        continue
    json.dump(keep, open(OUT, 'w')); t.update_case(i, f); z = t.case(i)
    ok = all(html.unescape(z[k] or '') == html.unescape(f.get(k, c[k]) or '') for k in ('title', 'preconditions', 'steps', 'expected', 'refs')) and z['section_id'] == c['section_id']
    bad += not ok
    if not ok: print(i, 'READ BACK DIFFERS', z['version_no'])
print('done', len(keep), 'problems', bad)
if '--version' in sys.argv: print('run 70 shows the new text:', t.call('POST', '/runs/70/items/update-version', {'case_ids': ALL})[0])

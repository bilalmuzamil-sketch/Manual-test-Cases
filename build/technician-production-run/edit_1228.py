#!/usr/bin/env python3
"""edit_1228.py — 28 Dec 2026, QA lead "1. Yes" (W86): the words of proposed/words-new-tests-1228.json in eight tests of run 90, and the Logout line in 10006205 and 10008407 (table shown in chat 28 Dec 17:30 UTC).
  python3 edit_1228.py            dry: prints every line that will change and checks that the result reads like proposed/cases-new-tests-1228.json
  python3 edit_1228.py --apply    writes (only with his recorded yes, Rule 176), puts run 90 on the new version, reads back; before-texts in edits-1228/"""
import difflib, html, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H + '/../testing-tools']; import case_edit_guard; from fetch_run90 import f as plain
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; GO = '--apply' in sys.argv; O = H + '/edits-1228'; os.makedirs(O, exist_ok=True); FL = ('preconditions', 'steps', 'expected')
EIGHT = '10008394 10008395 10008397 10008398 10008399 10008400 10008401 10008406'.split(); W = json.load(open(H + '/proposed/words-new-tests-1228.json')); N = {x['id']: x for x in json.load(open(H + '/proposed/cases-new-tests-1228.json'))}
INV = 'Open the email that says you have been invited to join that organization,'; LOG = 'Log out of ShopView first (click your initials at the top right, then Logout); while you are signed in as Admin the invitation only opens the Work Orders page. Then open the email that says you have been invited to join that organization,'
R = {i: [w for w in W if w['id'] == i] for i in EIGHT}
R['10006205'] = [dict(section='preconditions', old=INV, new=LOG)]; R['10008407'] = [dict(section='preconditions', old=INV, new=LOG), dict(section='step 1', old='Click your name at the top right.', new='Click your initials at the top right.')]
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True).stdout; return json.loads(r) if r.strip() else {}
def case(i): d = c('GET', f'/cases/{i}'); return d.get('data', d)
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
def once(t, a, b, i): a = esc(a); assert t.count(a) == 1, (i, 'found', t.count(a), a[:90]); return t.replace(a, esc(b))
def new(i, d):
    pre, st, ex = (d[k] for k in FL); m = re.fullmatch(r'<ol>(.*)</ol>', st.strip(), re.S); S = re.findall(r'<li>(.*?)</li>', m.group(1), re.S); assert ''.join(f'<li>{x}</li>' for x in S) == m.group(1), i
    p = re.split(r'<p><strong>Step (\d+):</strong></p>', ex); assert p[0] == '' and [int(x) for x in p[1::2]] == list(range(1, len(S) + 1)), i
    X = [list(re.fullmatch(r'(<ul>.*?</ul>)(.*)', b, re.S).groups()) for b in p[2::2]]; assert all(t == '' for _, t in X[:-1]), i; cut_s, cut_x = set(), set()
    for w in R[i]:
        a, b = w['old'], w['new']; g = re.match(r'(step|expected) (\d+)', w['section'])
        if not g: pre = once(pre, a, b, i); continue
        n = int(g.group(2)) - 1
        if g.group(1) == 'step': assert S[n] == esc(a), (i, S[n]); S[n] = esc(b); cut_s |= {n} if not b else set()
        elif not b: assert X[n][0] == f'<ul><li>{esc(a)}</li></ul>', (i, X[n]); cut_x.add(n)
        else: q = 1 if 'What you should see' in w['section'] else 0; X[n][q] = once(X[n][q], a, b, i)
    assert cut_s == cut_x and len(S) - 1 not in cut_s, i; keep = [n for n in range(len(S)) if n not in cut_s]
    return dict(zip(FL, (pre, '<ol>' + ''.join(f'<li>{S[n]}</li>' for n in keep) + '</ol>', ''.join(f'<p><strong>Step {k}:</strong></p>{X[n][0]}{X[n][1]}' for k, n in enumerate(keep, 1)))))
def lines(t): return [re.sub(r'^\s*[-•*]\s*', '', l).strip() for l in t.split('\n') if l.strip()]
def like(i, v):
    if i not in N: return 'no finished text to compare with (only the shown words)'
    n = N[i]; E, k = {}, '1'
    for l in lines(re.split(r'\nLast checked|\nAUTOMATION|\nSource', plain(v['expected']))[0]):
        s = re.match(r'Step (\d+):$', l)
        if s: k = s.group(1); E[k] = []
        else: E[k].append(l)
    r = {'pre': lines(plain(v['preconditions'])) == n['pre'], 'steps': lines(plain(v['steps'])) == n['steps'], 'exp': E == n['exp']}; assert all(r.values()), (i, r, E, n['exp']); return 'reads the same as the finished text'
if __name__ == '__main__':
    bad = 0
    for i in R:
        d = case(i)
        if d['created_by'] in (1, 2) or d['automation_status'] == 3: print(i, 'HELD: made by', d['created_by'], 'automation', d['automation_status']); continue
        v = new(i, d); print(f"## {i} v{d['version_no']} {d['title']}: {len(R[i])} places; {like(i, v)}")
        for k in FL:
            for l in difflib.unified_diff(plain(d[k]).split('\n'), plain(v[k]).split('\n'), lineterm='', n=0):
                if l[0] in '+-' and l[:3] not in ('+++', '---'): print('  ', k[:4], l[:420])
        if not GO: continue
        case_edit_guard.require(i, 'wording of 28 Dec'); json.dump({x: d.get(x) for x in ('id', 'title', 'section_id', *FL, 'refs', 'version_no')}, open(f'{O}/{i}-before.json', 'w'), indent=1)
        v = {k: x for k, x in v.items() if x != d[k]}; c('PATCH', f'/cases/{i}', v); u = c('POST', '/runs/90/items/update-version', {'case_ids': [int(i)]}); z = case(i)
        ok = all(html.unescape(z[k]) == html.unescape(v.get(k, d[k])) for k in ('title', *FL, 'refs') if d[k]) and z['section_id'] == d['section_id']; bad += not ok; print('  ', i, 'WRITTEN, read back equal' if ok else 'READ BACK DIFFERS', 'v', d['version_no'], '->', z['version_no'], '|', like(i, z), '|', json.dumps(u)[:120])
    sys.exit(bool(bad))

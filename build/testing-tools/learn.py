#!/usr/bin/env python3
"""learn.py (Rule 130): every learning is saved once, can always be found, and comes up BY ITSELF when it is needed.
  learn.py find <words> [--top 5]     search learnings, playbook, rules and skills (about a second)
  learn.py show <L0066>               print one learning whole
  learn.py add <new.json>             save a learning WITH its reminder: {"title","body","on","match","say","example"}
  learn.py check                      every learning can be found, every reminder fires (run at every commit)
  learn.py hook                       run by .claude/settings.json: prints the reminders that fit what is happening now
Reminders: build/LEARNINGS-TRIGGERS.json. on = prompt (his message) | do (a command or a write) | result (what came back).
A reminder shows again after 90 minutes, and after the conversation was compacted or restarted."""
import json, math, os, re, sys, time, glob, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); LOG = ROOT + '/build/LEARNINGS-LOG.md'; TRG = ROOT + '/build/LEARNINGS-TRIGGERS.json'
HEAD = re.compile(r'(?m)^#{2,3} (L[-\w]+)[^\n]*'); CAP, SAY, AGAIN = 5, 330, 5400
def entries():
    t = open(LOG).read(); t = t[t.index('## ENTRIES'):]; M = [m for m in HEAD.finditer(t) if re.match(r'L[-\d]', m.group(1))]
    return [(m.group(1), t[m.start():(M[i + 1].start() if i + 1 < len(M) else len(t))].strip()) for i, m in enumerate(M)]
def title(e):
    a = [re.sub(r'[*`#🛑🔴]+', '', x).strip() for x in e.split('\n')]; h = re.sub(r'^L[-\w]+( \(first saved[^)]*\))?[ ·—-]*(20\d\d-\d\d-\d\d)?[ ·—-]*', '', a[0])
    h = re.sub(r'#?\b(build-verify|testrail|mistake-corrected|methodology|probe|rule|qa-lead|shopview-app|playwright)\b', '', h) if a[0].count('·') > 1 else h
    return (h.strip() if len(h.strip()) > 25 else re.sub(r'^L\d+ \([^)]*\) — ', '', ' '.join(a[1:4])))[:220]
stem = lambda w: re.sub(r'(ing|ed|es|s)$', '', w) if len(w) > 4 else w
words = lambda s: [stem(w) for w in re.findall(r'[a-z0-9]+', s.lower()) if len(w) > 1]
def blocks():
    for k, e in entries(): yield 'learning', k, title(e), e, 1.6
    for f in [ROOT + '/build/APP-ACTIONS-PLAYBOOK.md'] + sorted(glob.glob(ROOT + '/build/rules/RULES-*.md') + glob.glob(ROOT + '/build/skills/*.md')):
        n, cur, st = os.path.relpath(f, ROOT), [], 1
        for i, l in enumerate(open(f), 1):
            if re.match(r'#{1,4} |\d{1,3}\. ', l) and cur: yield 'note', f'{n}:{st}', cur[0].strip()[:160], ''.join(cur), 1.0; cur, st = [], i
            cur.append(l)
        if cur: yield 'note', f'{n}:{st}', cur[0].strip()[:160], ''.join(cur), 1.0
_ix = None
def index():
    global _ix
    if _ix is None:
        B = list(blocks()); W = [words(b[3]) for b in B]; df = {}
        for w in W:
            for x in set(w): df[x] = df.get(x, 0) + 1
        C = []
        for w in W:
            c = {}
            for x in w: c[x] = c.get(x, 0) + 1
            C.append(c)
        _ix = B, C, [len(w) for w in W], df, sum(map(len, W)) / len(W), [set(words(b[2])) for b in B]
    return _ix
def find(q, only=None):
    B, C, L, df, avg, T = index(); qs = set(words(q)); R = []
    for i, b in enumerate(B):
        if only and b[0] != only: continue
        s = sum(math.log(1 + len(B) / df[x]) * (C[i][x] * 2.2 / (C[i][x] + 1.2 * (0.25 + 0.75 * L[i] / avg)) + (1.0 if x in T[i] else 0)) for x in qs if x in C[i])
        if s: R.append((s * b[4], b))
    return sorted(R, key=lambda r: -r[0])
def fits(text, on): return [r for r in json.load(open(TRG)) if on in r['on'].split(',') and re.search(r['match'], text, re.I | re.S)]
def seen_file(sid): return os.path.join(tempfile.gettempdir(), 'learn-seen-' + re.sub(r'\W', '', sid or 'x')[:40])
def text_of(d):
    e, i = d.get('hook_event_name'), d.get('tool_input') or {}
    if e == 'UserPromptSubmit': return 'prompt', d.get('prompt') or ''
    if e in ('PostToolUse', 'PostToolUseFailure'): return 'result', json.dumps(d.get('tool_response') or d.get('error') or '', ensure_ascii=False)[:60000]
    return 'do', d.get('tool_name', '') + ' ' + '\n'.join(str(v) if isinstance(v, str) else json.dumps(v, ensure_ascii=False) for k, v in i.items() if k != 'description')
def hook(d):
    e, f = d.get('hook_event_name'), seen_file(d.get('session_id'))
    if e == 'SessionStart':
        if os.path.exists(f): os.remove(f)
        bad = check(quiet=True); return (f"Learnings: {len(entries())} saved, {len(json.load(open(TRG)))} reminders that come up by themselves" + ('.' if not bad else f'. BROKEN, repair first: {bad[:3]}') +
            ' Before working something out from scratch: python3 build/testing-tools/learn.py find <words>. Learned something: learn.py add, in the same turn (Rule 130).')
    on, text = text_of(d); now = time.time(); seen = {}
    if on != 'prompt' and re.search(r'LEARNINGS-|learn\.py', json.dumps(d.get('tool_input') or {})): return ''   # work on the learnings themselves
    if os.path.exists(f):
        for l in open(f):
            w, _, s = l.rstrip('\n').partition('\t'); seen[s] = float(w or 0)
    R = [r for r in fits(text, on) if now - seen.get(r['say'][:60], 0) > AGAIN][:CAP]
    if not R: return ''
    open(f, 'a').write(''.join(f"{now:.0f}\t{r['say'][:60]}\n" for r in R))
    return 'Already learned, use it now:\n' + '\n'.join(f"- {r['say']} ({', '.join(r['ids'])})" for r in R)
def check(quiet=False):
    bad = []; E = entries(); ids = [k for k, _ in E]; T = json.load(open(TRG)); known = set(ids)
    bad += [f'number used twice: {x}' for x in {x for x in ids if ids.count(x) > 1}]
    raw = open(LOG).read(); bad += [f'entry without a heading: {m}' for m in re.findall(r'(?m)^\*\*(L\d+) \(', raw) if m not in known]
    for k, e in E:
        if k not in [r[1][1] for r in find(title(e), 'learning')[:3]]: bad.append(f'{k} is not found by its own title')
    for r in T:
        n = r['say'][:50]
        bad += [f'"{n}": no learning {x}' for x in r['ids'] if x not in known]
        if len(r['say']) > SAY: bad.append(f'"{n}": longer than {SAY} letters')
        try: hit = [x['say'] for x in fits(r['example'], r['on'].split(',')[0])]
        except re.error as x: bad.append(f'"{n}": {x}'); continue
        if r['say'] not in hit[:CAP]: bad.append(f'"{n}": its example does not bring it up ({len(hit)} others do)')
    cov = {x for r in T for x in r['ids']}; bad += [f'{k} has no reminder' for k in ids if k not in cov]
    bad += [f'{k} points at a file that is not there: {q}' for k, e in E if k >= 'L0058' and k[1].isdigit() for q in re.findall(r'`(build/[\w./-]+)`', e) if not os.path.exists(os.path.join(ROOT, q))]
    if not quiet: print(f'{len(ids)} learnings, all by their own title in the top 3' if not bad else '\n'.join('BAD ' + b for b in bad)); print(f'{len(T)} reminders tested, {len(cov)} learnings come up by themselves, {len(known - cov)} by search only')
    return bad
def add(p):
    n = json.load(open(p)); n['on'] = ','.join(n['on']) if isinstance(n.get('on'), list) else n.get('on'); miss = [x for x in ('title', 'body', 'on', 'match', 'say', 'example') if not n.get(x)]
    if miss: sys.exit('missing: ' + ', '.join(miss))
    k = 'L%04d' % (1 + max(int(re.match(r'L(\d{4})', x).group(1)) for x, _ in entries() if re.match(r'L\d{4}', x)))
    old = open(LOG).read(), open(TRG).read(); T = json.loads(old[1]) + [{'ids': [k], 'on': n['on'], 'match': n['match'], 'say': n['say'], 'example': n['example']}]
    open(LOG, 'w').write(old[0].rstrip('\n') + f"\n\n## {k} — {time.strftime('%Y-%m-%d')} — {n['title']}\n{n['body'].strip()}\n"); save(T); bad = check(quiet=True)
    if bad: open(LOG, 'w').write(old[0]); open(TRG, 'w').write(old[1]); sys.exit('not saved: ' + '; '.join(bad))
    print('saved', k, 'with its reminder; commit build/LEARNINGS-LOG.md and build/LEARNINGS-TRIGGERS.json')
def save(T): open(TRG, 'w').write('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in T) + '\n]\n')
def main():
    a = sys.argv[1:]
    if a[:1] == ['hook']:
        try:
            d = json.load(sys.stdin); s = hook(d)
            if s: print(json.dumps({'hookSpecificOutput': {'hookEventName': d['hook_event_name'], 'additionalContext': s}}))
        except Exception as e: print(json.dumps({'systemMessage': f'Learning reminders are broken ({type(e).__name__}: {e}). Repair build/testing-tools/learn.py.'}))
    elif a[:1] == ['check']: sys.exit(1 if check() else 0)
    elif a[:1] == ['add']: add(a[1])
    elif a[:1] == ['show']: [print(e) for k, e in entries() if k == a[1]]
    elif a[:1] == ['find']:
        n = int(a[a.index('--top') + 1]) if '--top' in a else 5; q = ' '.join(x for x in a[1:] if x not in ('--top', str(n)))
        for s, b in find(q)[:n]: print(f'{s:5.1f} {b[1]}  {b[2][:150]}')
    else: print(__doc__)
if __name__ == '__main__': main()

#!/usr/bin/python3
"""sv15114_side.py [before-folder after-folder] — puts the two runs of tests/182-sv15114.spec.ts side by side: every claim with what was seen on the site without the change and on the site with it, one line each, then the totals and what is still open.
Writes side.csv and one picture pair per claim that has a picture (side/<name>.png, left before, right after) next to the two folders. Exit 0 only when every check is there and right on the site with the change, and the control ("the question still shows") was seen in that same run."""
import csv, json, os, sys
B = '/tmp/claude-0/shipto/sv15114/'; b, a = (sys.argv[1:3] if len(sys.argv) > 2 else (B + 'before', B + 'after')); out = os.environ.get('SIDE_OUT') or os.path.dirname(a.rstrip('/')) + '/side'; os.makedirs(out, exist_ok=True); CHECKS = range(1, 35)
def load(d):
    r = {}; new = {}
    if os.path.exists(d + '/claims.jsonl'):
        rows = [json.loads(l) for l in open(d + '/claims.jsonl') if l.strip()]
        for x in rows: new[x['check']] = x['run']            # a check that ran again: only its newest run counts
        r = {x['id']: x for x in rows if x['check'] and x['run'] == new[x['check']]}
    return r
L, R = load(b), load(a); T = {x['check']: x['title'] for S in (L, R) for x in S.values()}; ids = sorted(set(L) | set(R), key=lambda i: (int(i.split('.')[0]), min(x[i]['at'] for x in (L, R) if i in x), i)); rows = []
say = lambda x: ('ok   ' if x['ok'] else 'WRONG') if x else 'none '
for i in ids:
    l, r = L.get(i), R.get(i); g = (r or l); rows.append([i, g['group'], g['what'], (l or {}).get('expected', ''), (l or {}).get('seen', ''), say(l).strip(), (r or {}).get('expected', ''), (r or {}).get('seen', ''), say(r).strip(), g['pic']])
    if g['check'] in T: print(f"\n== check {g['check']}: {T.pop(g['check'])}")
    print(f"{i:<18} {g['what']}\n    before {say(l)} {(l or {}).get('seen', 'not run')[:230]}\n    after  {say(r)} {(r or {}).get('seen', 'not run')[:230]}")
with open(out + '/side.csv', 'w', newline='') as f: csv.writer(f).writerows([['claim', 'group', 'what', 'before: expected', 'before: seen', 'before', 'after: expected', 'after: seen', 'after', 'picture']] + rows)
try:
    if os.environ.get('NOPICS'): raise ImportError   # only the claims
    from PIL import Image, ImageDraw, ImageFont
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34); n = 0
    for i in ids:
        g = R.get(i) or L.get(i); p = g['pic']
        if not p or not (os.path.exists(f'{b}/{p}') and os.path.exists(f'{a}/{p}')): continue
        A = [Image.open(f'{d}/{p}').convert('RGB') for d in (b, a)]; h = max(x.height for x in A); w = sum(x.width for x in A) + 40; o = Image.new('RGB', (w, h + 90), 'white'); d = ImageDraw.Draw(o); x0 = 0
        for im, t, c in zip(A, (f"BEFORE the change ({L[i]['site'] if i in L else ''})", f"AFTER the change ({R[i]['site'] if i in R else ''})"), ('#b91c1c', '#15803d')): d.text((x0 + 20, 24), t, font=F, fill=c); o.paste(im, (x0, 90)); x0 += im.width + 40
        o.save(f'{out}/{p}'); n += 1
    print(f'{n} picture pairs in {out}')
except ImportError: os.environ.get('NOPICS') or print('no picture pairs: run it with /usr/bin/python3 (Pillow)')
have = lambda S: {x['check'] for x in S.values()}; miss = lambda S: [str(c) for c in CHECKS if c not in have(S)]; bad = lambda S: [i for i in ids if i in S and not S[i]['ok']]
ctl = [i for i in R if R[i]['group'] == 'question' and i.endswith('.ask') and R[i]['ok']]; q = [i for i in R if R[i]['group'] == 'quiet']
print(f"\nBEFORE {len(L)} claims, wrong: {', '.join(bad(L)) or 'none'}; checks not run: {', '.join(miss(L)) or 'none'}\nAFTER  {len(R)} claims, wrong: {', '.join(bad(R)) or 'none'}; checks not run: {', '.join(miss(R)) or 'none'}")
print(f"CONTROL on the site with the change: the question was seen {len(ctl)} times where it must still show; \"no question\" claims: {len(q)}" + ('' if ctl or not q else '  -> NOT PROVED: the script never saw the question on this site'))
flip = [i for i in ids if i in L and i in R and L[i]['ok'] and R[i]['ok'] and L[i]['group'] in ('quiet', 'closed')]; print(f"SIDE BY SIDE: {len(flip)} claims were the old way before and are the new way now; {len([i for i in ids if i in L and i in R and L[i]['ok'] and R[i]['ok'] and i not in flip])} are the same on both sites")
sys.exit(0 if R and not bad(R) and not miss(R) and ctl else 1)

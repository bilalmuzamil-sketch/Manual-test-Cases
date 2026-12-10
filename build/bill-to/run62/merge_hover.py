"""merge_hover.py — 10 Dec 2026, Bill To section 16: append the pictures p87_hover.mjs took in ev/<item>-hover/ to the test's own numbering (ev/<item>/marks.json),
renaming them Screenshot-<next>-hover.png. Usage: python3 merge_hover.py 296808 296814"""
import json, os, shutil, sys
for it in sys.argv[1:]:
    M = json.load(open(f'ev/{it}/marks.json')); H = json.load(open(f'ev/{it}-hover/marks.json')); n = max(m['n'] for m in M)
    for h in H:
        n += 1; dst = f'{os.path.abspath("ev/" + it)}/Screenshot-{n}-{h["tag"]}.png'; shutil.copy(h['file'], dst); h.update(n=n, file=dst); M.append(h)
    json.dump(M, open(f'ev/{it}/marks.json', 'w'), indent=1); print(it, 'now', n, 'pictures')

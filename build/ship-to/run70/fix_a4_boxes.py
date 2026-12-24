"""fix_a4_boxes.py — 24 Dec 2026 (L0955): marks on printed A4 documents stood 90 pixels too high (page height 792 used instead of 841.89 points). Moves them down in each run's result.json (time stamp kept, done once per
file) and prints the tests per build, so post_run70.py can post them again with the right pictures. Usage: python3 fix_a4_boxes.py <ids to leave out> → lines "<build> <section> <id,id>" """
import collections, glob, json, os, re, struct, sys
skip = set(sys.argv[1:]); H = os.path.dirname(os.path.abspath(__file__)); best = {}
for f in glob.glob('/tmp/claude-0/out/*/*/result.json'):
    j = json.load(open(f))
    if not j.get('stopped') and (j['id'] not in best or os.path.getmtime(f) > os.path.getmtime(best[j['id']])): best[j['id']] = f
sec = {c['id']: os.path.basename(p)[:2] for p in glob.glob(f'{H}/../e2e/cases/*.json') for c in json.load(open(p))}; out = collections.defaultdict(list)
for i, f in best.items():
    if i in skip or os.path.getmtime(f) > 1798117500: continue   # runs after 13:05 UTC already use the right height
    d = os.path.dirname(f); j = json.load(open(f)); n = 0
    for l in j['lines']:
        p = f"{d}/step-{l['step']}.png"
        if l.get('box') and os.path.exists(p):
            w, h = struct.unpack('>II', open(p, 'rb').read(24)[16:24])
            if 1070 < w < 1080 and 1515 < h < 1525:
                if not j.get('a4'): l['box'][1] += 90
                n += 1
    if n:
        if not j.get('a4'): st = os.stat(f); j['a4'] = 1; json.dump(j, open(f, 'w'), indent=1); os.utime(f, (st.st_atime, st.st_mtime))
        t = open(f'{H}/results/{i}.txt').read(); out[(re.search(r'build (v[0-9.]+-[0-9a-f]+)', t)[1], sec[i])].append(i)
for (b, s), v in sorted(out.items()): print(b, s, ','.join(v))

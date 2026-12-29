"""progress.py — how the Staging lanes stand: the newest result of every test (folders /tmp/claude-0/out/st-g*), ok / miss, and for each miss where it stopped. Usage: python3 progress.py [--misses]"""
import glob, json, os, re, sys, collections
best = {}
for f in glob.glob('/tmp/claude-0/out/st-g*/*/result.json'):
    j = json.load(open(f)); m = os.path.getmtime(f)
    if j['id'] not in best or m > best[j['id']][0]: best[j['id']] = (m, j, f)
c = collections.Counter()
for i, (m, j, f) in sorted(best.items()):
    bad = [l for l in j['lines'] if l['st'] != 'ok']; n = sum(1 for l in j['lines']); ok = not j.get('stopped') and not bad; c['ok' if ok else 'miss'] += 1
    if not ok and '--misses' in sys.argv: print(i, f.split('/')[4], '|', re.sub(r'\x1b\[[0-9;]*m', '', str(j.get('stopped') or '')).replace('\n', ' ')[:200], '||', [(l['step'], l['st'], l['exp'][:80], re.sub(r'\x1b\[[0-9;]*m', '', str(l.get('err') or '')).replace('\n', ' ')[:160]) for l in bad][:3])
print(dict(c), 'tests seen', len(best))

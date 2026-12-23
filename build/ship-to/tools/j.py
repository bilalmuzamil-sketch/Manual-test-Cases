# j.py — record hand-judged lines of a design test. Usage: j.py <case> <<< '1.4=what was seen' (one per line)
import sys,json,os
f='/home/user/Manual-test-Cases/build/ship-to/run70/judged.json'; d=json.load(open(f)) if os.path.exists(f) else {}
for l in sys.stdin.read().strip().split('\n'):
    if l.startswith('#'): c=l[1:].strip(); continue
    k,v=l.split('=',1); d.setdefault(c,{})[k.strip()]=v.strip()
json.dump(d,open(f,'w'),indent=1,ensure_ascii=False); print({k:len(v) for k,v in d.items()})

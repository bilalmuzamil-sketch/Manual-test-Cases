#!/usr/bin/env python3
"""versions_all.py — every version (number, time, author) of every test in run 70, to find the text a test had at a given moment (QA lead 25 Dec 2026: revert all to the state when the last test passed). Writes /tmp/claude-0/shipto/versions.json"""
import json, subprocess, concurrent.futures as cf
import time
def g(u):
    for k in range(8):   # the library limits the number of requests: wait and ask again
        try:
            r = json.loads(subprocess.run(['/tmp/claude-0/shipto/tms.sh', u], capture_output=True, text=True).stdout)
            if 'data' in r: return r
        except Exception: pass
        time.sleep(3 + 2 * k)
    return {}
I = json.load(open(__file__.rsplit('/', 1)[0] + '/items.json' if '/' in __file__ else 'items.json')); ids = [str(x['case_id']) for x in I]
with cf.ThreadPoolExecutor(5) as ex: V = dict(zip(ids, ex.map(lambda i: g(f'/cases/{i}/versions').get('data'), ids)))
json.dump(V, open('/tmp/claude-0/shipto/versions.json', 'w')); print(len(V), 'cases', sum(v is None for v in V.values()), 'unread')

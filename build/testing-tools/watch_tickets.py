#!/usr/bin/env python3
"""watch_tickets.py — waits quietly until a named Jira ticket changes its status, a Slack thread gets a new message from somebody else, or a test site gets a new version; then prints what changed and ends (exit 0). Nothing is written anywhere. For "update me when <developer> moves the tickets" (QA lead 30 Dec 2026): start it in the background, it wakes the session by ending.
Usage: watch_tickets.py --tickets SV-1,SV-2 [--thread <channel>:<ts> --me <his Slack id>] [--site https://…] [--ignore "In Progress,Code Review" = statuses that wake nobody] [--every 600] [--hours 1.7: more is stopped by the 2-hour limit]"""
import argparse, json, re, subprocess, sys, time
a = argparse.ArgumentParser(); [a.add_argument('--' + n, default=d) for n, d in (('tickets', ''), ('thread', ''), ('me', ''), ('site', ''), ('ignore', ''), ('every', '600'), ('hours', '1.7'))]; a = a.parse_args(); H = __file__.rsplit('/', 1)[0]
def sh(*c): return subprocess.run(c, capture_output=True, text=True, timeout=90).stdout
def look():
    o = {}
    if a.tickets:
        try:
            for i in json.loads(sh('curl', '-s', '-m', '40', '-G', '--data-urlencode', f'jql=key in ({a.tickets})', '--data', 'fields=status&maxResults=50', 'https://shopview.atlassian.net/rest/api/3/search/jql')).get('issues', []): o[i['key']] = i['fields']['status']['name']
        except ValueError: pass
    if a.thread:
        L = [l for l in sh('python3', H + '/slack_as_him.py', 'thread', *a.thread.split(':')).split('\n') if re.match(r'\d+ \w+ \d\d:\d\d UTC \d+\.\d+ ', l) and (not a.me or f' {a.me} ' not in l)]
        if L: o['thread'] = L[-1][:400]
    if a.site:
        m = re.search(r'v\d+\.\d+\.\d+-[0-9a-f]+', sh('curl', '-s', '-m', '30', a.site))
        if m: o['site'] = m[0]
        d = re.search(r'(?im)^last-modified: *(.+?)\r?$', sh('curl', '-sI', '-m', '30', a.site))   # 30 Dec 2026: sv13755 got a new version while its version label stayed the same
        if m and d: o['site'] += ' put there ' + d[1]
    return o
first = look()
if a.site and 'site' not in first: sys.exit(f'NOT WATCHING: no version could be read from {a.site} (wrong address, or the site is asleep). Staging is https://app.staging.shopview.com')   # 31 Dec 2026: a wrong Staging address was "watched" for hours without a word
print('START', json.dumps(first)[:900], flush=True); end = time.time() + float(a.hours) * 3600
while time.time() < end:
    time.sleep(int(a.every)); now = look(); d = {k: (first.get(k), v) for k, v in now.items() if first.get(k) != v and k in first and v not in a.ignore.split(',')}
    if d: print('CHANGED', json.dumps(d, ensure_ascii=False, indent=1)); sys.exit(0)
print('NOTHING CHANGED, start it again')

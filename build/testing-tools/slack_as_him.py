#!/usr/bin/env python3
"""slack_as_him.py — Slack through the QA lead's own key (Rule 179, 26 Dec 2026: "Never use slack connector rather my slack key from the envuronment"). The key is the environment's network secret for slack.com: the proxy adds it, it is never seen, printed or saved here.
  slack_as_him.py check                                   does the key work, whose is it (exit 1 = not available: only then the connector may be used, and say so)
  slack_as_him.py send <channel or user id> --file msg.txt [--thread <ts>] [--dry]     send exactly this text (*bold*, <https://link|words>) as him; prints the link
  slack_as_him.py edit <channel id> <ts> --file msg.txt [--dry]     change one message of his: prints the old text, writes the new one, reads it back (Rule 157.11: a part nobody needs to do any more is taken out)
  slack_as_him.py delete <channel id> <ts> --begins "<its first words>"     delete one message of his, only on his order for that message; refuses when the text begins differently; checks that it is gone
  slack_as_him.py read <channel id> [--limit 10] | thread <channel id> <ts> | search "<words>" [--limit 10]
Sending still needs his order for that message (Rules 62, 178). User ids: `users <name>`."""
import json, subprocess, sys, datetime
def api(m, **p):
    a = ['curl', '-s', '-m', '30', '-X', 'POST', f'https://slack.com/api/{m}']; [a.extend(['--data-urlencode', f'{k}={v}']) for k, v in p.items() if v is not None]
    r = subprocess.run(a, capture_output=True, text=True).stdout
    try: return json.loads(r)
    except Exception: return {'ok': False, 'error': 'no answer from Slack: ' + r[:120]}
def need(d):
    if not d.get('ok'): sys.exit(f"SLACK KEY: {d.get('error')} (invalid_auth / not_authed / no answer = key not available; then, and only then, the connector)")
    return d
def show(ms): [print(datetime.datetime.fromtimestamp(float(m['ts']), datetime.timezone.utc).strftime('%d %b %H:%M UTC'), m['ts'], m.get('user') or m.get('username'), '|', (m.get('text') or '').replace('\n', ' / ')[:600]) for m in ms]
def main(a):
    g = lambda n, d=None: a[a.index(n) + 1] if n in a else d
    if not a: print(__doc__); return 2
    if a[0] == 'check': d = need(api('auth.test')); print('key works:', d['user'], d['team']); return 0
    if a[0] == 'send':
        t = open(g('--file')).read().strip(); assert t and 'sent using claude' not in t.lower(), 'empty text, or it names Claude'
        c = a[1]
        if '--dry' in a: print(f'--- to {c}, thread {g("--thread")}\n{t}'); return 0
        d = need(api('chat.postMessage', channel=c, text=t, thread_ts=g('--thread'), unfurl_links='false')); print('sent', need(api('chat.getPermalink', channel=d['channel'], message_ts=d['ts']))['permalink']); return 0
    if a[0] == 'edit':
        t = open(g('--file')).read().strip(); assert t and 'sent using' not in t.lower(), 'empty text, or it names the connector'
        one = lambda: next((m for m in need(api('conversations.history', channel=a[1], latest=a[2], oldest=a[2], inclusive='true', limit='1'))['messages'] if m['ts'] == a[2]), None)
        m = one(); assert m and m.get('user') == need(api('auth.test'))['user_id'], 'not found, or not his own message'; print('--- old\n' + m['text'])
        if '--dry' in a: print('--- new (not written)\n' + t); return 0
        need(api('chat.update', channel=a[1], ts=a[2], text=t, blocks='[]')); m = one(); print('--- now\n' + m['text'], '\nedited:', 'edited' in m); return 0
    if a[0] == 'delete':
        one = lambda: next((m for m in need(api('conversations.history', channel=a[1], latest=a[2], oldest=a[2], inclusive='true', limit='1'))['messages'] if m['ts'] == a[2]), None)
        m = one(); assert m and m.get('user') == need(api('auth.test'))['user_id'] and g('--begins') and m['text'].startswith(g('--begins')), 'not found, not his own message, or other words'
        print('--- deleting\n' + m['text']); need(api('chat.delete', channel=a[1], ts=a[2])); print('gone:', one() is None); return 0
    if a[0] == 'read': show(reversed(need(api('conversations.history', channel=a[1], limit=g('--limit', '10')))['messages'])); return 0
    if a[0] == 'thread': show(need(api('conversations.replies', channel=a[1], ts=a[2], limit='100'))['messages']); return 0
    if a[0] == 'search': show(need(api('search.messages', query=a[1], count=g('--limit', '10'), sort='timestamp'))['messages']['matches']); return 0
    if a[0] == 'users': [print(u['id'], u.get('real_name'), u['name']) for u in need(api('users.list', limit='500'))['members'] if a[1].lower() in (u.get('real_name', '') + u['name']).lower()]; return 0
    print(__doc__); return 2
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))

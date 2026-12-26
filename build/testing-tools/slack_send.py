#!/usr/bin/env python3
"""Send one Slack message as the QA lead with his own key (no connector), only when he asked for that message.
  python3 build/testing-tools/slack_send.py <channel id> <text file>          checks only, sends nothing
  python3 build/testing-tools/slack_send.py <channel id> <text file> --send   sends once, reads it back
The key is never here: the environment's network secret for slack.com adds it to the request. A text that asks something must be
sealed by question_gate.py first (Rule 127). The same text is never sent twice to the same channel (build/slack-sent.jsonl)."""
import json, os, sys, datetime, urllib.request, urllib.parse
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(R, 'build/testing-tools')); import question_gate as g
ch, f = sys.argv[1], os.path.abspath(sys.argv[2]); os.chdir(R); text = open(f).read().strip(); LOG = 'build/slack-sent.jsonl'
def call(m, **p):
    q = urllib.request.Request('https://slack.com/api/' + m, data=urllib.parse.urlencode(p).encode(), method='POST'); return json.load(urllib.request.urlopen(q, timeout=30))
if g.asks(text) or not g.cleared(open(f).read())[0]:
    ok, why = g.cleared(open(f).read()); print('gate:', ok, why)
    if not ok: sys.exit('REFUSED: ' + why)
if os.path.isfile(LOG) and any(json.loads(l)['text'] == g.digest(text) and json.loads(l)['channel'] == ch for l in open(LOG) if l.strip()): sys.exit('REFUSED: this text was already sent there')
me = call('auth.test'); print('signed in:', me.get('ok'), me.get('user_id'))
if '--send' not in sys.argv: sys.exit('checked only, nothing sent')
r = call('chat.postMessage', channel=ch, text=text, unfurl_links='false'); print('sent:', r.get('ok'), r.get('error'), r.get('ts'))
if not r.get('ok'): sys.exit(1)
open(LOG, 'a').write(json.dumps({'at': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'), 'channel': ch, 'ts': r['ts'], 'file': os.path.relpath(f, R), 'text': g.digest(text)}) + '\n')
b = call('conversations.history', channel=ch, latest=r['ts'], inclusive='true', limit=1)['messages'][0]; print('read back:', b.get('user'), 'bot' if b.get('bot_id') else '', '\n' + b['text'])

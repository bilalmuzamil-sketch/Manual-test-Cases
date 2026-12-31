"""qa_half_fixed_ticket.py — a story or ticket of which a part still fails, the SECOND comment and the move (Rule 170): "→ QA Status: Failed", the sentence that points to the previous comment, the developer tagged, every failed check with its annotated picture, then status Rejected from Testing, read back (a STORY has no such status in Jira: it stays in TESTING QA; only Story Defects and Bugs have it, 31 Dec 2026). Run qa_pass_ticket.py with "keep_status" first: that is the Passed comment before it.
Usage: python3 qa_half_fixed_ticket.py <spec.json> [--dry | --move-only = the comment is there already]    spec: {"key","site","build","date","first":number of the first failed check,"checks":[{"text":"… (Picture 1)","ticket":"SV-…"}],"pictures":["a.png"],"next":"what happens next"}
The tagged person is the live assignee of the ticket. Refuses when the live status is not Ready for QA / Testing QA, or the newest comment is not the Passed one. 31 Dec 2026."""
import html, json, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import jira_comment_as_him as J
s = json.load(open(sys.argv[1])); K = s['key']; H = os.path.dirname(os.path.abspath(__file__)); DRY = '--dry' in sys.argv; MOVE = '--move-only' in sys.argv; B = 'https://shopview.atlassian.net/browse/'
txt = lambda t, *m: {'type': 'text', 'text': t, **({'marks': list(m)} if m else {})}; para = lambda *c: {'type': 'paragraph', 'content': list(c)}; bold = {'type': 'strong'}; red = {'type': 'textColor', 'attrs': {'color': '#bf2600'}}; link = lambda u: txt(u, {'type': 'link', 'attrs': {'href': u}})
flat = lambda n: n.get('text', '') + ''.join(flat(x) for x in n.get('content', []))
def live(): c, j = J.call('GET', f'/issue/{K}?fields=status,assignee,summary'); return j['fields'] if c == 200 else sys.exit(f'{K}: read answered {c}')
f = live(); st = f['status']['name']; who = f['assignee'] or sys.exit(f'{K}: nobody is assigned'); print(K, '|', st, '|', f['summary'], '|', who['displayName'])
c, j = J.call('GET', f'/issue/{K}/comment?maxResults=100'); last = flat(j['comments'][-1]['body'])[:60] if j['comments'] else ''
if MOVE and ('QA Status: Failed' not in last or st.lower() not in ('ready for qa', 'testing qa')): sys.exit(f'not moved: status {st}, newest comment {last!r}')
if not DRY and not MOVE and 'QA Status: Passed' not in last: sys.exit(f'the newest comment is not the Passed one: {last!r}')
named = {int(x) for c in s['checks'] for x in re.findall(r'\(Picture (\d+)\)', c['text'])}
if named != set(range(1, len(s['pictures']) + 1)): sys.exit('checks and pictures do not match')
a = s['first']; n = a + len(s['checks']) - 1; W = f' (check {a})' if n == a else f' (checks {a} to {n})'; OPEN = 'Everything that has been fixed is confirmed in the previous comment. What still needs a fix is listed below.'
h = f'<p><strong>→ QA Status: Failed</strong>{W}</p><p>{OPEN}</p><p><span data-type="mention">@{who["displayName"].split()[0]}</span></p><p>Retested on <a href="{s["site"]}">{s["site"]}</a>, build {s["build"]}, {s["date"]}.</p><ol start="{a}">' + ''.join(f'<li><p>{html.escape(c["text"])} (FAILED) {B}{c["ticket"]}</p></li>' for c in s['checks']) + f'</ol><p>{html.escape(s["next"])}</p>'
p = tempfile.mktemp('.html'); open(p, 'w').write(h); g = subprocess.run([sys.executable, f'{H}/qa_comment_gate.py', p, '--ticket-status', st, '--inline-files', str(len(s['pictures'])), '--half-fixed'], capture_output=True, text=True); print(g.stdout.strip()[-600:], g.stderr.strip()[-300:])
if g.returncode: sys.exit('comment gate refused')
if DRY: print(re.sub(r'<[^>]+>', ' ', h)); sys.exit()
ids = [J.attach(K, q) for q in s['pictures']] if not MOVE else [0] * len(s['pictures'])
body = {'type': 'doc', 'version': 1, 'content': [para(txt('→ QA Status: Failed', bold), txt(W)), para(txt(OPEN)), para({'type': 'mention', 'attrs': {'id': who['accountId'], 'text': '@' + who['displayName']}}, txt(' please see below.')), para(txt('Retested on '), link(s['site']), txt(f', build {s["build"]}, {s["date"]}.')),
    {'type': 'orderedList', 'attrs': {'order': a}, 'content': [{'type': 'listItem', 'content': [para(txt(c['text'] + ' '), txt('(FAILED)', bold, red), txt(' Ticket: '), link(B + c['ticket']))]} for c in s['checks']]}, para(txt(s['next']))] + [J.figure(i, q) for i, q in zip(ids, s['pictures'])]}
MOVE or print('comment', J.post(K, body))
if J.check(K): sys.exit('a picture does not open: NOT moved, look at the comment')
def move(to):
    _, t = J.call('GET', f'/issue/{K}/transitions'); m = [x['id'] for x in t['transitions'] if x['to']['name'].lower() == to.lower()]
    if not m: return print('no way to', to, 'from here:', [x['to']['name'] for x in t['transitions']]) or False
    c, r = J.call('POST', f'/issue/{K}/transitions', {'transition': {'id': m[0]}}); print('->', to, c, '' if c == 204 else str(r)[:300]); return c == 204
if not move('Rejected from Testing') and live()['status']['name'].lower() == 'ready for qa': move('TESTING QA') and move('Rejected from Testing')
print('now:', live()['status']['name'])

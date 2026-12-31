"""qa_pass_ticket.py — a ticket passes QA, in one go (Rules 154, 155, 170): live status must be Ready for QA or Testing QA → Passed comment with
pictures through the QA lead's own Jira key → every picture opens → TESTING QA → QA Complete → label QAcomplete → QA Assignee filled if empty → read back.
Usage: python3 qa_pass_ticket.py <spec.json> [--dry]    spec: {"key","site","build","date","intro","checks":["… (Picture 1)", …],"pictures":["a.png", …],"keep_status":"why the status is left alone" (optional)}
--dry prints the comment text and runs the comment gate, writes nothing. Refuses a check without "(Picture N)" and a picture no check names. 25 Dec 2026."""
import html, json, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import jira_comment_as_him as J
s = json.load(open(sys.argv[1])); K = s['key']; H = os.path.dirname(os.path.abspath(__file__)); n = len(s['checks'])
txt = lambda t, *m: {'type': 'text', 'text': t, **({'marks': list(m)} if m else {})}; para = lambda *c: {'type': 'paragraph', 'content': list(c)}
def live():
    c, j = J.call('GET', f'/issue/{K}?fields=status,labels,customfield_10385,summary'); return j['fields'] if c == 200 else sys.exit(f'{K}: read answered {c}')
f = live(); st = f['status']['name']; print(K, '|', st, '|', f['summary'])
named = {int(x) for c in s['checks'] for g in re.findall(r'\(Pictures? ([\d, and]+)\)', c) for x in re.findall(r'\d+', g)}
if any(not re.search(r'\(Pictures? \d', c) for c in s['checks']) or named != set(range(1, len(s['pictures']) + 1)): sys.exit(f'checks and pictures do not match: named {sorted(named)}, pictures {len(s["pictures"])}')
h = f'<p><strong>→ QA Status: Passed</strong> (checks 1 to {n})</p><p>Retested on <a href="{s["site"]}">{s["site"]}</a>, build {s["build"]}, {s["date"]}.</p><p>{html.escape(s["intro"])}</p><ol>' + ''.join(f'<li><p>{html.escape(c)} <strong><span style="color: #36b37e">(PASSED)</span></strong></p></li>' for c in s['checks']) + '</ol>'
p = tempfile.mktemp('.html'); open(p, 'w').write(h); g = subprocess.run([sys.executable, f'{H}/qa_comment_gate.py', p, '--ticket-status', st, '--inline-files', str(len(s['pictures']))], capture_output=True, text=True); print(g.stdout.strip()[-600:], g.stderr.strip()[-300:])
if g.returncode: sys.exit('comment gate refused')
if '--dry' in sys.argv: print(re.sub(r'<[^>]+>', ' ', h)); sys.exit()
ids = [J.attach(K, q) for q in s['pictures']]; green = {'type': 'textColor', 'attrs': {'color': '#36b37e'}}; bold = {'type': 'strong'}
body = {'type': 'doc', 'version': 1, 'content': [para(txt('→ QA Status: Passed', bold), txt(f' (checks 1 to {n})')), para(txt('Retested on '), txt(s['site'], {'type': 'link', 'attrs': {'href': s['site']}}), txt(f', build {s["build"]}, {s["date"]}.')), para(txt(s['intro'])),
    {'type': 'orderedList', 'attrs': {'order': 1}, 'content': [{'type': 'listItem', 'content': [para(txt(c + ' '), txt('(PASSED)', bold, green))]} for c in s['checks']]}] + [J.figure(i, q) for i, q in zip(ids, s['pictures'])]}
cid = J.post(K, body); print('comment', cid)
if J.check(K): sys.exit('a picture does not open: NOT moved, look at the comment')
if s.get('keep_status'): print('status left as it is:', st, '-', s['keep_status']); sys.exit()   # somebody else is testing it (31 Dec 2026, SV-13755)
def move(to):
    _, t = J.call('GET', f'/issue/{K}/transitions'); m = [x['id'] for x in t['transitions'] if x['to']['name'].lower() == to.lower()]
    if not m: sys.exit(f'{K}: no way to "{to}" from here: {[x["to"]["name"] for x in t["transitions"]]}')
    c, r = J.call('POST', f'/issue/{K}/transitions', {'transition': {'id': m[0]}}); print('->', to, c, '' if c == 204 else str(r)[:300])
    if c != 204: sys.exit(1)
if live()['status']['name'].lower() == 'ready for qa': move('TESTING QA')
move('QA Complete'); f = live(); d = {}
if 'QAcomplete' not in f['labels']: d['labels'] = f['labels'] + ['QAcomplete']
if not f.get('customfield_10385'): d['customfield_10385'] = [{'accountId': J.call('GET', '/myself')[1]['accountId']}]
if d: print('fields', J.call('PUT', f'/issue/{K}', {'fields': d})[0])
f = live(); print('READ BACK', K, f['status']['name'], f['labels'], 'QA assignee', bool(f.get('customfield_10385')))

#!/usr/bin/env python3
"""post_failed90.py — writes one Failed (or Blocked) result with annotated pictures for TMS run 90 (Rules 130/132/135): text to results/<case>.txt, pictures to /tmp/claude-0/tp-pics; without --dry it also posts. Copied from ship-to/run70/post_hand.py.
Usage: python3 post_failed90.py failed/<case>.json [more.json] [--dry] [--force]
{"case","status":5,"defects":"SV-…","lines":[…],"pics":[{"src","title","marks":["x,y,w,h:bad:text"]}]}: marks in the source picture's own pixels, no colon in a caption. Refuses a text without the bold failing step first, "Fails against:", 4 to 7 bullets, a ticket line, or a picture named in the text that does not exist. Ledger results/posted-hand.json."""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{H}/../..'); B = 'https://tms.shopview.com/api/v1'; RD = os.environ.get('TP_ROUND', ''); K = f'{H}/final' if RD else H; os.makedirs(f'{K}/results', exist_ok=True); LED = f'{K}/results/posted-hand.json'; PICS = f'/tmp/claude-0/tp/final/{RD}/pics' if RD else '/tmp/claude-0/tp-pics'; os.makedirs(PICS, exist_ok=True); DRY = '--dry' in sys.argv
def c(a): T = open('/tmp/tms/token').read().strip(); r = subprocess.run(['curl', '-s', '--max-time', '90', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True); return json.loads(r.stdout or '{}')
def wrong(s):
    L = s['lines']; w = []; b = [l for l in L[2:] if l.startswith('- ')]; n = [int(x) for x in re.findall(r'Screenshot (\d+)', ' '.join(L))]; steps = set(re.findall(r'\d+', re.match(r'\*\*(?:Failed|Blocked) at steps? ([\d, and]+)', L[0]).group(1))) if re.match(r'\*\*(?:Failed|Blocked) at steps? ([\d, and]+)', L[0]) else None
    if not steps: w.append('the first line does not name the failing step in bold')
    if not L[1].startswith('**Fails against:**'): w.append('the second line is not "Fails against:"')
    if not 4 <= len(b) <= 7: w.append(f'{len(b)} bullets, 4 to 7 wanted')
    if not re.search(r'build v[\d.]+-[0-9a-f]+', L[0]): w.append('no build in the first line')
    if s.get('held'):   # Rule 113: the result goes in now, the ticket waits for the QA lead's yes (31 Dec 2026, 10006387)
        if s['defects'] or L[-1] != 'The ticket for this is prepared and waits for the QA lead.': w.append('held: no ticket number, and the last line must say that the ticket waits')
    elif not L[-1].startswith('Follow the status here https://shopview.atlassian.net/browse/' + s['defects'].split(',')[0]): w.append('the last line is not the ticket')
    if set(n) != set(range(1, len(s['pics']) + 1)): w.append(f'pictures named {sorted(set(n))}, there are {len(s["pics"])}')
    for l in b:
        m = re.match(r'- \*\*Steps? ([\d, and]+)', l)
        if m and not set(re.findall(r'\d+', m.group(1))) <= (steps or set()): w.append('a bullet about a step that did not fail: ' + l[:60])
    return w
led = json.load(open(LED)) if os.path.exists(LED) else {}; item = {str(i['case_id']): i['id'] for i in json.load(open(f'{K}/items.json'))}
for f in [a for a in sys.argv[1:] if not a.startswith('--')]:
    s = json.load(open(f)); cid = s['case']; outs = []; w = wrong(s)
    if w: sys.exit(f'{cid}: ' + '; '.join(w))
    for k, p in enumerate(s['pics'], 1):
        out = f'{PICS}/{cid}-Screenshot-{k}.png'; src = p['src'] if p['src'].startswith('/') else f'{H}/{p["src"]}'
        if os.path.exists(out): os.remove(out)
        r = subprocess.run(['/usr/bin/python3', f'{ROOT}/build/testing-tools/annotate_v2.py', src, out, '--title', f"Screenshot {k} · {p['title']}", '--scale', '2'] + [x for m in p['marks'] for x in ('--mark', m)], capture_output=True, text=True)
        if not os.path.exists(out): sys.exit(f'{cid} picture {k}: {r.stderr[-300:]}')
        outs.append(out)
    txt = '\n'.join(s['lines']); open(f'{K}/results/{cid}.txt', 'w').write(txt + '\n'); print('DRY' if DRY else 'to post', cid, outs)
    HD = json.load(open(f'{K}/hold.json')) if RD and os.path.exists(f'{K}/hold.json') else {}
    if cid in HD and '--force' not in sys.argv: print('HELD, not posted:', HD[cid]); continue
    if DRY: continue
    if cid in led and '--force' not in sys.argv: print('already posted'); continue
    r = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'status': s['status'], 'comment': txt, 'version': re.search(r'build (v[0-9.]+-[0-9a-f]+)', s['lines'][0]).group(1), 'defects': s['defects']}), f'{B}/run-items/{item[cid]}/results'])
    if 'id' not in r: sys.exit(f'{cid} NOT posted: {str(r)[:300]}')
    att = [c(['-X', 'POST', '-F', f'file=@{o};type=image/png', f"{B}/results/{r['id']}/attachments"]).get('id') for o in outs]
    led[cid] = {'item': item[cid], 'result': r['id'], 'status': s['status'], 'pictures': att}; json.dump(led, open(LED, 'w'), indent=1); print('posted', cid, r['id'], att)

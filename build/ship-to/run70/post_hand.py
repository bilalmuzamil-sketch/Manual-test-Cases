"""post_hand.py — 24 Dec 2026: post one hand-written Blocked/Retest result with annotated pictures into TMS run 70 (Rules 112/130/132/135/148).
Usage: python3 post_hand.py hand/<case>.json [--dry]   {"case","status":2,"lines":[…],"pics":[{"src","title","marks":["x,y,w,h:bad:text"]}]} — marks in the source picture's own pixels."""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{H}/../../..'); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; LED = f"/tmp/claude-0/shipto/{os.environ['ST_ROUND']}-results/posted-hand-{os.environ['ST_ROUND']}.json" if os.environ.get('ST_ROUND') else f'{H}/results/posted-hand.json'
def c(a): r = subprocess.run(['curl', '-s', '--max-time', '90', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True); return json.loads(r.stdout or '{}')
led = json.load(open(LED)) if os.path.exists(LED) else {}; item = {str(i['case_id']): i['id'] for i in json.load(open(f'{H}/items.json'))}
for f in [a for a in sys.argv[1:] if not a.startswith('--')]:
    s = json.load(open(f)); cid = s['case']; outs = []
    for k, p in enumerate(s['pics'], 1):
        out = f'/tmp/claude-0/st-pics/hand-{cid}-Screenshot-{k}.png'; src = p['src']
        if os.path.exists(out): os.remove(out)
        r = subprocess.run(['/usr/bin/python3', f'{ROOT}/build/testing-tools/annotate_v2.py', src, out, '--title', f"Screenshot {k} · {p['title']}", '--scale', '2'] + [x for m in p['marks'] for x in ('--mark', m)], capture_output=True, text=True)
        if not os.path.exists(out): sys.exit(f'{cid} picture {k}: {r.stderr[-300:]}')
        outs.append(out)
    print(cid, outs)
    if s['status'] == 1:
        sys.path.insert(0, f'{ROOT}/build/testing-tools'); import new_qa_gate; why = new_qa_gate.check(cid, '\n'.join(s['lines']))  # Rule 171
        if why: print(cid, 'NOT posted, ask the QA lead first (Rule 171):', *why, sep='\n  - '); continue
    if '--dry' in sys.argv: continue
    if cid in led and '--force' not in sys.argv: print('already posted'); continue
    r = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'status': s['status'], 'comment': '\n'.join(s['lines']), 'version': __import__('re').search(r'build (v[0-9.]+-[0-9a-f]+)', s['lines'][0]).group(1), **({'defects': s['defects']} if s.get('defects') else {})}), f'{B}/run-items/{item[cid]}/results'])
    if 'id' not in r: sys.exit(f'{cid} NOT posted: {str(r)[:300]}')
    att = [c(['-X', 'POST', '-F', f'file=@{o};type=image/png', f"{B}/results/{r['id']}/attachments"]).get('id') for o in outs]
    led[cid] = {'result': r['id'], 'status': s['status'], 'pictures': att}; json.dump(led, open(LED, 'w'), indent=1); print('posted', cid, r['id'], att)

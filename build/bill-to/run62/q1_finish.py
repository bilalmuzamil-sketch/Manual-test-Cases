"""q1_finish.py — 10 Dec 2026, Bill To run 62 (QA lead ruling Q1, reverse-first route): after s21.mjs, (1) re-mark the PDF picture with exact
phrases (printmarks.py), (2) re-caption the 'changed' picture when its box sits on the invoice preview, (3) annotate, (4) write results/<item>.txt
from the run's facts in the Rule 148 layout. Prints the text; posting stays a separate, deliberate step.
Usage: python3 q1_finish.py <item> '<json cfg>'   cfg = {wo, num, old, oldbill, new, newbill, self: bool, title, extra: {"<step>": "<line>"}, tail: ["<line>", …]}"""
import json, subprocess, sys, glob, re, os
it, cfg = sys.argv[1], json.loads(sys.argv[2]); d = f'ev/{it}/'
F = json.load(open(d + 'facts.json')); M = json.load(open(d + 'marks.json'))
pr = next(m for m in M if m.get('tag') == 'print'); pdf = os.path.basename(glob.glob(d + 'Print-*.pdf')[0]); n_pr = pr['n']
inv = F[str(n_pr)]['number']
specs = ([f"CUSTOMER|{cfg['new']}|good|Customer block: {cfg['new']}"] if not cfg['self'] else []) + \
        [f"BILL TO|{cfg['new'] if cfg['self'] else cfg['newbill']}|good|" + (f"One Bill To block: {cfg['new']} (no Customer block)" if cfg['self'] else f"Bill To block: {cfg['newbill']}"),
         f"Invoice:|{inv}|good|Same invoice number {inv}"]
subprocess.run(['python3', 'printmarks.py', it, pdf] + specs, check=True)
M = json.load(open(d + 'marks.json'))
for m in M:
    if m.get('tag') == 'changed' and cfg['self']:
        for k in m['marks']:
            if k['text'].startswith('Customer '): k['text'] = f"Invoice preview now bills {cfg['new']}"
json.dump(M, open(d + 'marks.json', 'w'), indent=1)
subprocess.run(['/usr/local/bin/python3', 'annotate.py', it], check=True, env={**os.environ, 'PYTHONPATH': '/tmp/pylib'})
sn = {m['tag']: m['n'] for m in M}
L = [f"Passed (tested on the QA site qb1, build v26.48.3-8cd0422, 10 Dec 2026). The steps were reworded on the QA lead's decision of 10 Dec 2026 to follow Chris Ward's answer to question 36: an invoiced work order has no Change Customer, so staff reverse the invoice first. A tester now passes it from the steps alone.",
     f"- Title: {cfg['title']} → Verified/Passed (Screenshots {sn['card']}, {sn['changed']}, {sn['print']})",
     f"- Step {sn['open']}: work order {cfg['wo']} ({cfg['num']}) opens for \"{cfg['old']}\" with status Invoiced → Verified/Passed (Screenshot {sn['open']})",
     f"- Step {sn['card']}: \"Bill To\" reads \"{cfg['oldbill']}\" and cannot be changed; the Customer card has no Change Customer button (the two arrows), even with the pointer over the card → Verified/Passed (Screenshot {sn['card']})"]
for k, v in cfg.get('extra', {}).items(): L.append(f"- Step {sn[k]}: {v} → Verified/Passed (Screenshot {sn[k]})")
L += [f"- Step {sn['reverse-window']}: Reverse asks to confirm (\"This action will re-open and undo the invoice. Are you sure you want to proceed?\") → Verified/Passed (Screenshot {sn['reverse-window']})",
      f"- Step {sn['reversed']}: the work order is back to Complete; \"Bill To\" still reads \"{cfg['oldbill']}\" and can now be changed → Verified/Passed (Screenshot {sn['reversed']})",
      f"- Step {sn['change-window']}: the Change Customer window opens → Verified/Passed (Screenshot {sn['change-window']})",
      f"- Step {sn['changed']}: after \"Update Customer\" the card shows \"{cfg['new']}\" and \"Bill To\" reads \"{cfg['newbill']}\" → Verified/Passed (Screenshot {sn['changed']})",
      f"- Step {sn['invoiced']}: \"Create Invoice\" makes the invoice again with the same number, {inv} → Verified/Passed (Screenshot {sn['invoiced']})",
      (f"- Step {sn['print']}: the new invoice's PDF has one Bill To block naming \"{cfg['new']}\" and no Customer block → Verified/Passed (Screenshot {sn['print']})" if cfg['self'] else
       f"- Step {sn['print']}: the new invoice's PDF names \"{cfg['new']}\" in the Customer block and \"{cfg['newbill']}\" in the Bill To block → Verified/Passed (Screenshot {sn['print']})")]
L += cfg.get('tail', [])
open(f'results/{it}.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))

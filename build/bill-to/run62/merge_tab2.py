"""merge_tab2.py — 9 Dec 2026: fold the second-tab pictures (ev/<item>/Tab2-<n>-<tag>.png, taken by s05 for 296662/296663) into marks.json in step
order, renumbering every picture so the result's "Screenshot N" matches. Order: first-tab picture 1, then all Tab2 pictures, then the rest."""
import json, os, re, sys, shutil
T = {'tab2': 'Second tab - the same work order', 'finance': 'Second tab - Finance tab', 'invoiced': 'Second tab - Create Invoice clicked', 'create-deposit': 'Second tab - Create Deposit window',
     'method': 'Second tab - payment method picked', 'amount': 'Second tab - Deposit Amount 10.00', 'recorded': 'Second tab - deposit recorded'}
for it in sys.argv[1:]:
    d = f'ev/{it}/'; M = json.load(open(d + 'marks.json'))
    if any('Tab2' in m['file'] for m in M): print(it, 'already merged'); continue
    tabs = sorted([f for f in os.listdir(d) if f.startswith('Tab2-')], key=lambda f: int(f.split('-')[1]))
    new = [M[0]] + [{'file': d + f, 'tag': f.split('-', 2)[2][:-4], 'title': T.get(f.split('-', 2)[2][:-4], 'Second tab'), 'marks': []} for f in tabs] + M[1:]
    out = []
    for i, m in enumerate(new, 1):
        tag = m['tag']; nf = f'{d}Screenshot-{i}-{tag}.png'
        if os.path.abspath(m['file']) != os.path.abspath(nf): shutil.copy(m['file'], nf + '.tmp'); m['_tmp'] = nf
        m['n'] = i; out.append(m)
    for m in out:
        if '_tmp' in m: os.replace(m['_tmp'] + '.tmp', m['_tmp']); m['file'] = m.pop('_tmp')
    for f in os.listdir(d):
        if f.startswith('Tab2-'): os.remove(d + f)
    keep = {os.path.basename(m['file']) for m in out}
    for f in os.listdir(d):
        if f.startswith('Screenshot-') and f.endswith('.png') and f not in keep: os.remove(d + f)
    json.dump(out, open(d + 'marks.json', 'w'), indent=1); print(it, [os.path.basename(m['file']) for m in out])

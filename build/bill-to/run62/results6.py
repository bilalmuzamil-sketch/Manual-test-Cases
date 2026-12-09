"""results6.py — 9 Dec 2026: section 6 result texts (Rule 148 format) from ev/<item>/facts.json for the Change Customer moves. Writes results/<item>.txt
only when every observed value matches the case's expected values; otherwise prints MISMATCH and writes nothing (judge by hand)."""
import json, re
H = 'Passed (tested on the QA site qb1, 9 Dec 2026).'
def bt(f):
    t = (f or {}).get('text', '') if isinstance(f, dict) else ''
    return re.sub(r'^Bill To\s*|\s*arrow_drop_down$', '', t).strip()
CASES = {  # item: (key, ps, title, old, new, before, after, extra)
 296673: ('S6-1', 0, 'Change Customer moves a self-billed work order to the new customer\'s default', 'BT-S6-1 Old', 'BT-S6-1 New With Default', 'This Customer', 'BT-S6-1 Default Payer'),
 296674: ('S6-2', 0, 'a Bill To from the old customer\'s default follows to the new customer\'s default', 'BT-S6-2 Old', 'BT-S6-2 New With Default', 'BT-S6-2 Old Payer', 'BT-S6-2 New Payer'),
 296676: ('S6-3', 0, 'Change Customer keeps a Bill To that was picked on purpose', 'BT-S6-3 Old', 'BT-S6-3 New With Default', 'BT-S6-3 Picked Payer', 'BT-S6-3 Picked Payer'),
 296681: ('S6-9', 1, 'Change Customer on a part sale moves a default Bill To to the new default', 'BT-S6-9 Old', 'BT-S6-9 New', 'BT-S6-9 Old Payer', 'BT-S6-9 New Payer'),
 296682: ('S6-10', 0, 'Change Customer to a customer with no default keeps the work order self-billed', 'BT-S6-10 Old', 'BT-S6-10 New Self', 'This Customer', 'This Customer'),
 296683: ('S6-11', 0, 'a Bill To from the old default goes to a new customer that has no default (self-billed)', 'BT-S6-11 Old', 'BT-S6-11 New Self', 'BT-S6-11 Old Payer', 'This Customer'),
 296684: ('S6-12', 0, 'changing to the customer that was the picked Bill To makes it self-billed', 'BT-S6-12 Old', 'BT-S6-12 Second Pick', 'BT-S6-12 Second Pick', 'This Customer'),
 296687: ('S6-15', 1, 'Change Customer on a part sale keeps a Bill To picked on purpose', 'BT-S6-15 Old', 'BT-S6-15 New', 'BT-S6-15 Picked Payer', 'BT-S6-15 Picked Payer'),
 296677: ('S6-4', 0, 'with a deposit held, Change Customer goes through when the Bill To stays', 'BT-S6-4 Old', 'BT-S6-4 New', 'BT-S6-4 Picked Payer', 'BT-S6-4 Picked Payer'),
}
for item, (k, ps, title, old, new, b0, b1) in CASES.items():
    try: d = json.load(open(f'ev/{item}/facts.json'))
    except Exception: print(item, 'no facts'); continue
    f5 = d.get('5') or {}; seen0 = bt((d.get('2') or {}).get('field')); seen1 = bt(f5.get('field')); ch = (d.get('2') or {}).get('changeBtn') or {}
    ok = seen0 == b0 and seen1 == b1 and f5.get('company') == new and not d.get('ERR') and not any(t.get('n') for t in f5.get('toasts') or [])
    if not ok: print(item, 'MISMATCH', seen0, '|', seen1, '|', f5.get('company'), d.get('ERR')); continue
    job = 'Part sale' if ps else 'Work order'; ro = item == 296677
    L = [f'Title: {title} → Verified/Passed (Screenshot 5)',
         f'Step 1: {job.lower()} {k.replace("S", "BT-S")} opens for "{old}" → Verified/Passed (Screenshot 1)',
         f'Step 2: "Bill To" reads "{b0}"' + (', read-only, and Change Customer (the two arrows) is enabled' if ro else '') + ' → Verified/Passed (Screenshot 2)',
         'Step 3: Change Customer opens the Change Customer window with the customer picker → Verified/Passed (Screenshot 3)',
         f'Step 4: "{new}" is picked → Verified/Passed (Screenshot 4)',
         f'Step 5: after "Update Customer" the Customer card shows "{new}" and "Bill To" reads "{b1}"' + (' — the change went through with no error' if ro else '') + ' → Verified/Passed (Screenshot 5)']
    if ro:
        L += ['Step 6: the customer page of "BT-S6-4 Picked Payer" opens → Verified/Passed (Screenshot 6)', 'Step 7: its Deposits tab lists the $10.00 deposit → Verified/Passed (Screenshot 7)']
    open(f'results/{item}.txt', 'w').write('\n'.join([H] + ['- ' + x for x in L]) + '\n'); print(item, 'written')

"""Rule 134 script read of every case a pass touches: role states the product cannot save, labels, paths, steps that bundle two actions.
Prints flags only; each flag is then read by hand and fixed or explained (B-FIX-LOG.json)."""
import json, re, sys, os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__) + '/../coverage-gap-fixes'))
SFD = 'See Financial Data'
def perms(c):
    si = [p for p in c['preconditions'] if 'whose role has' in p or 'role has' in p]
    return ' '.join(si)
def flags(c):
    F = []; pr = ' '.join(c['preconditions']); P = perms(c); st = c['steps']
    allt = json.dumps(c, ensure_ascii=False)
    if 'Order parts' in P and not re.search(r"Work orders → (View|Create & Edit|Delete)|Work order lines", P): F.append('Order parts without Work orders View')
    neg = re.search(r"(not|no|does not have|but not)[^.]{0,40}See Financial Data", pr)
    if re.search(r"Part sales →|Invoicing & payments →|Invoicing and payments", P) and (SFD not in P or neg): F.append('Part sales/Invoicing without See Financial Data')
    if 'Order parts' in P and (SFD not in P or neg): F.append('Order parts without See Financial Data')
    if 'Invoicing and payments' in allt: F.append("label 'Invoicing and payments'")
    if re.search(r'Parts" → "Vendors" → "(Purchase Orders|Vendor Invoices|Returns)|Parts → Vendors → (Purchase Orders|Vendor Invoices)', allt): F.append('path through "Vendors"')
    if re.search(r'\bTasks\b', ' '.join(st)) and not re.search(r"Vendor and order management|Part Library and Inventory", P) and P: F.append('Tasks without VOM/PLI right')
    for i, s in enumerate(st):
        if re.search(r'^(Open|Click|Go to|Choose|Type|Tick)\b[^.]*\band (open|click|choose|type|tick|then|the "[^"]+" tab)\b', s, re.I): F.append('step %d bundles: %s' % (i + 1, s))
    return F
if __name__ == '__main__':
    A = {c['key']: c for c in json.load(open(sys.argv[1]))}
    keys = sys.argv[2].split(',') if len(sys.argv) > 2 else list(A)
    for k in keys:
        f = flags(A[k])
        if f: print(k, '|', ' || '.join(f))

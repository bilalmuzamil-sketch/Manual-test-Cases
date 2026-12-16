"""State-vs-step check (QA lead, 16 Dec 2026): for each step, what state is the record in, and does the Bill To PRD
(v35, build/bill-to-bv/source-verify-2026-12-16/PRD-bill-to-v35.md) allow that action in that state?
Heuristic first pass: it FLAGS candidates; each flag is then read by hand against the case text. Rules encoded:
  S6-N1  Invoiced: no Change Customer (reverse first)        S5-R1/M4 Invoiced: Bill To read-only
  S5-R4/M1 Open + deposit held: Bill To read-only           S6-R3 Open + deposit: Change Customer refused if Bill To changes
  S11-N1/S11-R5 Reverse refused while payment/deposit/credit applied
  'Create Invoice' n/a while Invoiced                       S15-R1 Internal/No Charge: no Bill To field
  S1-N3 Counter Sale: "Change" hidden
A flagged step whose own expected result says the action is refused/locked/read-only/hidden is a deliberate negative
test and is reported as NEGATIVE-OK, not as a conflict."""
import json, re, sys, html
cases = json.load(open(sys.argv[1]))
def txt(s): return html.unescape(re.sub(r'<[^>]+>', ' ', s or '')).replace('\xa0', ' ')
def items(s): return [txt(x).strip() for x in re.findall(r'<li>(.*?)</li>', s or '', re.S)]
def exp_by_step(e):
    t = txt(e); parts = re.split(r'Step\s+(\d+)\s*:', t); d = {}
    for i in range(1, len(parts) - 1, 2): d[int(parts[i])] = parts[i + 1].strip()
    return d
NEG = re.compile(r'refus|read-only|locked|lock|not offered|no "?change customer|is not shown|not shown|hidden|disabled|grayed|greyed|cannot|can.t|not available|does not (open|appear|show)|nothing (opens|happens)|warning|toast|tooltip|M1|M4|M6|not listed|no option|absent', re.I)
def state0(p):
    pl = p.lower(); s = {}
    s['inv'] = bool(re.search(r'\b(is|been|already|was) (invoiced|paid)|invoiced for|, invoiced|invoice (already )?(exists|created|shows)|paid in full|partly paid|\binvoiced\b', pl)) and not re.search(r'not (yet )?invoiced|ready to invoice', pl)
    s['paid'] = bool(re.search(r'paid in full|partly paid|payment (of|was|is) (recorded|applied|taken)|is paid|been paid|credit (is )?applied|deposit (is )?applied|deposit applied', pl)) and not re.search(r'no payment, deposit or credit', pl)
    s['dep'] = bool(re.search(r'deposit (taken|held|of \$|is held)|holds? a (\$[\d.]+ )?deposit|a \$[\d.,]+ deposit', pl)) and not re.search(r'no (payment, )?deposit', pl)
    s['internal'] = bool(re.search(r'\binternal\b|no charge', pl))
    s['counter'] = 'counter sale' in pl
    return s
out = []
for cid, c in cases.items():
    if str(c.get('created_by')) != '4': continue
    pre = txt(c.get('preconditions')); steps = items(c.get('steps')); ex = exp_by_step(c.get('expected'))
    s = state0(pre); flags = []
    for n, st in enumerate(steps, 1):
        sl = st.lower(); e = ex.get(n, ''); neg = bool(NEG.search(e))
        def flag(rule, why):
            flags.append({'step': n, 'rule': rule, 'why': why, 'state': dict(s), 'text': st[:220], 'expected': e[:260], 'kind': 'NEGATIVE-OK' if neg else 'CONFLICT?'})
        if 'change customer' in sl and s['inv']: flag('S6-N1', 'Change Customer on an invoiced record')
        if 'change customer' in sl and s['dep'] and not s['inv']: flag('S6-R3', 'Change Customer while a deposit is held (allowed only if Bill To stays and new customer not internal)')
        if re.search(r'(click|pick|change|open|set|clear|choose|select|type).{0,40}"?bill to"? (field|list)|"bill to" field|change bill to|pick "[^"]+" (in|from) the bill to', sl) and not re.search(r'\bread\b|look at|hover|check', sl):
            if s['inv']: flag('S5-R1/M4', 'Bill To change on an invoiced record')
            elif s['dep']: flag('S5-R4/M1', 'Bill To change while a deposit is held')
            if s['internal']: flag('S15-R1', 'Bill To on an internal / no charge work order')
        if re.search(r'\breverse\b', sl) and not re.search(r'reverse (the )?(payment|deposit)', sl):
            if s['paid'] or s['dep']: flag('S11-N1', 'Reverse while a payment, deposit or credit is applied')
        if re.search(r'create invoice', sl) and s['inv']: flag('n/a', 'Create Invoice on a record that is already invoiced')
        if s['counter'] and re.search(r'click "?change"?', sl): flag('S1-N3', 'Change on Counter Sale')
        # state transitions after the step
        if re.search(r'click "?create invoice"?|invoice (it|the work order)', sl) and not neg: s['inv'] = True; s['dep_applied'] = s['dep']; s['paid'] = s['paid'] or s['dep']; s['dep'] = False
        if re.search(r'\breverse\b', sl) and not re.search(r'reverse (the )?(payment|deposit)', sl) and not neg and not (s['paid']): s['inv'] = False
        if re.search(r'reverse (the )?(payment|deposit)|delete (the )?payment', sl): s['paid'] = False; s['dep'] = False
        if re.search(r'make payment|record (a )?payment|take (a )?payment|pay (the|it)|new payment', sl) and s['inv']: s['paid'] = True
        if re.search(r'(take|record|add) (a |the )?(\$[\d.]+ )?deposit|new deposit|collect in portal', sl) and not s['inv']: s['dep'] = True
    if flags: out.append({'case': int(cid), 'title': c['title'], 'section': c.get('section_path', ''), 'automation': c.get('automation_status'), 'flags': flags})
json.dump(out, open(sys.argv[2], 'w'), indent=1)
conf = [o for o in out if any(f['kind'] == 'CONFLICT?' for f in o['flags'])]
print('ours scanned:', sum(1 for c in cases.values() if str(c.get('created_by')) == '4'), '| cases with any flag:', len(out), '| with a possible conflict:', len(conf))
for o in conf:
    for f in o['flags']:
        if f['kind'] == 'CONFLICT?': print(o['case'], 'step', f['step'], f['rule'], '|', f['why'], '|', f['text'][:110])

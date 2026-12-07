#!/usr/bin/env python3
"""Rule 135: split "Fill in Name "A", Address 1 "B", ... and State/Province "E"." into one step per field.
Typed fields -> 'Type "A" in Name.' (result: 'Name shows "A".'); pick lists (State/Province, Country) -> 'Pick "E" in State/Province.'
(result: 'State/Province shows "E".'). The original step's results go on the last new step. Steps that cannot be parsed are listed."""
import json, re, sys, copy
PICK = {"State/Province", "Country", "Taxes"}
PAIR = re.compile(r'(?:the customer name|[A-Z][\w/ ]*?\d?)\s+"([^"]*)"')
def parse(step):
    m = re.match(r'^(Fill in|Enter) (.*?)(, leaving (.*?) empty)?\.$', step)
    if not m: return None
    body = m.group(2)
    parts = re.split(r',\s*(?:and\s+)?|\s+and\s+', body)
    out = []
    for p in parts:
        mm = re.match(r'^(.+?)\s+"([^"]*)"$', p.strip())
        if not mm: return None
        out.append((mm.group(1).strip(), mm.group(2)))
    left = m.group(4)
    return out, left
def fix(c):
    steps, exp = c["steps"], {b["step"]: b["results"] for b in c["expected"]}
    ns, ne, changed, bad = [], [], False, []
    for i, s in enumerate(steps, 1):
        p = parse(s) if re.match(r'^(Fill in|Enter) .*".*".*(,| and )', s) else None
        if re.match(r'^(Fill in|Enter) .*".*".*(,| and )', s) and not p: bad.append(s)
        if not p:
            ns.append(s); ne.append(exp.get(i, [])); continue
        fields, left = p; changed = True
        for j, (f, v) in enumerate(fields):
            f2 = "the customer name" if f == "the customer name" else f
            if f in PICK: ns.append(f'Pick "{v}" in {f}.'); r = [f'{f} shows "{v}".']
            else: ns.append(f'Type "{v}" in {f2}.'); r = [f'{f2[0].upper()+f2[1:]} shows "{v}".']
            last = j == len(fields) - 1
            ne.append((r + [x for x in exp.get(i, []) if x not in ("The fields show what was typed.",)]) if last and not left else r)
        if left:
            ns.append(f'Leave {left} empty.'); ne.append(exp.get(i, []) or [f'{left} stays empty.'])
    if not changed: return None, bad
    d = copy.deepcopy(c); d["steps"] = ns
    d["expected"] = [{"step": k, "results": r or ["The step is done."]} for k, r in enumerate(ne, 1)]
    return d, bad
if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    D = json.load(open(src)); res, bads = [], []
    for c in D:
        d, bad = fix(c); bads += [(c["key"], b) for b in bad]
        res.append(d if d else c)
    json.dump(res, open(out, "w"), indent=1, ensure_ascii=False)
    ch = [a["key"] for a, b in zip(D, res) if a is not b]
    print(src.split("/")[-1], "changed", len(ch), "unparsed", bads)

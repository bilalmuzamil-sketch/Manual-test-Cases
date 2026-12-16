#!/usr/bin/env python3
"""STATE-vs-STEP CHECK (Standing Rule 126, QA lead 2026-12-16) — a FINDER, not a judge.

For every step (and every set-up action written into the preconditions) it works out the state the record is in at
that moment and flags a step whose action the feature's requirements do not allow in that state. Every flag is then
READ BY HAND against the case and the requirement (Rule 126 (f)); the tool never edits a case.

The engine is generic; everything feature-specific is in a RULES file (JSON), one per feature:
  build/<feature>/state-check/rules-<feature>.json   — schema at the bottom of this docstring.
Positive controls are mandatory (Rule 104): the run REFUSES to check cases until the controls file passes.

Usage
  python3 build/testing-tools/state_step_check.py --rules <rules.json> --controls <controls.json> \
      --cases <cases.json> --out <flags.json> [--created-by 4] [--ids 1,2,3]
  python3 build/testing-tools/state_step_check.py --rules <rules.json> --controls <controls.json> --self-test
cases.json = {id: case} or [case] with the FULL text (preconditions/steps/expected). A TMS/TestRail *list* call
returns no text — fetch each case (TMS().case(id) / get_case) first, or every case scans clean (learned 2026-12-16).
Exit: 0 = ran (flags or not) · 1 = controls failed (nothing checked) · 2 = bad input.

Output kinds per flag:  CONFLICT?    the step's action is not allowed in that state and its expected result does
                                     not say it is refused  -> read by hand; if real, a defect IN THE TEST CASE
                        NEGATIVE-OK  the expected result says refused/hidden/locked -> a deliberate negative test
Location: "step N" or "precondition" (a set-up action inside the preconditions; Rule 126 (e)).

RULES schema
{ "feature": "...", "source": "doc + version + read date",
  "negative_expected": "<regex: an expected result that describes a refusal>",
  "flags": { "<flag>": {"set": "<regex on a precondition sentence>", "unless": "<regex>"} },
  "actions": [ {"id": "<requirement id>", "why": "<plain>", "quote": "<verbatim requirement sentence>",
                "match": "<regex on the step>", "unless": "<regex>",
                "when_all": ["flag", ...], "when_none": ["flag", ...]} ],
  "transitions": [ {"match": "<regex>", "unless": "<regex>", "if_all": [], "if_none": [],
                    "skip_if_negative": true, "set": {"flag": true | false | "or:<flag>" | "copy:<flag>"}} ] }
Regexes are matched case-insensitively on plain text (tags stripped, entities decoded).
CONTROLS schema: {"cases": {id: case}, "expect": {id: [[location, rule, kind], ...]}}  — exact match required.
"""
import argparse, html, json, re, sys


def txt(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or '')).replace('\xa0', ' ')).strip()


def items(s):
    li = [txt(x) for x in re.findall(r'<li>(.*?)</li>', s or '', re.S)]
    return li if li else [x for x in (txt(p) for p in re.split(r'</p>|\n', s or '')) if x]


def sentences(s):
    out = []
    for it in items(s):
        out += [x.strip() for x in re.split(r'(?<=[.!?])\s+(?=[A-Z"(])', it) if x.strip()]
    return out


def exp_by_step(e):
    parts = re.split(r'Step\s+(\d+)\s*:', txt(e))
    return {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)}


def rx(p):
    return re.compile(p, re.I) if p else None


class Engine:
    def __init__(self, rules):
        self.r = rules
        self.neg = rx(rules['negative_expected'])
        self.flags = {k: (rx(v['set']), rx(v.get('unless'))) for k, v in rules['flags'].items()}
        self.actions = [dict(a, _m=rx(a['match']), _u=rx(a.get('unless'))) for a in rules['actions']]
        self.trans = [dict(t, _m=rx(t['match']), _u=rx(t.get('unless'))) for t in rules['transitions']]

    def _check(self, s, text, exp, loc, out):
        neg = bool(exp and self.neg.search(exp))
        for a in self.actions:
            if a['_m'].search(text) and not (a['_u'] and a['_u'].search(text)) \
                    and all(s[f] for f in a.get('when_all', [])) and not any(s[f] for f in a.get('when_none', [])):
                out.append({'loc': loc, 'rule': a['id'], 'why': a['why'], 'quote': a.get('quote', ''),
                            'state': {k: v for k, v in s.items() if v}, 'text': text[:240], 'expected': exp[:280],
                            'kind': 'NEGATIVE-OK' if neg else 'CONFLICT?'})
        return neg

    def _move(self, s, text, neg):
        old = dict(s)
        for t in self.trans:
            if t['_m'].search(text) and not (t['_u'] and t['_u'].search(text)) and not (neg and t.get('skip_if_negative', True)) \
                    and all(old[f] for f in t.get('if_all', [])) and not any(old[f] for f in t.get('if_none', [])):
                for f, v in t['set'].items():
                    if isinstance(v, bool): s[f] = v
                    elif v.startswith('or:'): s[f] = old[f] or old[v[3:]]
                    elif v.startswith('copy:'): s[f] = old[v[5:]]

    def run_case(self, c):
        s = {k: False for k in self.flags}
        out = []
        for sen in sentences(c.get('preconditions')):          # set-up actions and stated states, in order
            self._check(s, sen, '', 'precondition', out)
            self._move(s, sen, False)
            for k, (st, un) in self.flags.items():
                if st.search(sen) and not (un and un.search(sen)): s[k] = True
        ex = exp_by_step(c.get('expected'))
        for n, st in enumerate(items(c.get('steps')), 1):
            e = ex.get(n, '')
            neg = self._check(s, st, e, f'step {n}', out)
            self._move(s, st, neg)
        return out


def load_cases(p):
    d = json.load(open(p))
    return {str(c['id']): c for c in d} if isinstance(d, list) else {str(k): v for k, v in d.items()}


def self_test(eng, controls):
    ok = True
    for cid, c in controls['cases'].items():
        got = sorted([f['loc'], f['rule'], f['kind']] for f in eng.run_case(c))
        want = sorted(controls['expect'].get(cid, []))
        if got != want:
            ok = False
            print(f'CONTROL FAILED {cid} ({c.get("title", "")[:60]}):\n  want {want}\n  got  {got}')
    print('controls:', 'PASS' if ok else 'FAIL', f'({len(controls["cases"])} control cases)')
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rules', required=True); ap.add_argument('--controls', required=True)
    ap.add_argument('--cases'); ap.add_argument('--out'); ap.add_argument('--created-by')
    ap.add_argument('--ids'); ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    eng = Engine(json.load(open(a.rules)))
    if not self_test(eng, json.load(open(a.controls))):
        print('REFUSED: the positive controls do not pass, so a clean result would mean nothing (Rule 104).'); sys.exit(1)
    if a.self_test: return
    if not (a.cases and a.out): print('need --cases and --out'); sys.exit(2)
    cases = load_cases(a.cases)
    ids = set(a.ids.split(',')) if a.ids else None
    sel = {k: c for k, c in cases.items() if (not ids or k in ids) and (not a.created_by or str(c.get('created_by')) == a.created_by)}
    notext = [k for k, c in sel.items() if not (c.get('steps') or '').strip()]
    if sel and len(notext) == len(sel):
        print('REFUSED: no case carries step text — fetch each case in full first.'); sys.exit(2)
    res = []
    for k, c in sel.items():
        fl = eng.run_case(c)
        if fl: res.append({'case': k, 'title': c.get('title', ''), 'flags': fl})
    json.dump({'rules': a.rules, 'source': eng.r.get('source'), 'scanned': len(sel), 'no_step_text': notext, 'results': res},
              open(a.out, 'w'), indent=1)
    conf = [r for r in res if any(f['kind'] == 'CONFLICT?' for f in r['flags'])]
    print(f'scanned {len(sel)} | with any flag {len(res)} | with a possible conflict {len(conf)} | no step text {len(notext)}')
    for r in conf:
        for f in r['flags']:
            if f['kind'] == 'CONFLICT?': print(r['case'], f['loc'], f['rule'], '|', f['why'], '|', f['text'][:100])
    print('NEXT: read every CONFLICT? by hand against the case and the quoted requirement (Rule 126 (f)). Change no case '
          'without the QA lead\'s go-ahead for the cases named.')


if __name__ == '__main__':
    main()

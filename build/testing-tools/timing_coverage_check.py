#!/usr/bin/env python3
"""Timing, failure and path-map coverage check (Rule 147 amendment, 18 Dec 2026, PERMANENT; lesson L-29, SV-14445).

python3 timing_coverage_check.py <suite folder> --prd <prd.md> [--tech-plan <plan.md>] [--cases <live.json> ...] [--proposals]

Reads the suite's cases (TMS/TestRail live JSON lists given with --cases, and/or <suite folder>/authoring/proposals.json with --proposals)
and FAILS (exit 1) when:
  1. the PRD has an immediate-save line ("saves at once", "saves immediately", ...) and no case acts before a save finishes;
  2. the suite has no double-click / click-twice case;
  3. the suite has no case whose result is an error message or error toast;
  4. <suite folder>/PATH-MAP.md is missing;
  5. a tech-plan risk line ("no catch", "race", "lock", "serialize", "retry", "409", "stale", "refetch") is not a key in
     <suite folder>/TECH-PLAN-RISK-MAP.json (keys are the plan's line numbers as strings; values name a case or a PO question).
It prints every immediate-save line and every risk line so a person can check the mapping makes sense. Word checks cannot judge
meaning: the coordinator still reads the timing cases (L-13)."""
import sys, json, re, os, html

SAVE = r"saves? (at once|immediately|right away|on pick)|is saved (at once|immediately)|saving happens (at once|immediately)|saves the [^.]{0,60} immediately"
RISK = r"no catch|\brace\b|\braces\b|row[- ]lock|\block(s|ed)? (the|its|on)\b|serializ|\bretr(y|ies)\b|\b409\b|\bstale\b|refetch"
TIMING = (r"before [^.]{0,40}(save|saving|change)[^.]{0,40}(finish|end|is done|complete)|"
          r"while (the |it is |it's )?[^.]{0,40}(still )?saving|before [^.]{0,60} finishes saving|during (the |a )?save")
DOUBLE = r"double[- ]click|click[^.]{0,40}\btwice\b|clicks? [^.]{0,40} again (straight away|quickly|at once|while)"
FAIL = r"error toast|error message|standard error|is refused|refusal|shows [^.]{0,40}(error|cannot|could not)"


def txt(s):
    s = re.sub(r"<[^>]+>", " ", s or "")
    return html.unescape(s)


def case_text(c):
    f = c.get("fields", c)
    return " ".join(txt(str(f.get(k) or "")) for k in
                    ("title", "custom_preconds", "custom_steps", "custom_expected", "preconditions", "steps", "expected"))


def load_cases(a, folder):
    out = []
    for i, x in enumerate(a):
        if x == "--cases":
            d = json.load(open(a[i + 1]))
            if isinstance(d, dict):
                d = d.get("cases", list(d.values()))
            out += [(str(c.get("id")), c.get("title", ""), case_text(c)) for c in d]
    if "--proposals" in a:
        p = os.path.join(folder, "authoring", "proposals.json")
        for k, v in json.load(open(p)).items():
            f = v.get("fields", v)
            out.append((k, f.get("title", ""), case_text(v)))
    return out


def lines(path, pat):
    return [(n, l.strip()) for n, l in enumerate(open(path, encoding="utf-8"), 1) if re.search(pat, l, re.I)] if path else []


def main():
    a = sys.argv[1:]
    if not a or "--prd" not in a:
        sys.exit(__doc__)
    folder = a[0]
    prd = a[a.index("--prd") + 1]
    tp = a[a.index("--tech-plan") + 1] if "--tech-plan" in a else None
    cases = load_cases(a, folder)
    fails = []
    saves = lines(prd, SAVE)
    tim = [c for c in cases if re.search(TIMING, c[2], re.I)]
    dbl = [c for c in cases if re.search(DOUBLE, c[2], re.I)]
    fal = [c for c in cases if re.search(FAIL, c[2], re.I)]
    print(f"cases read: {len(cases)}")
    print(f"PRD immediate-save lines: {len(saves)}")
    for n, l in saves:
        print(f"  L{n}: {l[:160]}")
    print(f"timing cases on one page: {len(tim)}")
    for c in tim:
        print(f"  {c[0]} {c[1][:90]}")
    print(f"double-click cases: {len(dbl)}")
    for c in dbl:
        print(f"  {c[0]} {c[1][:90]}")
    print(f"failure-message cases: {len(fal)}")
    if saves and not tim:
        fails.append("PRD has immediate saves but no case acts before a save finishes")
    if not dbl:
        fails.append("no double-click / click-twice case")
    if not fal:
        fails.append("no failure-message case")
    if not os.path.exists(os.path.join(folder, "PATH-MAP.md")):
        fails.append("PATH-MAP.md missing")
    if tp:
        risks = lines(tp, RISK)
        mp = os.path.join(folder, "TECH-PLAN-RISK-MAP.json")
        m = json.load(open(mp)) if os.path.exists(mp) else {}
        miss = [(n, l) for n, l in risks if str(n) not in m]
        print(f"tech-plan risk lines: {len(risks)}, mapped: {len(risks) - len(miss)}")
        for n, l in miss:
            print(f"  UNMAPPED L{n}: {l[:160]}")
        if miss:
            fails.append(f"{len(miss)} tech-plan risk lines not in TECH-PLAN-RISK-MAP.json")
    for f in fails:
        print("FAIL:", f)
    print("RESULT:", "FAIL" if fails else "PASS")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()

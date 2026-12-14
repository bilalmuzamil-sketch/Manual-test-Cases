#!/usr/bin/env python3
"""Sales By Technician: update a named set of OUR cases in TMS (QA lead 14 Dec 2026: "Named set (Recommended)").

The 7 cases: INV-02..INV-06 (Rule 149: before/after pictures on staging, both sides), D-90 (attached pictures showed the briefcase; now the
wrench pictures the case describes), D-95 (the design draws the no-fill chip only when no record matches). Each is rewritten top to bottom
from authoring/FINAL-DRAFTS.json (Rule 134). Rule 138: the readiness check runs first. Rule 142: snapshot of folder 10000216 before and after
(none of the 7 is in a run; the snapshot proves it).
  python3 update_tms_tp.py --only INV-02,...           dry run
  python3 update_tms_tp.py --only INV-02,... --apply   write"""
import sys, os, json, re, html, subprocess
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(H); REPO = os.path.abspath(f"{P}/../..")
T = f"{REPO}/build/testing-tools"; sys.path.insert(0, T); sys.path.insert(0, f"{P}/authoring")
from tms_client import TMS, case_payload
from tp_lib import render, fig_name
APPLY = "--apply" in sys.argv
ONLY = sys.argv[sys.argv.index("--only") + 1].split(",")
D = [c for c in json.load(open(f"{P}/authoring/FINAL-DRAFTS.json")) if c["key"] in ONLY]
st = json.load(open(f"{H}/state.json"))
LOG = f"{H}/ops-update-2026-12-14.jsonl"


def plain(h):
    h = re.sub(r"<img[^>]*>", "[img]", h or ""); h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(h)).strip()


def main():
    assert len(D) == len(ONLY), f"keys not found: {set(ONLY) - {c['key'] for c in D}}"
    r = subprocess.run([sys.executable, f"{T}/tester_readiness_check.py", P], capture_output=True, text=True)
    print("readiness:", (r.stdout.strip().splitlines() or ["?"])[-1])
    if r.returncode: sys.exit("REFUSED: readiness check failed (Rule 138)")
    missing = [p for c in D for p in c["pictures"] if p not in st["pictures"]]
    if missing: sys.exit(f"REFUSED: pictures not uploaded: {missing}")
    for c in D: print(" ", c["key"], "C%d" % st["cases"][c["key"]], c["title"])
    if not APPLY: print("dry run: nothing written"); return
    t = TMS(log_path=LOG); bad = []
    for c in D:
        cid = st["cases"][c["key"]]
        body = render(c, [(fig_name(p), st["pictures"][p]) for p in c["pictures"]])
        code, d = t.update_case(cid, case_payload(template=1, priority=2, type=7, test_layer=1, **body))
        got = t.case(cid); got = got.get("data", got)
        diff = [f for f in ("title", "preconditions", "steps", "expected", "refs") if plain(got.get(f)) != plain(body[f])]
        t.log("verify", cid, code, "OK" if not diff and code < 300 else "MISMATCH " + ",".join(diff))
        print(" ", c["key"], cid, code, "OK" if not diff and code < 300 else diff)
        if code >= 300 or diff: bad.append(c["key"])
    if bad: sys.exit(f"STOP: {bad}")


if __name__ == "__main__":
    main()

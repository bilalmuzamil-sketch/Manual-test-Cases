"""Builds DRAFTS-LIBRARY-2026-12-07.json from part1..part5 and runs the self-checks (worker A, 7 Dec 2026).
python3 build.py  -> writes the library and prints every check failure; exit 1 on any failure."""
import json, re, sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
for p in ("part1", "part2", "part3", "part4", "part5"):
    __import__(p)
C = lib.CASES
by = {c["key"]: c for c in C}


def subst(c, old, new):
    for f in ("preconditions", "steps"):
        c[f] = [x.replace(old, new) for x in c[f]]
    for e in c["expected"]:
        e["results"] = [x.replace(old, new) for x in e["results"]]


# per-case record names for the second case of each close pair (Rule 117, 17th amendment: two cases never share a name)
subst(by["ST-S1-20"], "ST-S1-19", "ST-S1-20")
subst(by["ST-S1-22"], "ST-S1-21", "ST-S1-22")
subst(by["ST-S1-22"], "ST-S1-22 change", "ST-S1-22 note")
by["ST-S1-21"]["steps"] = [s.replace("ST-S1-21", "ST-S1-21") for s in by["ST-S1-21"]["steps"]]
for k in ("ST-S1-21", "ST-S1-22"):
    c = by[k]
    c["steps"] = [s if not s.startswith("Change one field") else "Type \"ST-S1-22 note\" at the end of the window's first text field." for s in c["steps"]]

# fold read-only steps into the previous result (Rule 136 point 5a)
def fold(key, idx):
    c = by[key]
    prev = c["expected"][idx - 1]["results"]
    prev += c["expected"][idx]["results"]
    del c["steps"][idx]
    del c["expected"][idx]
    for i, e in enumerate(c["expected"]):
        e["step"] = i + 1


# split bundled steps found by the check below ("X and Y" with two UI verbs)
def split(key, idx, a, ares, b):
    c = by[key]
    c["steps"][idx:idx + 1] = [a, b]
    c["expected"].insert(idx, {"step": 0, "results": ares})
    for i, e in enumerate(c["expected"]):
        e["step"] = i + 1

FIX = {
    ("ST-S1-06", "Open work order ST-S1-6-1 and expand its Customer card."): ("Open work order ST-S1-6-1.", ["Work order ST-S1-6-1 opens."], "Expand the Customer card."),
    ("ST-S1-08", "Click \"Edit Customer\" again and click the \"Ship To\" field."): ("Click \"Edit Customer\" again.", ["The Edit Customer window opens."], "Click the \"Ship To\" field."),
    ("ST-S1-09", "Click \"Edit Customer\" again and click the \"Ship To\" field."): ("Click \"Edit Customer\" again.", ["The Edit Customer window opens."], "Click the \"Ship To\" field."),
    ("ST-S1-10", "Click \"Edit Customer\" again and click the \"Ship To\" field."): ("Click \"Edit Customer\" again.", ["The Edit Customer window opens."], "Click the \"Ship To\" field."),
    ("ST-S1-11", "Click \"Edit Customer\" again and click the \"Ship To\" field."): ("Click \"Edit Customer\" again.", ["The Edit Customer window opens."], "Click the \"Ship To\" field."),
    ("ST-S1-13", "In another browser tab, open work order ST-S1-13 and expand its Customer card."): ("In another browser tab, open work order ST-S1-13.", ["Work order ST-S1-13 opens in the second tab."], "Expand the Customer card."),
    ("ST-S1-13", "In the second tab, reload work order ST-S1-13 and expand its Customer card."): ("In the second tab, reload the page.", ["Work order ST-S1-13 opens again."], "Expand the Customer card."),
    ("ST-S1-14", "Open work order ST-S1-14 and expand its Customer card."): ("Open work order ST-S1-14.", ["Work order ST-S1-14 opens."], "Expand the Customer card."),
    ("ST-S2-06", "Click \"Change\" again and click the \"Ship To\" field."): ("Click \"Change\" again.", ["The \"Ship To\" window opens."], "Click the \"Ship To\" field."),
    ("ST-S2-07", "Click \"Change\" again and click the \"Ship To\" field."): ("Click \"Change\" again.", ["The \"Ship To\" window opens."], "Click the \"Ship To\" field."),
    ("ST-S10-10", "Sign in as a user who can reach the other location, and open work order ST-S10-10-2's Customer card."): ("Sign in as a user who can reach the other location.", ["The app opens for that user."], "Open work order ST-S10-10-2."),
}
# ST-S10-10: after the split, add the Customer card step
# ST-S1-14 last step bundles three actions: rewrite it as three steps
c = by["ST-S1-14"]
j = c["steps"].index("Open the customer page of \"ST-S1-14 Shop\", click \"Edit Customer\" and click the edit icon of \"ST-S1-14 Yard\".")
c["steps"][j:j + 1] = ["Open the customer page of \"ST-S1-14 Shop\".", "Click \"Edit Customer\".", "Click the \"Ship To\" field.", "Click the edit icon of \"ST-S1-14 Yard\"."]
c["expected"][j:j + 1] = [{"step": 0, "results": ["The customer page opens."]}, {"step": 0, "results": ["The Edit Customer window opens."]},
                          {"step": 0, "results": ["The Ship To list opens."]}, {"step": 0, "results": ["Address 1 reads \"114 Orchard Road\"."]}]
for i, e in enumerate(c["expected"]):
    e["step"] = i + 1

for (k, s), (a, ares, b) in FIX.items():
    c = by[k]
    while s in c["steps"]:
        split(k, c["steps"].index(s), a, ares, b)
c = by["ST-S10-10"]
j = c["steps"].index("Open work order ST-S10-10-2.")
c["expected"][j]["results"] = ["Work order ST-S10-10-2 opens."]
c["steps"].insert(j + 1, "Expand the Customer card.")
c["expected"].insert(j + 1, {"step": 0, "results": ["The Ship To hint line still reads \"1010 Richter Street, Kelowna\"."]})
for i, e in enumerate(c["expected"]):
    e["step"] = i + 1

# ---------------- self-checks ----------------
BAN = [r"\{[A-Z][A-Za-z-]*\}", r"(?m)^\s*For example:", r"mark this test Blocked", r"setup not done", r"ask your QA lead",
       r"\bC\d{5,6}\b", r"\bnative\b", r"as described\b", r"looks right", r"the same style\b", r"as designed\b",
       r"Exact quotes", r"References from Design", r"\bFrom: ", r"\bSV-\d{4,5}\b", r"\bS\d{1,2}-[RNE]\d", r"\bVT-|\bKD-"]
NOMANUAL = r"automated check|manual tester cannot|cannot cause|cannot set up|request sent outside|only a request|a request from outside"
BUNDLE = r"\b(and|then) (click|press|pick|open|expand|confirm|type|tick|untick|reload|select|save)\b|, (click|pick|open|expand) "
fails, warn, nomanual = [], [], []
keys = collections.Counter(c["key"] for c in C)
for k, n in keys.items():
    if n > 1: fails.append(f"{k}: duplicate key")
names = collections.defaultdict(set)
for c in C:
    k = c["key"]
    if len(c["steps"]) != len(c["expected"]): fails.append(f"{k}: steps {len(c['steps'])} != expected {len(c['expected'])}")
    if [e["step"] for e in c["expected"]] != list(range(1, len(c["steps"]) + 1)): fails.append(f"{k}: expected step numbers")
    if any(not e["results"] for e in c["expected"]): fails.append(f"{k}: an empty result block")
    if len(c["title"]) > 80 or ";" in c["title"]: fails.append(f"{k}: title")
    if not c["automation"].startswith("AUTOMATION: "): fails.append(f"{k}: automation")
    tester = "\n".join([c["title"]] + c["preconditions"] + c["steps"] + [r for e in c["expected"] for r in e["results"]])
    if "AUTOMATION" in tester: fails.append(f"{k}: AUTOMATION text inside the case body (must appear once, last)")
    for b in BAN:
        m = re.search(b, tester)
        if m: fails.append(f"{k}: banned text {b!r}: …{tester[max(0, m.start() - 40):m.end() + 30]}…".replace("\n", " "))
    for s in c["steps"]:
        if re.search(BUNDLE, s) and not s.startswith(("Fill in", "Have ")):
            warn.append(f"{k}: possible two actions in one step: {s[:150]}")
    if re.search(NOMANUAL, tester, re.I) or c["automation"] in (lib.H_FAIL, lib.H_SERVER, lib.H_LOAD, lib.H_DATA, lib.H_OLD):
        nomanual.append(k)
    if c["held"] and not c["hold_reason"]: fails.append(f"{k}: held without a reason")
    if not c["preconditions"]: fails.append(f"{k}: no preconditions")
    if "Make sure" in tester and re.search(r"Make sure [^.]{0,120}\b(was created|is new|created today)\b", tester): fails.append(f"{k}: Make sure for a record this test makes")
    for nm in set(re.findall(r"ST-(?:S\d{1,2}|API|REL)-(\d+)", tester)):
        names[(re.search(r"ST-(S\d{1,2}|API|REL)", k).group(1), nm)].add(k)
for (st, nm), ks in names.items():
    if len(ks) > 1: fails.append(f"record names ST-{st}-{nm} shared by {sorted(ks)}")

for c in C:
    c["no_manual"] = c["key"] in nomanual

out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "DRAFTS-LIBRARY-2026-12-07.json")
json.dump(C, open(out, "w"), indent=1, ensure_ascii=False)
fold_count = collections.Counter(c["folder_path"].split(" > ")[-1] for c in C)
print(f"cases {len(C)} | held {sum(c['held'] for c in C)} | no-manual {len(nomanual)} | fails {len(fails)} | warnings {len(warn)}")
for f, n in fold_count.items(): print(f"  {n:3d}  {f}")
for f in fails: print("FAIL", f)
for w in warn: print("WARN", w)
sys.exit(1 if fails else 0)

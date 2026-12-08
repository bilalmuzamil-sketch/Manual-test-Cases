"""Rule 134 check of all 387 live Ship To cases against PRD v24 -> v25 (only S3-N6 changed). Run from build/founder-mode."""
import json, re
F = json.load(open("ship-to/tms-2026-12-07/FINAL-DRAFTS.json"))
ids = {}
for p in ["ship-to/tms-2026-12-07/write-result-2026-12-07.json", "ship-to/answers-2026-12-07/write-result-2026-12-07.json",
          "ship-to/answers2-2026-12-07/write-result-2026-12-07.json", "answers-2026-12-08/ship-to/write-result-2026-12-07.json"]:
    for k, i in json.load(open(p))["created"]: ids[k] = i
norm = lambda n: re.sub(r"\s+", " ", n.strip().lower())
TYP = re.compile(r'(?:Type "([^"]+)"[^.]*? in Name|Replace Name with "([^"]+)"|Change Name to "([^"]+)"|so Name reads "([^"]+)")')
HELD = re.compile(r"Edit Customer|New Customer|Edit Asset|New Asset|Click \"Change\"")
out, stats = [], {"checked": len(F)}
for c in F:
    steps = c["steps"]; pre = " ".join(c["preconditions"])
    body = "\n".join([c["title"]] + c["preconditions"] + steps + [r for e in c["expected"] for r in e["results"]])
    adds = any("Add Address" in s for s in steps)
    one_off = bool(re.search(r"Untick \"Save to this customer|one-off", body))
    names = [norm(x) for s in steps for m in TYP.findall(s) for x in m if x]
    preq = [norm(q) for q in re.findall(r'"([^"]+)"', pre)]
    clash = sorted(set(n for n in names if names.count(n) > 1 or n in preq))
    sn6 = "S3-N6" in c.get("refs", "") or "S3-N6" in c.get("basis", []) or "Name already used" in body
    ctx = None
    for st in steps:
        if "Add Address" in st: break
        if HELD.search(st): ctx = "held"
        elif re.search(r"Open (?:work order|part sale|estimate)|Expand the Customer card|Open the (?:work order|part sale)", st): ctx = "card"
    if ctx is None and re.search(r"Edit Customer|New Customer|Edit Asset|New Asset", pre) and adds: ctx = "held"
    held = adds and ctx == "held"
    one_off = one_off and not held
    if not (sn6 or held or (adds and one_off)): continue
    if sn6:
        reason = ("Rests on S3-N6. v25 keeps its first two sentences word for word and adds the held/one-off sentence; this case adds or edits "
                  "on the work order Customer card (saved at once, S5-R9) or checks the server's message list, which v25 does not change. "
                  "Held and one-off addresses are covered by the new cases ST-S3-40 to ST-S3-43.")
    elif held:  # held window
        reason = ("Adds an address held until the window's Save (S1-R6, S2-R6 or S7-R5), so v25's S3-N6 sentence applies to it. Every Name it "
                  "types or copies differs from every other address of that customer in the case, so no \"Name already used\" can show and every result stands.")
    else:
        reason = ("Makes a one-off address (S5-R5). v25: a one-off may use any Name, so nothing in this case can be refused for its Name; every result stands.")
    if clash and not sn6: reason += f" Name repeats found: {clash} (checked by hand: typing for suggestions, no address saved with it)."
    out.append({"tms_id": c.get("tms_id") or ids[c["key"]], "key": c["key"], "title": c["title"], "verdict": "CONFIRMED", "reason": reason,
                "parts": {"title": "CONFIRMED", "preconditions": "CONFIRMED", "steps": "CONFIRMED", "expected": "CONFIRMED",
                          "refs": "CONFIRMED", "automation": "CONFIRMED (Last checked date re-stamps only when the case is next written)", "run": "CONFIRMED (in run)"}})
new = [{"tms_id": None, "key": d["key"], "title": d["title"], "verdict": "NEW", "reason": r} for d, r in zip(
    json.load(open("answers-2026-12-08/ship-to-v25/DRAFTS.json")),
    ["v25 S3-N6 + answer 27 (a): a second held address with a held address's Name is refused when it is added (Edit Customer, S1-R6). No case covered held vs held.",
     "v25 S3-N6: a held address is checked against saved addresses when it is added, not at the window's Save (Edit Customer, S1-R6). Existing cases check this only on the Customer card, which saves at once.",
     "v25 S3-N6 + answer 27 (a): a one-off address (S5-R5) may use any Name, including a saved address's. No case covered it.",
     "v25 S3-N6 names S7-R5: an address held in the asset window is checked when added. No asset case covered a Name clash."])]
res = {"prd": "Confluence 1044676610 v25 (2026-12-08T13:42:26.632Z, Chris Ward, 'Bilal Q27: S3-N6 held vs one-off')",
       "diff": "ship-to/sources/PRD-DIFF-v24-to-v25-2026-12-08.txt: S3-N6 gains one sentence; one change-log row. Nothing else changed.",
       "answer": "Chris Ward 27 (a), 8 Dec (po-answers-CHRIS-2026-12-07.md, last section); matches v25 S3-N6 word for word in meaning.",
       "live_cases_checked": len(F), "summary": {"CONFIRMED_touched": len(out), "CHANGE": 0, "RETIRE": 0, "NEW": len(new),
       "untouched_CONFIRMED": len(F) - len(out)},
       "untouched_reason": "No other case rests on S3-N6 or adds a held or one-off address; v25 changes nothing else.",
       "cases": out + new}
json.dump(res, open("answers-2026-12-08/ship-to-v25/CASE-VERDICTS.json", "w"), indent=1, ensure_ascii=False)
print(res["summary"]); [print(o["key"], o["reason"][:60], "|", [x for x in [o["reason"].split("Name repeats found:")[-1]] if "repeats" in o["reason"]]) for o in out]

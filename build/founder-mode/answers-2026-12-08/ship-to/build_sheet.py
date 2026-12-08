#!/usr/bin/env python3
"""Ship To differences sheet, 8 Dec: apply SHEET-ROW-UPDATES.json (answer 4 changed, answer 26, PRD v24) to the 7 Dec evening values
(answers2-2026-12-07/t2.json, t3.json) and write t2.json / t3.json here. Draft keys -> TMS numbers from write-result."""
import json, re, os
H = os.path.dirname(os.path.abspath(__file__)); P = f"{H}/../../ship-to/answers2-2026-12-07"
W = dict(json.load(open(f"{H}/write-result-2026-12-07.json"))["created"])
ids = lambda s: re.sub(r"\s*\(draft keys?(; TMS number after the write)?\)", "", re.sub(r"\bST-(?:S\d+|D|REL)-\d+\b", lambda m: str(W.get(m.group(0), m.group(0))), s or ""))
t2 = json.load(open(f"{P}/t2.json")); t3 = json.load(open(f"{P}/t3.json"))
U = {r["findings_row"]: r for r in json.load(open(f"{H}/SHEET-ROW-UPDATES.json"))["rows"]}
F = {r[0]: r for r in t3[3:]}
R2 = [r for r in t2[4:] if len(r) > 1 and r[1].isdigit()]
# row 13
u = U[13]; ft = u["findings_tab"]; f = F["13"]
f[3] = ft["what_the_prd_and_other_sources_said"]; f[4] = ft["how_it_was_settled"]; f[5] = ids(ft["what_we_changed"])
f[6] = ft["what_the_update_protects_against"]; f[7] = ft["risk"]["new"]; f[8] = ft["kind_of_difference"]["new"]
g = next(r for r in R2 if r[1] == "13")
g[0] = u["new_group"]; g[3] = u["example"]; g[4] = u["what_the_prd_said"]; g[6] = u["how_settled"]
g[7] = u["if_only_prd"]["B row"]; g[8] = u["if_only_tech_plan"]["B row"]
g2 = list(g); g2[0] = u["second_tab2_row_group"]; g2[7] = u["if_only_prd"]["A row"]; g2[8] = u["if_only_tech_plan"]["A row"]
R2.append(g2)
# row 12
u = U[12]; g = next(r for r in R2 if r[1] == "12"); f = F["12"]
g[4] = g[4] + " " + u["what_the_prd_said_append"]; g[6] = g[6] + " " + u["how_settled_append"]; g[7] = g[7] + " " + u["if_only_prd_append"]
f[3] = f[3] + " " + u["what_the_prd_said_append"]; f[4] = f[4] + " " + u["how_settled_append"]; f[5] = ids(f[5] + " " + u["what_we_changed_append"])
# row 14
u = U[14]; g = next(r for r in R2 if r[1] == "14"); g[6] = g[6] + " " + u["how_settled_append"]; F["14"][4] = F["14"][4] + " " + u["how_settled_append"]
for r in R2:
    for i, c in enumerate(r): r[i] = ids(c)
for r in F.values():
    for i, c in enumerate(r): r[i] = ids(c)
R2.sort(key=lambda g: ("ABCD".index(g[0][0]), int(g[1])))
cnt = {k: [g[1] + (" (partly)" if "partly" in g[0] else "") for g in R2 if g[0][0] == k] for k in "ABCD"}
names = {"A": "A. Chris kept the PRD's description", "B": "B. Chris updated the PRD to match what the engineers built",
         "C": "C. The tech plan covered a detail the PRD did not mention", "D": "D. Same meaning in both, or our own test case needed correcting"}
tot = " ".join(f"{names[k]}: {len(v)} ({', '.join(v)})." for k, v in cnt.items())
nb, nc, na = len(cnt["B"]), len(cnt["C"]), len(cnt["A"])
t2n = t2[:4] + R2 + [[""] * 9, ["Totals", "", tot, "", "", "", "", f"Using only PRD version 21: {nb} places where the agreed behaviour would have been reported as a bug (group B) and {nc} built behaviours without a case (group C).", f"Using only the tech plan: {na} places where the cases would not have checked the agreed behaviour (group A); none waiting on Chris."]]
t2n[1] = [t2n[1][0].replace("PRD versions 22 and 23", "PRD versions 22, 23 and 24")]
t3[1] = [t3[1][0].replace("versions 21, 22 and 23 (7 Dec 2026)", "versions 21 to 24 (7-8 Dec 2026)").replace("(questions 1-25, 7 Dec 2026)", "(questions 1-26, 7-8 Dec 2026)")]
json.dump(t2n, open(f"{H}/t2.json", "w"), ensure_ascii=False); json.dump(t3, open(f"{H}/t3.json", "w"), ensure_ascii=False)
left = [c for r in t2n + t3 for c in r if re.search(r"\bST-[A-Z0-9]+-\d+", c)]
risk = {k: [r[0] for r in t3[3:] if r[7] == k] for k in ["High", "Medium", "Low"]}
print("rows tab2", len(R2), {k: len(v) for k, v in cnt.items()}, "unmapped", left[:2], "risk", {k: len(v) for k, v in risk.items()}, risk["Medium"])

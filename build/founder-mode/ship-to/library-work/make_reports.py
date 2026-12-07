"""Writes CODE-COVERAGE-2026-12-07.md and TICKET-LEDGER.json from the library (worker A, 7 Dec 2026)."""
import json, re, collections, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
prd = open(f"{H}/sources/CONFLUENCE-1044676610-v21-read-2026-12-07.md").read()
D = json.load(open(f"{H}/DRAFTS-LIBRARY-2026-12-07.json"))
codes = list(dict.fromkeys(re.findall(r"\*\*(S\d+-[RNE]\d+a?):\*\*", prd)))
text = {}
for m in re.finditer(r"\*\*(S\d+-[RNE]\d+a?):\*\*\s*(.+)$", prd, re.M):
    text[m.group(1)] = re.sub(r"\\", "", m.group(2)).strip()
M = collections.defaultdict(list)
for c in D:
    for t in set(re.findall(r"S\d+-[A-Z]+\d+a?", c["refs"])) | set(c["basis"]):
        M[t].append(c["key"] + ("*" if c["held"] else ""))
NOT = {"S14-R3": "Not testable by hand: a statement about the release process (no AccountingHub change and no sign-off). ST-S14-01, ST-S14-02 and ST-S14-04 show AccountingHub working unchanged."}
LAB = {
 "S1-EH1": "Story 1 Error Handling: Counter Sale refusal message", "S1-EH2": "Story 1 Error Handling: save fails, error toast, window stays open",
 "S2-EH1": "Story 2 Error Handling: save fails", "S3-EH1": "Story 3 Error Handling: server refusal messages (six)",
 "S4-EH1": "Story 4 Error Handling: tax without permission", "S4-EH2": "Story 4 Error Handling: tax deleted meanwhile",
 "S5-EH1": "Story 5 Error Handling: save fails, field keeps previous value", "S6-EH1": "Story 6 Error Handling: suggestions cannot load",
 "S7-EH1": "Story 7 Error Handling: asset pointed at another customer's address", "S13-EH1": "Story 13 Error Handling: failed sync, Unexported report",
 "S3-FF": "Story 3 form factor: one column on phones, stacked footer buttons", "S5-FF": "Story 5 form factor: same card on phones", "S6-FF": "Story 6 form factor: tap does what click does",
 "S5-PRE": "Story 5 prerequisites: which permission changes a part sale's Ship To; Open statuses", "S10-PRE": "Story 10 prerequisite: Open documents in any location",
 "M1": "Feedback M1", "M2": "Feedback M2 (wording rules)", "M3": "Feedback M3", "Delete": "Feedback Delete", "Close": "Feedback Close", "Own": "Feedback Own",
 "Field-dup": "Feedback Field: Already saved as", "Server": "Feedback Server rows", "Tax-perm": "Feedback Tax: permission", "Tax-deleted": "Feedback Tax: deleted meanwhile",
 "Counter": "Feedback Counter", "Asset": "Feedback Asset", "Toast": "Feedback Toast (both texts)", "Hint": "Feedback Hint", "Picker": "Feedback Picker (both texts)",
 "REL-1": "Release day: Ship To on every Customer card", "REL-2": "Release day: Ship To in New/Edit Customer", "REL-3": "Release day: Ship To in New/Edit Asset",
 "REL-4": "Release day: Sales Tax report column, blank", "REL-5": "Release day: country picker new search in six windows", "REL-6": "Release day: close prompt only on change",
 "REL-NOMIGRATE": "Release day: nothing migrated, every document This customer",
 "BC-UNCHANGED": "Business case: a shop that never sets a Ship To sees everything as before", "GOAL-4": "Goal 4 (same)",
 "KD-PERM": "Key decision: Permissions", "KD-FORM": "Key decision: form windows never close on a click outside", "KD-PREC": "Key decision: tax precedence",
 "KD-TAX-ALWAYS": "Key decision: a Ship To always applies its tax", "KD-QB": "Key decision: QuickBooks never changes ShopView's tax", "KD-AH": "Key decision: AccountingHub unchanged",
 "INT-QB": "Feature overview: QuickBooks", "INT-AH": "Feature overview: AccountingHub", "INT-PORTAL": "Feature overview: customer portal", "INT-API": "Feature overview: Public API",
 "STATE-CHANGE": "State table: Change Customer when Invoiced", "STATE-DELETE": "State table: delete a used address", "STATE-EDIT": "State table: edit a used address, Invoiced never changes",
 "STATE-INVOICE": "State table: create the invoice keeps a copy", "STATE-REVERSE": "State table: reverse makes the Ship To changeable", "STATE-SPLIT": "State table: split copies", "STATE-REOPEN": "State table: reopen copies",
 "T-OPEN": "Terminology: Open / Invoiced statuses (Declined is Open, Paid is Invoiced)",
 "OOS-AHMANUAL": "Out of scope: AccountingHub manual invoices", "OOS-CLOSE": "Out of scope: other windows keep today's close behaviour (SV-13523)", "OOS-DROPSHIP": "Out of scope: purchase orders (drop ship)",
 "OOS-LISTS": "Out of scope: Work Orders list, Board View, Tech View", "OOS-PORTAL": "Out of scope: Ship To shown in the portal", "OOS-PORTALSET": "Out of scope: portal users set a Ship To",
 "OOS-STATEMENTS": "Out of scope: statements", "L-21": "Lesson L-21 stress data (long names, no spaces, special characters)", "R116": "Rule 116 rounding to the cent",
 "VT-SV-13851": "Verification task SV-13851 statement not in the PRD (question 9)", "VT-SV-13852": "Verification task SV-13852 statement not in the PRD (question 5)",
 "VT-SV-13853": "Verification task SV-13853 statement not in the PRD (question 6)", "VT-SV-13854": "Verification task SV-13854 statements not in the PRD (questions 3, 4)",
 "VT-SV-13856": "Verification task SV-13856 statement not in the PRD (question 7)", "ENG-SV-13636": "Story SV-13636 engineering note not in the PRD (question 11)",
}
L = ["# Ship To — PRD code coverage (worker A, 7 Dec 2026)", "",
     "Source: PRD \"Ship To\", Confluence 1044676610 v21 (4 Dec 2026, Chris Ward), read in full 7 Dec 2026. Library: `DRAFTS-LIBRARY-2026-12-07.json`.",
     "A key marked * is held (AUTOMATION: HOLD). Keys come from each draft's References field and its internal basis list.", "",
     f"**{len(codes)} numbered PRD codes: {sum(1 for c in codes if c in M)} have at least one draft; {sum(1 for c in codes if c not in M)} is not testable by hand (reason below).**", "",
     "## Numbered requirements", "", "| Code | Requirement (PRD, start) | Drafts |", "|---|---|---|"]
for c in codes:
    L.append(f"| {c} | {text.get(c, '')[:110].replace('|', '/')}{'…' if len(text.get(c, '')) > 110 else ''} | {', '.join(sorted(set(M[c]))) if c in M else 'NOT TESTABLE BY HAND: ' + NOT[c]} |")
L += ["", "## Un-numbered PRD items (Error Handling, form factor, User Feedback rows, release day, Key Decisions, state table, terminology, out of scope)", "",
      "| Item | What | Drafts |", "|---|---|---|"]
for k, v in LAB.items():
    L.append(f"| {k} | {v} | {', '.join(sorted(set(M.get(k, []))))} |")
L += ["", "## Parts of a requirement a tester cannot check by hand (case kept, part not asserted)", "",
      "- S6-R5 \"250 milliseconds after typing stops\": the steps say \"wait a moment\"; the exact delay is a developer or automated check.",
      "- S6-R2 \"the list is 320px wide\": not measurable without tools; left to worker B's design cases (the look). ST-S6-02 checks the \"…\" and the wrapping tax line.",
      "- S4-R2 \"a Ship To tax that still exists\": needs a tax deleted while a document's Ship To uses it; S9-E1 blocks that on Open documents and the PRD does not say whether an invoiced document's tax can be deleted. Not asserted.",
      "- S11-R3 \"thin gray border\" and other looks of the boxes: asserted in plain words in ST-S11-01; the exact look is worker B's design cases.",
      "- Assumptions (90% use \"This customer\"; 15 or more saved addresses; set at a desk): not requirements, no case.",
      "- Out of scope with nothing to see (tax lookups, a per-location tax switch, shipping charges, carriers, tracking, a Shipped status): no case; absence of a feature that never existed has no screen to check.", "",
      "## Cases a manual tester cannot run (kept with AUTOMATION: HOLD, flag no_manual = true)", ""]
for c in D:
    if c["no_manual"]:
        L.append(f"- {c['key']} — {c['title']} — {c['automation'].replace('AUTOMATION: HOLD - ', '')}")
L += ["", "## Cases held on a PO question", ""]
for c in D:
    if c["held"] and "question" in c["automation"]:
        L.append(f"- {c['key']} — {c['title']} — {c['automation'].replace('AUTOMATION: HOLD - ', '')}")
L += ["", "## Cases that run on production after the release", ""]
for c in D:
    if c["automation"].startswith("AUTOMATION: HOLD - runs on production"):
        L.append(f"- {c['key']} — {c['title']}")
open(f"{H}/CODE-COVERAGE-2026-12-07.md", "w").write("\n".join(L) + "\n")

# ---- ticket ledger
J = open(f"{H}/sources/JIRA-SV-13430-tickets-2026-12-07.md").read()
rows = re.findall(r"^## (SV-\d+) — (.+)\n- Type: (.+?) \| Status: (.+?) \| Created: .+? \| Updated: (.+?) \| Parent", J, re.M)
keys_by_ticket = collections.defaultdict(list)
for c in D:
    for t in re.findall(r"SV-\d+", c["refs"]):
        keys_by_ticket[t].append(c["key"])
NOTE = {
 "SV-13430": ("ASKED", "Epic description says each saved address carries its tax \"by default (checkbox)\"; PRD v21 has no checkbox (a Ship To always applies its tax). Question 1. Cases follow the PRD."),
 "SV-13851": ("ASKED", "Backend checks quoting tech plan Phase 1; checks agree with the PRD except: other organizations' customers never suggested (question 9) and \"addresses at this customer's own locations\" left out (question 10). Short-code State/Province stored as full name is not visible except through the log and report texts, which the cases already assert."),
 "SV-13852": ("ASKED", "Agrees with the PRD (Counter Sale case added: ST-S8-16; tax held only by a saved address can be deleted: ST-S4-07, ST-S9-10) except \"the log's search finds the entry\", not in the PRD (question 5, ST-S12-10 held)."),
 "SV-13853": ("ASKED", "Agrees with the PRD except \"a VIN change and both merge paths keep the right Ship To\" (question 6, ST-S7-19 held)."),
 "SV-13854": ("ASKED", "Adds \"the no-charge document\" to the printed documents and \"invoice and credit rows\" in the Sales Tax report (questions 3 and 4; ST-S11-23 and ST-S12-11 held). Reverse and re-invoice carries the current Ship To: ST-S11-15."),
 "SV-13855": ("COVERED", "Same six country pickers as the PRD release-day list; close prompt; ZIP/postal formatting. The \"dialogs pattern doc\" line is internal (no case)."),
 "SV-13856": ("ASKED", "Agrees with the PRD except: Taxes \"disabled, with no suggestion\" without the permission (question 7, ST-S4-10 held) and Contact Phone \"plain for other countries\" (question 8, cases follow the PRD)."),
 "SV-13857": ("ASKED", "Agrees with the PRD except \"the field is hidden without Customers edit\" in New/Edit Customer, where the PRD says the window does not open (question 12; ST-S1-23 follows S1-N1)."),
 "SV-13858": ("COVERED", "Work Order Log, Sales Tax report, Print Work Order: agrees with the PRD."),
 "SV-13632": ("NEW-CASES", "Story text identical to PRD Story 6. Engineering note (filter before capping to 5) agrees with S6-R7/S6-N2; ST-S6-07 and ST-S6-20 would catch it."),
 "SV-13635": ("NEW-CASES", "Story text identical to PRD Story 9. Engineering note (an unused tax override on the API) agrees with S9-R1; no screen sends it."),
 "SV-13636": ("ASKED", "Story text identical to PRD Story 10, new cases written. Engineering notes: deleted customer's saved addresses left behind (question 11, ST-S6-26 held); M2 query speed (no tester-visible behaviour)."),
 "SV-13637": ("NEW-CASES", "Story text identical to PRD Story 11. Engineering note (print same-address check must compare field by field) agrees with S11-N2; ST-S11-18 and ST-S11-19 would catch it."),
 "SV-13638": ("NEW-CASES", "Story text identical to PRD Story 12. Engineering note (full province/state name server-side) agrees with S12-R4; ST-S12-06 and ST-S12-07."),
 "SV-13639": ("NEW-CASES", "Story text identical to PRD Story 13. QA note: retest Automated Sales Tax in the QA QuickBooks company before release: ST-S13-07, ST-S13-08."),
 "SV-2353": ("COVERED", "Older request (shipping address on the customer); fixed by the epic. Covered by the saved Ship To address cases (Stories 1, 2, 5)."),
 "SV-5196": ("NO-CASE", "Asks for separate Bill To and Ship To CUSTOMERS; PRD Key Decision: a Ship To is an address, not a second customer. The Bill To half belongs to SV-12289. Ship To address cases cover what this PRD delivers."),
 "SV-5402": ("NO-CASE", "Asks for automatic tax by address; PRD puts tax lookups out of scope (the shop picks its own tax per address). Covered only as the per-address tax cases (Stories 4, 8, 9)."),
 "SV-5610": ("NO-CASE", "Same as SV-5196 (Ship To as a customer, accounting mapping); out of this PRD's scope; Bill To epic SV-12289 owns the payer half."),
 "SV-7825": ("COVERED", "Delivery address on part sales: Story 5/6/11/13 part sale cases. Shipping status, carrier and tracking are out of scope in the PRD."),
 "SV-12289": ("NO-CASE", "Bill To epic, which Ship To builds on; its own suite (TMS folder 10000025). No Bill To behaviour is duplicated here; the Ship To print cases use Bill To's blocks."),
 "SV-13523": ("COVERED", "Follow-up ticket for the other ~130 windows; this PRD keeps them as today: ST-REL-13."),
}
ledger = []
for k, summ, typ, st, upd in rows:
    out, note = NOTE.get(k, ("NEW-CASES", "Story text identical to its PRD story (all requirement and error lines compared by script)."))
    ledger.append({"ticket": k, "updated": upd, "summary": summ, "type": typ, "status": st, "outcome": out,
                   "draft_keys": sorted(set(keys_by_ticket.get(k, []))), "note": note})
json.dump({"project": "Ship To", "epic": "SV-13430", "swept": "2026-12-07", "prd_version_handled": 21,
           "query": "key in (SV-13430) OR parent = SV-13430 OR parent in (SV-13627..SV-13641); plus linked SV-2353, SV-5196, SV-5402, SV-5610, SV-7825, SV-12289, SV-13523",
           "tickets": ledger}, open(f"{H}/TICKET-LEDGER.json", "w"), indent=1, ensure_ascii=False)
print(len(codes), "codes;", len(ledger), "tickets;", collections.Counter(r["outcome"] for r in ledger))

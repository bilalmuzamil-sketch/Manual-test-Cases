#!/usr/bin/env python3
"""Bill To, 2 Dec 2026: apply Chris Ward's answers (PRD v22) to the named set and draft the new cases.
Reads tms-2026-12-01/FINAL-DRAFTS.json (+ write-result for created ids) and NAMED-SET-2026-12-02.json; writes UPDATE-2026-12-02.json.
Draft only: nothing is written to TMS. Run: python3 build_update.py"""
import json, os, re, copy, sys
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(H, "..", "tms-2026-12-01")
AUTO = "AUTOMATION: Not available on Build to test Yet - Last checked 12/2/2026"
REL_HOLD = "AUTOMATION: HOLD - runs on production after the Bill To release, against an invoice made before it"
D = json.load(open(f"{T}/FINAL-DRAFTS.json"))
created = dict(json.load(open(f"{T}/write-result-2026-12-01.json"))["created"])
NS = json.load(open(f"{H}/NAMED-SET-2026-12-02.json"))
IDX = {}
for c in D:
    t = c.get("tms_id") or created.get(c["key"])
    if t: IDX[str(t)] = c
PICS = {}
for c in D:
    for p in c.get("pictures") or []: PICS.setdefault(p.split("/")[-1], p)
def pics(*names): return [PICS[n] for n in names]
def E(*steps): return [{"step": i, "results": list(r)} for i, r in enumerate(steps, 1)]
FP = "Founder Mode (September 2026) > Bill To > "
SEC = {}
for c in D: SEC.setdefault(c["folder_path"], c["section_id"])

A = {  # Chris Ward's answers, 2 Dec 2026 (sheet 1o55Q5O5..., column E), and the PRD v22 code that states each
 "Q1": 'Q1 (Chris 1): "(a) The button needs both permissions. Missing either one, the message shows with no button." PRD v22 S5-N1, S5-N2.',
 "Q2": 'Q2 (Chris 2): "(b) Nothing. The customer is not paying, so its own Credit Hold does not apply (S7-N1, S7-R11). If the Bill To on the invoice is on Credit Hold, the banner reads as today." PRD v22 S7-N4.',
 "Q3": 'Q3 (Chris 3): "(a) The payer, the same as on a work order. Part sales use the same status card." PRD v22 S7-R11.',
 "Q4": 'Q4 (Chris 4): "(a) As the spec: \\"(this customer)\\" first, then every customer A to Z, with the current Bill To in its A to Z place. Test with a Bill To inside the first 50 names." PRD v22 S3-R3 (adds: listed second when not among the first 50 matches).',
 "Q5": 'Q5 (Chris 5): "As built, which is neither (a) nor (b): with permission, the red message shows only its action button (\\"Go To Invoice\\" or \\"Open Deposits\\"), no Close. Without permission, the same red message shows with the standard close button every error message has. Both fade after 10 seconds." PRD v22 section 8 intro.',
 "Q6": 'Q6 (Chris 6): "(a) Keep Cancel and Save, as drawn." PRD v22 S1-R4.',
 "Q7": 'Q7 (Chris 7): "(a) Cancel, Remove, as drawn." PRD v22 S12-R4, D8.',
 "Q9": 'Q9 (Chris 8): "(b) Show \\"...\\" and the full name on hover or tap." PRD v22 S3-R10.',
 "Q10": 'Q10 (Chris 9): "(a) Sideways scrolling inside the table at 1440 is fine when the Bill To column shows. Check that the page itself never scrolls sideways." Sheet only (not in PRD v22).',
 "Q12": 'Q12 (Chris 10): "(a) As drawn. It is the app\'s standard search list, the same as the Customer and Asset fields. Check that the whole list is readable and clickable." Sheet only (not in PRD v22).',
 "Q13": 'Q13 (Chris 11): "(a) As drawn: where today\'s Credit Hold banner already sits (under the tab bar, above the lines or the document). Part sales: Finance tab." PRD v22 S7-R6.',
 "Q19": 'Q19 (Chris 12): "(a) The same format as the Bill To block, per S8-R3. A developer fixes the Customer block; the design pictures will be retaken." PRD v22 S8-R3 (unchanged).',
 "Q21": 'Q21 (Chris 13): "(a) X\'s name. The invoice still bills X (S5-R1a). After Reverse, the field shows the work order\'s Bill To." PRD v22 S5-R1a.',
 "Q22": 'Q22 (Chris 14): "When someone else is billed, saving Edit Work Order asks: \\"Are you sure you want to save this work order? The Bill To customer, [Bill To], is on Credit Hold and the work order will not be able to be invoiced.\\" When the customer pays for itself, today\'s words stay." PRD v22 S7-R5b, N3.',
 "Q23": 'Q23 (Chris 15): "(b) New reason once the invoice is marked as exported: \\"Invoice [number] was marked as exported, so this payment is not sent automatically. Export it or mark it as exported.\\"" PRD v22 S17-R4b, Q3.',
 "Q24": 'Q24 (Chris 16): "(c) Billed to someone else, deposit applied, no payment: the \\"Warning\\" window reads \\"This invoice has a deposit from [Bill To] applied. Reverse the deposit before reversing.\\" with \\"Open Deposits\\" and \\"Close\\" (new message M7; same permissions as Open Payments). If a payment is also applied, M6 shows. A self-billed invoice stays as today." PRD v22 S11-R5a, M7.',
 "Q25": 'Q25 (Chris 17): "(a) Never split. The province or state and the postal or ZIP code always stay together on one line, in every address block, modern and legacy." PRD v22 S8-R3a.',
 "Q26": 'Q26 (Chris 18): "(a) Intended. It becomes the 9th change on the release day list." PRD v22 Release day, 9th item (S10-R4).',
 "Q27": 'Q27 (Chris 19): "(b) Accept the payment. While invoiced, the invoice\'s Bill To counts (as for the locked field, S5-R1a), and it did not change." PRD v22 S16-R7.',
}

OUT = []; DONE = set()
def confirm(tid, reason):
    c = IDX[tid]; DONE.add(tid)
    OUT.append({"key": c["key"], "tms_id": int(tid), "action": "confirmed", "reason": reason})
def update(tid, why, release=False, **f):
    old = IDX[tid]; c = copy.deepcopy(old); DONE.add(tid)
    c.update(f); c["action"] = "update"; c["tms_id"] = int(tid); c["key"] = tid if old["key"].isdigit() else old["key"]
    c["automation"] = f.get("automation", AUTO); c["held"] = f.get("held", False)
    if release:
        c["note"] = ((old.get("note") or "") + " Released from hold on 2 Dec 2026 on Chris Ward's answer (see why); marker updated.").strip()
    c["why"] = why
    c["parts"] = {p: ("CHANGED" if json.dumps(old.get(p), ensure_ascii=False) != json.dumps(c.get(p), ensure_ascii=False) else "CONFIRMED")
                  for p in ("title", "preconditions", "steps", "expected", "automation", "refs", "pictures", "held")}
    c["parts"]["checked_against"] = "PRD v22 (Confluence 1003585538, 2026-12-02) and Chris Ward's answers of 2 Dec 2026"
    if release: c["released_from_hold"] = True
    OUT.append(c)
def delete(tid, why):
    c = copy.deepcopy(IDX[tid]); DONE.add(tid)
    c["action"] = "delete"; c["tms_id"] = int(tid); c["why"] = why; OUT.append(c)
def create(key, folder, why, **f):
    c = {"key": key, "action": "create", "tms_id": None, "folder_path": FP + folder, "section_id": SEC[FP + folder]}
    c.update(f); c.setdefault("automation", AUTO); c.setdefault("held", False); c.setdefault("source_batch", "U"); c["why"] = why
    OUT.append(c)
R = lambda tid: IDX[tid]

# ---------------- Q6 S1-R4 Cancel + Save ----------------
c = R("10000626")
update("10000626", A["Q6"] + " This is the PRD-version case for S1-R4: the window's buttons now read Cancel and Save.",
       expected=E(c["expected"][0]["results"],
                  [c["expected"][1]["results"][0],
                   'The window has a "Bill Invoices To" field showing "BT-S1-1 Payer", and two buttons, "Cancel" and "Save".']))
confirm("10000628", "Still right on v22: checks S1-R4's searchable field and S1-R5's first option; it says nothing about the buttons, and the current pick is typed into view (S3-R3 is the work order field).")
confirm("10000629", "Still right on v22: S1-R5, S1-R7, S1-N1, S1-N4 unchanged; no button list is asserted.")
confirm("10000630", "Still right on v22: S1-R6, S3-R6, S3-R8 unchanged.")
confirm("10001726", "Still right on v22: a layout case for long names; \"opens with its Save button\" is still true with Cancel beside it (Cancel and Save are checked in 10000626 and 10005422).")
confirm("10005311", "Still right on v22: S1-N5 unchanged.")
confirm("10005363", "Still right on v22 and the design: the blue Save at the bottom right is as drawn; the Cancel button beside it is checked by the released design case 10005422.")
c = R("10005422")
update("10005422", A["Q6"] + " The design's side won: held design-version case released (Rule 130), marker updated.", release=True,
       expected=E(['The window\'s buttons read "Cancel" (grey) then "Save" (blue), left to right, as in the picture.']),
       refs="SV-12303 (S1-R4)")

# ---------------- Q4 S3-R3 list order ----------------
confirm("10000644", "Still right on v22: the Edit Customer list keeps the current pick in its A to Z place, which is what S3-R3 now says for the work order field too.")
c = R("10000659")
update("10000659", A["Q4"] + " The A to Z place of the current Bill To is now checked by the released 10005313 (split from this case), so the three extra customers this case kept but never used are dropped (Rule 137); the case still checks that the field names the payer and that the payer is in the list.",
       preconditions=[c["preconditions"][0],
                      'Have two customers created for this test: "BT-S3-3 Shop" and "BT-S3-3 Zulu Payer". "BT-S3-3 Shop" has an asset, "BT-S3-3 Unit".',
                      c["preconditions"][2]])
confirm("10000660", "Still right on v22: the list starts with (this customer), sorts A to Z and narrows by typing; no current pick is involved (the work order bills itself).")
confirm("10000661", "Still right on v22: the work order bills itself, so the new \"listed second\" sentence of S3-R3 does not apply; the first-50 limit is unchanged.")
confirm("10000674", "Still right on v22: S3-R9 unchanged; the payer is typed into view.")
confirm("10000739", "Still right on v22: \"(this customer) first and the payer highlighted\" holds whether the payer is in its A to Z place or listed second; the banner position is not asserted.")
confirm("10005359", "Still right on v22: Edit Customer list keeps the current pick in its A to Z place.")
confirm("10005372", "Still right on v22: the search keeps (this customer) first and never shows an empty list.")
confirm("10005387", "Still right on v22: only (this customer) first is asserted.")
c = R("10005313")
update("10005313", A["Q4"] + " The PRD's side (a) won: held case released and rewritten to the ruling, using a Bill To inside the first 50 names as Chris asked. Records renamed \"BT-S3-20 Ref …\" so the typed search matches the four other customers and not the work order's own customer.", release=True,
       title="The current Bill To keeps its A to Z place in the Bill To list",
       preconditions=[c["preconditions"][0],
                      'Have five customers created for this test: "BT-S3-20 Shop", "BT-S3-20 Ref Alpha", "BT-S3-20 Ref Bravo", "BT-S3-20 Ref Charlie" and "BT-S3-20 Ref Zulu Payer", so three customers sort before the payer. "BT-S3-20 Shop" has an asset, "BT-S3-20 Unit". No other customer\'s name contains "BT-S3-20 Ref".',
                      'Have an Estimate work order for "BT-S3-20 Shop" on "BT-S3-20 Unit" with "BT-S3-20 Ref Zulu Payer" picked as its Bill To (work order BT-S3-20).'],
       steps=["Open work order BT-S3-20.", "Expand the Customer card.", 'Click the "Bill To" field.', 'Type "BT-S3-20 Ref".'],
       expected=E(['Work order BT-S3-20 opens for "BT-S3-20 Shop".'],
                  ['The "Bill To" field reads "BT-S3-20 Ref Zulu Payer".'],
                  ['The list opens with "BT-S3-20 Shop (this customer)" first.'],
                  ['The list shows "BT-S3-20 Shop (this customer)" first, then "BT-S3-20 Ref Alpha", "BT-S3-20 Ref Bravo", "BT-S3-20 Ref Charlie" and "BT-S3-20 Ref Zulu Payer", in that order.',
                   'The current Bill To, "BT-S3-20 Ref Zulu Payer", sits in its A to Z place at the end, not moved up to second.']),
       refs="SV-12305 (S3-R3)")
delete("10005420", A["Q4"] + " Design-version case \"Bill To list puts the current Bill To second\": the design lost (the current Bill To keeps its A to Z place; it is listed second only when it is not among the first 50 matches, checked by the new case NEW-D2-01). Delete with the QA lead's go-ahead (Rule 130).")

# ---------------- Q10 asset column ----------------
for t in ("10000813", "10000816", "10000825"):
    confirm(t, "Still right on v22: Story 14 unchanged; the case does not judge sideways scrolling at 1440 pixels.")
confirm("10001742", "Still right: checks that headings stay put and long names stay in their cells; the page-never-scrolls-sideways check from answer Q10 is the new case NEW-D2-11.")
for t in ("10005416", "10005417", "10005418"):
    confirm(t, "Still right on v22: the Bill To column's place and presence are unchanged; no sideways-scroll judgement.")
confirm("10005431", "Still right: released 1 Dec 2026 on the tech plan's answer; nothing in v22 or the 2 Dec answers touches the Invoices tab Customer column.")
confirm("10005432", "Still right: released 1 Dec 2026 on the tech plan's answer (D9); unchanged by v22.")
c = R("10005425")
update("10005425", A["Q10"] + " The design's side won: held design-version case released (Rule 130); a step to scroll the table is added so the tester sees the hidden columns come into view inside the table.", release=True,
       title="Design: With a Bill To column the asset table scrolls sideways at 1440",
       steps=['Open the page of asset "BT-D-72 Unit".', "Scroll the Work Orders table to its right end."],
       expected=E(["A \"Bill To\" column shows after Customer, and the last columns run past the table's right edge (the Total Price header shows only its first letter), as in the picture."],
                  ['The table scrolls sideways inside itself and the "Total Price" header shows in full.']),
       refs="SV-12316 (S14-R6)")

# ---------------- Q5 toast Close / Q1 permissions ----------------
c = R("10000695")
update("10000695", A["Q5"] + " As-built answer goes into the PRD-version case: the toast with the button has no Close.",
       expected=E(*[b["results"] for b in c["expected"][:3]],
                  ['An error toast shows "Invoiced. Reverse the invoice to change who\'s billed." with a "Go To Invoice" button. No customer list opens.',
                   'The toast has no "Close" button: "Go To Invoice" is its only button.'],
                  *[b["results"] for b in c["expected"][4:]]))
confirm("10000698", "Still right on v22: the part sale toast offers Go To Invoice; the no-Close detail is checked on the same toast in 10000695.")
confirm("10000699", "Still right on v22, left word for word (a KEEP case in Vladimir's words): the no-Close detail is checked on the same toast in 10000695.")
c = R("10000700")
update("10000700", A["Q5"] + " As-built answer goes into the PRD-version case: the deposit toast with the button has no Close.",
       expected=E(*[b["results"] for b in c["expected"][:3]],
                  ['An error toast shows the same words with an "Open Deposits" button. No customer list opens.',
                   'The toast has no "Close" button: "Open Deposits" is its only button.'],
                  *[b["results"] for b in c["expected"][4:]]))
confirm("10000704", "Still right on v22: checks the part sale wording of the deposit message; the no-Close detail is checked on the same toast in 10000700.")
CLOSE = "The toast has the same close button as the app's other error messages."
for t, n in (("10000709", "BT-S5-8"), ("10000710", "BT-S5-9"), ("10000712", "BT-S5-11")):
    c = R(t)
    ex = copy.deepcopy(c["expected"]); ex[2]["results"].append(CLOSE)
    update(t, A["Q1"] + " " + A["Q5"] + " The PRD's side won on Q1 (missing either permission hides the button): held case released (Rule 130), and the Q5 answer adds the standard close button.", release=True,
           expected=ex, refs=c["refs"])
c = R("10000711")
update("10000711", A["Q5"] + " Without the button's permissions the toast carries the app's standard close button and fades after 10 seconds, not 3 (a click, not a server refusal); two wait steps check the timing.",
       steps=c["steps"] + ["Wait 5 seconds without clicking anything.", "Wait 5 more seconds without clicking anything."],
       expected=E(*[b["results"] for b in c["expected"][:2]],
                  c["expected"][2]["results"] + [CLOSE],
                  ["The toast is still showing, 5 seconds after it appeared."],
                  ["The toast has faded away by itself."]))
for t, r in (("10000713", "S5-N3 (a user who cannot change the Bill To) is not what answer Q5 names; the case asserts no close control either way."),
             ("10000714", "S5-N3 (a user who cannot change the Bill To) is not what answer Q5 names; the case asserts no close control either way."),
             ("10000715", "S5-E1 refusal with Go To Invoice: still right; the no-Close detail is checked in 10000695."),
             ("10000716", "S5-E2 refusal with Open Deposits: still right; the no-Close detail is checked in 10000700."),
             ("10000717", "S5-E3: still right on v22."),
             ("10000718", "Phone tap, no AP/AR access: still right on v22 (missing one permission hides the button, as answer Q1 says)."),
             ("10001733", "Layout of long names in the list and toast: still right; it asserts every toast button fully visible, whatever they are."),
             ("10005315", "Missing both permissions: still right on v22 (S5-N1)."),
             ("10005316", "Missing both permissions: still right on v22 (S5-N2)."),
             ("10005384", "Design case for the no-button toast: still right; it asserts only that Open Deposits is absent."),
             ("10005385", "Phone design case: still right; it asserts only that Open Deposits is absent.")):
    confirm(t, "Still right on v22. " + r)
for t, btn in (("10005381", "Go To Invoice"), ("10005383", "Open Deposits")):
    c = R(t); ex = copy.deepcopy(c["expected"])
    ex[0]["results"].append(f'There is no "Close" button in the toast: "{btn}" is its only button. Where the attached picture also draws a "Close" button, the picture is out of date.')
    update(t, A["Q5"] + " Chris: \"The design picture with both buttons will be fixed.\" The design case now says the toast has no Close, and that the picture's Close is out of date.", expected=ex)
delete("10005421", A["Q5"] + " Design-version case \"Bill To lock toasts carry a Close button\": neither the design (a) nor the old spec (b) won; the as-built answer is now in the PRD-version cases 10000695, 10000700, 10000709 to 10000712 and the design cases 10005381 and 10005383. Delete with the QA lead's go-ahead (Rule 130).")

# ---------------- Q21 S5-R1a ----------------
confirm("10000697", "Still right on v22: after Reverse the field shows the work order's Bill To and unlocks (S5-R1a last sentence, S5-R8).")
confirm("10000722", "Still right on v22: the invoice bills a payer, not the former customer; the field shows the invoice's Bill To and, after Reverse, the work order's.")
confirm("10005317", "Still right on v22: this case already checks the new S5-R1a sentence (a self-billed invoice moved by Change Customer shows the former customer's name, never \"This customer\").")
confirm("10005331", "Still right on v22: the Over Limit badge of an invoiced work order follows the invoice's payer.")
confirm("10005343", "Still right on v22: S13-R3 and S5-R1a unchanged in meaning.")

# ---------------- Q3 S7-R11 / Q13 S7-R6 / Q2 S7-N4 / Q22 ----------------
confirm("10000735", "Still right on v22: work order Over Limit badge; the part sale version is the new case NEW-D2-05.")
confirm("10000736", "Still right on v22: work order Over Limit badge; the part sale version is the new case NEW-D2-05.")
c = R("10000737")
update("10000737", A["Q13"] + " The banner's place is reworded from \"page header\" to where v22 S7-R6 puts it.",
       expected=E(['A banner under the work order\'s tab bar, above the lines, reads "Cannot invoice. The Bill To customer, BT-S7-12 Payer, is on Credit Hold", with a "Change Bill To" button.',
                   c["expected"][0]["results"][1]],
                  *[b["results"] for b in c["expected"][1:]]))
confirm("10000738", "Still right on v22: on a part sale the banner shows on the Finance tab (S7-R6), which is where step 2 looks.")
confirm("10000740", "Still right on v22: the phone banner and Change Bill To; the place is checked by the released design case 10005430.")
c = R("10000748")
update("10000748", A["Q2"] + " Once invoiced, a payer on Credit Hold shows the plain Credit Hold banner (\"reads as today\"; its words are the ones PRD S7-N2 quotes); the case now checks that banner as well as the absence of the Bill To banner.",
       title="Once invoiced, a payer on Credit Hold shows the plain Credit Hold banner",
       expected=E(*[b["results"] for b in c["expected"][:5]],
                  ['Work order BT-S7-19-1 shows status Invoiced and the banner "This customer is on Credit Hold!".',
                   'No banner starting "Cannot invoice. The Bill To customer" and no "Change Bill To" button show on it.']),
       refs="SV-12309 (S7-N4 S7-N2)")
c = R("10005325")
update("10005325", A["Q2"] + " Answer (b) won: held case released and rewritten to it; the payer is on COD, so the Credit Hold badge is absent too (S7-R11).", release=True,
       title="Invoiced and billed to a payer: no banner for the customer's own Credit Hold",
       expected=E(c["expected"][0]["results"],
                  ['Work order BT-S7-23-1 shows status Invoiced and no Credit Hold banner: neither "This customer is on Credit Hold!" nor a banner starting "Cannot invoice. The Bill To customer".',
                   'Its header shows no "Credit Hold" badge.']),
       refs="SV-12309 (S7-N4 S7-N1 S7-R11)")
confirm("10001735", "Still right on v22: the banner moves the content down by its height, which matches the place S7-R6 now names.")
c = R("10005327")
update("10005327", A["Q22"] + " Rewritten to S7-R5b: the prompt now has exact words (N3), and the second work order is now the self-billed control (today's words, which do not name a Bill To). The old second part (a customer on Credit Hold billed to a payer not on hold) is split into the new case NEW-D2-06 (Rule 136).",
       title="Edit Work Order's Credit Hold prompt names a Bill To on Credit Hold",
       preconditions=[c["preconditions"][0],
                      'Have three customers created for this test: "BT-S7-25 Branch" on COD, "BT-S7-25 Hold Payer" on Credit Hold and "BT-S7-25 Held Branch" on Credit Hold.',
                      c["preconditions"][2],
                      'Have an Approved work order for "BT-S7-25 Held Branch" that bills itself (work order BT-S7-25-2).'],
       steps=["Open work order BT-S7-25-1.", "Open Edit Work Order.", "Save the window without changing anything.", "Cancel the confirmation.",
              "Open work order BT-S7-25-2.", "Open Edit Work Order.", "Save the window without changing anything."],
       expected=E(c["expected"][0]["results"],
                  ["The Edit Work Order window opens."],
                  ['A confirmation window reads "Are you sure you want to save this work order? The Bill To customer, BT-S7-25 Hold Payer, is on Credit Hold and the work order will not be able to be invoiced.", although "BT-S7-25 Branch" is on COD.'],
                  ["The confirmation closes and the Edit Work Order window stays open."],
                  ['Work order BT-S7-25-2 shows the banner "This customer is on Credit Hold!".'],
                  ["The Edit Work Order window opens."],
                  ['A Credit Hold confirmation shows. Its words do not contain "The Bill To customer": the customer pays for itself, so no Bill To is named.']),
       refs="SV-12309 (S7-R5b N3 S7-N2)")
confirm("10005328", "Still right on v22: on a part sale the banner shows on the Finance tab (S7-R6), where step 4 looks.")
c = R("10005386")
update("10005386", A["Q13"] + " The design case now names where the banner sits, as drawn.",
       expected=E([c["expected"][0]["results"][0],
                   'A full-width pink banner with red text sits under the tab bar, above the lines table, and reads "Cannot invoice. The Bill To customer, BT-D-32 Payer, is on Credit Hold" with no full stop.',
                   c["expected"][0]["results"][2]],
                  c["expected"][1]["results"]))
for t in ("10005428", "10005429", "10005430"):
    update(t, A["Q13"] + " The design's side won: held design-version case released (Rule 130), marker updated; text unchanged.", release=True)

# ---------------- Q19/Q25 S8-R3 address ----------------
for t in ("10000753", "10000758", "10001762", "10005333", "10005388", "10005389", "10005390", "10005391", "10005392", "10005393", "10005394", "10005395"):
    confirm(t, "Still right on v22: the Customer block uses the Bill To block's format (S8-R3 unchanged, answer Q19 (a)); the never-split rule S8-R3a is the new cases NEW-D2-07 and NEW-D2-08.")
delete("10005433", A["Q19"] + " Design-version case \"Legacy Customer block prints its last address line as drawn\": the design lost (the Customer block follows the Bill To block's format, S8-R3; the PRD-version cases 10005333 and 10005389 already check it). Delete with the QA lead's go-ahead (Rule 130).")

# ---------------- Q24 S11-R5 deposits ----------------
confirm("10000789", "Still right on v22: a self-billed paid invoice; M7 applies only to invoices billed to someone else.")
confirm("10000790", "Still right on v22: a payment only, so M6 (S11-R5); the deposit-and-payment variant is the new case NEW-D2-10.")
c = R("10000792")
update("10000792", A["Q24"] + " The deposit-only reverse on an invoice billed to someone else now has exact words (M7) and an Open Deposits button that opens the Bill To's Deposits tab (S11-R5a); the vague \"write the message shown\" result is replaced.",
       title="Reverse with only a deposit applied warns and opens the payer's Deposits",
       preconditions=["Sign in as a user whose role has 'Customers → View', 'View and Manage AP/AR Data', 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data' and can reverse invoices.",
                      c["preconditions"][1], c["preconditions"][2]],
       steps=["Open work order BT-S11-5's Finance tab.", 'Click "Reverse" on the invoice.', 'Click "CLOSE".', 'Click "Reverse" on the invoice again.', 'Click "OPEN DEPOSITS".'],
       expected=E(["The invoice shows Balance $70.00 ($100.00 − $30.00)."],
                  ['A "Warning" window opens reading "This invoice has a deposit from BT-S11-5 Payer applied. Reverse the deposit before reversing.", with the buttons "OPEN DEPOSITS" and "CLOSE" side by side, in capitals.'],
                  ["The window closes; the invoice is still listed and work order BT-S11-5 is still Invoiced."],
                  ['The "Warning" window opens again with the same message and buttons.'],
                  ['The Deposits tab of "BT-S11-5 Payer" opens and lists the $30.00 deposit.']),
       refs="SV-12313 (S11-R5a S11-N1 M7)",
       picture_note="none fits: the design does not draw the deposit warning (new in PRD v22)")
confirm("10000793", "Still right on v22: a used credit, not a deposit or payment, so neither M6 nor M7 applies; S11-N1 unchanged.")
confirm("10005340", "Still right on v22: an unused credit, nothing applied.")
confirm("10005405", "Still right on v22: paid invoice billed to someone else, M6 window as drawn.")
confirm("10005406", "Still right on v22: self-billed paid invoice, as drawn.")
confirm("10005408", "Still right on v22: phone layout of the paid warning, as drawn.")

# ---------------- Q7 S12-R4 Cancel/Remove ----------------
for t, n in (("10000795", 4), ("10000800", 4)):
    c = R(t); ex = copy.deepcopy(c["expected"])
    ex[n]["results"] = [re.sub(r'with "Remove" and "Cancel"( buttons)?\.$', 'with the buttons "Cancel" and "Remove", in that order from left to right.', ex[n]["results"][0])]
    assert ex[n]["results"][0] != c["expected"][n]["results"][0], t
    update(t, A["Q7"] + " The confirmation's buttons now read Cancel, then Remove.", expected=ex)
confirm("10001739", "Still right on v22: it asserts only that Remove and Cancel are fully visible, not their order (the order is checked in 10000795, 10000800 and 10005423).")
c = R("10005410"); ex = copy.deepcopy(c["expected"]); ex[2]["results"][2] = 'It has a "Cancel" button and a "Remove" button.'
update("10005410", A["Q7"] + " Title and result now name the buttons in the drawn order.",
       title="Design: Remove as default Bill To asks its question with Cancel and Remove", expected=ex)
confirm("10005411", "Still right on v22: S12-R5, S12-R6 unchanged.")
update("10005423", A["Q7"] + " The design's side won: held design-version case released (Rule 130), marker updated; text unchanged.", release=True)

# ---------------- Q9 S3-R10 long name ----------------
c = R("10001741"); ex = copy.deepcopy(c["expected"])
ex[3]["results"] = ['The "Bill To" field shows "BT-S13-6NorthernPlainsHeavyTruckandTrailerRepairServicesWest"; if it is too long for the field, it ends in "..." and stays inside the card.']
update("10001741", A["Q9"] + " The field's long-name result now follows S3-R10 (ends in \"...\") instead of \"may be cut at the card's width\".", expected=ex, refs="SV-12315, SV-12305 (S13-R1 S13-R2 S3-R10)")
delete("10005424", A["Q9"] + " Design-version case \"Long Bill To name is cut at the card edge with no ellipsis\": the design lost (S3-R10: \"...\" and the full name on hover or tap, new cases NEW-D2-02 and NEW-D2-03). Delete with the QA lead's go-ahead (Rule 130).")

# ---------------- Q12 list opens up ----------------
update("10005426", A["Q12"] + " The design's side won: held design-version case released (Rule 130), marker updated; text unchanged.", release=True)
update("10005427", A["Q12"] + " The design's side won: held design-version case released (Rule 130), marker updated; text unchanged. Readable and clickable rows are the new case NEW-D2-12.", release=True)

# ---------------- Q26 release day payment ----------------
confirm("10000779", "Still right on v22: one payment from the payer across two customers' invoices (S10-R4).")
confirm("10000874", "Still right on v22: balances follow the Bill To.")
confirm("10005341", "Still right on v22: this case already checks the behaviour of the 9th release-day item on the build (a payment after Change Customer on a self-billed invoice settles on the original customer); the production release-day check is the new case NEW-D2-13.")
confirm("10005403", "Still right on v22: the New Customer Payment window as drawn.")

# ---------------- Q27 S16-R7 ----------------
confirm("10000837", "Still right on v22: the work order is Approved (not invoiced), so its own Bill To counts and it changed.")
c = R("10005345")
update("10005345", A["Q27"] + " Answer (b) won: held case released and rewritten to it; the payment goes through and the deposit lands on the invoice's Bill To, which the link remembered (S16-R6).", release=True,
       title="A deposit link paid after Change Customer on an invoiced work order goes through",
       steps=c["steps"] + ["Reload work order BT-S16-8's Finance tab."],
       expected=E(*[b["results"] for b in c["expected"][:7]],
                  ['The payment goes through: the portal confirms it, and the message "This work order is now billed to another customer. Contact the shop." does not show.'],
                  ['A $25.00 deposit from "BT-S16-8 Payer One" is listed on the Finance tab.']),
       refs="SV-12318, SV-12308 (S16-R6 S16-R7 S5-R1a S6-R1)")

# ---------------- Q23 S17-R4b Q3 ----------------
confirm("10005346", "Still right on v22: the held invoice is sent after the rename, so its payment goes with it (Q2 reason); the marked-as-exported reason is in 10005348.")
confirm("10005347", "Still right on v22: a payment that also pays another invoice waits as a whole.")
c = R("10005348")
update("10005348", A["Q23"] + " The payment's reason after the invoice is marked as exported now has exact words (Q3); the case no longer asks the tester to write the reason down, and the reason codes in its text are replaced by the words the tester sees.",
       title="A held invoice marked as exported leaves its payment with a new reason",
       expected=E(['Work order BT-S17-11\'s invoice is listed with the reason "QuickBooks customer BT-S17-11 Twin Fleet is already linked to another ShopView customer." Note its invoice number.',
                   'The $100.00 payment is listed with the reason "Waiting for invoice [the number you noted] to be sent to QuickBooks. It is sent once that invoice is."'],
                  ["The invoice is marked as exported."],
                  ["Work order BT-S17-11's invoice is no longer listed.",
                   'The $100.00 payment is still listed, not sent, with the reason "Invoice [the number you noted] was marked as exported, so this payment is not sent automatically. Export it or mark it as exported."'],
                  c["expected"][3]["results"]),
       refs="SV-12319 (S17-R4b Q3)")

# ---------------- NEW cases ----------------
WOE = "Sign in as a user whose role has 'Work orders → Create & Edit'."
create("NEW-D2-01", "Bill To on the work order and part sale Customer card",
       A["Q4"] + " New: no case checked the v22 sentence \"when it is not among the first 50 matches, it is listed second\".",
       title="A current Bill To outside the first 50 matches is listed second",
       preconditions=[WOE,
                      'Have 52 customers created for this test: "BT-S3-22 Shop", with an asset "BT-S3-22 Unit", and 51 customers named "BT-S3-22 Match 01" to "BT-S3-22 Match 51" (two digits each, so they sort A to Z in number order). No other customer\'s name contains "BT-S3-22 Match".',
                      'Have an Estimate work order for "BT-S3-22 Shop" on "BT-S3-22 Unit" with "BT-S3-22 Match 51" picked as its Bill To (work order BT-S3-22).'],
       steps=["Open work order BT-S3-22.", "Expand the Customer card.", 'Click the "Bill To" field.', 'Type "BT-S3-22 Match".', "Scroll to the end of the list."],
       expected=E(['Work order BT-S3-22 opens for "BT-S3-22 Shop".'],
                  ['The "Bill To" field reads "BT-S3-22 Match 51".'],
                  ['The list opens with "BT-S3-22 Shop (this customer)" first.'],
                  ['The list shows "BT-S3-22 Shop (this customer)" first and "BT-S3-22 Match 51", the current Bill To, second.',
                   'After them come "BT-S3-22 Match 01", "BT-S3-22 Match 02" and onward, A to Z.'],
                  ['The list ends at "BT-S3-22 Match 50" (the first 50 of the 51 matches).',
                   '"BT-S3-22 Match 51" is not listed again at the end: it shows once, in second place.']),
       refs="SV-12305 (S3-R3)", pictures=pics("after-p2-wo-billto-search.png"))
create("NEW-D2-02", "Bill To on the work order and part sale Customer card",
       A["Q9"] + " New: S3-R10 is new in v22 (desktop hover part).",
       title='A long Bill To name ends in "..." and hovering shows the full name',
       preconditions=[WOE, "Use a desktop browser window 1440 pixels wide, at 100% zoom.",
                      'Have two customers created for this test: "BT-S3-23 Shop", with an asset "BT-S3-23 Unit", and "BT-S3-23 Northern Plains Heavy Truck and Trailer Repair Services West" (below: the long payer).',
                      'Have an Estimate work order for "BT-S3-23 Shop" on "BT-S3-23 Unit" with the long payer picked as its Bill To (work order BT-S3-23).'],
       steps=["Open work order BT-S3-23.", "Expand the Customer card.", 'Hover over the "Bill To" field.'],
       expected=E(['Work order BT-S3-23 opens for "BT-S3-23 Shop".'],
                  ['The "Bill To" field shows the start of the long payer\'s name ending in "...", and the name stays inside the field.'],
                  ['A tooltip shows the full name "BT-S3-23 Northern Plains Heavy Truck and Trailer Repair Services West".']),
       refs="SV-12305 (S3-R10)", pictures=pics("after-p2-wo-billto-picked.png"))
create("NEW-D2-03", "Bill To on the work order and part sale Customer card",
       A["Q9"] + " New: S3-R10 is new in v22 (phone tap part). The user cannot change the Bill To, so the field is read-only (S3-N1) and a tap cannot open the customer list instead.",
       title="On a phone, tapping a long Bill To name shows the full name",
       preconditions=["Sign in as a user whose role can open work orders but does not have 'Work orders → Create & Edit' (if no such role exists, create one for this test).",
                      "Use a phone, or a browser window 390 pixels wide.",
                      'Have two customers created for this test: "BT-S3-24 Shop", with an asset "BT-S3-24 Unit", and "BT-S3-24 Northern Plains Heavy Truck and Trailer Repair Services West" (below: the long payer).',
                      'Have an Estimate work order for "BT-S3-24 Shop" on "BT-S3-24 Unit" with the long payer picked as its Bill To, set up by an Admin (work order BT-S3-24).'],
       steps=["Open work order BT-S3-24.", "Open the work order Details.", 'Tap the "Bill To" field.'],
       expected=E(["Work order BT-S3-24 opens in the phone layout."],
                  ['The Customer card shows "Bill To" with the start of the long payer\'s name ending in "...".'],
                  ['The full name "BT-S3-24 Northern Plains Heavy Truck and Trailer Repair Services West" shows, with no hover needed.']),
       refs="SV-12305 (S3-R10 S3-N1)", pictures=pics("after-p2-wo-billto-picked.png"))
create("NEW-D2-04", "Invoicing to the Bill To",
       A["Q3"] + " New: S7-R11 now names part sales; no case checked a part sale's Credit Hold badge.",
       title="A part sale's Credit Hold badge describes its payer",
       preconditions=["Sign in as a user whose role has 'Part sales → Create & Edit'.",
                      'Have four customers created for this test: "BT-S7-31 Branch" on COD, "BT-S7-31 Hold Payer" on Credit Hold, "BT-S7-31 Held Branch" on Credit Hold and "BT-S7-31 Good Payer" on COD.',
                      'Have an open part sale for "BT-S7-31 Branch" whose "Bill To" was picked as "BT-S7-31 Hold Payer" (part sale BT-S7-31-1).',
                      'Have an open part sale for "BT-S7-31 Held Branch" whose "Bill To" was picked as "BT-S7-31 Good Payer" (part sale BT-S7-31-2).'],
       steps=["Open part sale BT-S7-31-1.", "Open part sale BT-S7-31-2."],
       expected=E(['Part sale BT-S7-31-1\'s header shows a "Credit Hold" badge, although "BT-S7-31 Branch" is on COD.'],
                  ['Part sale BT-S7-31-2\'s header shows no "Credit Hold" badge, although "BT-S7-31 Held Branch" is on Credit Hold.']),
       refs="SV-12309 (S7-R11 S7-N1)", pictures=pics("after-p2-part-sale-card.png"))
create("NEW-D2-05", "Invoicing to the Bill To",
       A["Q3"] + " New: S7-R11 now names part sales; no case checked a part sale's Over Limit badge.",
       title="A part sale's Over Limit badge measures its payer",
       preconditions=["Sign in as a user whose role has 'Part sales → Create & Edit'.",
                      "Have a credit term other than COD and Credit Hold (the credit check is skipped for COD).",
                      'Have two customers created for this test: "BT-S7-32 Branch" with no credit limit and nothing owed, and "BT-S7-32 Payer" on that term with a $500.00 credit limit.',
                      'Have "BT-S7-32 Payer" owe $600.00 on one unpaid invoice of its own (a work order for it invoiced with lines totalling $600.00, set up by an Admin), so it is over its limit.',
                      'Have an open part sale for "BT-S7-32 Branch" with no parts ($0.00), whose "Bill To" was picked as "BT-S7-32 Payer" (part sale BT-S7-32-1).',
                      'Have an open part sale for "BT-S7-32 Branch" that bills itself (part sale BT-S7-32-2).'],
       steps=["Open part sale BT-S7-32-2.", "Open part sale BT-S7-32-1."],
       expected=E(['Part sale BT-S7-32-2\'s header shows no "Over Limit" badge: "BT-S7-32 Branch" has no limit and owes nothing.'],
                  ['Part sale BT-S7-32-1\'s header shows an "Over Limit" badge: "BT-S7-32 Payer" owes $600.00 ($600.00 invoice + $0.00 part sale), over its $500.00 limit.']),
       refs="SV-12309 (S7-R11 S7-R5)", pictures=pics("after-p2-part-sale-card.png"))
create("NEW-D2-06", "Invoicing to the Bill To",
       A["Q22"] + " Split from 10005327 (Rule 136): its old second part. Answer Q22 makes the prompt N3 only when someone else is billed and on Credit Hold; the tech plan (Phase 4: \"In edit mode the Credit Hold prompt … uses the work order's receivable\") and S7-N1 give no prompt when only the customer is on hold.",
       title="Edit Work Order asks nothing when only the customer is on Credit Hold",
       preconditions=[WOE,
                      'Have two customers created for this test: "BT-S7-30 Held Branch" on Credit Hold and "BT-S7-30 Good Payer" on COD.',
                      'Have an Approved work order for "BT-S7-30 Held Branch" whose "Bill To" was picked as "BT-S7-30 Good Payer" (work order BT-S7-30).'],
       steps=["Open work order BT-S7-30.", "Open Edit Work Order.", "Save the window without changing anything."],
       expected=E(["Work order BT-S7-30 shows no Credit Hold banner."],
                  ["The Edit Work Order window opens."],
                  ['No Credit Hold confirmation shows, although "BT-S7-30 Held Branch" is on Credit Hold; the window closes and the work order is saved.']),
       refs="SV-12309 (S7-R5b S7-N1)", split_of="10005327", pictures=pics("after-p3-credit-hold-banner.png"))
for key, design, n, pic in (("NEW-D2-07", "modern", "BT-S8-22", "v5-modern-invoice-4-paid-by-other-remit.png"),
                            ("NEW-D2-08", "legacy", "BT-S8-23", "v6-legacy-invoice-4-paid-by-other-remit.png")):
    word = "boxes" if design == "modern" else "blocks"
    create(key, "Customer, Bill To and Remit Payment To on invoices and estimates",
           A["Q25"] + f" New: S8-R3a is new in v22 ({design} design; the other design is {'NEW-D2-08' if design == 'modern' else 'NEW-D2-07'}). Long street and city names make each address line wrap, so a split would show.",
           title=f"{design.capitalize()} invoice keeps province and postal code together in every block",
           preconditions=["Sign in as a user whose role has 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data'.",
                          f"Make sure the organization's document design setting (the setting that switches invoices and estimates between the modern and legacy layouts) is {design}.",
                          '"Location A" has a Remit To set. Make sure its address has the city "Port Peterchester Heights North", province British Columbia and postal code "V8W 1N6". You are on "Location A", and the work order below was created on "Location A".',
                          f'Have a customer created for this test, "{n} Customer", with Address 1 "8237 Brittney Divide Industrial Park Access Road", city "Port Peterchester Heights North", province British Columbia, postal code "P5H 7C4", and an asset "{n} Unit".',
                          f'Have a customer created for this test, "{n} Payer", with Address 1 "4100 South Lake Tahoe Boulevard Building C", city "South Lake Tahoe Junction Crossing", state California, ZIP code "96150-1234".',
                          f'Work order {n} for "{n} Customer" on "{n} Unit" exists, invoiced, whose Customer card "Bill To" field was set to "{n} Payer" before it was invoiced.'],
           steps=[f"Open work order {n}'s Finance tab.", "Open the invoice's PDF."],
           expected=E(["The Finance tab shows the invoice."],
                      [f'In the Customer block, "British Columbia" and "P5H 7C4" print together on one line: no line break falls inside either of them or between them. Where the address line is too long, it breaks before "British Columbia".',
                       f'In the Bill To block, "California" and "96150-1234" print together on one line, with no line break inside or between them.',
                       f'In the Remit Payment To block, "British Columbia" and "V8W 1N6" print together on one line, with no line break inside or between them.']),
           refs="SV-12310 (S8-R3a S8-R3)", pictures=pics(pic))
create("NEW-D2-09", "Reverse and invoice again",
       A["Q24"] + " New: S11-R5a says S11-R7 applies to both buttons; without View and Manage AP/AR Data the deposit warning offers Close only.",
       title="Without AP/AR access the deposit reverse warning offers only Close",
       preconditions=["Sign in as a user whose role has 'Work orders → Create & Edit', 'Invoicing & payments → View', 'See Financial Data' and 'Customers → View' and can reverse invoices, but not 'View and Manage AP/AR Data' (if no such role exists, create one for this test).",
                      'Have two customers created for this test, "BT-S11-11 Branch" and "BT-S11-11 Payer".',
                      'Have a work order for "BT-S11-11 Branch" with "BT-S11-11 Payer" picked as "Bill To", invoiced for $100.00, with a $30.00 deposit taken under "BT-S11-11 Payer" applied to the invoice and no payment or credit, set up by an Admin (work order BT-S11-11).'],
       steps=["Open work order BT-S11-11's Finance tab.", 'Click "Reverse" on the invoice.', 'Click "CLOSE".'],
       expected=E(["The invoice shows Balance $70.00 ($100.00 − $30.00)."],
                  ['A "Warning" window opens reading "This invoice has a deposit from BT-S11-11 Payer applied. Reverse the deposit before reversing."',
                   'Its only button is "CLOSE": there is no "OPEN DEPOSITS" button.'],
                  ["The window closes; the invoice is still listed and work order BT-S11-11 is still Invoiced."]),
       refs="SV-12313 (S11-R5a S11-R7 M7)", picture_note="none fits: the design does not draw the deposit warning (new in PRD v22)", pictures=[])
create("NEW-D2-10", "Reverse and invoice again",
       A["Q24"] + " New: S11-R5a \"With a payment applied, it reads M6\": a deposit and a payment together show the paid warning, not the deposit one.",
       title="Reverse with a deposit and a payment applied shows the paid warning",
       preconditions=["Sign in as a user whose role has 'Customers → View', 'View and Manage AP/AR Data', 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data' and can reverse invoices.",
                      'Have two customers created for this test, "BT-S11-12 Branch" and "BT-S11-12 Payer".',
                      'Have a work order for "BT-S11-12 Branch" with "BT-S11-12 Payer" picked as "Bill To", invoiced for $100.00, with a $30.00 deposit taken under "BT-S11-12 Payer" and a $20.00 payment from "BT-S11-12 Payer" both applied to the invoice (work order BT-S11-12).'],
       steps=["Open work order BT-S11-12's Finance tab.", 'Click "Reverse" on the invoice.', 'Click "OPEN PAYMENTS".'],
       expected=E(["The invoice shows Balance $50.00 ($100.00 − $30.00 − $20.00)."],
                  ['A "Warning" window opens reading "This invoice has been paid by BT-S11-12 Payer. Delete the payment before reversing.", with the buttons "OPEN PAYMENTS" and "CLOSE" side by side, in capitals.',
                   'It does not show the deposit message "This invoice has a deposit from BT-S11-12 Payer applied."'],
                  ['The Payments tab of "BT-S11-12 Payer" opens and lists the $20.00 payment.']),
       refs="SV-12313 (S11-R5a S11-R5 S11-R6 M6)", pictures=pics("after-p5-reverse-paid-bill-to.png", "after-p5-reverse-open-payments-landing.png"))
create("NEW-D2-11", "Design — how it looks",
       A["Q10"] + " New: the page itself never scrolls sideways at 1440 pixels while the asset table may.",
       title="Design: With a Bill To column the asset page never scrolls sideways",
       preconditions=["Sign in as a user whose role can view assets and their work orders, at the test location.",
                      "Use a desktop browser window 1440 pixels wide, at 100% zoom.",
                      'Have a new customer for this test, "BT-D-82 Payer".',
                      'Have a new asset for this test, "BT-D-82 Unit", of "BT-D-82 Customer", with one work order at the test location billed to "BT-D-82 Payer", so the Bill To column shows.',
                      "Open the attached picture after-p7-asset854-work-orders.png at 100% zoom beside the screen."],
       steps=['Open the Work Orders tab of asset "BT-D-82 Unit".', "Scroll the Work Orders table to its right end.",
              "Hold Shift and turn the mouse wheel with the pointer over the page header."],
       expected=E(['A "Bill To" column shows after Customer.',
                   "The browser window has no sideways scroll bar for the page itself; only the table may have one."],
                  ["The table's last columns come into view inside the table.",
                   "The page header, the asset details and the toolbar (Search, Status, the Customer chip and New) stay where they were."],
                  ["The page does not move sideways: the page header and the left edge of the page stay where they were."]),
       refs="SV-12316 (S14-R6)", pictures=pics("after-p7-asset854-work-orders.png"))
create("NEW-D2-12", "Design — how it looks",
       A["Q12"] + " New: the upward list is drawn as is; every row of it must be readable and clickable.",
       title="Design: The upward Bill Invoices To list can be read and clicked to its top",
       preconditions=["Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'View and Manage AP/AR Data', at the test location.",
                      "Use a desktop browser window 1440 pixels wide and 900 pixels tall, at 100% zoom.",
                      'Have a new customer for this test, "BT-D-83 Payer".',
                      'Have a new customer for this test, "BT-D-83 Branch", with "BT-D-83 Payer" saved as its Bill Invoices To.',
                      'Start on "BT-D-83 Branch"\'s page.',
                      "Open the attached picture after-p1-buda-change-dialog-open.png at 100% zoom beside the screen."],
       steps=["Click Change under Bill Invoices To.", "Click the Bill Invoices To field.", "Scroll the list to its top.", 'Click the row "BT-D-83 Branch (this customer)".'],
       expected=E(["The Bill Invoices To window opens."],
                  ["The list opens above the field, as in the picture."],
                  ['The first row, "BT-D-83 Branch (this customer)", is fully visible: no part of it is hidden under the app\'s top bar or cut off by the top of the browser window.',
                   "Every row from the first to the last can be read."],
                  ['The list closes and the field reads "BT-D-83 Branch (this customer)": the top row took the click.']),
       refs="SV-12303 (S1-R4 S1-R5)", pictures=pics("after-p1-buda-change-dialog-open.png"))
create("NEW-D2-13", "Release day",
       A["Q26"] + " New: release-day check of the 9th item on production with an invoice made before the release (the build check is 10005341). Exact values only, no comparison with an earlier screen, so Rule 141's two-sides conditions do not apply.",
       title="On release day a payment after Change Customer settles the original's invoice",
       preconditions=["Sign in as a user whose role has 'Customers → View', 'View and Manage AP/AR Data', 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data' and can take payments, on the production test account at \"Location A\", right after the Bill To release.",
                      'Customers "BT-REL-12 Original" and "BT-REL-12 New" exist on production, each billing itself.',
                      'Work order BT-REL-12, for "BT-REL-12 Original", was invoiced for $100.00 before the release, billing itself, with nothing paid on it.'],
       steps=["Open work order BT-REL-12.", 'Click "Change Customer" (the two arrows at the top right of the Customer card).', 'Pick "BT-REL-12 New".', "Confirm the change.",
              "Open the Finance tab.", "Record a $100.00 payment on the invoice from the Finance tab.", 'Open the Payments tab of "BT-REL-12 Original".', 'Open the Payments tab of "BT-REL-12 New".'],
       expected=E(['Work order BT-REL-12 opens, Invoiced, for "BT-REL-12 Original".'], ["The Change Customer window opens."], ['"BT-REL-12 New" is picked.'],
                  ['The Customer card shows "BT-REL-12 New".'], ["The Finance tab shows the $100.00 invoice with Balance $100.00."],
                  ["The payment is recorded with no error, and the invoice shows Balance $0.00 ($100.00 − $100.00)."],
                  ["The $100.00 payment for work order BT-REL-12's invoice is listed."],
                  ["No payment for work order BT-REL-12's invoice is listed."]),
       automation=REL_HOLD, held=True, refs="SV-12312, SV-12308 (S10-R4 S6-N1)", pictures=pics("after-p2-wo77-change-customer.png"))

# ---------------- coverage of the named set, then gates ----------------
missing = [t for t in NS["cases"] if t not in DONE]
if missing: sys.exit(f"named-set cases with no verdict: {missing}")
sys.path.insert(0, os.path.join(H, "..", "..", "..", "testing-tools"))
import tester_readiness_check as TRC, rule141_gate as G, html
probs = []
for c in OUT:
    if c["action"] not in ("update", "create"): continue
    k = c["key"]
    if len(c["title"]) > 80: probs.append(f"{k}: title {len(c['title'])} chars")
    if ";" in c["title"]: probs.append(f"{k}: semicolon in title")
    if not c.get("refs"): probs.append(f"{k}: no refs")
    if len(c["steps"]) != len(c["expected"]) or [b["step"] for b in c["expected"]] != list(range(1, len(c["steps"]) + 1)):
        probs.append(f"{k}: steps and Step N results do not pair")
    body = json.dumps([c["title"], c["preconditions"], c["steps"], c["expected"]], ensure_ascii=False)
    if "<" in body: probs.append(f"{k}: '<' in text")
    for s in c["steps"]:
        if re.search(r"\b(and then|then click|, then|and click|and save|and open)\b", s, re.I): probs.append(f"{k}: step may bundle two actions: {s}")
    e = lambda s: html.escape(s or "", quote=False)
    f = {"title": c["title"], "custom_preconds": "<ul>" + "".join(f"<li>{e(p)}</li>" for p in c["preconditions"]) + "</ul>",
         "custom_steps": "<ol>" + "".join(f"<li>{e(s)}</li>" for s in c["steps"]) + "</ol>",
         "custom_expected": "".join(f"<p>Step {b['step']}:</p><ul>" + "".join(f"<li>{e(r)}</li>" for r in b["results"]) + "</ul>" for b in c["expected"]) + f"<p>{e(c['automation'])}</p>"}
    t = TRC.tester_text(f); body2 = "\n".join(t.values()); inner = "\n".join([t["pre"], t["steps"], t["exp"]])
    for name, pat in TRC.HARD.items():
        src = re.sub(r'\S+\.png', '', re.sub(r'"[^"\n]*"', '""', inner)) if name == "vague look" else (re.sub(r"\b[A-Z]{2,4}-[A-Z0-9]+-[A-Z0-9]+(?:-[A-Z0-9]+)*[a-z]?\b", "RECNAME", inner) if name == "case id in tester text" else body2)
        if re.search(pat, src, re.I if name != "case id in tester text" else 0): probs.append(f"{k}: {name}")
    fl = G.fails({"fields": f})
    if fl: probs.append(f"{k}: Rule 141 {fl}")
    if c["automation"] not in (AUTO, REL_HOLD): probs.append(f"{k}: automation line {c['automation']}")
cnt = {}
for c in OUT: cnt[c["action"]] = cnt.get(c["action"], 0) + 1
rel = [c["key"] for c in OUT if c.get("released_from_hold")]
res = {"written": "2026-12-02", "by": "worker (draft only; nothing written to TMS)",
       "sources": {"prd": "Bill To PRD v22, Confluence 1003585538, 2026-12-02T13:46Z (read in full 2 Dec 2026, file sources/CONFLUENCE-1003585538-v22-read-2026-12-02.md; diff v21 to v22 read in full)",
                   "answers": "po-answers-2026-12-02/CHRIS-ANSWERS-2026-12-02.md (sheet 1o55Q5O5..., column E, read in full 2 Dec 2026)",
                   "base": "tms-2026-12-01/FINAL-DRAFTS.json (1 Dec 2026 write) + write-result-2026-12-01.json"},
       "qa_lead_choice": "Named set + new cases (Recommended)", "named_set": len(NS["cases"]),
       "counts": cnt, "released_from_hold": rel, "gates": {"problems": probs},
       "notes": ["Released held cases join the Bill To run only when written (Rule 130); deletions need the QA lead's go-ahead (Rules 6, 130).",
                 "Cases written 1 Dec from Vladimir's cases were edited with the QA lead's permission on 1 Dec; 10000699 (a KEEP case in his words) is left unchanged.",
                 "NEW-D2-13 is a production release-day case and carries the release-day HOLD line of its folder, like the other release-day cases, not the 'Not available on Build' line."],
       "entries": OUT}
json.dump(res, open(f"{H}/UPDATE-2026-12-02.json", "w"), indent=1, ensure_ascii=False)
print(cnt, "released", len(rel), "problems", len(probs)); [print(" ", p) for p in probs]

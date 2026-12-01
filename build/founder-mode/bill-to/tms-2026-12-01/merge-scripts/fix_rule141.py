#!/usr/bin/env python3
"""1 Dec 2026: bring the 45 Bill To drafts that failed the Rule 141 gate (and the one 'not manual' case) into line, in FINAL-DRAFTS.json.
Loose "as today"/"today's"/"as before" wording is removed or replaced by the exact value; release-day comparisons name the same user,
location, app and computer time zone, as-of date, same sitting, side by side and a screenshot of both sides; date cases get the midday rule."""
import json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = f"{H}/FINAL-DRAFTS.json"
raw = json.load(open(F)); D = raw if isinstance(raw, list) else raw.get("cases") or raw.get("entries"); by = {c["key"]: c for c in D}
n = 0
def sub(k, old, new, where=("title", "pre", "steps", "res")):
    global n; c = by[k]; hit = 0
    if "title" in where and old in c["title"]: c["title"] = c["title"].replace(old, new); hit += 1
    if "pre" in where: c["preconditions"] = [p.replace(old, new) if old in p and (hit := hit + 1) else p for p in c["preconditions"]]
    if "steps" in where: c["steps"] = [s.replace(old, new) if old in s and (hit := hit + 1) else s for s in c["steps"]]
    if "res" in where:
        for b in c["expected"]: b["results"] = [r.replace(old, new) if old in r and (hit := hit + 1) else r for r in b["results"]]
    if not hit: sys.exit(f"{k}: text not found: {old!r}")
    n += hit
def title(k, t):
    global n; assert len(t) <= 80 and ";" not in t, t; by[k]["title"] = t; n += 1
def res(k, step, old_start, new):
    global n
    for b in by[k]["expected"]:
        if b["step"] == step:
            for i, r in enumerate(b["results"]):
                if r.startswith(old_start): b["results"][i] = new; n += 1; return
    sys.exit(f"{k}: result not found step {step} {old_start!r}")
def add_pre(k, p, replace_start=None):
    global n; c = by[k]
    if replace_start:
        for i, x in enumerate(c["preconditions"]):
            if x.startswith(replace_start): c["preconditions"][i] = p; n += 1; return
        sys.exit(f"{k}: precondition not found {replace_start!r}")
    c["preconditions"].append(p); n += 1

MIDDAY = "Make sure the app's time-zone setting matches your computer's time zone, and run the test around midday, so the invoice date cannot fall on another day."
SAME = ("Use the same user and the same location, and make sure the app's time-zone setting and your computer's time zone are both the same as "
        "when the before-release copy above was made (and the same as-of date, where one applies).")
SIDE = "In this same sitting, keep the before-release copy open side by side with the screen, and take a screenshot of both sides for each result."

# loose wording: exact value already in the case, or an instruction that compares nothing
for k in ("10000722", "10000728"): sub(k, "Reverse asks to confirm, as today.", "Reverse asks to confirm.", ("res",))
sub("10005184", "Reverse asks to confirm, as today (", "Reverse asks to confirm (", ("res",))
sub("10000727", "bills the new customer, as today.", "bills the new customer.", ("res",))
sub("10000844", "the same invoice number as before.", "the same invoice number as the reversed invoice.", ("res",))
for k in ("10000838", "10000837", "NEW-B13"): sub(k, "(today's deposit link action)", "(the existing deposit link action)", ("steps",))
sub("10005190", "with today's credit action", "with the existing credit action", ("steps",))
sub("10000841", "Invoice part sale BT-S17-1, as today.", "Invoice part sale BT-S17-1.", ("steps",))
sub("NEW-B14", "on the invoice, as today.", "on the invoice.", ("steps",))
sub("NEW-B14", "invoice again, as today.", "invoice again.", ("steps",))
sub("NEW-B15", ", as today for a name twin's own invoice.", ".", ("pre",))
sub("NEW-B16", "as exported, as today.", "as exported.", ("steps",))
sub("10000851", "on the invoice, as today, also using", "on the invoice, also using", ("steps",))
sub("10005189", "on work order BT-S17-8-2's invoice, as today.", "on work order BT-S17-8-2's invoice.", ("steps",))
sub("10005189", ", the one linked to \"BT-S17-8 Owner\", which is how such a name twin posts before this release.", ", the one linked to \"BT-S17-8 Owner\".", ("res",))
for k in ("DC-53", "10005180", "NEW-B22"): sub(k, " (as today)", "", ("pre",))
for k in ("10005180", "NEW-B22"): sub(k, "at a location of the same name on both", "at the same named location on both", ("pre",))
title("10000746", "A self-billed customer on Credit Hold keeps its own Credit Hold messages")
title("10000881", "A self-billed customer on Credit Hold is refused an invoice with its own message")
title("10000789", "Reverse on a paid self-billed invoice shows the paid warning and Open Payments")
title("10000804", "A payer on a work order gets the work order refusal before Delete Customer")
title("10005185", "A payer with a contact gets the contact refusal before Delete Customer")
title("10005189", "For a QuickBooks name twin, its own invoice and payment still sync")
title("10000889", "A self-billed work order invoices with one Bill To block and the same totals")
# S7-R5a "otherwise they read as today": over-limit text is the current app text quoted in the Credit Terms sources; Credit Hold has no
# quoted text, so the result checks what S7-R5a does say: it does not name a Bill To (N1 is only for a saved default Bill To)
res("10000922", 4, "The over-limit confirmation", "A confirmation reads \"Are you sure you want to open a new work order? This customer is over their credit limit.\"")
res("10000750", 4, "The Credit Hold confirmation", "A Credit Hold confirmation shows about the customer itself. It does not name a Bill To customer (no \"The Bill To customer\" wording, which step 8 shows for a payer).")
# date wording: a day, not a comparison
for k, o, nw in (("10000774", "so today's invoice cannot", "so the invoice created today cannot"),
                 ("10000784", "so today's invoice and credit cannot", "so the invoice and credit created today cannot"),
                 ("10005195", "so today's invoice cannot", "so the invoice created today cannot"),
                 ("NEW-B21", "so today's invoice cannot", "so the invoice created today cannot"),
                 ("10000880", "so today's credit cannot", "so the credit issued today cannot")):
    sub(k, o, nw, ("pre",))
for k in ("10000853", "10000855"):
    sub(k, "Open the IBS batch that holds today's invoices", "Open the IBS batch that holds the invoices created today", ("steps",)); add_pre(k, MIDDAY)
sub("10000855", "is in today's IBS batch", "is in the IBS batch for invoices created today", ("res",))
for k in ("10000729", "10000730"): add_pre(k, MIDDAY)
# release-day comparisons against a copy made before the release
add_pre("10000767", SAME, replace_start="Make sure you open the invoice today"); add_pre("10000767", SIDE)
res("10000767", 2, "Take a screenshot of the address row", "The screenshot shows both the address row and the saved PDF.")
add_pre("10000785", SAME, replace_start="Make sure you use the same user"); add_pre("10000785", SIDE)
for k in ("10000846", "10000857", "10000860", "10005191", "10005193", "10000877", "10000878"): add_pre(k, SAME); add_pre(k, SIDE)
sub("10005192", "use customers that were saved before the release", "use customers created before the release", ("pre",))
# 10005179: what a tester can see by eye stays manual; the loading instant goes to the AUTOMATION line
res("10005179", 2, "Watch the contact list", "When the list has filled, \"BT-S9-9 Own Contact\" is not listed.")
by["10005179"]["automation"] = "AUTOMATION: HOLD - the instant while the window loads is too short to judge by eye; only a recorded or scripted run can check that the customer's own contact never flashes"
n += 1
json.dump(raw, open(F, "w"), indent=1, ensure_ascii=False); print("edits", n)
# second round (same day): "the invoice created today" in a "Make sure" line read as a record this test makes -> "the new invoice"
# (applied for 10000774, 10005195, NEW-B21)

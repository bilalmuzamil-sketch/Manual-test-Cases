#!/usr/bin/env python3
"""Builds ROUND2-DRAFTS-2026-12-03.json (Credit Terms: answers 20-22 and PRD v12; design version 1796303444-b88a). Draft only."""
import json, os, importlib.util
spec = importlib.util.spec_from_file_location("a", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_answer_drafts.py"))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ROUND2-DRAFTS-2026-12-03.json")
HB = "AUTOMATION: HOLD - not yet build-verified"
FIN = "Sign in as a user whose role has 'Settings → Finance', at the test location."
CTP = "Start on the Credit Terms page (Settings, then \"Credit Terms\" in the Finance group), Active tab."
W1440 = "Use a desktop browser window 1440 pixels wide, at 100% zoom."
W1536 = "Resize the browser window to 1536 px wide (for example, maximise it on a 1536 x 864 screen at 100% zoom)."
R1536 = ["At 1536 px nothing overlaps, nothing is cut off and nothing needs a sideways scroll.", "The layout described above is unchanged, only wider."]
def E(*s): return [{"step": i + 1, "results": r if isinstance(r, list) else [r]} for i, r in enumerate(s)]
C = []
def case(**k):
    k.setdefault("note", ""); k.setdefault("automation", HB); k.setdefault("pictures", []); k.setdefault("held", False); k.setdefault("owner_format", "")
    C.append(k)

case(key="R-01", tms_id="10005507", verdict="UPDATE", folder=10000167, refs="SV-11672", depends_on=["Q20", "S3-R9 (v12)"],
     reason="Answer 20: '(b) \"A term called Net 30 already exists.\" S3-R9 is fixed in v12.' PRD v12 S3-R9: a name that matches any term "
            "'when accents are also ignored: \"A term called {existing name} already exists.\" (… \"Nét 30\": \"A term called Net 30 already "
            "exists.\")'; the standard-term message stays for capitals and spaces only. The expected message changes, the note naming "
            "the open question goes, and a control step shows the standard-term message for \"net 30\" in the same window. Rewritten top "
            "to bottom.",
     title="A name differing only in accents from a standard term is refused as a duplicate",
     preconditions=[FIN, "Make sure Net 30 is active.", CTP],
     steps=["Click \"New Credit Term\".", "Type \"Nét 30\" in Name.", "Click the Days box.", "Replace the Name with \"net 30\".",
            "Click the Days box."],
     expected=E("The \"New Credit Term\" window opens.", "Name reads \"Nét 30\".",
                ["The message \"A term called Net 30 already exists.\" shows under Name.", "\"Create Credit Term\" is disabled."],
                "Name reads \"net 30\".",
                ["The message under Name now reads \"Net 30 is already a standard term. Pick another name.\" (capitals and spaces only "
                 "give the standard-term message).", "\"Create Credit Term\" is disabled."]))

case(key="R-02", tms_id="10005515", verdict="UPDATE", folder=10000167, refs="SV-11672,SV-11674", depends_on=["Q21", "S3-R7 (v12)"],
     reason="Answer 21: '(b) Only after a page reload. S3-R7 is fixed in v12.' PRD v12 S3-R7: 'A user who already had the app open sees it "
            "in their dropdowns only after reloading the page; closing and reopening a screen without a reload still shows the list as it "
            "was when the page loaded.' The live case expected the term after reopening the window; now reopening shows the old list and "
            "only a reload lists it. Title, steps and results rewritten; the note naming the open question goes.",
     title="Another user's open app lists a new term only after a page reload",
     preconditions=[FIN, "Have a second user created for this test, \"CT-A-30 User B\", whose role has 'Customers → Create & Edit' and "
                    "'View and Manage AP/AR Data', signed in in a second browser on the Customers page with the New Customer window open.",
                    "Make sure no term named \"CT-A-30 Net 11\" exists.", CTP],
     steps=["Click \"New Credit Term\".", "Type \"CT-A-30 Net 11\" in Name.", "Type 11 in the Days box.", "Click \"Create Credit Term\".",
            "In CT-A-30 User B's browser, open the Credit Terms dropdown of the New Customer window that was already open.",
            "In CT-A-30 User B's browser, click Cancel.", "In CT-A-30 User B's browser, click \"New Customer\".",
            "In CT-A-30 User B's browser, open the Credit Terms dropdown.", "In CT-A-30 User B's browser, click Cancel.",
            "In CT-A-30 User B's browser, reload the page.", "In CT-A-30 User B's browser, click \"New Customer\".",
            "In CT-A-30 User B's browser, open the Credit Terms dropdown."],
     expected=E("The \"New Credit Term\" window opens.", "Name reads \"CT-A-30 Net 11\".", "The blue information line shows.",
                "The toast \"CT-A-30 Net 11 created\" shows.",
                "The dropdown lists the terms as they were when User B's page loaded; CT-A-30 Net 11 is not among them.",
                "The window closes.", "A new New Customer window opens.",
                "The list is still the one from when User B's page loaded: CT-A-30 Net 11 is still not listed (opening the window again "
                "does not refresh it).",
                "The window closes.", "The Customers page reloads.", "A new New Customer window opens.",
                "CT-A-30 Net 11 is now listed, between Net 7 and Net 15."))

case(key="R-03", tms_id="724164", verdict="UPDATE", folder=91468, refs="SV-11670", depends_on=["Q2", "design version 1796303444-b88a"],
     reason="The design was fixed for answer 2 (canvas version 1796303444-b88a, Empty board figure 3): the drawn picture now shows no table "
            "and no headings, only the line, with the caption \"With nothing inactive there is no table and no column headings, only the "
            "line \\\"No inactive terms\\\"\". The sentence telling the tester to ignore the drawn picture's headings goes; the whole picture "
            "is compared. The picture ct-p4-03-a-new-shop-inactive-tab-empty.png must be replaced by the new render "
            "(design-2026-12-03/images/). Rewritten top to bottom.",
     title="Design: Empty Inactive tab shows only the line No inactive terms",
     preconditions=[FIN, "Make sure no term is deactivated (every standard term is active and the shop has no inactive term of its own).",
                    W1440, "Open the attached design pictures ct-p4-03-a-new-shop-inactive-tab-empty.png, ct-p3-05-inactive-tab-reactivate.png "
                    "at 100% zoom beside the screen.", CTP],
     steps=["Click the \"Inactive\" tab.", W1536],
     expected=E(["The tab's count pill reads 0.",
                 "Under the tabs there is no table and no column headings: one centred grey line reads \"No inactive terms\", as in "
                 "ct-p4-03-a-new-shop-inactive-tab-empty.png.",
                 "The tabs and the text font look as in the build picture ct-p3-05-inactive-tab-reactivate.png."], R1536),
     pictures=["ct-p4-03-a-new-shop-inactive-tab-empty.png", "ct-p3-05-inactive-tab-reactivate.png"])

KEEP = [
 ("10005506", "PRD v12 S3-R9 keeps \"A term called {existing name} already exists.\" for an accent-only match with the shop's own term (\"Café 30\" / \"Cafe 30\")."),
 ("723949", "PRD v12 S3-R9: \"net 30\", \"Net30\" and \"due on receipt\" still get the standard-term message (capitals and spaces only)."),
 ("724177", "\"net 30\" still gets the standard-term message under v12."),
 ("10005504", "\"net 30\" still gets the standard-term message under v12; the blue line part is unchanged."),
 ("723944", "PRD v12 S3-R7: the creating user opens Edit Customer and Edit Vendor in new tabs (pages loaded after the term was created); unchanged."),
 ("723924", "Reactivate (S2-R8) with Edit Customer opened in a new tab; v12's reload rule concerns another user's already-open page."),
 ("723930", "Two-browser Credit Terms page case (S2-E2); not about the dropdown list."),
 ("723936", "Two-browser Credit Terms page case (S2-E2); not about the dropdown list."),
 ("724010", "Same customer's Edit Customer reopened after a save (S5-R13); not about another user's new term."),
 ("724151", "Move Customers counts update without reloading the Credit Terms page (S4-R9); not about S3-R7."),
 ("724060", "PRD v12 S9-R1 only defines 'balance' as the amount owed (SV-9493); the S9 cases (724060-724069, 724204) set the amount as unpaid invoices, which is that amount; no case text changes."),
 ("724069", "Title says 'A balance equal to the limit': v12 keeps the word 'balance' and defines it; unchanged."),
 ("723877", "Due on Receipt tooltip (PRD wording): unchanged text; its attached picture ct-p1-02 must be replaced by the new render, which now shows the PRD wording."),
 ("723887", "Empty Inactive tab (S1-23): unchanged text; its attached picture ct-p4-03 must be replaced by the new render."),
 ("724095", "Unchanged text; its attached picture ct-p4-03 must be replaced by the new render."),
 ("723878", "Unchanged text; it attaches ct-p1-02, which must be replaced by the new render."),
 ("723972", "Unchanged text; its attached picture ct-p2-05 (caption now states S8-R6) must be replaced by the new render."),
 ("723974", "Unchanged text; its attached picture ct-p2-05 must be replaced by the new render."),
 ("724159", "Unchanged text; its attached picture ct-p2-05 must be replaced by the new render."),
]
order = ["key", "tms_id", "verdict", "reason", "depends_on", "folder", "title", "preconditions", "steps", "expected", "note", "automation", "refs", "pictures", "held", "owner_format"]
out = {"made": "2026-12-03", "sources": "Chris Ward's answers 20-22 (sheet rows 31-33, 3 Dec 2026); PRD v12 (Confluence 963346440, 3 Dec 2026 13:59Z); design canvas version 1796303444-b88a",
       "cases": [{k: c.get(k) for k in order} for c in C], "keep": [{"tms_id": t, "reason": r} for t, r in KEEP], "no_manual_case": [],
       "pictures_to_replace": {"ct-p1-02-info-tooltip-due-on-receipt.png": ["723877", "723878"],
                               "ct-p4-03-a-new-shop-inactive-tab-empty.png": ["723887", "724095", "724164"],
                               "ct-p2-05-moved.png": ["723972", "723974", "724159"],
                               "_source": "build/credit-terms/design-2026-12-03/images/ (rendered 3 Dec 2026 from canvas version 1796303444-b88a)"}}
json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(C), "cases", len(KEEP), "keep")

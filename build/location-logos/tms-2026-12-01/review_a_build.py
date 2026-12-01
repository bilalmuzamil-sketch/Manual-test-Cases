#!/usr/bin/env python3
"""Worker A (Location Logos, 1 Dec 2026): builds REVIEW-A.json from the drafts below and runs the gates.
Read only / draft only: writes nothing outside this folder. Run: python3 review_a_build.py"""
import json, re, html, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
AUTO = "AUTOMATION: Not available on Build to test Yet - Last checked 12/1/2026"
PRD = "PRD Location Logos, Confluence 1020198918, v17 (25 Nov 2026, Chris Ward)"
TP = "Tech plan Location Logos (21 Nov 2026, written on PRD v15), file TECH-PLAN-Location-Logos-2026-12-01.md"

SIGN = "Sign in as a user whose role has 'Page Access → Settings → App Settings'."
SIGN_WO = "Sign in as a user whose role has 'Page Access → Settings → App Settings' and 'Work orders → Create & Edit'."
DESK = "Use a desktop browser window 1440 pixels wide, at 100% zoom."
ORG = ('Make sure the organization logo in Settings > Organization is a PNG of about 100 KB showing the words "LL ORG" '
       '(upload it there if it is not).')
AH = "Make sure your organization uses AccountingHub."
NOAH = "Use an organization that does not use AccountingHub."


def png(name, words):
    return f'Have a PNG of about 100 KB showing the words "{words}" in large letters, saved as "{name}".'


def loc(name, state="on \"Use organization logo\" and never given a logo of its own"):
    return f'Have a location created for this test, "{name}", {state}.'


def wo(code, locname, state="not invoiced"):
    return f'Have a work order created at "{locname}", {state} (work order {code}).'


OPEN_LOC = "Open Settings > Locations."
R_OPEN_LOC = "The Locations list opens."


def edit(name):
    return f'Click the edit icon on the "{name}" row.'


CHOOSE_LOC = 'Choose "Use location logo".'
CHOOSE_ORG = 'Choose "Use organization logo".'
PENCIL = "Click the pencil button in the logo box."
R_PICKER = "The computer's file window opens."
SAVE = 'Click "Save & Close".'
CLOSE_X = "Click the X at the top right of the window, leaving without saving if the app asks."
MSG_NOLOGO = "Upload a logo for this location, or choose Use organization logo."
MSG_BIG = "The file is too large (601 KB). Allowed maximum size is 600 KB."
MSG_TYPE = "Please upload a valid PNG or JPEG image"
AHLINE = "Changing this logo also changes it on AccountingHub manual invoices, including old ones you reprint."

cases = []


def C(key, verdict, replaces, title, pre, steps, exp, refs, pictures, wrong, changed, based_on, held=False, automation=AUTO):
    assert len(steps) == len(exp), key
    cases.append({
        "key": key, "verdict": verdict, "replaces": replaces, "folder": "Miscellaneous", "title": title,
        "preconditions": pre, "steps": steps,
        "expected": [{"step": i + 1, "results": r if isinstance(r, list) else [r]} for i, r in enumerate(exp)],
        "automation": automation, "refs": refs, "pictures": pictures, "held": held,
        "doc_row": {"case": None, "wrong": wrong, "changed": changed, "based_on": based_on},
    })


P_ORGSAVED = "p1-settings-2-after-1-release-day-use-organization-logo.png"
P_BOX = "p1-settings-3-after-2-use-location-logo-upload-box.png"
P_BLOCK = "p1-settings-4-after-3-save-blocked-with-no-logo.png"
P_OWN = "p1-settings-5-after-4-own-logo-uploaded-and-saved.png"
P_BACK = "p1-settings-6-after-5-back-to-organization-logo-own-logo-kept.png"
P_BEFORE = "p1-settings-1-before-edit-location-today.png"
P_ORG1 = "p4-organization-1-before-settings-organization-today.png"
P_ORG2 = "p4-organization-2-after-settings-organization-after.png"

SHARED_WRONG = ("Shared records HD/LB are changed by other cases in the same folder, so the result depends on the order the "
                "cases run in (Rule 137); ")

# ---------------- Story 1 ----------------
C("LL-A-01", "CORRECT", 10002797, "New Location opens on Use organization logo with no upload box",
  [SIGN, 'Have a location created for this test with "New Location", "LL-S1-1 West", saved without touching the Logo choice.'],
  [OPEN_LOC, 'Click "New Location".', CLOSE_X, edit("LL-S1-1 West")],
  [R_OPEN_LOC,
   ['The New Location window opens.', 'Under Default Color, "Logo" shows two options: "Use organization logo" is chosen and "Use location logo" is not.',
    "No logo upload box shows."],
   "The window closes.",
   ['The Edit Location window opens.', '"Use organization logo" is chosen.', "No logo upload box shows."]],
  "SV-12956 (S1-R2 S1-R3)", [P_ORGSAVED],
  SHARED_WRONG + "'Open every existing location' fails falsely once another case has switched HD or LB to their own logo; "
  "two actions per step and one result for two steps; the release-day half belongs on release day.",
  "Checks the default on New Location and on a new location saved without touching the choice, on a location made for "
  "this test. The release-day half for existing locations is its own held case.",
  [f'{PRD}, S1-R2: "\\"Use organization logo\\" is chosen for every existing location on release day and for every new location."',
   f'{PRD}, S1-R3: "While \\"Use organization logo\\" is chosen, no upload box shows and the location prints the organization logo."'])

C("LL-A-02", "NEW", None, "After the release an existing location shows Use organization logo",
  [SIGN, "Use the production organization and location this check is planned for, signed in as the same user on both days.",
   'Have a location that existed before the release and has not been saved since, "LL-S1-2 Old".',
   'The day before the release, open its Edit Location window and take a screenshot (it has no Logo choice).',
   "On release day, after the release is applied, use the same computer, browser and time-zone settings as for that screenshot."],
  [OPEN_LOC, edit("LL-S1-2 Old")],
  [R_OPEN_LOC,
   ['Under Default Color, "Logo" shows "Use organization logo" chosen and "Use location logo" not chosen.',
    "No logo upload box shows.", "Every other field shows the same value as in the screenshot from the day before.",
    "Take a screenshot and keep both screenshots side by side."]],
  "SV-12956 SV-12961 (S1-R2 S6-R1)", [P_BEFORE, P_ORGSAVED],
  "NEW: his case mixed the release-day check into a case that also creates locations, so it could not be run on its own.",
  "A release-day check of one named existing location, with both sides seen under the same conditions (Rule 141).",
  [f'{PRD}, S1-R2: "\\"Use organization logo\\" is chosen for every existing location on release day and for every new location."',
   f'{PRD}, S6-R1: "Every existing location is set to \\"Use organization logo\\"."'],
  held=True, automation="AUTOMATION: HOLD - runs only on production release day")

C("LL-A-03", "CORRECT", 10002798, "Choosing Use location logo shows an empty upload box below",
  [SIGN, loc("LL-S1-3 North")],
  [OPEN_LOC, edit("LL-S1-3 North"), CHOOSE_LOC],
  [R_OPEN_LOC,
   ['The Edit Location window opens with "Use organization logo" chosen.', "No logo upload box shows."],
   ['A grey logo upload box appears right below the two options (below the grey AccountingHub line where that line shows).',
    "The box is empty, with the pencil button at its top-left corner."]],
  "SV-12956 SV-12957 (S1-R4 S2-R1)", [P_BOX],
  SHARED_WRONG + "\"Edit HD\" expects an empty box, but HD is given its own logo by other cases, so the box may show a logo; "
  "the tooltip check had no hover step.",
  "Uses a location made for this test that has never had its own logo; the tooltip has its own case.",
  [f'{PRD}, S1-R4: "Choosing \\"Use location logo\\" shows the location\'s upload box right below the choice (Story 2)."',
   f'{PRD}, S2-R1: "With no logo yet, the upload box is empty with a pencil button; its tooltip reads \\"Add logo\\"."',
   f'{TP}, D18: "Location window order: \\"Logo\\" label, two radios, AH notice (when shown), upload box, missing-logo red text."'])

C("LL-A-04", "CORRECT", 10002799, "A new location logo reaches the estimate only after Save & Close",
  [SIGN_WO, ORG, loc("LL-S1-4 North"), wo("LL-S1-4", "LL-S1-4 North"), png("LL-S1-4 Own.png", "LL-S1-4 OWN"),
   "Open work order LL-S1-4 in a second browser tab."],
  [OPEN_LOC, edit("LL-S1-4 North"), CHOOSE_LOC, PENCIL, 'Choose "LL-S1-4 Own.png" in the file window.',
   "Switch to the second tab.", "Print the estimate of work order LL-S1-4.", "Switch back to the first tab.", SAVE,
   "Switch to the second tab.", "Print the estimate of work order LL-S1-4 again."],
  [R_OPEN_LOC, 'The Edit Location window opens with "Use organization logo" chosen.', "An empty upload box shows.", R_PICKER,
   'The box shows the "LL-S1-4 OWN" picture. The window is still open.', "Work order LL-S1-4 shows.",
   'The estimate prints the "LL ORG" logo, not "LL-S1-4 OWN".', "The Edit Location window is still open.",
   "The window closes with no message.", "Work order LL-S1-4 shows.", 'The estimate now prints the "LL-S1-4 OWN" logo.'],
  "SV-12956 SV-12957 (S1-R5 S1-R3 S2-R4 S2-R7)", [P_BOX, P_OWN],
  SHARED_WRONG + "steps bundled three actions (\"Edit HD → 'Use location logo' → upload logoB\"); the HD estimate it prints "
  "was never set up; one result covered all steps.",
  "One action per step, its own location and work order, and a result for every step; same expectation (organization logo "
  "before saving, own logo after).",
  [f'{PRD}, S1-R5: "The choice takes effect on Save & Close, not before."',
   f'{PRD}, S2-R4: "An uploaded logo is used only after Save & Close."',
   f'{PRD}, S2-R7: "A chosen file uploads at once and shows in the box."'])

C("LL-A-05", "CORRECT", 10002800, "Closing Edit Location without saving keeps Use organization logo",
  [SIGN_WO, ORG, loc("LL-S1-5 North"), wo("LL-S1-5", "LL-S1-5 North"), png("LL-S1-5 Own.png", "LL-S1-5 OWN")],
  [OPEN_LOC, edit("LL-S1-5 North"), CHOOSE_LOC, PENCIL, 'Choose "LL-S1-5 Own.png" in the file window.', CLOSE_X,
   edit("LL-S1-5 North"), CLOSE_X, "Open work order LL-S1-5.", "Print its estimate."],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.", R_PICKER,
   'The box shows the "LL-S1-5 OWN" picture.', "The window closes.",
   ['"Use organization logo" is chosen.', "No upload box shows."], "The window closes.", "Work order LL-S1-5 opens.",
   'The estimate prints the "LL ORG" logo.'],
  "SV-12956 (S1-E2 S2-R4)", [P_ORGSAVED],
  SHARED_WRONG + "it did not say HD starts on \"Use organization logo\"; it named a Cancel button the design does not show "
  "(the window closes with the X); \"documents unchanged\" had no document to check.",
  "Own location and work order, X as in the design, a printed estimate as the proof.",
  [f'{PRD}, S1-E2: "Closing the window without saving leaves the location\'s logo choice as it was."',
   f'{PRD}, S2-R4: "Closing the window without saving leaves the location\'s logo as it was."'])

C("LL-A-06", "CORRECT", 10002801, "Going back to Use organization logo prints the organization logo at once",
  [SIGN_WO, ORG, loc("LL-S1-6 North", 'on "Use location logo" with its own logo saved, a PNG showing the words "LL-S1-6 OWN"'),
   wo("LL-S1-6", "LL-S1-6 North")],
  ["Open work order LL-S1-6.", "Print its estimate.", OPEN_LOC, edit("LL-S1-6 North"), CHOOSE_ORG, SAVE,
   "Open work order LL-S1-6.", "Print its estimate."],
  ["Work order LL-S1-6 opens.", 'The estimate prints the "LL-S1-6 OWN" logo.', R_OPEN_LOC,
   ['"Use location logo" is chosen.', 'The box shows the "LL-S1-6 OWN" picture.'], "The upload box disappears.",
   "The window closes with no message.", "Work order LL-S1-6 opens.", 'The estimate prints the "LL ORG" logo.'],
  "SV-12956 (S1-R6 S1-R3)", [P_OWN, P_BACK],
  SHARED_WRONG + "the precondition \"HD on location logo B\" is a state other cases change; there was no estimate set up and "
  "no check of what it printed before the switch; bundled steps.",
  "Own location and work order; the estimate is printed before and after the switch in one sitting.",
  [f'{PRD}, S1-R6: "Choosing \\"Use organization logo\\" again and saving returns the location to the organization logo at once."'])

C("LL-A-07", "CORRECT", 10002802, "The location's own logo comes back without a new upload",
  [SIGN_WO, ORG, loc("LL-S1-7 North", 'on "Use location logo" with its own logo saved, a PNG showing the words "LL-S1-7 OWN"'),
   wo("LL-S1-7", "LL-S1-7 North")],
  [OPEN_LOC, edit("LL-S1-7 North"), CHOOSE_ORG, SAVE, edit("LL-S1-7 North"), CHOOSE_LOC, SAVE, "Open work order LL-S1-7.",
   "Print its estimate."],
  [R_OPEN_LOC, 'The box shows the "LL-S1-7 OWN" picture.', "The upload box disappears.", "The window closes with no message.",
   ['"Use organization logo" is chosen.', "No upload box shows."],
   ['The upload box shows the "LL-S1-7 OWN" picture again.', "No file was chosen."],
   "The window closes with no message (no request to upload a logo).", "Work order LL-S1-7 opens.",
   'The estimate prints the "LL-S1-7 OWN" logo.'],
  "SV-12956 (S1-R7 S1-R10)", [P_OWN, P_BACK],
  SHARED_WRONG + "it FAILED in run 54. The expectation is right (PRD S1-R7, S1-R10) and stays; but HD's own logo is replaced "
  "by logo C in other cases (S1-E3 case, new-logo case), so the box can rightly show C, not B, and the result cannot say "
  "whether the product or the shared data failed. \"Save uses B\" had no save step and no document check.",
  "Same expectation, on its own location, with the save step and a printed estimate added.",
  [f'{PRD}, S1-R7: "Choosing \\"Use organization logo\\" again keeps the location\'s own logo."',
   f'{PRD}, S1-R10: "After S1-R7, choosing \\"Use location logo\\" again shows the location\'s own logo in the upload box and uses it on Save & Close, with no new upload."'])

C("LL-A-08", "CORRECT", 10002803, "A new upload is kept unused when Use organization logo is saved",
  [SIGN_WO, ORG, loc("LL-S1-8 North", 'on "Use location logo" with its own logo saved, a PNG showing the words "LL-S1-8 OLD"'),
   png("LL-S1-8 New.png", "LL-S1-8 NEW"), wo("LL-S1-8", "LL-S1-8 North")],
  [OPEN_LOC, edit("LL-S1-8 North"), PENCIL, 'Choose "LL-S1-8 New.png" in the file window.', CHOOSE_ORG, SAVE,
   "Open work order LL-S1-8.", "Print its estimate.", OPEN_LOC, edit("LL-S1-8 North"), CHOOSE_LOC],
  [R_OPEN_LOC, 'The box shows the "LL-S1-8 OLD" picture.', R_PICKER, 'The box shows the "LL-S1-8 NEW" picture.',
   "The upload box disappears.", "The window closes with no message.", "Work order LL-S1-8 opens.",
   'The estimate prints the "LL ORG" logo.', R_OPEN_LOC, ['"Use organization logo" is chosen.', "No upload box shows."],
   'The upload box shows the "LL-S1-8 NEW" picture, not "LL-S1-8 OLD".'],
  "SV-12956 (S1-E3 S1-R7)", [P_BACK],
  SHARED_WRONG + "it FAILED in run 54. The expectation is right (PRD S1-E3) and stays. Step 1 bundled opening and uploading, "
  "\"HD prints ORG A\" had no document step, and \"Later choose\" did not say to reopen the window.",
  "Same expectation, own location and work order, one action per step, printed estimate added.",
  [f'{PRD}, S1-E3: "If a new logo is uploaded and \\"Use organization logo\\" is then chosen before Save & Close, saving keeps the new upload as the location\'s own logo, unused (S1-R7); choosing \\"Use location logo\\" later brings back that new upload."'])

C("LL-A-09", "CORRECT", 10002804, "Save & Close with Use location logo and no logo saves nothing",
  [SIGN, loc("LL-S1-9 North", 'on "Use organization logo", never given a logo of its own, with Address 2 saved as "LL-S1-9 Suite A"')],
  [OPEN_LOC, edit("LL-S1-9 North"), 'Replace Address 2 with "LL-S1-9 Suite B".', CHOOSE_LOC, SAVE, CLOSE_X, edit("LL-S1-9 North")],
  [R_OPEN_LOC, '"Use organization logo" is chosen and Address 2 reads "LL-S1-9 Suite A".', 'Address 2 reads "LL-S1-9 Suite B".',
   "An empty upload box shows.",
   ["The window stays open.", f'Red text under the upload box reads exactly "{MSG_NOLOGO}"',
    f'A red error toast at the bottom right reads "{MSG_NOLOGO}", with a "Close" button.'],
   "The window closes.",
   ['Address 2 still reads "LL-S1-9 Suite A" (the change was not saved).', '"Use organization logo" is chosen.']],
  "SV-12956 (S1-N2 S1 error handling)", [P_BLOCK],
  SHARED_WRONG + "LB is given its own logo by the \"edit location B\" case, so it may no longer be a location with no logo; "
  "\"Nothing saved\" had no control a tester can see.",
  "Own location with no logo, and an Address 2 change that must not be saved as the visible control.",
  [f'{PRD}, S1-N2: "If \\"Use location logo\\" is chosen and the location has no logo of its own, Save & Close saves nothing and shows \\"{MSG_NOLOGO}\\""',
   f'{PRD}, Story 1 Error Handling: "the message \\"{MSG_NOLOGO}\\" shows in red under the upload box ... The same text shows as an error toast"',
   f'{TP}, Phase 4: "Logo preflight before existing hours/remit/location writes."'])

C("LL-A-10", "CORRECT", 10002805, "The no-logo red text goes when Use organization logo is chosen",
  [SIGN, loc("LL-S1-10 North")],
  [OPEN_LOC, edit("LL-S1-10 North"), CHOOSE_LOC, SAVE, CHOOSE_ORG, SAVE, edit("LL-S1-10 North")],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.",
   f'Red text under the box reads "{MSG_NOLOGO}"', ["The upload box and the red text disappear."],
   "The window closes with no message.", '"Use organization logo" is chosen.'],
  "SV-12956 (S1 error handling)", [P_BLOCK, P_ORGSAVED],
  "\"Trigger the no-logo error\" is not an action a tester can follow; two fixes were bundled in one case so one failure "
  "hid the other (Rule 136); no record was set up.",
  "Split in two: this part clears the text by choosing \"Use organization logo\".",
  [f'{PRD}, Story 1 Error Handling: "shows in red under the upload box and stays until the user chooses \\"Use organization logo\\" or uploads a logo."'])

C("LL-A-11", "CORRECT", 10002805, "The no-logo red text goes when a logo is uploaded",
  [SIGN, loc("LL-S1-11 North"), png("LL-S1-11 Own.png", "LL-S1-11 OWN")],
  [OPEN_LOC, edit("LL-S1-11 North"), CHOOSE_LOC, SAVE, PENCIL, 'Choose "LL-S1-11 Own.png" in the file window.', SAVE,
   edit("LL-S1-11 North")],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.", f'Red text under the box reads "{MSG_NOLOGO}"',
   R_PICKER, ['The box shows the "LL-S1-11 OWN" picture.', "The red text is gone."], "The window closes with no message.",
   ['"Use location logo" is chosen.', 'The box shows the "LL-S1-11 OWN" picture.']],
  "SV-12956 (S1 error handling)", [P_BLOCK, P_OWN],
  "Same as the first part: not a runnable trigger, two fixes in one case.",
  "Second part of the split: the text clears when a logo is uploaded, then the save succeeds.",
  [f'{PRD}, Story 1 Error Handling: "stays until the user chooses \\"Use organization logo\\" or uploads a logo."'])

C("LL-A-12", "CORRECT", 10002806, "New Location checks required fields before the logo message",
  [SIGN],
  [OPEN_LOC, 'Click "New Location".', CHOOSE_LOC, SAVE, 'Type "LL-S1-12 West" in Name.', 'Type "1 Test Street" in Address 1.',
   'Type "Lethbridge" in City.', "Fill in any other field the window still marks as required.", SAVE, CLOSE_X],
  [R_OPEN_LOC, "The New Location window opens.", "An empty upload box shows.",
   ["The window stays open.", "Name, Address 1 and City show their required-field messages.",
    f'The red text "{MSG_NOLOGO}" does not show, and no error toast shows.'],
   'Name reads "LL-S1-12 West".', 'Address 1 reads "1 Test Street".', 'City reads "Lethbridge".',
   "No field shows a required-field message.",
   ["The window stays open.", f'Red text under the upload box reads "{MSG_NOLOGO}"', "The same words show in a red error toast."],
   ["The window closes.", 'The Locations list does not show "LL-S1-12 West"; the locations that were there before are still listed.']],
  "SV-12956 (S1-N3 S1-N2)", [P_BLOCK],
  "Steps bundled four actions; \"no side effects\" had no check; one result line for two saves.",
  "One action per step, a result for each save, and the Locations list as proof that nothing was created.",
  [f'{PRD}, S1-N3: "On New Location, the window\'s own required-field checks (Name, Address, City and the rest) run first, as today; the logo message shows once those pass."'])

C("LL-A-13", "CORRECT", 10002807, "A new location saved with its own logo prints it on its estimate",
  [SIGN_WO, ORG, png("LL-S1-13 Own.png", "LL-S1-13 OWN"), 'Have a customer created for this test with an asset, "LL-S1-13 Customer".'],
  [OPEN_LOC, 'Click "New Location".', 'Type "LL-S1-13 West" in Name.', 'Type "13 Test Street" in Address 1.', 'Type "Lethbridge" in City.',
   "Fill in any other field the window marks as required.", CHOOSE_LOC, PENCIL, 'Choose "LL-S1-13 Own.png" in the file window.',
   SAVE, 'Switch the top bar to "LL-S1-13 West".', 'Create a work order for "LL-S1-13 Customer" (work order LL-S1-13).',
   "Print the estimate of work order LL-S1-13."],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', 'Name reads "LL-S1-13 West".', 'Address 1 reads "13 Test Street".',
   'City reads "Lethbridge".', "No field shows a required-field message.", "An empty upload box shows.", R_PICKER,
   'The box shows the "LL-S1-13 OWN" picture.', ['The window closes.', 'The Locations list shows "LL-S1-13 West".'],
   'The top bar shows "LL-S1-13 West".', "Work order LL-S1-13 is created.", 'The estimate prints the "LL-S1-13 OWN" logo.'],
  "SV-12956 SV-12957 (S1-R4 S2-R6 S2-R7)", [P_BOX, P_OWN],
  "Step 1 bundled the whole form, the logo choice and the upload; \"Create estimate at that location\" did not say how the "
  "estimate belongs to the new location.",
  "One action per step; the work order is created at the new location from the top bar.",
  [f'{PRD}, S1-R4: "Choosing \\"Use location logo\\" shows the location\'s upload box right below the choice (Story 2)."',
   f'{PRD}, S2-R6: "Saving with a new logo changes the location\'s estimates and future invoices"'])

C("LL-A-14", "CORRECT", 10002808, "AccountingHub line shows on Edit Location under both options",
  [SIGN, AH, loc("LL-S1-14 North")],
  [OPEN_LOC, edit("LL-S1-14 North"), CHOOSE_LOC, CHOOSE_ORG],
  [R_OPEN_LOC,
   ['"Use organization logo" is chosen.', f'Directly under the two options, small grey text reads exactly "{AHLINE}"'],
   ["The grey line stays where it was, directly under the two options.", "The upload box appears below the grey line."],
   ["The grey line is still there, in the same place.", "The upload box is gone."]],
  "SV-12956 (S1-R8 S1-R9)", [P_ORGSAVED, P_BOX],
  "Two windows and two options were bundled into two steps with one result; \"stays in place\" had no before/after step. The "
  "note about SV-13132 is good and is kept in the doc for him, not in the tester text.",
  "Split into Edit Location and New Location; each option is its own step with a result.",
  [f'{PRD}, S1-R8: "For an organization that uses AccountingHub, a line of small grey text sits directly under the two logo options and reads \\"{AHLINE}\\" (S8-R3)."',
   f'{PRD}, S1-R9: "When the line shows, it shows on both New Location and Edit Location, whichever logo option is chosen, and it stays in place when the choice changes."'])

C("LL-A-15", "CORRECT", 10002808, "AccountingHub line shows on New Location under both options",
  [SIGN, AH],
  [OPEN_LOC, 'Click "New Location".', CHOOSE_LOC, CHOOSE_ORG],
  [R_OPEN_LOC,
   ['"Use organization logo" is chosen.', f'Directly under the two options, small grey text reads exactly "{AHLINE}"'],
   ["The grey line stays directly under the two options.", "The upload box appears below the grey line."],
   ["The grey line is still there, in the same place.", "The upload box is gone."]],
  "SV-12956 (S1-R8 S1-R9)", [P_BOX],
  "As for the Edit Location part (split).", "New Location part of the split.",
  [f'{PRD}, S1-R9: "it shows on both New Location and Edit Location, whichever logo option is chosen"'])

C("LL-A-16", "CORRECT", 10002809, "No AccountingHub line for an organization without AccountingHub",
  [SIGN, NOAH, loc("LL-S1-16 North")],
  [OPEN_LOC, edit("LL-S1-16 North"), CHOOSE_LOC, CLOSE_X, 'Click "New Location".', CHOOSE_LOC],
  [R_OPEN_LOC,
   ['"Logo" shows the two options with "Use organization logo" chosen.', "No grey line about AccountingHub shows under them."],
   ["The upload box shows directly under the two options.", "No grey line about AccountingHub shows."], "The window closes.",
   ['"Logo" shows the two options.', "No grey line about AccountingHub shows."],
   ["The upload box shows directly under the two options.", "No grey line about AccountingHub shows."]],
  "SV-12956 (S1-N4)", [P_OWN],
  "\"Line never shown\" had no control showing the tester was looking at the right place; both windows and options were in one step.",
  "The two logo options (and the box) are the visible control; each window and option is its own step.",
  [f'{PRD}, S1-N4: "An organization that does not use AccountingHub never sees the line, on New Location or Edit Location, whichever logo option is chosen."'])

C("LL-A-17", "CORRECT", 10002810, "Without App Settings the Locations page cannot be opened",
  ["Sign in as a user whose role has 'Work orders → Create & Edit' but not 'Page Access → Settings → App Settings'."],
  ["Open Work Orders.", "Try to open Settings > Locations from the menu."],
  ["The work order list opens (the sign-in works).",
   "Settings > Locations does not open: it is not offered in the menu, or choosing it does not show the Locations list."],
  "SV-12956 (S1-N1)", [],
  "\"Blocked as today\" does not say what the tester should see, and \"as today\" has no reference side (Rule 141); "
  "the direct-address step needs knowledge a tester is not given; the role was not described.",
  "A role named by what it has and lacks, a control that the sign-in works, and a plain result.",
  [f'{PRD}, S1-N1: "If the user does not have the \'Page Access → Settings → App Settings\' setting, they cannot open Settings > Locations, as today."'])

C("LL-A-18", "NEW", None, "Without App Settings the Organization settings cannot be opened",
  ["Sign in as a user whose role has 'Work orders → Create & Edit' but not 'Page Access → Settings → App Settings'."],
  ["Open Work Orders.", "Try to open Settings > Organization from the menu."],
  ["The work order list opens (the sign-in works).",
   "Settings > Organization does not open: it is not offered in the menu, or choosing it does not show the organization logo and fields."],
  "SV-12960 SV-13223 (S5 prerequisite)", [],
  "NEW: no case checked that the organization logo page stays closed to users without App Settings.",
  "Same check as the Locations page, for Settings > Organization.",
  [f'{PRD}, Key Decisions, Permissions: "Viewing and changing a location\'s logo is governed by \'Page Access → Settings → App Settings\', the same setting that governs Settings > Organization, where the organization logo lives."',
   'SV-13223 (task): "A user without App Settings access can\'t open either page."'])

C("LL-A-19", "CORRECT", 10002811, "Changing another location's logo leaves the top-bar location as it was",
  [SIGN_WO, ORG, loc("LL-S1-19 North"), loc("LL-S1-19 South"), png("LL-S1-19 South.png", "LL-S1-19 SOUTH"),
   wo("LL-S1-19A", "LL-S1-19 North"), wo("LL-S1-19B", "LL-S1-19 South"), 'Make sure the top bar shows "LL-S1-19 North".'],
  [OPEN_LOC, edit("LL-S1-19 South"), CHOOSE_LOC, PENCIL, 'Choose "LL-S1-19 South.png" in the file window.', SAVE,
   edit("LL-S1-19 North"), CLOSE_X, "Open work order LL-S1-19B.", "Print its estimate.", "Open work order LL-S1-19A.",
   "Print its estimate."],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.", R_PICKER,
   'The box shows the "LL-S1-19 SOUTH" picture.', ['The window closes.', 'The top bar still shows "LL-S1-19 North".'],
   ['"Use organization logo" is chosen.', "No upload box shows."], "The window closes.", "Work order LL-S1-19B opens.",
   'The estimate prints the "LL-S1-19 SOUTH" logo.', "Work order LL-S1-19A opens.", 'The estimate prints the "LL ORG" logo.'],
  "SV-12956 SV-13220 (S1-R5 tech plan D5)", [P_OWN],
  SHARED_WRONG + "\"Check LB and HD documents\" did not name a document; steps bundled.",
  "Own pair of locations and work orders; the edited location's estimate and the top-bar location's estimate are both printed.",
  [f'{TP}, D5: "Validate target organization membership ... Existing Settings can edit B while top bar is A."',
   'SV-13220 (task): "Editing a location other than the one in the top bar saves to that location"'])

C("LL-A-20", "CORRECT", 10002812, "With no organization logo the estimate prints no logo",
  [SIGN_WO, "Use an organization that has never had a logo uploaded in Settings > Organization.",
   loc("LL-S1-20 North"), wo("LL-S1-20", "LL-S1-20 North")],
  ["Open work order LL-S1-20.", "Print its estimate."],
  ["Work order LL-S1-20 opens.",
   ["The estimate prints no logo at the top.", 'The location name "LL-S1-20 North", its address and phone still print at the top.']],
  "SV-12956 SV-12958 (S1-E1 S3-N1)", [],
  "\"Same as today\" has no reference side (Rule 141); the estimate it prints was never set up.",
  "States the exact result from S3-N1 (no logo on an estimate) with the letterhead as the control.",
  [f'{PRD}, S1-E1: "If the organization has no logo, a location on \\"Use organization logo\\" prints what each document prints today for a shop with no logo (S3-N1)."',
   f'{PRD}, S3-N1: "Estimates, invoices of every kind, credit memos, part sale credits, report PDFs and AccountingHub manual invoice letterheads print no logo."',
   f'{PRD}, Business Case: "the name, address and phone at the top of an estimate or invoice come from the location that issued it."'])

# ---------------- Story 2 ----------------
C("LL-A-21", "CORRECT", 10002813, "Empty upload box shows the Add logo tooltip",
  [SIGN, DESK, loc("LL-S2-21 North")],
  [OPEN_LOC, edit("LL-S2-21 North"), CHOOSE_LOC, "Hover over the pencil button."],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', ["An empty grey upload box shows, with the pencil button at its top-left corner."],
   'A tooltip reads "Add logo".'],
  "SV-12957 (S2-R1)", [P_BOX],
  SHARED_WRONG + "LB may already have its own logo, so the box would not be empty.",
  "Own location with no logo; opening steps added.",
  [f'{PRD}, S2-R1: "With no logo yet, the upload box is empty with a pencil button; its tooltip reads \\"Add logo\\"."'])

C("LL-A-22", "CORRECT", 10002814, "Upload box with a saved logo shows the Change logo tooltip",
  [SIGN, DESK, loc("LL-S2-22 North", 'on "Use location logo" with its own logo saved, a PNG showing the words "LL-S2-22 OWN"')],
  [OPEN_LOC, edit("LL-S2-22 North"), "Hover over the pencil button."],
  [R_OPEN_LOC, ['"Use location logo" is chosen.', 'The box shows the "LL-S2-22 OWN" picture with the pencil button over its top-left corner.'],
   'A tooltip reads "Change logo".'],
  "SV-12957 (S2-R2)", [P_OWN],
  SHARED_WRONG + "there was no step to open the window, and HD may have been switched back to the organization logo by another case.",
  "Own location already on its own logo; opening steps added.",
  [f'{PRD}, S2-R2: "With a logo, the box shows it with the pencil button; its tooltip reads \\"Change logo\\"."'])

C("LL-A-23", "CORRECT", 10002815, "The pencil button opens the file window and the file shows at once",
  [SIGN, loc("LL-S2-23 North"), png("LL-S2-23 Own.png", "LL-S2-23 OWN")],
  [OPEN_LOC, edit("LL-S2-23 North"), CHOOSE_LOC, PENCIL, 'Choose "LL-S2-23 Own.png" in the file window.'],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.", R_PICKER,
   ['The box shows the "LL-S2-23 OWN" picture straight away.', "The window is still open (nothing was saved yet)."]],
  "SV-12957 (S2-R3 S2-R7)", [P_OWN],
  "It needs browser developer tools (Slow 3G), which a manual tester does not use (Rule 114); the spinner part cannot be "
  "set up by hand and is listed as no manual case.",
  "Keeps the parts a tester can see by hand: the file window opens and the picture shows at once.",
  [f'{PRD}, S2-R3: "The pencil button opens the file picker."', f'{PRD}, S2-R7: "A chosen file uploads at once and shows in the box."'])

C("LL-A-24", "CORRECT", 10002821, "Save-blocked toast closes with Close and goes after about 2 minutes",
  [SIGN, loc("LL-S1-24 North"), "Have a clock or timer that shows seconds."],
  [OPEN_LOC, edit("LL-S1-24 North"), CHOOSE_LOC, SAVE, 'Click "Close" on the toast.', SAVE,
   "Wait 1 minute 45 seconds without clicking anything.", "Wait 30 seconds more."],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.",
   f'A red error toast at the bottom right reads "{MSG_NOLOGO}", with a "Close" button.',
   ["The toast disappears.", "The red text under the upload box is still there."], "The toast shows again.",
   "The toast is still showing.", ["The toast has gone by itself.", "The red text under the upload box is still there."]],
  "SV-12956 (S1 error handling, User Feedback Summary)", [P_BLOCK],
  "\"Trigger each refusal; wait / close\" bundled every action; \"closes on X\" names an X, but the design's toast has a "
  "\"Close\" button; \"stays ≤2 min\" gives no time points to judge.",
  "Split per message; each has a Close step and a timed wait with fixed time points.",
  [f'{PRD}, Story 1 Error Handling: "The same text shows as an error toast, which stays up to 2 minutes or until closed."',
   f'{TP}, Phase 4: "Error notifications reuse dismissible 120000ms wrapper."'])

C("LL-A-25", "CORRECT", 10002821, "Too-large file toast closes with Close and goes after about 2 minutes",
  [SIGN, loc("LL-S2-25 North"), 'Have a PNG file of exactly 600,001 bytes, "LL-S2-25 Big.png" (the file\'s Properties show 600,001 bytes).',
   "Have a clock or timer that shows seconds."],
  [OPEN_LOC, edit("LL-S2-25 North"), CHOOSE_LOC, PENCIL, 'Choose "LL-S2-25 Big.png" in the file window.', 'Click "Close" on the toast.',
   PENCIL, 'Choose "LL-S2-25 Big.png" in the file window.', "Wait 1 minute 45 seconds without clicking anything.", "Wait 30 seconds more."],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.", R_PICKER,
   [f'A red error toast reads "{MSG_BIG}"', "The upload box stays empty."], "The toast disappears.", R_PICKER,
   "The toast shows again.", "The toast is still showing.", ["The toast has gone by itself.", "The upload box is still empty."]],
  "SV-12957 (S2-N1 S2 error handling, User Feedback Summary)", [P_BOX],
  "As above (split of the toast case).", "Too-large message for a location: words, Close and the 2-minute limit.",
  [f'{PRD}, S2-N1: "A file over 600 KB is refused before upload with \\"The file is too large (N KB). Allowed maximum size is 600 KB.\\", where N is the file size in KB, rounded up."',
   f'{PRD}, Story 2 Error Handling: "Both refusal messages show as error toasts that stay up to 2 minutes or until closed. The location\'s saved logo is unchanged."'])

C("LL-A-26", "CORRECT", 10002821, "Wrong file type toast closes with Close and goes after about 2 minutes",
  [SIGN, loc("LL-S2-26 North"), 'Have a GIF picture, "LL-S2-26 Logo.gif".', "Have a clock or timer that shows seconds."],
  [OPEN_LOC, edit("LL-S2-26 North"), CHOOSE_LOC, PENCIL, 'Choose "LL-S2-26 Logo.gif" in the file window, switching it to show all files if needed.', 'Click "Close" on the toast.',
   PENCIL, 'Choose "LL-S2-26 Logo.gif" in the file window, switching it to show all files if needed.', "Wait 1 minute 45 seconds without clicking anything.", "Wait 30 seconds more."],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.", R_PICKER,
   [f'A red error toast reads "{MSG_TYPE}"', "The upload box stays empty."], "The toast disappears.", R_PICKER,
   "The toast shows again.", "The toast is still showing.", ["The toast has gone by itself.", "The upload box is still empty."]],
  "SV-12957 (S2-N2 S2 error handling, User Feedback Summary)", [P_BOX],
  "As above (split of the toast case).", "Wrong-type message for a location: words, Close and the 2-minute limit.",
  [f'{PRD}, S2-N2: "A file that is not PNG or JPEG is refused with \\"{MSG_TYPE}\\"."',
   f'{PRD}, Story 2 Error Handling: "Both refusal messages show as error toasts that stay up to 2 minutes or until closed."'])

C("LL-A-27", "NEW", None, "Organization logo refusal toasts close with Close and go after 2 minutes",
  [SIGN, ORG, 'Have a PNG file of exactly 600,001 bytes, "LL-S5-27 Big.png".', 'Have a GIF picture, "LL-S5-27 Logo.gif".',
   "Have a clock or timer that shows seconds."],
  ["Open Settings > Organization.", "Click the pencil button above the logo.", 'Choose "LL-S5-27 Big.png" in the file window.',
   'Click "Close" on the toast.', "Click the pencil button above the logo.", 'Choose "LL-S5-27 Logo.gif" in the file window, switching it to show all files if needed.',
   "Wait 1 minute 45 seconds without clicking anything.", "Wait 30 seconds more."],
  ['The Organization tab shows the "LL ORG" logo.', R_PICKER,
   [f'A red error toast reads "{MSG_BIG}"', 'The logo still shows "LL ORG".'], "The toast disappears.", R_PICKER,
   [f'A red error toast reads "{MSG_TYPE}"', 'The logo still shows "LL ORG".'], "The toast is still showing.", "The toast has gone by itself."],
  "SV-12960 (S5-N1 S5-N2, User Feedback Summary)", [P_ORG2],
  "NEW: no case checked how long the organization page's refusal toasts stay or that they close with Close.",
  "Both organization refusal toasts, with Close and the 2-minute limit.",
  [f'{PRD}, User Feedback Summary: "Logo file over 600 KB (location or organization) | \\"The file is too large (N KB). Allowed maximum size is 600 KB.\\" | Error toast, up to 2 minutes or until closed"',
   f'{PRD}, User Feedback Summary: "Logo file not PNG or JPEG (location or organization) | \\"{MSG_TYPE}\\" | Error toast, up to 2 minutes or until closed"'])

C("LL-A-28", "CORRECT", 10002822, "A failed upload keeps the saved logo in the box",
  [SIGN, loc("LL-S2-28 North", 'on "Use location logo" with its own logo saved, a PNG showing the words "LL-S2-28 OLD"'),
   png("LL-S2-28 New.png", "LL-S2-28 NEW"), "Use a computer whose network you can turn off and on (for example its Wi-Fi)."],
  [OPEN_LOC, edit("LL-S2-28 North"), "Turn off the computer's network connection.", PENCIL,
   'Choose "LL-S2-28 New.png" in the file window.', "Turn the computer's network connection back on.", CLOSE_X, edit("LL-S2-28 North")],
  [R_OPEN_LOC, 'The box shows the "LL-S2-28 OLD" picture.', "The Edit Location window is still open.", R_PICKER,
   ["An error message shows that the upload failed.", 'The box still shows the "LL-S2-28 OLD" picture.'],
   "The Edit Location window is still open.", "The window closes.", 'The box shows the "LL-S2-28 OLD" picture.'],
  "SV-12957 (S2 error handling)", [P_OWN],
  SHARED_WRONG + "it used browser developer tools (offline mode), which a manual tester does not use; the retry half is its own case.",
  "Turning the computer's network off is something a tester can do by hand. The exact words of the failure message are a PO "
  "question (the PRD says only \"the same error message ShopView shows today\").",
  [f'{PRD}, Story 2 Error Handling: "Any other upload failure (for example a lost connection or a server error) shows the same error message ShopView shows today for that failure. Nothing is uploaded, the box keeps what it showed before, and choosing the file again tries again."'])

C("LL-A-29", "CORRECT", 10002824, "Choosing the same file again after a failed upload uploads it",
  [SIGN, loc("LL-S2-29 North", 'on "Use location logo" with its own logo saved, a PNG showing the words "LL-S2-29 OLD"'),
   png("LL-S2-29 New.png", "LL-S2-29 NEW"), "Use a computer whose network you can turn off and on (for example its Wi-Fi)."],
  [OPEN_LOC, edit("LL-S2-29 North"), "Turn off the computer's network connection.", PENCIL, 'Choose "LL-S2-29 New.png" in the file window.',
   "Turn the computer's network connection back on.", PENCIL, 'Choose the same file, "LL-S2-29 New.png", again.', SAVE, edit("LL-S2-29 North")],
  [R_OPEN_LOC, 'The box shows the "LL-S2-29 OLD" picture.', "The Edit Location window is still open.", R_PICKER,
   ["An error message shows that the upload failed.", 'The box still shows the "LL-S2-29 OLD" picture.'],
   "The Edit Location window is still open.", R_PICKER, 'The box shows the "LL-S2-29 NEW" picture.',
   "The window closes with no message.", 'The box shows the "LL-S2-29 NEW" picture.'],
  "SV-12957 (S2 error handling tech plan same-file retry)", [P_OWN],
  "Picking the same file twice after a successful upload has nothing a tester can see; the tech plan's same-file point is "
  "about trying again after a failure.",
  "The same file is chosen again after a failed upload and must upload and save.",
  [f'{PRD}, Story 2 Error Handling: "choosing the file again tries again."',
   f'{TP}, Phase 4: "Same-file retry resets the input."'])

C("LL-A-30", "CORRECT", 10002823, "The last of several uploads is the one saved",
  [SIGN, loc("LL-S2-30 North"), png("LL-S2-30 First.png", "LL-S2-30 FIRST"), png("LL-S2-30 Second.png", "LL-S2-30 SECOND")],
  [OPEN_LOC, edit("LL-S2-30 North"), CHOOSE_LOC, PENCIL, 'Choose "LL-S2-30 First.png" in the file window.', PENCIL,
   'Choose "LL-S2-30 Second.png" in the file window.', SAVE, edit("LL-S2-30 North")],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.", R_PICKER, 'The box shows the "LL-S2-30 FIRST" picture.',
   R_PICKER, 'The box shows the "LL-S2-30 SECOND" picture.', "The window closes with no message.",
   ['"Use location logo" is chosen.', 'The box shows the "LL-S2-30 SECOND" picture.']],
  "SV-12957 (S2-E1)", [P_OWN],
  SHARED_WRONG + "\"LOGO C saved\" had no step showing what was saved.",
  "Own location; the window is reopened to see the saved logo.",
  [f'{PRD}, S2-E1: "Uploading several files before saving: the last one shown in the box is the one saved."'])

C("LL-A-31", "CORRECT", 10002826, "A new saved logo changes the estimate and new invoices only",
  [SIGN_WO, loc("LL-S2-31 North", 'on "Use location logo" with its own logo saved, a PNG showing the words "LL-S2-31 OLD"'),
   wo("LL-S2-31A", "LL-S2-31 North", "invoiced while that logo was saved"),
   wo("LL-S2-31B", "LL-S2-31 North", "not invoiced, with one labor line"), png("LL-S2-31 New.png", "LL-S2-31 NEW")],
  [OPEN_LOC, edit("LL-S2-31 North"), PENCIL, 'Choose "LL-S2-31 New.png" in the file window.', SAVE, "Open work order LL-S2-31A.",
   "Print its invoice.", "Open work order LL-S2-31B.", "Print its estimate.", "Invoice work order LL-S2-31B.", "Print its invoice."],
  [R_OPEN_LOC, 'The box shows the "LL-S2-31 OLD" picture.', R_PICKER, 'The box shows the "LL-S2-31 NEW" picture.',
   "The window closes with no message.", "Work order LL-S2-31A opens.", 'The invoice still prints the "LL-S2-31 OLD" logo.',
   "Work order LL-S2-31B opens.", 'The estimate prints the "LL-S2-31 NEW" logo.', "Work order LL-S2-31B is invoiced.",
   'The new invoice prints the "LL-S2-31 NEW" logo.'],
  "SV-12957 SV-12959 (S2-R6 S4-R1 S4-R2)", [P_OWN],
  SHARED_WRONG + "step 2 bundled three documents with one result line.",
  "Own location and two work orders; each document is one step with its own result.",
  [f'{PRD}, S2-R6: "Saving with a new logo changes the location\'s estimates and future invoices; documents already final keep theirs (Story 4)."'])

# ---------------- Story 5 ----------------
C("LL-A-32", "CORRECT", 10002879, "Design: Settings > Organization keeps its logo where it was",
  [SIGN, DESK, AH, ORG, f"Open the attached pictures {P_ORG1} and {P_ORG2} at 100% zoom beside the screen."],
  ["Open Settings > Organization.", "Make the browser window 1536 pixels wide."],
  [['The "Organization" tab is chosen, with "Invoice" and "Work Orders" beside it.',
    "In the left column, the square blue pencil button sits above the logo, and the logo shows below it with no grey box around it, as in both pictures.",
    'The company fields are on the right, with "Save Details" under them.',
    f'Small grey text in the left column, under the logo, reads "{AHLINE}", as in the second picture.'],
   ["The pencil button, the logo, the grey text and the fields keep the same layout.", "Nothing overlaps or is cut off."]],
  "SV-12960 (S5-R1 S5-R5 tech plan D18)", [P_ORG1, P_ORG2],
  "\"Same upload box, same place\" gave no picture or reference side to compare with (Rule 141); it named the tech-plan "
  "pin \"D18\" in tester text.",
  "Design case compared with the design's before and after pictures, plus the AccountingHub line and a second width.",
  [f'{PRD}, S5-R1: "The organization logo stays in Settings > Organization, with the same upload box in the same place."',
   f'{TP}, D18: "Organization exactly as today (pencil above the image, no grey box)"',
   'Design board "Settings > Organization, before and after", caption: "Same screen, same place, same upload rules"'])

C("LL-A-33", "CORRECT", 10002880, "A new organization logo changes only locations on Use organization logo",
  [SIGN_WO, loc("LL-S5-33 North"), loc("LL-S5-33 South", 'on "Use location logo" with its own logo saved, a PNG showing the words "LL-S5-33 SOUTH"'),
   wo("LL-S5-33A", "LL-S5-33 North"), wo("LL-S5-33B", "LL-S5-33 South"),
   'Upload a PNG showing the words "LL-S5-33 ORG OLD" as the organization logo in Settings > Organization.',
   png("LL-S5-33 Org New.png", "LL-S5-33 ORG NEW")],
  ["Open work order LL-S5-33A.", "Print its estimate.", "Open Settings > Organization.", "Click the pencil button above the logo.",
   'Choose "LL-S5-33 Org New.png" in the file window.', "Open work order LL-S5-33A.", "Print its estimate.",
   "Open work order LL-S5-33B.", "Print its estimate."],
  ["Work order LL-S5-33A opens.", 'The estimate prints the "LL-S5-33 ORG OLD" logo.', 'The Organization tab shows the "LL-S5-33 ORG OLD" logo.',
   R_PICKER, 'The logo spot shows "LL-S5-33 ORG NEW".', "Work order LL-S5-33A opens.", 'The estimate prints the "LL-S5-33 ORG NEW" logo.',
   "Work order LL-S5-33B opens.", 'The estimate prints the "LL-S5-33 SOUTH" logo.'],
  "SV-12960 (S5-R2)", [P_ORG2],
  "HD and LB states are changed by other cases; no estimates were set up and nothing showed what LB printed before the replacement.",
  "Own pair of locations and work orders; the estimate is printed before and after the replacement in one sitting.",
  [f'{PRD}, S5-R2: "Replacing it changes the logo of every location that is on \\"Use organization logo\\", from that moment on."'])

C("LL-A-34", "CORRECT", 10002884, "AccountingHub line shows under the organization logo",
  [SIGN, AH, ORG],
  ["Open Settings > Organization."],
  [['The "LL ORG" logo shows with the pencil button above it.', f'Small grey text under the logo reads exactly "{AHLINE}"']],
  "SV-12960 (S5-R5)", [P_ORG2],
  "Two organizations were bundled in one case with one step each and no control for the \"none\" half.",
  "Split: this part is the AccountingHub organization.",
  [f'{PRD}, S5-R5: "For an organization that uses AccountingHub, the same line of small grey text sits directly under the organization logo and reads \\"{AHLINE}\\" (S8-R3)."'])

C("LL-A-35", "CORRECT", 10002884, "No AccountingHub line on the Organization page without AccountingHub",
  [SIGN, NOAH, ORG],
  ["Open Settings > Organization."],
  [['The "LL ORG" logo shows with the pencil button above it.', "No grey text about AccountingHub shows under the logo."]],
  "SV-12960 (S5-N3)", [P_ORG1],
  "As above (split); the \"none\" half had no control.", "The logo and pencil button are the visible control.",
  [f'{PRD}, S5-N3: "An organization that does not use AccountingHub never sees that line."'])

C("LL-A-36", "CORRECT", 10002885, "A new organization logo is used at once without Save Details",
  [SIGN_WO, loc("LL-S5-36 North"), wo("LL-S5-36", "LL-S5-36 North"),
   'Upload a PNG showing the words "LL-S5-36 ORG OLD" as the organization logo in Settings > Organization.',
   png("LL-S5-36 Org New.png", "LL-S5-36 ORG NEW")],
  ["Open Settings > Organization.", "Click the pencil button above the logo.", 'Choose "LL-S5-36 Org New.png" in the file window.',
   'Without clicking "Save Details", open work order LL-S5-36.', "Print its estimate."],
  ['The Organization tab shows the "LL-S5-36 ORG OLD" logo.', R_PICKER, 'The logo spot shows "LL-S5-36 ORG NEW".',
   "Work order LL-S5-36 opens.", 'The estimate prints the "LL-S5-36 ORG NEW" logo.'],
  "SV-12960 (S5-R1 S5-R2 tech plan D2)", [P_ORG2],
  "Step 2 bundled leaving the page and printing; no estimate was set up; the expected logo was not named.",
  "Own location and work order; the \"do not click Save Details\" is part of its own step.",
  [f'{PRD}, Story 5: "I want the organization logo to work as it does today"',
   f'{TP}, D2: "Organization uploads remain immediate."'])

C("LL-A-37", "CORRECT", 10002886, "Uploading an organization logo keeps an unsaved Address 2",
  [SIGN, ORG, png("LL-S5-37 Org.png", "LL-S5-37 ORG"),
   'Make sure Address 2 in Settings > Organization is saved as something other than "LL-S5-37 Suite".'],
  ["Open Settings > Organization.", 'Replace Address 2 with "LL-S5-37 Suite".', "Click the pencil button above the logo.",
   'Choose "LL-S5-37 Org.png" in the file window.', 'Click "Save Details".', "Reload the page."],
  ['The Organization tab shows the "LL ORG" logo.', 'Address 2 reads "LL-S5-37 Suite".', R_PICKER,
   ['The logo spot shows "LL-S5-37 ORG".', 'Address 2 still reads "LL-S5-37 Suite" (the unsaved edit was not lost).'],
   "The details are saved.", ['Address 2 reads "LL-S5-37 Suite".', 'The logo shows "LL-S5-37 ORG".']],
  "SV-13194 SV-13307", [P_ORG1],
  "Step 1 bundled two field edits; step 3 said \"Save\" but the button is \"Save Details\"; it changed the organization name, "
  "which every other case's letterhead shows.",
  "One field (Address 2), the button's own label, a reload as proof. Chris Ward: fix in this release, not a release blocker.",
  ['SV-13194 (bug), Expected: "Unsaved edits stay in the form after a logo upload; only the logo changes."',
   'SV-13307, Chris Ward 25 Nov 2026, answer 4: "Not accepted. ... please fix SV-13194 in this release ... It isn\'t a release blocker if it slips."'])

# ---------------- NEW ----------------
C("LL-A-38", "NEW", None, "Closing without saving keeps the location's saved logo",
  [SIGN_WO, loc("LL-S2-38 North", 'on "Use location logo" with its own logo saved, a PNG showing the words "LL-S2-38 OLD"'),
   wo("LL-S2-38", "LL-S2-38 North"), png("LL-S2-38 New.png", "LL-S2-38 NEW")],
  [OPEN_LOC, edit("LL-S2-38 North"), PENCIL, 'Choose "LL-S2-38 New.png" in the file window.', CLOSE_X, edit("LL-S2-38 North"),
   CLOSE_X, "Open work order LL-S2-38.", "Print its estimate."],
  [R_OPEN_LOC, 'The box shows the "LL-S2-38 OLD" picture.', R_PICKER, 'The box shows the "LL-S2-38 NEW" picture.', "The window closes.",
   'The box shows the "LL-S2-38 OLD" picture.', "The window closes.", "Work order LL-S2-38 opens.", 'The estimate prints the "LL-S2-38 OLD" logo.'],
  "SV-12957 (S2-R4)", [P_OWN],
  "NEW: the close-without-saving cases only covered a location on the organization logo, never a change of an own logo.",
  "A location with its own logo uploads a new one and closes with the X; the saved logo stays.",
  [f'{PRD}, S2-R4: "An uploaded logo is used only after Save & Close. Closing the window without saving leaves the location\'s logo as it was."'])

C("LL-A-39", "NEW", None, "The no-logo red text stays when a too-large file is refused",
  [SIGN, loc("LL-S1-39 North"), 'Have a PNG file of exactly 600,001 bytes, "LL-S1-39 Big.png".'],
  [OPEN_LOC, edit("LL-S1-39 North"), CHOOSE_LOC, SAVE, PENCIL, 'Choose "LL-S1-39 Big.png" in the file window.'],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.", f'Red text under the box reads "{MSG_NOLOGO}"', R_PICKER,
   [f'A red error toast reads "{MSG_BIG}"', "The upload box stays empty.", f'The red text "{MSG_NOLOGO}" is still under the box.']],
  "SV-12956 SV-12957 (S1 error handling S2-N1)", [P_BLOCK],
  "NEW: no case checked that a refused file does not clear the no-logo message.",
  "A refused file is not an upload, so the red text stays.",
  [f'{PRD}, Story 1 Error Handling: "stays until the user chooses \\"Use organization logo\\" or uploads a logo."',
   f'{TP}, Phase 4: "New successful upload or organization choice clears it; starting/failing upload does not."'])

C("LL-A-40", "NEW", None, "A PNG with no file extension is accepted as a location logo",
  [SIGN, loc("LL-S2-40 North"), 'Have a PNG of about 100 KB showing the words "LL-S2-40 OWN", renamed to "LL-S2-40 Logo" with no extension.'],
  [OPEN_LOC, edit("LL-S2-40 North"), CHOOSE_LOC, PENCIL, 'Set the file window to show all files.', 'Choose "LL-S2-40 Logo" in the file window.'],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.", R_PICKER, '"LL-S2-40 Logo" is listed.',
   ['The box shows the "LL-S2-40 OWN" picture.', "No error toast shows."]],
  "SV-12957 (S2-R5 tech plan Phase 4)", [P_OWN],
  "NEW: no case checked that a real PNG is judged by its content, not by its file name.",
  "A real PNG with no extension must be accepted.",
  [f'{PRD}, S2-R5: "Accepted files: PNG or JPEG, up to 600 KB (600,000 bytes)"',
   f'{TP}, Phase 4: "server validates actual PNG/JPEG. Do not reject valid bytes merely because browser MIME metadata is empty."'])

C("LL-A-41", "NEW", None, "A 532,000-byte JPEG is still accepted as the organization logo",
  [SIGN, 'Have a JPEG of exactly 532,000 bytes showing the words "LL-S5-41 ORG" (under the old 520 KB screen limit).'],
  ["Open Settings > Organization.", "Click the pencil button above the logo.", 'Choose the "LL-S5-41 ORG" JPEG in the file window.'],
  ["The Organization tab shows the logo and the pencil button.", R_PICKER,
   ['The logo spot shows "LL-S5-41 ORG".', "No error toast shows."]],
  "SV-12960 (S5-E1)", [P_ORG2],
  "NEW: his \"between 520 and 600 KB\" case checks the new limit (S5-R3), not that files accepted before the release are still accepted.",
  "A JPEG under the old screen limit is still accepted.",
  [f'{PRD}, S5-E1: "Every file the organization picker accepted before release is still accepted."',
   f'{TP}, Phase 4: "replacing Organization.vue\'s 1024*520 limit"'])

C("LL-A-42", "NEW", None, "A replaced organization logo still prints on the invoice issued with it",
  [SIGN_WO, loc("LL-S5-42 North"), 'Upload a PNG showing the words "LL-S5-42 ORG OLD" as the organization logo in Settings > Organization.',
   wo("LL-S5-42", "LL-S5-42 North", "invoiced after that upload"), png("LL-S5-42 Org New.png", "LL-S5-42 ORG NEW")],
  ["Open work order LL-S5-42.", "Print its invoice.", "Open Settings > Organization.", "Click the pencil button above the logo.",
   'Choose "LL-S5-42 Org New.png" in the file window.', "Open work order LL-S5-42.", "Print its invoice."],
  ["Work order LL-S5-42 opens.", 'The invoice prints the "LL-S5-42 ORG OLD" logo.', 'The Organization tab shows "LL-S5-42 ORG OLD".',
   R_PICKER, 'The logo spot shows "LL-S5-42 ORG NEW".', "Work order LL-S5-42 opens.", 'The invoice still prints the "LL-S5-42 ORG OLD" logo.'],
  "SV-12960 SV-12959 (S5-R4 S4-R3)", [P_ORG2],
  "NEW: no case in the organization folder checked that a replaced organization logo stays on invoices issued with it.",
  "Invoice issued with the old organization logo, logo replaced, invoice reprinted.",
  [f'{PRD}, S5-R4: "Every logo uploaded is kept, so a replaced logo still prints on the documents issued with it."'])

C("LL-A-43", "NEW", None, "A non-Admin role with App Settings can give a location its own logo",
  ["Sign in as a user whose role is not the Admin role and has 'Page Access → Settings → App Settings'.",
   loc("LL-S1-43 North"), png("LL-S1-43 Own.png", "LL-S1-43 OWN")],
  [OPEN_LOC, edit("LL-S1-43 North"), CHOOSE_LOC, PENCIL, 'Choose "LL-S1-43 Own.png" in the file window.', SAVE, edit("LL-S1-43 North")],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.", R_PICKER, 'The box shows the "LL-S1-43 OWN" picture.',
   "The window closes with no message.", ['"Use location logo" is chosen.', 'The box shows the "LL-S1-43 OWN" picture.']],
  "SV-12956 SV-13220 (S1 prerequisite Key Decisions Permissions)", [P_OWN],
  "NEW: only the refused side of the permission was tested; nothing showed that a role with App Settings (not only an Admin) can do it.",
  "A non-Admin role with App Settings changes and saves a location's logo.",
  [f'{PRD}, Key Decisions, Permissions: "No new permission and no narrowing ... Viewing and changing a location\'s logo is governed by \'Page Access → Settings → App Settings\'"',
   'SV-13220 (task): "Whoever has \'Page Access → Settings → App Settings\' today can do all of this; nobody new can."'])

# ---------------- Design: how it looks ----------------
def pics(*p):
    return f"Open the attached picture{'s' if len(p) > 1 else ''} {', '.join(p)} at 100% zoom beside the screen."


C("LL-A-44", "NEW", None, "Design: Edit Location on Use organization logo looks as in the design",
  [SIGN, DESK, AH, loc("LL-D-44 North"), pics(P_ORGSAVED)],
  [OPEN_LOC, edit("LL-D-44 North")],
  [R_OPEN_LOC,
   ['Under Default Color the grey word "Logo" shows, then the two round options on one line: "Use organization logo" with a filled blue dot, then "Use location logo" with an empty circle.',
    f'Under the options, small grey text reads "{AHLINE}"',
    "Below that a thin divider line, then BUSINESS HOURS.", "No upload box shows.", "It looks as in the picture, and nothing overlaps."]],
  "SV-12956 (S1-R1 S1-R2 S1-R8)", [P_ORGSAVED],
  "NEW: no case compared the window with the design picture.", "Look of the window on release day.",
  ['Design board "Settings > Locations window, before and after", board 1 caption: "Under Default Color, a Logo choice with two options. \\"Use organization logo\\" is chosen for every location on release day, so nothing changes."'])

C("LL-A-45", "NEW", None, "Design: Use location logo shows a grey upload box with a corner pencil",
  [SIGN, DESK, AH, pics(P_BOX)],
  [OPEN_LOC, 'Click "New Location".', CHOOSE_LOC],
  [R_OPEN_LOC, '"Use organization logo" is chosen and no upload box shows.',
   ["Order from the top: the word \"Logo\", the two options, the grey AccountingHub line, then the upload box.",
    "The upload box is a light grey rectangle about as wide as the Remit To field (the left half of the window), with a square blue pencil button at its top-left corner.",
    'The yellow bar "Setting up a new location may result in additional billing." stays below the box.',
    "It looks as in the picture, and nothing overlaps."]],
  "SV-12956 SV-12957 (S1-R4 S2-R1 tech plan D18)", [P_BOX],
  "NEW: no case compared the upload box with the design picture.", "Look of the empty upload box on New Location.",
  ['Design board 2 caption: "Choosing \\"Use location logo\\" shows the upload box right below, the same picker as the organization logo (PNG or JPEG, up to 600 KB). Nothing is saved until Save & Close. Shown on New Location."',
   f'{TP}, D18: "location as a grey box with the pencil on its top-left corner."'])

C("LL-A-46", "NEW", None, "Design: Save blocked shows red text and a red toast as in the design",
  [SIGN, "Use a desktop browser window 1536 pixels wide, at 100% zoom.", loc("LL-D-46 North"), pics(P_BLOCK)],
  [OPEN_LOC, edit("LL-D-46 North"), CHOOSE_LOC, SAVE],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.",
   [f'Directly under the upload box, small red text reads "{MSG_NOLOGO}"',
    "Order from the top: \"Logo\", the two options, the grey AccountingHub line (where it shows), the upload box, the red text.",
    "At the bottom right of the screen a red toast shows a white warning triangle at its left, the message in white on two lines, and \"Close\" at its right.",
    "It looks as in the picture (the picture shows New Location; the logo part is the same), and nothing overlaps or is cut off."]],
  "SV-12956 (S1-N2 S1 error handling tech plan D18)", [P_BLOCK],
  "NEW: no case compared the blocked state with the design picture or checked the order of the parts.",
  "Look of the save-blocked state, checked at 1536 pixels.",
  ['Design board 3 caption: "Save & Close on \\"Use location logo\\" with no logo: nothing is saved. \\"Upload a logo for this location, or choose Use organization logo.\\" shows under the box and as an error toast."',
   f'{TP}, D18: "Location window order: \\"Logo\\" label, two radios, AH notice (when shown), upload box, missing-logo red text."'])

C("LL-A-47", "NEW", None, "Design: A saved location logo fills the upload box",
  [SIGN, DESK, loc("LL-D-47 North", 'on "Use location logo" with its own logo saved, a wide PNG (about 720 by 220 pixels) showing the words "LL-D-47 OWN"'),
   pics(P_OWN)],
  [OPEN_LOC, edit("LL-D-47 North")],
  [R_OPEN_LOC,
   ['The "LL-D-47 OWN" picture shows where the grey box was, in the left half of the window.',
    "The square blue pencil button sits over the picture's top-left corner.", "It looks as in the picture, and nothing overlaps."]],
  "SV-12957 (S2-R2)", [P_OWN],
  "NEW: no case compared a saved own logo with the design picture.", "Look of the box with a saved logo.",
  ['Design board 4 caption: "Staging Heavy Duty on \\"Use location logo\\" with its own logo saved. The pencil button replaces it."'])

C("LL-A-48", "NEW", None, "Design: Back on Use organization logo the own logo is hidden",
  [SIGN, DESK, loc("LL-D-48 North", 'on "Use organization logo", with its own logo kept from earlier (it was on "Use location logo" with a PNG showing "LL-D-48 OWN", then switched back and saved)'),
   pics(P_BACK)],
  [OPEN_LOC, edit("LL-D-48 North")],
  [R_OPEN_LOC,
   ['"Use organization logo" is chosen.', 'No upload box and no "LL-D-48 OWN" picture show.',
    "The section goes straight from the grey AccountingHub line (where it shows) to the divider and BUSINESS HOURS, as in the picture."]],
  "SV-12956 (S1-R3 S1-R7)", [P_BACK],
  "NEW: no case compared this state with the design picture.", "Look of a location that went back to the organization logo.",
  ['Design board 5 caption: "Choosing \\"Use organization logo\\" again hides the upload box and goes back to the organization logo on Save."'])

C("LL-A-49", "NEW", None, "Design: A very wide logo fits whole inside the location upload box",
  [SIGN, DESK, loc("LL-D-49 North"),
   'Have a PNG of 3000 by 300 pixels with a thick red border on all four edges and the words "LL-D-49 WIDE" across it, "LL-D-49 Wide.png".'],
  [OPEN_LOC, edit("LL-D-49 North"), CHOOSE_LOC, PENCIL, 'Choose "LL-D-49 Wide.png" in the file window.'],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty grey upload box shows. Note its width and height.", R_PICKER,
   ["The whole picture shows, scaled down: the red border is visible on all four edges.",
    "The box is no wider and no taller than the empty box was, and nothing beside or below it moves out of place."]],
  "SV-12957 (S2-R7 tech plan Phase 4)", [P_OWN],
  "NEW: no case checked a very wide logo in the settings preview.", "Wide picture is contained, not cut off.",
  [f'{TP}, Phase 4 verification: "Check create/edit, ... wide/tall preview"',
   f'{TP}, Manual verification 2: "wide/tall contain."'])

C("LL-A-50", "NEW", None, "Design: A very tall logo fits whole inside the location upload box",
  [SIGN, DESK, loc("LL-D-50 North"),
   'Have a PNG of 300 by 3000 pixels with a thick red border on all four edges and the words "LL-D-50 TALL" down it, "LL-D-50 Tall.png".'],
  [OPEN_LOC, edit("LL-D-50 North"), CHOOSE_LOC, PENCIL, 'Choose "LL-D-50 Tall.png" in the file window.'],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty grey upload box shows. Note its width and height.", R_PICKER,
   ["The whole picture shows, scaled down: the red border is visible on all four edges.",
    "The box is no wider and no taller than the empty box was, and nothing beside or below it moves out of place."]],
  "SV-12957 (S2-R7 tech plan Phase 4)", [P_OWN],
  "NEW: no case checked a very tall logo in the settings preview.", "Tall picture is contained, not cut off.",
  [f'{TP}, Phase 4 verification: "wide/tall preview"', f'{TP}, Manual verification 2: "wide/tall contain."'])

C("LL-A-51", "NEW", None, "Design: Very wide and very tall organization logos fit whole",
  [SIGN, DESK, pics(P_ORG2),
   'Have a PNG of 3000 by 300 pixels with a thick red border on all four edges, "LL-D-51 Wide.png".',
   'Have a PNG of 300 by 3000 pixels with a thick red border on all four edges, "LL-D-51 Tall.png".'],
  ["Open Settings > Organization.", "Click the pencil button above the logo.", 'Choose "LL-D-51 Wide.png" in the file window.',
   "Click the pencil button above the logo.", 'Choose "LL-D-51 Tall.png" in the file window.'],
  ["The Organization tab shows the logo with the pencil button above it, as in the picture.", R_PICKER,
   ["The whole wide picture shows, scaled down: the red border is visible on all four edges.",
    "The company fields on the right do not move and nothing overlaps."], R_PICKER,
   ["The whole tall picture shows, scaled down: the red border is visible on all four edges.",
    "The company fields on the right do not move and nothing overlaps."]],
  "SV-12960 (S5-R1 tech plan Phase 4)", [P_ORG2],
  "NEW: his wide/tall test images were listed but no organization case used them.", "Wide and tall organization pictures are contained.",
  [f'{TP}, Manual verification 2: "Organization picker: immediate upload, 600000-byte accepted vs 600001 refused, unchanged placement and layout (D18); wide/tall contain."'])


# ---------------- Coordinator follow-up (1 Dec 2026): copies of the 9 former runnable KEEPs ----------------
SHARED_BLOCK = ("The shared precondition block lists nine test files the case never uses (L-11); ")

C("LL-A-52", "CORRECT", 10002795, "Edit Location shows the Logo choice under Default Color",
  [SIGN, loc("LL-S1-52 North")],
  [OPEN_LOC, edit("LL-S1-52 North")],
  [R_OPEN_LOC,
   ['Directly under Default Color the word "Logo" shows.',
    'Under it, two round options sit side by side on one line: "Use organization logo" and "Use location logo".']],
  "SV-12956 (S1-R1)", [P_ORGSAVED],
  SHARED_BLOCK + "the single step \"Settings > Locations > edit HD\" is three clicks; the result is not tied to a step; HD is a "
  "location other cases change.",
  "Same expectation on a location made for this test, one click per step, a result for each step.",
  [f'{PRD}, S1-R1: "The Edit Location and New Location windows show a Logo choice directly under Default Color: two radio options side by side, \\"Use organization logo\\" and \\"Use location logo\\"."',
   f'{TP}, D18: "Location window order: \\"Logo\\" label, two radios, AH notice (when shown), upload box, missing-logo red text."'])

C("LL-A-53", "CORRECT", 10002796, "New Location shows the Logo choice under Default Color",
  [SIGN],
  [OPEN_LOC, 'Click "New Location".'],
  [R_OPEN_LOC,
   ['The New Location window opens.', 'Directly under Default Color the word "Logo" shows.',
    'Under it, two round options sit side by side on one line: "Use organization logo" and "Use location logo".']],
  "SV-12956 (S1-R1)", [P_BOX],
  SHARED_BLOCK + "\"Settings > Locations > New Location\" is two clicks in one step; \"Same 'Logo' radios\" points at another case "
  "instead of saying what to see.",
  "Names the label and both options; one click per step.",
  [f'{PRD}, S1-R1: "The Edit Location and New Location windows show a Logo choice directly under Default Color: two radio options side by side"'])

C("LL-A-54", "CORRECT", 10002817, "PNG, JPG and JPEG files are accepted as a location logo",
  [SIGN, loc("LL-S2-54 North"), png("LL-S2-54 Logo.png", "LL-S2-54 PNG"),
   'Have a JPEG of about 100 KB showing the words "LL-S2-54 JPG", saved as "LL-S2-54 Logo.jpg".',
   'Have a JPEG of about 100 KB showing the words "LL-S2-54 JPEG", saved as "LL-S2-54 Logo.jpeg".'],
  [OPEN_LOC, edit("LL-S2-54 North"), CHOOSE_LOC, PENCIL, 'Choose "LL-S2-54 Logo.png" in the file window.', PENCIL,
   'Choose "LL-S2-54 Logo.jpg" in the file window.', PENCIL, 'Choose "LL-S2-54 Logo.jpeg" in the file window.', SAVE,
   edit("LL-S2-54 North")],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.", R_PICKER,
   ['The box shows the "LL-S2-54 PNG" picture.', "No error toast shows."], R_PICKER,
   ['The box shows the "LL-S2-54 JPG" picture.', "No error toast shows."], R_PICKER,
   ['The box shows the "LL-S2-54 JPEG" picture.', "No error toast shows."], "The window closes with no message.",
   ['"Use location logo" is chosen.', 'The box shows the "LL-S2-54 JPEG" picture.']],
  "SV-12957 (S2-R5)", [P_OWN],
  SHARED_BLOCK + "\"Upload .png\" and \"Upload .jpg/.jpeg\" each hide opening the window, choosing the option, the pencil and the "
  "file; \"accepted\" does not say what the tester sees; no location was named.",
  "Own location; each file is chosen in its own step and \"accepted\" means the picture shows with no toast; saved and reopened as proof.",
  [f'{PRD}, S2-R5: "Accepted files: PNG or JPEG, up to 600 KB (600,000 bytes), the same rule as the organization logo."'])

C("LL-A-55", "CORRECT", 10002818, "A 600,000-byte logo is accepted and a 600,001-byte logo refused",
  [SIGN, loc("LL-S2-55 North"),
   'Have a PNG of exactly 600,000 bytes showing the words "LL-S2-55 MAX", "LL-S2-55 Max.png" (the file\'s Properties show 600,000 bytes).',
   'Have a PNG of exactly 600,001 bytes, "LL-S2-55 Big.png" (the file\'s Properties show 600,001 bytes).'],
  [OPEN_LOC, edit("LL-S2-55 North"), CHOOSE_LOC, PENCIL, 'Choose "LL-S2-55 Max.png" in the file window.', PENCIL,
   'Choose "LL-S2-55 Big.png" in the file window.'],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.", R_PICKER,
   ['The box shows the "LL-S2-55 MAX" picture.', "No error toast shows."], R_PICKER,
   [f'A red error toast reads exactly "{MSG_BIG}"', 'The box still shows the "LL-S2-55 MAX" picture.']],
  "SV-12957 (S2-R5 S2-N1 S2 error handling)", [P_OWN],
  SHARED_BLOCK + "each \"Upload\" step hides four clicks and no location is named; it did not say what the box shows after the refusal.",
  "Own location; one action per step; after the refusal the box keeps the accepted picture (the refused file never reaches it). 600,001 / 1,000 = 600.001, rounded up to 601.",
  [f'{PRD}, S2-R5: "Accepted files: PNG or JPEG, up to 600 KB (600,000 bytes)"',
   f'{PRD}, S2-N1: "A file over 600 KB is refused before upload with \\"The file is too large (N KB). Allowed maximum size is 600 KB.\\", where N is the file size in KB, rounded up."',
   f'{PRD}, Story 2 Error Handling: "Both refusal messages show as error toasts ... The location\'s saved logo is unchanged."'])

C("LL-A-56", "CORRECT", 10002819, "A 1,250,400-byte logo is refused with 1251 KB in the message",
  [SIGN, loc("LL-S2-56 North"), 'Have a PNG of exactly 1,250,400 bytes, "LL-S2-56 Big.png" (the file\'s Properties show 1,250,400 bytes).'],
  [OPEN_LOC, edit("LL-S2-56 North"), CHOOSE_LOC, PENCIL, 'Choose "LL-S2-56 Big.png" in the file window.'],
  [R_OPEN_LOC, '"Use organization logo" is chosen.', "An empty upload box shows.", R_PICKER,
   ['A red error toast reads exactly "The file is too large (1251 KB). Allowed maximum size is 600 KB."', "The upload box stays empty."]],
  "SV-12957 (S2-N1)", [P_BOX],
  SHARED_BLOCK + "\"Upload 1,250,400-byte file\" hides four clicks, names no location and does not say where; the box after the refusal is not checked.",
  "Own location, one action per step; 1,250,400 / 1,000 = 1,250.4, rounded up to 1251.",
  [f'{PRD}, S2-N1: "A file over 600 KB is refused before upload with \\"The file is too large (N KB). Allowed maximum size is 600 KB.\\", where N is the file size in KB, rounded up."'])

C("LL-A-57", "CORRECT", 10002820, "GIF, SVG and a PDF renamed .png are refused as a location logo",
  [SIGN, loc("LL-S2-57 North", 'on "Use location logo" with its own logo saved, a PNG showing the words "LL-S2-57 OLD"'),
   'Have a GIF picture, "LL-S2-57 Logo.gif".', 'Have an SVG picture, "LL-S2-57 Logo.svg".',
   'Have a PDF file renamed to "LL-S2-57 Fake.png".'],
  [OPEN_LOC, edit("LL-S2-57 North"), PENCIL, 'Choose "LL-S2-57 Logo.gif" in the file window, switching it to show all files if needed.', PENCIL,
   'Choose "LL-S2-57 Logo.svg" in the file window, switching it to show all files if needed.', PENCIL, 'Choose "LL-S2-57 Fake.png" in the file window.', CLOSE_X,
   edit("LL-S2-57 North")],
  [R_OPEN_LOC, 'The box shows the "LL-S2-57 OLD" picture.', R_PICKER,
   [f'A red error toast reads exactly "{MSG_TYPE}"', 'The box still shows the "LL-S2-57 OLD" picture.'], R_PICKER,
   [f'A red error toast reads exactly "{MSG_TYPE}"', 'The box still shows the "LL-S2-57 OLD" picture.'], R_PICKER,
   [f'A red error toast reads exactly "{MSG_TYPE}"', 'The box still shows the "LL-S2-57 OLD" picture.'], "The window closes.",
   'The box shows the "LL-S2-57 OLD" picture (the saved logo is unchanged).'],
  "SV-12957 (S2-N2 S2 error handling)", [P_OWN],
  SHARED_BLOCK + "each \".gif\" / \".svg\" step hides the opening clicks and names no location; one result for three steps; "
  "\"saved logo unchanged\" had no step to look at it.",
  "Own location with a saved logo; one result per file; the window is reopened to see that the saved logo is unchanged.",
  [f'{PRD}, S2-N2: "A file that is not PNG or JPEG is refused with \\"{MSG_TYPE}\\"."',
   f'{PRD}, Story 2 Error Handling: "Both refusal messages show as error toasts that stay up to 2 minutes or until closed. The location\'s saved logo is unchanged."',
   f'{TP}, Phase 4: "server validates actual PNG/JPEG."'])

C("LL-A-58", "CORRECT", 10002881, "Organization logo accepts 600,000 bytes and refuses 600,001",
  [SIGN, ORG,
   'Have a PNG of exactly 600,000 bytes showing the words "LL-S5-58 MAX", "LL-S5-58 Max.png" (the file\'s Properties show 600,000 bytes).',
   'Have a PNG of exactly 600,001 bytes, "LL-S5-58 Big.png" (the file\'s Properties show 600,001 bytes).'],
  ["Open Settings > Organization.", "Click the pencil button above the logo.", 'Choose "LL-S5-58 Max.png" in the file window.',
   "Click the pencil button above the logo.", 'Choose "LL-S5-58 Big.png" in the file window.'],
  ['The Organization tab shows the "LL ORG" logo.', R_PICKER, ['The logo spot shows "LL-S5-58 MAX".', "No error toast shows."], R_PICKER,
   [f'A red error toast reads exactly "{MSG_BIG}"', 'The message does not say "500kB".', 'The logo spot still shows "LL-S5-58 MAX".']],
  "SV-12960 (S5-R3 S5-N1)", [P_ORG2],
  SHARED_BLOCK + "\"Upload 600000-byte\" hides the clicks and does not say what the logo spot shows; results not tied to steps.",
  "One action per step and what the logo spot shows after each file. 600,001 / 1,000 rounded up is 601.",
  [f'{PRD}, S5-R3: "Its upload rule becomes PNG or JPEG up to 600 KB, the same as a location logo."',
   f'{PRD}, S5-N1: "A file over 600 KB is refused before upload with \\"The file is too large (N KB). Allowed maximum size is 600 KB.\\" (this replaces today\'s \\"...Allowed maximum size is 500kB\\" message)."'])

C("LL-A-59", "CORRECT", 10002882, "Organization logo refuses a GIF",
  [SIGN, ORG, 'Have a GIF picture, "LL-S5-59 Logo.gif".'],
  ["Open Settings > Organization.", "Click the pencil button above the logo.", 'Choose "LL-S5-59 Logo.gif" in the file window, switching it to show all files if needed.'],
  ['The Organization tab shows the "LL ORG" logo.', R_PICKER,
   [f'A red error toast reads exactly "{MSG_TYPE}"', 'The logo still shows "LL ORG".']],
  "SV-12960 (S5-N2)", [P_ORG2],
  SHARED_BLOCK + "\"Upload .gif\" hides the clicks; it did not check that the logo stayed as it was.",
  "One action per step; the logo staying \"LL ORG\" is the visible control.",
  [f'{PRD}, S5-N2: "A file that is not PNG or JPEG is refused with \\"{MSG_TYPE}\\", as today."'])

C("LL-A-60", "CORRECT", 10002883, "A 550,000-byte organization logo is now accepted",
  [SIGN, 'Have a PNG of exactly 550,000 bytes showing the words "LL-S5-60 ORG", "LL-S5-60 Org.png" (between the old 520 KB screen limit and 600 KB).'],
  ["Open Settings > Organization.", "Click the pencil button above the logo.", 'Choose "LL-S5-60 Org.png" in the file window.'],
  ["The Organization tab shows the logo with the pencil button above it.", R_PICKER,
   ['The logo spot shows "LL-S5-60 ORG".', "No error toast shows."]],
  "SV-12960 (S5-R3)", [P_ORG2],
  SHARED_BLOCK + "\"550 KB\" did not say whether 550,000 or 563,200 bytes; it was labelled S5-E1, but it checks the new 600 KB limit (S5-R3).",
  "Exact size 550,000 bytes, one action per step, cited to S5-R3 and the Key Decision; S5-E1 has its own case.",
  [f'{PRD}, S5-R3: "Its upload rule becomes PNG or JPEG up to 600 KB, the same as a location logo."',
   f'{PRD}, Key Decisions: "Why 600 KB: the server already accepted logos up to 600 KB; only the screen stopped earlier, at 520 KB, while its message said \\"500kB\\"."'])

# ---------------- Mudassir's 42 cases: verdicts ----------------
VERD = {
 10002795: ("CORRECT", "Correct expectation (S1-R1) but below standard: unused shared file list, three clicks in one step, result not tied to a step, shared HD. Copy LL-A-52."),
 10002796: ("CORRECT", "Correct expectation (S1-R1) but two clicks in one step and a result that points at another case. Copy LL-A-53."),
 10002797: ("CORRECT", "Depends on other cases not having changed HD or LB; release-day part mixed in. Copy LL-A-01, release-day part LL-A-02."),
 10002798: ("CORRECT", "Expects an empty box on HD, which other cases give a logo; hover not a step. Copy LL-A-03 (tooltip in LL-A-21)."),
 10002799: ("CORRECT", "Bundled steps, no estimate set up, shared HD. Copy LL-A-04."),
 10002800: ("CORRECT", "Starting state not set; names a Cancel button the design does not show; \"documents unchanged\" has no document. Copy LL-A-05."),
 10002801: ("CORRECT", "Shared HD state, no estimate set up, no before-print. Copy LL-A-06."),
 10002802: ("CORRECT", "FAILED in run 54. Expectation right (S1-R7, S1-R10) and kept; HD's own logo is replaced with C by other cases, so the result cannot tell product from data; no save step. Copy LL-A-07."),
 10002803: ("CORRECT", "FAILED in run 54. Expectation right (S1-E3) and kept; bundled steps, no document step, shared HD. Copy LL-A-08."),
 10002804: ("CORRECT", "LB may already have its own logo (given by 10002811); \"Nothing saved\" has no visible control. Copy LL-A-09."),
 10002805: ("CORRECT", "\"Trigger the no-logo error\" is not an action; two fixes in one case. Copies LL-A-10 and LL-A-11."),
 10002806: ("CORRECT", "Bundled four actions; \"no side effects\" unchecked. Copy LL-A-12."),
 10002807: ("CORRECT", "Whole form, choice and upload in one step; how the estimate belongs to the new location not said. Copy LL-A-13."),
 10002808: ("CORRECT", "Both windows and both options bundled; \"stays in place\" has no before/after. Copies LL-A-14, LL-A-15."),
 10002809: ("CORRECT", "Negative check without a control; bundled. Copy LL-A-16."),
 10002810: ("CORRECT", "\"Blocked as today\" is not something a tester can judge (Rule 141); role not described. Copy LL-A-17; Organization page added as LL-A-18."),
 10002811: ("CORRECT", "\"Check LB and HD documents\" names no document; shared records. Copy LL-A-19."),
 10002812: ("CORRECT", "\"Same as today\" without a reference side; estimate not set up. Copy LL-A-20."),
 10002950: ("KEEP", "Right against the tech plan's API table (Section 5); an API case for automation, not a manual case, so no manual copy (listed in no_manual_case)."),
 10002813: ("CORRECT", "LB may already have its own logo. Copy LL-A-21."),
 10002814: ("CORRECT", "No step to open the window; HD's state is shared. Copy LL-A-22."),
 10002815: ("CORRECT", "Uses browser developer tools (Slow 3G). Copy LL-A-23 keeps the parts a tester can see; the spinner is no manual case."),
 10002816: ("KEEP", "Right against S2-R8; needs a slowed network (developer tools), so it stays an automation case; no manual copy (no_manual_case)."),
 10002817: ("CORRECT", "Correct expectation (S2-R5) but each step hides four clicks, no location, \"accepted\" not described. Copy LL-A-54."),
 10002818: ("CORRECT", "Correct expectation (600,000 accepted, 601 KB message) but steps hide the clicks, no location, box after refusal unchecked. Copy LL-A-55."),
 10002819: ("CORRECT", "Correct expectation (1251 KB) but one step hides four clicks and no location. Copy LL-A-56."),
 10002820: ("CORRECT", "Correct expectation (S2-N2) but one result for three steps and \"saved logo unchanged\" not looked at. Copy LL-A-57."),
 10002821: ("CORRECT", "Bundled, and \"closes on X\" names an X where the design's toast has \"Close\". Copies LL-A-24, LL-A-25, LL-A-26."),
 10002822: ("CORRECT", "Uses developer tools (offline mode); retry half split out. Copy LL-A-28 (network turned off by hand); retry in LL-A-29."),
 10002823: ("CORRECT", "No step shows what was saved; shared HD. Copy LL-A-30."),
 10002824: ("CORRECT", "Picking the same file twice after a success has nothing to see; the source point is the retry after a failure. Copy LL-A-29."),
 10002825: ("KEEP", "Right against S2-E2, but \"dev breaks logo file\" is not something a manual tester can set up; stays a developer/automation case (no_manual_case)."),
 10002826: ("CORRECT", "Three documents bundled in one step with one result; shared HD. Copy LL-A-31."),
 10005170: ("KEEP", "Right against PRD v17 S2-R8a (new in v17); needs developer tools to fail the upload while Save waits, so it stays an automation case (no_manual_case)."),
 10002879: ("CORRECT", "\"Same place\" with no picture or reference side; names the tech-plan pin in tester text. Copy LL-A-32 (design case)."),
 10002880: ("CORRECT", "Shared HD/LB, no estimates set up, no before-print. Copy LL-A-33."),
 10002881: ("CORRECT", "Correct expectation (S5-R3, S5-N1) but steps hide the clicks; results not tied to steps. Copy LL-A-58."),
 10002882: ("CORRECT", "Correct expectation (S5-N2) but no control that the logo stayed. Copy LL-A-59."),
 10002883: ("CORRECT", "Correct expectation but labelled S5-E1 while it checks the new 600 KB limit (S5-R3); \"550 KB\" not exact. Copy LL-A-60 cites S5-R3."),
 10002884: ("CORRECT", "Two organizations bundled; the \"none\" half has no control. Copies LL-A-34, LL-A-35."),
 10002885: ("CORRECT", "Leaving the page and printing bundled; no estimate set up. Copy LL-A-36."),
 10002886: ("CORRECT", "Two edits bundled; \"Save\" is \"Save Details\" on screen; it changes the organization name other cases rely on. Copy LL-A-37."),
}

# ---------------- build ----------------
mud = json.load(open(os.path.join(HERE, "mudassir-cases-2026-12-01.json")))
mine = [c for c in mud if c["folder"][:2] in ("1.", "2.", "5.")]
assert len(mine) == 42, len(mine)
byid = {c["id"]: c for c in mine}
assert set(VERD) == set(byid), set(VERD) ^ set(byid)

rows = []
for c in mine:
    v, reason = VERD[c["id"]]
    rows.append({"id": c["id"], "link": c["link"], "title": c["title"], "folder": c["folder"], "verdict": v,
                 "run54": (c.get("run54") or {}).get("status"), "automated_flag": c["automation_status"] == 3,
                 "reason": reason, "copies": [x["key"] for x in cases if x["replaces"] == c["id"]]})
for x in cases:
    if x["replaces"]:
        m = byid[x["replaces"]]
        x["doc_row"]["case"] = f'{m["id"]} {m["link"]} "{m["title"]}"'
        assert VERD[x["replaces"]][0] == "CORRECT", x["key"]
    else:
        x["doc_row"]["case"] = "NEW"
    rows.append(x)

for cid, (v, _) in VERD.items():
    if v == "CORRECT":
        assert any(x["replaces"] == cid for x in cases), cid

# ---------------- gates ----------------
BANNED = re.compile(r"mark this test blocked|setup not done|ask your qa lead", re.I)
IDS = re.compile(r"\bLL-A-\d|\bC\d{5,}\b|\b1000\d{4}\b|\bS\d-[RNE]\d|\bD1\d\b|\bFR-\d")
TWO = re.compile(r"→| then (click|choose|open|save)| and (click|choose|save|open|print|upload)\b", re.I)
fails = []
for x in cases:
    k = x["key"]
    if len(x["title"]) > 80: fails.append((k, "title > 80"))
    if ";" in x["title"]: fails.append((k, "semicolon in title"))
    if x["title"].startswith("Design") and not x["title"].startswith("Design: "): fails.append((k, "design prefix"))
    tester = " ".join(x["preconditions"] + x["steps"] + [r for e in x["expected"] for r in e["results"]] + [x["title"]])
    if BANNED.search(tester): fails.append((k, "banned line"))
    if "<" in tester or ">" in tester.replace("Settings > ", "").replace("Settings &gt; ", ""):
        fails.append((k, "angle bracket"))
    if IDS.search(tester): fails.append((k, "id in tester text: " + IDS.search(tester).group(0)))
    if len(x["expected"]) != len(x["steps"]) or any(not e["results"] for e in x["expected"]): fails.append((k, "Step N result missing"))
    for s in x["steps"]:
        if TWO.search(s): fails.append((k, "two actions? " + s))
    if not x["refs"].startswith("SV-"): fails.append((k, "refs"))
    if not x["automation"].startswith("AUTOMATION: "): fails.append((k, "automation"))
    if x["held"] != x["automation"].startswith("AUTOMATION: HOLD"): fails.append((k, "held/automation mismatch"))
    for p in x["preconditions"]:
        if p.startswith("Make sure") and "created for this test" in p: fails.append((k, "Make sure for created record"))
    names = set(re.findall(r'"(LL-[^"]+)"', tester)) | set(re.findall(r"\b(LL-[SD]\d*-\d+[A-Z]?)\b", tester))
    for n in names:
        pref = re.match(r"LL-(S\d+|D)-(\d+)", n)
        if pref:
            for y in cases:
                if y is x: continue
                t2 = " ".join(y["preconditions"] + y["steps"])
                if re.search(re.escape(n) + r'(?![0-9])', t2): fails.append((k, "name shared with " + y["key"] + ": " + n))
    if "today" in re.sub(r"\S+\.png", "", tester).lower() and not x["held"]: fails.append((k, "'today' without Rule 141 conditions"))

# ---------------- coverage ----------------
COV = {
 "S1-R1": ["LL-A-52", "LL-A-53", "LL-A-44"], "S1-R2": ["LL-A-01", "LL-A-02", "LL-A-44"], "S1-R3": ["LL-A-01", "LL-A-04", "LL-A-06", "LL-A-48"],
 "S1-R4": ["LL-A-03", "LL-A-13", "LL-A-45"], "S1-R5": ["LL-A-04", "LL-A-19"], "S1-R6": ["LL-A-06"], "S1-R7": ["LL-A-07", "LL-A-08", "LL-A-48"],
 "S1-R8": ["LL-A-14", "LL-A-15", "LL-A-44"], "S1-R9": ["LL-A-14", "LL-A-15"], "S1-R10": ["LL-A-07"],
 "S1-N1": ["LL-A-17"], "S1-N2": ["LL-A-09", "LL-A-12", "LL-A-46"], "S1-N3": ["LL-A-12"], "S1-N4": ["LL-A-16"],
 "S1-E1": ["LL-A-20"], "S1-E2": ["LL-A-05"], "S1-E3": ["LL-A-08"],
 "S1 error handling (red text, toast, 2 minutes)": ["LL-A-09", "LL-A-10", "LL-A-11", "LL-A-24", "LL-A-39", "LL-A-46"],
 "S2-R1": ["LL-A-03", "LL-A-21", "LL-A-45"], "S2-R2": ["LL-A-22", "LL-A-47"], "S2-R3": ["LL-A-23"], "S2-R4": ["LL-A-04", "LL-A-05", "LL-A-38"],
 "S2-R5": ["LL-A-54", "LL-A-55", "LL-A-40"], "S2-R6": ["LL-A-13", "LL-A-31"], "S2-R7": ["LL-A-04", "LL-A-23", "LL-A-49", "LL-A-50"],
 "S2-R8": ["10002816 (automation; no manual case)"], "S2-R8a": ["10005170 (automation; no manual case)"],
 "S2-N1": ["LL-A-55", "LL-A-56", "LL-A-25", "LL-A-39"], "S2-N2": ["LL-A-57", "LL-A-26"],
 "S2-E1": ["LL-A-30"], "S2-E2": ["10002825 (automation; no manual case)"],
 "S2 error handling 1 (refusal toasts, saved logo unchanged)": ["LL-A-55", "LL-A-57", "LL-A-25", "LL-A-26"],
 "S2 error handling 2 (other failures, retry)": ["LL-A-28", "LL-A-29"],
 "S5-R1": ["LL-A-32", "LL-A-36", "LL-A-51"], "S5-R2": ["LL-A-33", "LL-A-36"], "S5-R3": ["LL-A-58", "LL-A-60"], "S5-R4": ["LL-A-42"],
 "S5-R5": ["LL-A-32", "LL-A-34"], "S5-N1": ["LL-A-58", "LL-A-27"], "S5-N2": ["LL-A-59", "LL-A-27"], "S5-N3": ["LL-A-35"], "S5-E1": ["LL-A-41"],
 "Section 8 row 1 (no-logo message)": ["LL-A-09", "LL-A-24"], "Section 8 row 2 (too large, location and organization)": ["LL-A-55", "LL-A-56", "LL-A-58", "LL-A-25", "LL-A-27"],
 "Section 8 row 3 (not PNG or JPEG, location and organization)": ["LL-A-57", "LL-A-59", "LL-A-26", "LL-A-27"],
 "Key Decision Permissions (no new permission)": ["LL-A-17", "LL-A-18", "LL-A-43"],
 "SV-13194 (unsaved organization edits kept on upload)": ["10002886 (his)", "LL-A-37"],
 "Tech plan D5 (edit another location than the top bar)": ["LL-A-19"], "Tech plan D18 (control order, two picker layouts)": ["LL-A-03", "LL-A-32", "LL-A-45", "LL-A-46"],
 "Tech plan D2 (organization upload is immediate)": ["LL-A-36"], "Tech plan Phase 4 (wide/tall preview contained)": ["LL-A-49", "LL-A-50", "LL-A-51"],
 "Tech plan Phase 4 (failing upload does not clear the red text)": ["LL-A-39"], "Tech plan Phase 4 (same-file retry)": ["LL-A-29"],
 "Tech plan Phase 4 (valid PNG with empty browser type accepted)": ["LL-A-40"], "Tech plan Phase 4 (logo check before other writes)": ["LL-A-09"],
 "Tech plan Section 5 (API: omitted choice kept, explicit null rejected)": ["10002950 (automation; no manual case)"],
}
keys = {x["key"] for x in cases} | {str(i) for i in byid}
for code, lst in COV.items():
    for it in lst:
        k0 = it.split(" ")[0]
        if k0 not in keys: fails.append(("coverage", f"{code}: unknown {it}"))
used = {it.split(" ")[0] for lst in COV.values() for it in lst}
for x in cases:
    if x["key"] not in used: fails.append(("coverage", "case not in coverage map: " + x["key"]))

NO_MANUAL = [
 {"what": "S2-R8 spinner while a chosen file uploads, and Save & Close waiting for the upload", "why": "Needs a slowed network (browser developer tools) to see; on a normal connection the upload ends before a person can look. Covered by 10002816 as an automation case."},
 {"what": "S2-R8a upload failing while Save & Close waits", "why": "The failure must land while Save waits; a person cannot time that by hand (turning the network off first makes the upload fail before Save is clicked). Covered by 10005170 as an automation case."},
 {"what": "S2-E2 saved logo cannot be loaded for the preview", "why": "Needs a developer to break the stored file. Covered by 10002825 as a developer/automation case."},
 {"what": "Tech plan Phase 4: a late upload result cannot replace a newer one; Save cannot be pressed twice; source and file locked while saving", "why": "Needs controlled upload timing (developer tools or test doubles). For developer tests."},
 {"what": "Tech plan Section 5: API create/change without the new fields, explicit null rejected; a location of another organization cannot be changed (SV-13220)", "why": "API requests and a second organization's ids; not reachable in the product's screens. Covered by 10002950 (API) and developer tests."},
 {"what": "SV-13195 cleanup of uploads never saved", "why": "No user-visible change (the ticket says so); a scheduled background job."},
]

CHECKLIST_6D = {
 "1 every screen and state": "Edit Location org chosen (LL-A-44), New Location location chosen empty box (LL-A-45), save blocked (LL-A-46), own logo saved (LL-A-47), back to organization (LL-A-48), Organization page before/after (LL-A-32); hover tooltips LL-A-21/22; no dark theme, density or phone in the design (settings are desktop only by rule).",
 "2 every menu, dialog, tooltip, toast row by row": "Toast: icon, message, Close (LL-A-46, LL-A-24..27); tooltips Add logo / Change logo (LL-A-21/22); Logo section order (LL-A-45/46).",
 "3 labels letter for letter": "Use organization logo, Use location logo, Logo, Save & Close, Save Details, Close, Add logo, Change logo, three messages and the AccountingHub line copied from PRD v17 and checked against the pictures: all match.",
 "4 design behaviour that differs from the PRD": "None found; no held design-version case needed.",
 "5 both directions": "Design to cases: every caption and picture word above is in a case or is data (Staging Lethbridge, Heavy Duty, LOCATION B, ORG LOGO A/C, Foothills fields). PRD to design: every PRD screen word for Stories 1, 2, 5 shows in the pictures except the tooltips and the size/type toasts (the design draws no hover or refusal state: DESIGN-SILENT, PRD words used).",
 "6 sizes, widths 1440/1536, no overlap": "1440 in LL-A-44/45/47/48/49/50/51, 1536 in LL-A-32 and LL-A-46.",
 "7 every PRD look sentence": "\"two radio options side by side\" (LL-A-44), \"small grey text\" (LL-A-14/34/44), \"red under the upload box\" (LL-A-46), \"same upload box in the same place\" (LL-A-32), \"directly under\" (LL-A-14/34).",
 "8 written down": "This file (REVIEW-A.json) and PO-A.md; the coordinator adds the divergence register rows.",
 "9 stress data": "No typed text is shown by this feature's settings controls (the location Name field is unchanged); the stress data here is the picture: very wide and very tall logos (LL-A-49/50/51).",
 "10 layout stays put when state changes": "Switching options: AccountingHub line stays (LL-A-14/15); box with a wide/tall picture does not grow (LL-A-49/50); organization fields do not move (LL-A-51). The design's pictures p1-2 and p1-3 compared: the Logo label, options and grey line sit in the same place in both.",
}

READING = [
 {"source": "PRD Location Logos, Confluence 1020198918", "version": "17 (2026-11-25, Chris Ward)", "size": "about 27 KB markdown", "read": "100% (getConfluenceContent full markdown + outline; one Confluence macro not convertible to markdown, every section in the outline present)", "saved": "build/location-logos/sources/CONFLUENCE-1020198918-v17-read-2026-12-01.md"},
 {"source": "Tech plan TECH-PLAN-Location-Logos-2026-12-01.md", "version": "21 Nov 2026, PRD v15 baseline, rev 9", "size": "126,057 bytes, 769 lines", "read": "100% (lines 1-150, 150-309, 309-443, 443-607, 607-769)"},
 {"source": "Jira SV-12801, SV-12956..SV-12963, SV-13194, SV-13195, SV-13220..SV-13225, SV-13307", "version": "read 2026-12-01", "size": "18 tickets, descriptions and all comments (only SV-13307 has one)", "read": "100%", "saved": "build/location-logos/sources/JIRA-SV-12801-tickets-2026-12-01.md"},
 {"source": "Design boards Main.dc.html (5,784 B), Organization.dc.html (2,532 B), canvas.json (1,734 B), PICTURE-INDEX.json (6,178 B)", "version": "export 2026-12-01", "size": "as listed", "read": "100%"},
 {"source": "Design pictures for my boards (8): p1-settings-1..6, p4-organization-1..2", "version": "export 2026-12-01", "size": "8 PNGs", "read": "100%, every word transcribed (see design_transcription)"},
 {"source": "Mudassir's cases, folders 1, 2, 5", "version": "TMS export 2026-12-01", "size": "42 cases", "read": "100% of every field (title, preconditions, steps, expected, refs, folder, run54, automation_status, version, updated_by)"},
]

TRANSCRIPTION = {
 "p1-settings-1-before-edit-location-today.png": "Edit Location; X; Name * Staging Lethbridge - 4310; Shop Id 3; Address 1 4310 9 Avenue North; Address 2; City Lethbridge; State/Province Alberta; Country Canada; ZIP/Postal Code T1H 6N4; Timezone America/Edmonton; Telephone (403) 327 - 3405; Remit To To This Address; Shop Supplies Charge % 10.50 of labor; Min $ 0.00; Max $ 350.00; Show % on Estimates and Invoices; Taxes GST; Sales Tax Rounding Line By Line (Default); Round the tax on every line to the cent, then add them up. This is how ShopView has always billed. Leave it here unless your QuickBooks totals disagree.; Default Color #00a300; BUSINESS HOURS; Set business hours for this shop; Save & Close. (No Logo section.)",
 "p1-settings-2-after-1-release-day-use-organization-logo.png": "Same fields as picture 1, then: Logo; (o) Use organization logo; ( ) Use location logo; Changing this logo also changes it on AccountingHub manual invoices, including old ones you reprint.; BUSINESS HOURS; Set business hours for this shop; Save & Close.",
 "p1-settings-3-after-2-use-location-logo-upload-box.png": "New Location; X; Name * Staging Medicine Hat - 5501; Shop Id; Address 1 550 Gershaw Drive SW; Address 2; City Medicine Hat; State/Province Alberta; Country Canada; ZIP/Postal Code T1A 4N6; Timezone America/Edmonton; Telephone (403) 555 - 0142; Remit To; Shop Supplies Charge; Min; Max; Taxes GST; Sales Tax Rounding Line By Line (Default); (rounding note as above); Default Color #2276DA; Logo; ( ) Use organization logo; (o) Use location logo; (AccountingHub line); grey box with blue pencil button; Setting up a new location may result in additional billing.; Save & Close.",
 "p1-settings-4-after-3-save-blocked-with-no-logo.png": "App frame: ShopHub; Dashboard; Work Orders; Schedule; Customers; Parts; Reports; Search customers, work orders... Ctrl K; Clock In; Staging Heavy Duty - 9919; AS. Left menu: SETTINGS Settings, Staff, Roles & Permissions, Locations, Departments, Taxes; SERVICE Labor Rates, Canned Lines, Fees & Discounts, Asset Types, Inspection Templates; PARTS Pricing, Bin Locations, Categories; INTEGRATIONS QuickBooks, IBS; FINANCE Payment Methods; IMPORTS Contacts, Assets, Vendors, Inventory, Invoices. Page: Locations; Search; New Location; columns Name, Shop Id, Color, City, State/Province, Address, Telephone, Timezone, Tax; rows Staging Lethbridge - 431.. 3405 America/Edmonton GST, Staging Heavy Duty - 99.. 0488 America/Edmonton GST. Dialog New Location as picture 3 with red text: Upload a logo for this location, or choose Use organization logo.; yellow billing bar; Save & Close. Toast bottom right, red, warning triangle: Upload a logo for this location, or choose Use organization logo.; Close.",
 "p1-settings-5-after-4-own-logo-uploaded-and-saved.png": "Edit Location; Name * Staging Heavy Duty - 9919; Shop Id 2; Address 1 9919 Shepard Road SE; City Calgary; State/Province Alberta; Country Canada; ZIP/Postal Code T2C 4M5; Timezone America/Edmonton; Telephone (403) 523 - 0488; Remit To To This Address; Shop Supplies Charge % 10.50 of labor; Min $ 0.00; Max $ 350.00; Show % on Estimates and Invoices; Taxes GST; Sales Tax Rounding Line By Line (Default); Default Color #d66c00; Logo; ( ) Use organization logo; (o) Use location logo; (AccountingHub line); logo picture LOCATION B / Heavy Duty 9919 with pencil button at top-left; BUSINESS HOURS; Set business hours for this shop (on); Monday..Thursday 6:00 AM to 5:00 PM, Add Hours.",
 "p1-settings-6-after-5-back-to-organization-logo-own-logo-kept.png": "As picture 5 with (o) Use organization logo, ( ) Use location logo, the AccountingHub line, no box; BUSINESS HOURS; Monday..Friday 6:00 AM to 5:00 PM; Add Hours.",
 "p4-organization-1-before-settings-organization-today.png": "Tabs Organization, Invoice, Work Orders; pencil button; logo ORG LOGO A / Foothills Group; Company Name Foothills Group Inc; Address 1 372 Morales Keys Apt. 670; Address 2 Suite 385; City Perryport; State/Province Manitoba; Country Canada; ZIP/Postal Code N6A3B6; Telephone (308) 862 - 7534; Email timothy.wolf@staging.shopview.local; Tax ID GST# 812694966 RT0001; Save Details; left menu as picture 4 (to FINANCE).",
 "p4-organization-2-after-settings-organization-after.png": "As picture p4-1 with logo ORG LOGO C / Foothills (new) and, in the left column under the logo: Changing this logo also changes it on AccountingHub manual invoices, including old ones you reprint.; top bar shows Staging Heavy Duty - 9919, AS; left menu to IMPORTS Contacts.",
 "board captions": "Main: Settings > Locations: organization logo or location logo; Before · Production code / Edit Location today / No logo control. Every location prints the one organization logo.; After · This build / 1. Release day: Use organization logo / ...; 2. Use location logo: upload box / ...; 3. Save blocked with no logo / ...; 4. Own logo uploaded and saved / ...; 5. Back to organization logo: own logo kept / .... Organization: Settings > Organization: same logo, plus the AccountingHub line; Settings > Organization today / The organization logo is uploaded here, with the pencil button. (The logo file was put in place on this local stack for the shot.); Settings > Organization after / Same screen, same place, same upload rules; replacing the logo no longer changes any issued invoice. An organization that uses AccountingHub also sees the grey line under the logo (S5-R5); one without AccountingHub never does (S5-N3).",
}

counts = {"KEEP": sum(1 for v in VERD.values() if v[0] == "KEEP"), "CORRECT": sum(1 for v in VERD.values() if v[0] == "CORRECT"),
          "RETIRE-candidate": sum(1 for v in VERD.values() if v[0] == "RETIRE-candidate"),
          "drafts_CORRECT": sum(1 for x in cases if x["verdict"] == "CORRECT"), "drafts_NEW": sum(1 for x in cases if x["verdict"] == "NEW"),
          "drafts_total": len(cases), "held": sum(1 for x in cases if x["held"])}
out = {"batch": "A", "written": "2026-12-01", "sources": {"prd": "Confluence 1020198918 v17", "tech_plan": "21 Nov 2026 (PRD v15)",
       "design": "export 2026-12-01, boards Main and Organization"}, "counts": counts, "rows": rows, "no_manual_case": NO_MANUAL,
       "coverage": COV, "uncovered": [], "design_checklist_6d": CHECKLIST_6D, "design_transcription": TRANSCRIPTION,
       "reading_coverage": READING, "gate_failures": fails}
json.dump(out, open(os.path.join(HERE, "REVIEW-A.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps(counts))
print("gate failures:", len(fails))
for f in fails: print(" ", f)
sys.exit(1 if fails else 0)

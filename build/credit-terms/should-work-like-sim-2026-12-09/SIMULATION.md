# "Should work like {M}" check: simulation on C723990 (9 Dec 2026)

QA lead's proposed process (9 Dec 2026, not yet recorded as a rule): when a PRD says a feature "should work like {M}", check {M} on
production before writing the case; if {M}'s behaviour contradicts the PRD's own requirement, ask the QA lead a short bullet question
with options (1) follow {M} and ignore the PRD requirement, (2) PO question: PRD requirement vs what {M} does on production, with a recommendation.

## Step 1: is there a "should work like" in the sources of C723990?
Case C723990 (https://tms.shopview.com/cases/723990), "With only Settings Finance, Move Customers is greyed with the reason", refs SV-11671, SV-11673.
Searched, 9 Dec 2026:
- PRD Confluence 963346440 v12 (what the case was written from) and the live v16 (7 Dec 2026, Chris Ward, "S8-R8 (SV-13906)"; copy
  sources/CONFLUENCE-963346440-live-read-2026-12-09.md): no "work(s) like payments" or any "work like" sentence. Only "behave like Net terms" (own terms).
- Jira SV-11670 to SV-11673, SV-11680 (descriptions and comments): none.
- Slack ("credit terms" "like payments"): none. Design package: none.
- Tech plan (28 Oct and 3 Dec): "the page ... registered like Payment Methods (`routes.ts` + `Administration.vue` + `AdminLeftMenuNav.vue`)":
  developer wiring (where the page is registered in Settings), not a behaviour requirement.
Answer: no. The PRD rule this case follows is S4-N1 (quoted below).

## Step 2: simulation (assumed sentence)
For the exercise, assume the PRD adds: "Credit Terms should work like Payment Methods" (the nearest real mention, from the tech plan).
- PRD requirement (S4-N1, v16, unchanged since v12): "If the user has 'Settings → Finance' but lacks 'Customers → Create & Edit' or
  'View and Manage AP/AR Data', "Move Customers" shows greyed in every row menu with the hover text "You need Customers → Create & Edit
  and View and Manage AP/AR Data to move customers.""
- {M} to check on production (app.shopview.com, test org, workplace Trucks Hill 2): Settings → Payment Methods, signed in as a custom role
  that has Settings → Finance but lacks the permission the row action needs:
  1. Is a row action the user can't perform hidden, greyed, or shown and refused on click?
  2. If greyed, does hovering show a reason, and in what words?
  3. Is there a row "⋯" menu at all, and does Escape close it?
- Then compare with S4-N1 and, if they differ, ask the QA lead (format below).

## Status
BLOCKED at step 2: no production login in this session (/tmp holds none; the playbook §K method needs a username and password).
Nothing observed yet; nothing inferred.

## Question format to use once production is checked (filled in only from what is seen)
- The PRD (S4-N1) says: "Move Customers" shows greyed, hover "You need Customers → Create & Edit and View and Manage AP/AR Data to move customers."
- The PRD also says: works like Payment Methods.
- On production, Payment Methods does: <observed>.
- So the case would expect: <observed-derived steps/results>.
Options: 1) follow Payment Methods and ignore S4-N1; 2) PO question: S4-N1 vs what Payment Methods does on production (recommended
unless the two agree); 3) follow S4-N1 (the more specific rule) and hold the case until the PO answers.

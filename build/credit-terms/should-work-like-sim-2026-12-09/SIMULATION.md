# "Should work like {M}" check: simulation on C723990 (9 Dec 2026)

QA lead's proposed process (9 Dec 2026, not yet recorded as a rule): when a PRD says a feature "should work like {M}", check {M} on
production before writing the case; if {M}'s behaviour contradicts the PRD's own requirement, ask the QA lead a short bullet question
with options (1) follow {M} and ignore the PRD requirement, (2) PO question: PRD requirement vs what {M} does on production, with a recommendation.

## Step 1: is there a "should work like" in the sources of C723990?
**Corrected 9 Dec 2026 (QA lead: "maybe find something for work like Payment Methods"): YES.** The first search looked for
"work like" / "Payments" and missed these PRD v16 sentences:
- Key decisions, Permissions: "Viewing and using the Credit Terms page (the list, New Credit Term, Edit, Make Default, Deactivate,
  Reactivate, Delete) is governed by 'Settings → Finance', the same permission as Payment Methods. Move Customers additionally needs
  'Customers → Create & Edit' and 'View and Manage AP/AR Data' ... a user with 'Settings → Finance' who lacks either sees "Move
  Customers" greyed with the reason, and the server refuses the move."
- S1-N1: "If the user does not have the 'Settings → Finance' setting, they do not see "Credit Terms" under Settings, and opening the
  page's address directly does not show the page (same behavior as Payment Methods)."
- SV-11670 comments, 9 Dec 2026 08:05-08:17Z, Mudassir Qamar (QA): "On staging, a user with only 'Settings → Finance' gets "Access
  restricted" on Credit Terms, the same as on Payment Methods (S1-N1 ...)". Question to Chris Ward open; SV-14049 closed as Obsolete.
(The older text below records the first, incomplete search.)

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

## Step 2 result (9 Dec 2026, production app.shopview.com, test org; signed in as the QA lead, Admin)
Observed (read-only):
- Settings → Finance → Payment Methods: tabs "Customer Payments" / "Vendor Payments", a "New Payment Method" button, a list of methods.
  No "⋯" row menu. Each removable row has a red delete icon (hover: "Remove payment method"). The built-in "Charge Account" row has
  no delete icon at all (hidden, not greyed, no reason on hover).
- Screen-side permission trim only (server role still Admin, so this shows what the screen does, not what the server allows):
  without settingsFinance → Payment Methods is not shown (sent to /workorders); with only settingsFinance, or without
  customersCreateAndEdit and seeApArData → Payment Methods looks the same as for Admin.
- Credit Terms is not on production yet (its address shows no Credit Terms page).
NOT observed: Payment Methods as a real user whose role has Settings → Finance without the customer permissions. Making one needs a
temporary role change on a production user; the session's auto-mode safety check refused it, and it was not attempted another way.
Production unchanged (checked: no test role, the tech test account still Technician).

## The question this produces (draft for the QA lead; not sent anywhere)
- The PRD (S4-N1, Key decisions) says: a user with Settings → Finance but without Customers → Create & Edit or AP/AR opens Credit Terms,
  and "Move Customers" shows greyed with the hover reason. C723990 tests exactly this.
- The PRD also says Credit Terms uses "the same permission as Payment Methods" and behaves the same way (S1-N1).
- Payment Methods: on production it never greys an action with a reason; an action that can't be used is simply not shown. On staging
  (QA, 9 Dec) a user with only Settings → Finance gets "Access restricted" on Payment Methods and on Credit Terms.
- If we follow Payment Methods, C723990's user may not reach the page at all, or would see no "Move Customers", instead of the greyed item.
Options:
1. Follow Payment Methods: rewrite C723990 to expect the page closed / the item hidden; ignore S4-N1.
2. (Recommended) Add to the Credit Terms PO sheet: S4-N1 (page opens, item greyed with reason) vs "same as Payment Methods" (no greyed
   items; Finance-only users get "Access restricted" on staging). Ask which one the case follows. Note Mudassir already asked Chris the
   page-access half on SV-11670 today; ours adds the Move Customers half. Keep C723990 as it is until answered.
3. Follow S4-N1 (the specific rule) and treat "same as Payment Methods" as being about Settings → Finance only; no question.

## Step 2 finished (9 Dec 2026, later): a real limited user on production
QA lead's instruction (9 Dec): use the tech test account; for new permissions give all, save, then remove all but the required, save;
put things back afterwards. The account's own role is the system role "Technician" (160+ staff), so the steps were applied to a spare
custom role with no users ("ZZAUTOTEST No Customers View"), which was assigned to the tech account. Logs (no secrets):
prod-run-finance-wo-customers-view-2026-12-09.log and prod-run-finance-only-2026-12-09.log.
- B. Role = Settings → Finance + Work Orders View + Customers View; no Customers → Create & Edit, no AP/AR (C723990's user):
  lands on Work Orders; Payment Methods opens with every action (10 delete icons, hover "Remove payment method", "New Payment Method"),
  no "Access restricted", no refused calls.
- A. Role = Settings → Finance only (Mudassir's staging test): lands on the user's own Timesheets; Payment Methods opens with every
  action, no "Access restricted", no refused calls.
- Afterwards (both runs, verified by read-back): the tech account back on "Technician" with no other difference; the spare role back to
  its original 22 permissions and toggles.

## Result of the simulation
- Payment Methods has no action that needs a permission beyond Settings → Finance, so it has nothing that is greyed or hidden for a
  missing permission. The only action it never offers (deleting the built-in "Charge Account") is hidden.
- The shared part agrees: a Settings → Finance user opens the page, as S4-N1 and the Permissions decision say.
- S4-N1's greyed "Move Customers" with its reason has no counterpart in Payment Methods, so Payment Methods neither confirms nor
  contradicts it. Under the proposed process: no contradiction, so no question; C723990 stays as written (S4-N1).
- Side finding for the QA lead (not for us to post): on production a Settings → Finance-only user DOES open Payment Methods. That differs from
  Mudassir's staging finding on SV-11670 ("Access restricted" on Payment Methods and Credit Terms), which is open with Chris.

## Staging check (QA lead, 9 Dec: "Check the same on staging, I believe then staging is behaving differently")
- BLOCKED: app.staging.shopview.com / api.staging.shopview.com sign-in is Google sign-in only. POST /api/login with the production
  credentials answers 401 {"error":"sso_required"} and auth.staging.shopview.com redirects to accounts.google.com (hd=shopview.com).
  No script can sign in; it needs cookies from a browser already signed in to staging (sv_sso_session, cf_clearance, PHPSESSID).
- What Mudassir recorded on staging (facts, his words):
  - SV-14049 (9 Dec 08:05Z, closed Obsolete 08:06Z): "Env: Staging ... Log in as a user whose only setting is Settings → Finance.
    Open Settings → Finance → Credit Terms ... Actual: "Access restricted". ... Found by: QA automation, PR #4884."
  - SV-11670 comment (08:11Z): "On staging, a user with only 'Settings → Finance' gets "Access restricted" on Credit Terms, the same as
    on Payment Methods". Question to Chris open.
- Production, same day (above): a Settings → Finance-only user lands on its own Timesheets and opens Payment Methods normally.
- To compare like for like on staging (Rule 141): the same user setup (Settings → Finance only, and the C723990 user), the same pages
  (Payment Methods, then Credit Terms), opened in one sitting, screenshots of both environments.

## Staging check done (9 Dec 2026, staging build v26.48.3-89a02ec; QA lead's cookies, kept in /tmp only)
Same method as production: the staging tech user (tech@shopview.com, Technician; bilal.muzamil+tech does not exist on staging) was given
the spare role "ZZAUTOTEST No Financial Data" (0 users), set with the QA lead's steps (all permissions, save; only the required, save);
quick-login as tech; pages opened in one sitting; then quick-login admin, tech back to Technician, role back to its original 24
permissions, toggles and view mode, read back each time (tech diff {} after every run). Logs: staging-run-A/B/C-2026-12-09.log.
| Run | Role makeup | Lands on | Payment Methods | Credit Terms | "Move Customers" (Net 30 row) |
|---|---|---|---|---|---|
| B | Settings → Finance + Work Orders View + Customers View (C723990's user) | Work Orders | opens, every action | opens | greyed; hover "You need Customers → Create & Edit and View and Manage AP/AR Data to move customers." |
| A | Settings → Finance only | Timesheets | opens, every action | opens | same as B |
| C | Mudassir's automation role "ZZ CT FinOnly" makeup: App Settings + Finance + history logs, no view mode | Locations | opens, every action | opens | same as B |
No "Access restricted" and no refused calls in any run. So staging behaves like production today, and C723990's steps 1-2 match
staging exactly. Mudassir's "Access restricted" (SV-14049, QA automation, PR #4884) did not reproduce with his role's makeup;
the cause is not known from here (his automation run, an earlier build, or something about that user). Reported to the QA lead only.

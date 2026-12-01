# Worker brief: Location Logos — review Mudassir's 84 TMS cases and draft the "Miscellaneous" folder (1 Dec 2026)

## The QA lead's decisions (verbatim, 1 Dec 2026)
- Intake: project type **"New + must-not-change (Recommended)"**; quotes and design references **"Leave them out (Recommended)"**; PO
  questions in a **"Google Sheet (Recommended)"**.
- **"Put A separate folder to add the missing and corrected test cases in the same suite call that fokder as Miscellaneous"**.
  So: Mudassir Qamar's 84 cases (TMS folders 10000107-10000111 under suite folder 10000106 "Location Logos") are NEVER edited. He is
  executing run 54 today and Dipesh flagged 75 of them Automated. Everything we add goes into a new folder "Miscellaneous" under 10000106:
  (a) every case the sources need that his suite lacks, and (b) a corrected copy of each of his cases that is out of date or mistaken
  (his original stays untouched; the copy is a full, standalone case).

**You only READ and DRAFT. No writes to TMS, TestRail, Jira, Slack, Google or any artifact; no git add/commit/push; never read or print
anything in /tmp.** (Exception, worker A only: save the source copies named below into `build/location-logos/sources/`.)

## Read first, in full
1. `build/skills/TOKEN-DISCIPLINE-CHARTER.md`; `build/LESSONS-REGISTER.md` (every row).
2. `build/rules/RULES-61-96.md`: Rules 57, 58, 113, 114, 117 (all amendments; the 14th sets the case format, the 15th bans any "mark this
   test Blocked" line, the 16th: this suite has NO quotes/design-reference sections, the 17th: per-case record names and exact permissions),
   122, 126, 130, 133, 134, 135, 136, 137, 138, 141, 142; `build/skills/IDEAL-TEST-CASE-STANDARD.md`; `build/skills/21-DESIGN-DRIVE-PROTOCOL.md`
   §6d (the design-case checklist); `build/skills/17-REGRESSION-IMPACT-V1-TO-V2.md` §1-§3 (only for the must-not-change idea: silence
   defaults to "must not change").
3. A finished example of the exact TMS case shape we use: `build/founder-mode/bill-to/tms-2026-12-01/FINAL-DRAFTS.json` (read 5 entries).
4. **Sources (expected results come ONLY from these, never from a build):**
   - PRD "Location Logos", Confluence page 1020198918, **version 17** (Chris Ward, 25 Nov 2026). Fetch it with the Atlassian MCP
     (`getConfluenceContent`, cloudId `shopview.atlassian.net`, detail full, markdown) and read it in full, change log included. Confirm the
     version number is 17; if it is higher, say so in your reply and work from the newer one.
     Worker A saves it as `build/location-logos/sources/CONFLUENCE-1020198918-v17-read-2026-12-01.md`.
   - Tech plan `build/location-logos/sources/TECH-PLAN-Location-Logos-2026-12-01.md` (126 KB, dated 21 Nov, written against PRD v15): read
     ALL of it in chunks. Where it and PRD v17 differ, the PRD wins and the difference is a PO question candidate.
   - Jira: epic SV-12801, stories SV-12956..SV-12963, bug SV-13194, tasks SV-13195, SV-13220..SV-13225, and **SV-13307 "QA questions on PRD
     v15 for Chris Ward"** (Mudassir's questions and Chris's answers: read its description AND comments in full). Fetch with
     `searchJiraIssuesUsingJql` (view full, add "comment" to fields). Worker A saves the text as
     `build/location-logos/sources/JIRA-SV-12801-tickets-2026-12-01.md`.
   - Design (Chris Ward is design authority): boards `build/location-logos/design-2026-12-01/files/project/*.dc.html` (4 boards: Main =
     page 1 Settings, Estimates = page 2, Invoices = page 3, Organization = page 4; captions are on the boards), pictures in
     `.../project/shots/` (19 PNGs, index `PICTURE-INDEX.json`). Look at EVERY picture of your boards (Read tool shows images) and transcribe
     every word on it.
5. Mudassir's cases, full text: `build/location-logos/tms-2026-12-01/mudassir-cases-2026-12-01.json` (84; field `run54` = his result).
   Read EVERY field of every case in your batch.

## Batches
- **A:** PRD Stories 1, 2, 5 (+ §8 messages for them); design boards Main and Organization; Mudassir folders "1. Location logo choice",
  "2. Upload location logo", "5. Organization logo" (42 cases); the bug SV-13194; tech-plan items for settings and upload.
- **B:** PRD Stories 3, 4, 6, 7, 8 (+ the Story 3 table, every row); design boards Estimates and Invoices; Mudassir folders "3. Which logo each
  document prints", "4. Final documents keep their logo" (42 cases); release day, portal, AccountingHub; tech-plan items for documents,
  freezing, backfill and rollback; and the **must-not-change set**: what the PRD's silence says must stay as today for the documents and
  screens this feature touches (layout, totals, the rest of the letterhead, email bodies, QuickBooks, history), as cases a tester can run.

## What to decide for EVERY Mudassir case in your batch
- **KEEP**: right against PRD v17, the design and the tech plan, and runnable by a manual tester in the product UI alone. No copy is made.
- **CORRECT**: out of date (PRD v16-v17: S2-R8a, S7-E2, S8-R2/S8-N2, S1-E1/S3-N1/S4-E3/S6-N1/S7-N1 wording, ...), mistaken (expectation not in
  or against a source, wrong label, missing step, untestable instruction), or so far below our standard that a tester cannot run it (two
  actions per step, no "Step N:" result, a record the test changes but does not create, vague look words). Draft the FULL corrected copy
  for "Miscellaneous", keeping everything he got right. His three failed cases in run 54 (10002802, 10002803, 10002840): check them against
  the source with special care; a failure is NOT a reason to change an expectation (Rule 57).
- **RETIRE-candidate**: the behaviour is in no current source (quote the removing sentence). We do not delete his case; we only list it.
- Plus **NEW** cases for everything in your scope a source requires and no case of his covers: every PRD v17 requirement code (S*-R*, N*, E*),
  every §8 message word for word, every Story 3 table row in both modern and legacy designs, every tech-plan behaviour a tester can set up,
  every design behaviour, and design-look cases ("Design: " title prefix) per Rules 126/133 and the §6d checklist for your boards.

For every CORRECT/RETIRE/NEW write a **doc row for Mudassir**: his case id + link + title (or "NEW"); what was wrong or missing (plain
words); what the Miscellaneous case does; based on what (document, version, section/code, the sentence quoted).

## Format of every drafted case (TMS)
Plain title ≤ 80 characters, no semicolons ("Design: " prefix for design cases). Preconditions = short plain bullets in setup order
("Sign in as a user whose role has 'Page Access → Settings → App Settings' …" naming the exact permissions the steps need; "Have a location
created for this test, "LL-S1-3 North" …"), only what the steps need; every record gets a unique per-case name starting "LL-" (like
"LL-S2-4 Logo.png", "LL-S3-7 East"); records the test changes are created fresh for it (Rule 137); every shared setting is a "Make sure …"
line. Logo files: describe each test image so a tester can make it (for example "a PNG of about 100 KB showing the text LL-S2-4"), and
give exact sizes for limit cases (600,000 bytes accepted, 600,001 refused, and the rounded-up N KB in the message). Numbered Steps, one UI
action each (135). Expected Result: "Step N:" then bullets, for every step. Then a blank line and exactly one AUTOMATION line:
`AUTOMATION: Not available on Build to test Yet - Last checked 12/1/2026`, or `AUTOMATION: HOLD - <plain reason>` for a case held on a
PO question or on production release day. No quotes, no design-reference section, no "mark this test Blocked" line, no case ids in tester
text. Rule 141 for every before/after, release-day or date case (same user, same location, app and computer time zone, same as-of date,
both sides open side by side in one sitting, screenshot of both). refs = story ticket + requirement codes, e.g. `SV-12956 (S1-R1 S1-R2)`.
pictures = file names from `shots/` that a tester should see beside the case (or [] with the reason). A case a manual tester cannot set
up is not written: list it under "no_manual_case" with the reason.

## Output (in build/location-logos/tms-2026-12-01/)
- `REVIEW-<A|B>.json`: {"rows": [...]} one row per Mudassir case in your batch (id, link, title, verdict, run54 status, reason) and one per
  drafted case: {key ("LL-A-01"... / "LL-B-01"...), verdict CORRECT|NEW, replaces (his case id or null), folder "Miscellaneous", title,
  preconditions[], steps[], expected[{step, results[]}], automation, refs, pictures[], held (bool), doc_row {case, wrong, changed, based_on[]}};
  plus "no_manual_case", "coverage" (every requirement code in your stories → the case ids or keys that cover it, Mudassir's or ours;
  zero uncovered unless listed with a reason), "reading_coverage" (each source, size, 100% read).
- `PO-<A|B>.md`: new questions for Chris Ward (topic, question with (a)/(b)/(c) and our suggestion, what we know, where we found it) only
  where two sources disagree (PRD vs design vs tech plan vs SV-13307 answers) or a source is silent on something a tester must judge. Do not
  repeat what SV-13307 already answered.
- `LEARN-<A|B>.md`: Mudassir's practices worth adopting (proposals only) and those that hurt, with examples.
- Gates on your drafts: no banned line, one action per step, a "Step N:" result for every step, title ≤ 80, every case names its source in
  refs, no angle brackets in tester text. Read 5 of your drafts end to end as a manual tester would and fix what you find.

Final reply (short): counts KEEP/CORRECT/RETIRE-candidate/NEW, uncovered codes (should be none), PO questions count, anything you could
not read in full and why.

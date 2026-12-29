# Ship To — build verification lane (RUN 23 Dec 2026 on sv13430, build v26.50.3-2d2209a; waits only for a QuickBooks sign-in and decisions)

**State, 23 Dec 2026:** 472 tests read, 436 written and read back (403 Ready · 16 QuickBooks tests with the ShopView half done · 12 with a step this build does not allow · 5 needing a request tool);
36 on hold untouched. Results safeguard: compared before/after. Findings and every number: `FINDINGS-2026-12-23.md`; labels: `build/OBSERVED-UI-LABELS-sv13430.md`.
**To finish:** (1) QuickBooks signed in → open both companies, confirm the QuickBooks steps, then replace the "Partly checked" line and marker on the 16 (pattern `apply/plan_qb.py`, set LOG= to a new log name);
(2) QA lead's decisions on the 12; (3) the 16 staging tests after Ship To reaches staging. Our own test key "Test-SV-13430 Key" stays in Settings → Open API; portal contact "Test-SV-13430 Portal Contact" (sign-in only in /tmp).


**Order (QA lead, 22 Dec 2026):** "Get ready to Build verify the test cases for the feature Ship TO … Get ready, I will let you know when you can
start and in the meantime tell me if you need anything to be prepared." QuickBooks items: https://qb1.qa.shopview.com/administration/QuickBooks,
"From the back end it is connected to the same Shipto environment. Location which is connected to Quickbooks is South Dallas Service center."

## Where
| What | Value (read 22 Dec 2026) |
|---|---|
| Main site | https://sv13430.qa.shopview.com — v26.50.3-2d2209a; sign-in proved (administrator, 60 permissions), opens on South Dallas Service Center |
| QuickBooks site | https://qb1.qa.shopview.com — same build; same sign-in works; QuickBooks settings page shows account and tax mappings (Canadian: GST, HST, Chequing) for South Dallas, on both sites. It warns "1 mapping points to QuickBooks items that no longer exist": the tax HST BC |
| QuickBooks itself | The QA lead's second session (22 Dec) opened **QA 1 CA** on sandbox.qbo.intuit.com at ~15:21 UTC. Minutes later it was signed out. **Cause (QA lead, 22 Dec): another session is using the same QuickBooks login, and when it signs in this one is signed out.** (My earlier guess, that my first look did not save the moved-on session, is withdrawn as the main cause.) Only one session can use QuickBooks at a time: agree the turn with the QA lead before the 9 tests. A new sign-in is needed when the 9 tests are reached; open it ONLY with `probe/prep05_intuit_keep.mjs`, which saves the newest session each time and blocks QuickBooks' sign-out requests |
| qb1 sign-in | qb1's screens call **sv13430api** (same data server as the main site, seen 22 Dec), so qb1 needs the sv13430 sign-in value; the value handed over under the qb1 link was refused (Google sign-in). `qb1-sso.txt` now holds the sv13430 value and opens |
| Public API key | ShopView makes these under Administration → Integrations → "Open API" → "Create API Key" (product code), but "Open API" is not in the menu on sv13430: the feature is off for this organization |
| AccountingHub | opens on both sites at /accounting; whether Ship To invoices reach it not looked at |
| Staging | v26.50.4-9a3b493: Ship To NO, Bill To YES (`build/testing-tools/shipto_on_site.py`, `billto_on_staging.py`, positive controls passed) |
| Customer portal | ENABLED (QA lead, 22 Dec; call it "customer portal", never "Bill To portal"). Seen: sv13430, menu under the initials top right → "Customer Portal New" opens a new tab, the staff side, listing this site's own invoices (S13430-…, P13430-…); `probe/prep06_portal.mjs`. Signing in as a customer's contact not tried here yet |
| Product code | /home/user/shopview-shipto at 2d2209a634 (finding aid only, Rule 117) |

## The tests (read live 22 Dec ~15:00 UTC; last change 12:49 UTC)
- Folder **10000170** "Ship To": **440 tests**, all created by user 4 (ours), 0 by Vladimir Tomovic. Run **70** "Ship To - Execution": 440, **0 results**.
- None has ever been checked on a build. 415 "Not available on Build to test Yet", 25 HOLD (15 not runnable by hand, 9 staging release-day, 1 = 10007815 waiting on question 37).
- QuickBooks sync folder 10; AccountingHub 3; Customer portal 2; Public API 6 (needs a Public API key and a REST client); "To be Run On Staging" 9.
- 266 carry pictures (image tags in their text).

## Requirements
- Confluence 1044676610 is at **v35** (22 Dec 14:17 UTC, "QA questions 34-39"). The tests were last source-checked against **v33** (22 Dec, writing session) and last changed
  12:49 UTC, before v35. The writing session (`claude/slack-session-setup-7v5itm`, facts in `build/founder-mode/ship-to/PROJECT-STATE.md`) owns that update.
  The contents of v34/v35 were NOT read here.

## First steps after the go-ahead
1. Confirm the writing session has finished; re-read all tests; `tms_results_guard.py snapshot` (Rule 125).
2. Re-read both build markers; `git worktree` the product code at the new commit if it moved.
3. State check (Rule 126): DONE in advance on 22 Dec, `state-check/FINDINGS-2026-12-22.md`; re-run it on the updated tests.
4. Walk every folder; own records only, named "Test-SV-13430 …" (Rule 122).

## QA lead's answers (22 Dec 2026, later)
1. "I will tell you when to start". 2. QuickBooks code: yes, but keep the supplied session. 3. Portal "will be enable shortly, but you can do the build verification for the tests
related to customer portal in the LAST". 4. Sign-ins for qb1 and sv13430 (not a Public API key). Questions 5 (same choices as Bill To) and 6 (the two Bill To checks) not answered yet.
5. (22 Dec, later) The four choices: **"YES"** — no requirements comparison in this pass; say what must exist, no setup clicks; the 9 release-day tests wait for Ship To on staging;
   tests that get a result meanwhile are updated anyway, results kept (Rule 125 fence). QuickBooks turn-taking: "OK". Open API switch and Nikola's portal answer: explained to him, waiting.
   **Nothing else is needed to start except his "start".**
6. (22 Dec, later) "I will tell you when to start"; the message asking Dipesh to switch on "Open API" **has been sent by the QA lead**; customer portal "is already enabled here https://sv13430.qa.shopview.com".
7. (22 Dec, evening) "Continue unattended as I am going to sleep now / I will let you know when to start": read-only preparation only. Requirements page now **v36** (15:43 UTC:
   S10-R9 "Show all", S10-N5 500 limit); at ~16:05 UTC no Ship To test had changed since 12:49 UTC. The writing session recorded a new QA lead order at 15:58 UTC, "QuickBooks US and
   Canada are both covered, always" (its Rule 158, a fact for us): the QuickBooks tests may grow; South Dallas is a Canadian location only.
8. (23 Dec, 05:18 UTC) **"Start Now"**; then "Continue unattended". The customer portal and Open API are both switched on for sv13430. QuickBooks companies (QA lead): **Canada = South Dallas Service
   Center → QA 1 CA; US = ZZAUTOTEST Ship To US → QA 1 US**. The Change Customer question is NOT on the "Ship To Questions" page (43 questions read 23 Dec; 40–43 open). Site sign-ins renewed 23 Dec; the
   QuickBooks cookies handed over landed on Intuit's sign-in page (copied while signed out). The suite is now 472 tests (`tms/bodies-start-2026-12-23.json`); requirements still v36.

9. (23 Dec, 07:00 UTC on) New QuickBooks cookies, "2. a / 3. a / 4. a". **State: 423 Ready · 7 not on this build · 42 on hold** (472), all on v26.50.4-8e20e02. All done; what waits is in `FINDINGS-2026-12-23.md` and the register. QuickBooks opens with
   `probe/qb.mjs` (reads only, blocks sign-OUT requests only; keeps the moved-on session in /tmp). Records made: see the names "Test-SV-13430 …" / "TEST-SV-13430-1…3", work orders S13430-20904 to 20927.
10. (23 Dec, later) "Yes to all four" + dated folder + RETEST + "no on hold test case should be on hold without something that can release them". **State: 422 Ready · 11 not on this build (folder 10000259, Retest in run 70) · 38 on hold, each with a named release (`ON-HOLD-AUDIT-2026-12-23.md`) · 1 retired (folder 10000260)** = 472. Tools: `apply/plan_release.py`, `apply/not_available_folder.py`; draft for Dipesh: `MESSAGE-DIPESH-2026-12-23.md` (not sent). Waiting for the QA lead: run the 16 by us, two wording OKs, retire C10005574, send the message.
**The 11:30 UTC hold is lifted (QA lead, 23 Dec: "Go ahead, start build verification for the pending tests"; then "Pause quickbooks ones and continue with the rest"). Items (b) and (c) of 11 are DONE; (a) is PAUSED until he says so.**
11. (23 Dec, 10:50 UTC) "Yes to all, go with your recommendations". **State: 477 tests = 424 Ready · 17 not on this build · 34 on hold · 2 retired.** Details: last section of `FINDINGS-2026-12-23.md`. **Next, in order:** (a) a QuickBooks sign-in → read the shipping address on the four credits (C10007838, C10007839); (b) sv13430 shows a version other than v26.50.4-8e20e02 → re-check the 7 waiting tests, C10007881-C10007885 and the 32 Ready tests; (c) Dipesh's three records → C10005698, C10006539, C10005594; (d) Ship To on staging → 16 staging tests; C293-C299 already say the new step 4 (changed 09:47 UTC by another session), walk them on staging that day; (e) Chris Ward's questions 40, 44, 45.
12. (23 Dec, 13:30 UTC) Pending tests and second look DONE on **v26.52.0-4188232**. **State: 477 = 434 Ready · 8 not on the build · 33 on hold · 2 retired.** Details: last section of `FINDINGS-2026-12-23.md`. **Next:** the QA lead's yes on 13 wording corrections (F1-F6 there), then Dipesh sets S13430-21557 to Complete (C10006539). QuickBooks C10007838, C10007839 paused. Tools: `apply/plan_1223_second.py`, `apply/back_1223.py`; walks w180-w213.
13. (23 Dec, 13:05 UTC) QuickBooks may go on (QA lead: "Quick books related tasks can also begin now"). The sign-in he gave (copied 11:58 UTC) and our own saved one both land on QuickBooks' sign-in page; nothing was read. **When a fresh one comes: run `probe/qb9_credits.mjs` straight away, Canada then US** (its first lines give the values). The 13 wording corrections still wait for his yes.

14. (23 Dec, 13:40 UTC) 13 corrections DONE. **State: 477 = 438 Ready · 4 not on the build · 33 on hold · 2 retired.** Waiting: a fresh QuickBooks sign-in ("Wait i will give you") → `probe/qb9_credits.mjs`; the QA lead sends the draft, Dipesh sets S13430-21557 → walk C10006539; Chris 40, 44, 45; Ship To on staging.

15. (23 Dec, 14:10 UTC) C10006539 Ready. **439 Ready · 3 not on the build · 33 on hold · 2 retired.** Chris answered 40-49 (requirements v37). Proposed, waiting for a yes: reword C10005674, C10005675, C10005699; move C10007827 to not on the build (Dipesh). After Dipesh's four v37 changes land: walk C10007827, C10007815, C10007850, C10005582, C10005618, C10005821, C10005883, C10005654.

16. (23 Dec, 13:55 UTC) QuickBooks credits read: C10007839 Passed; C10007838 all right but the country, which QuickBooks never displays for Canada → asked the QA lead. Still waiting for a yes: C10005674, C10005675, C10005699, C10007827.

17. (23 Dec, 15:10 UTC) "Yes to all" done and the 18 new tests plus 7 changed ones (test-writing session, 14:14 UTC) checked. **State: 495 = 447 Ready · 11 not on the build · 35 on hold or run by us (18 Passed, 16 staging, 1 waits for Dipesh) · 2 retired.** Details: last section of `FINDINGS-2026-12-23.md`. **Next:** Dipesh's v37 changes on sv13430 → walk the 10 Retest tests, C10007897, and C10007815, C10007850, C10005582, C10005618, C10005821, C10005883, C10005654 again; Dipesh's answer on the merge from a work order (C10007903, C10005890); Ship To on staging → 16 tests and C293-C299. The site sign-in ends 15:24 UTC. Walks w220-w230, qb10-qb12.

18. (23 Dec, 15:08 UTC) The QA lead passed on the test-writing session's list (`build/founder-mode/ship-to/tms-2026-12-23-v37/RECHECK-LIST.md`, branch `claude/slack-session-setup-7v5itm`, written 14:21 UTC). Checked live: outdated, all of its "verify now" part, C10007838, C10007905 and C10007906 were already done (item 17); C10007899 is Ready, not waiting. **Its section 4 replaces the short repeat list in item 17. On Dipesh's next build repeat these 25:** Create Invoice C10006550, C10006551, C10007804, C10007817, C10007818, C10007825, C10007826, C10007828 · "Used before" line C10005598, C10005600, C10005601, C10005817, C10005880, C10007815, C10007881, C10007882 · same address C10005582, C10005596, C10005613, C10005618, C10005654, C10005821, C10005883 · 500 limit C10007850, C10007851.

19. (23 Dec, later) **The Slack draft to Dipesh is withdrawn: neither question was valid** (last section of `FINDINGS-2026-12-23.md`). C10007903 and C10005890 wait for a decision by Chris, not Dipesh; the question is proposed to the QA lead, not on the page. Also: the Escape-key question in that chat was withdrawn by the QA lead in person; don't answer or raise it.

20. (23 Dec, later) Question 51 is on Chris's page; C10007903 and C10005890 on hold for it. **State: 495 = 446 Ready · 10 not on the build · 37 on hold or run by us · 2 retired.** Every question from now on first passes `build/testing-tools/question_gate.py`.

21. **(24 Dec) STOP ON CHANGING SHIP TO TESTS.** QA lead, verbatim: *"Regarding the test cases for Ship TO the other session is finalizing them, do not change any test cases for ship to now, we would rather add a new case if we need to test something differently in the same RUN for Ship To but would not change/edit any existing test, unless that existing test will fail due to being wrong."*
   What it means here: (a) no existing Ship To test is edited, moved or deleted: not its text, not its marker or "last checked" line, also after a new version; what a check shows goes into
   `FINDINGS-2026-12-23.md` and to the QA lead. (b) Something needs testing differently ⇒ a NEW test, added to run 70. (c) Only exception: an existing test that will fail because the TEST is wrong;
   prove it against the newest requirements and the screen, read it live first (Rule 129), name it to him, then correct only what is wrong. A test that fails because the APP is wrong is not changed.
   Enforced in `build/bill-to-bv/tms/tms_client.py` (`ship_to_stop`).

22. **(28 Dec) The 24 new tests C10008370 to C10008393 are walked on sv13755, all as written.** Nothing written to them: the ending lines and two set-up wordings wait for the QA lead's yes. Details and next step: `build/ship-to-bv/V43-24-TESTS-2026-12-28.md`.

23. **(28 Dec, evening) The 16 tests reworded that day are looked at again too** (build 86f0bef, with the banner fix): 15 as written, C10005730 prints a third line. The 24 new ones were run and passed by the running session. Nothing written; ending lines of all 40 wait for the yes. Same note, second half.

24. **(28 Dec, night) WAIT.** QA lead, verbatim: *"Lets wait the other session is adding more tests for Ship to, so we will have to build verify the tests again before we can have the other session run those tests again."*
   No Ship To walk and no write (also not the ending lines of the 40) until he says start. Then: read run 70 live; take every test that is new or whose newest version is later than our last check (L0118); read the site's build first
   and look at what changed for Ship To since v26.52.3-86f0bef; verify; ONE list and ONE yes for all ending lines and the two set-up wordings; only then does the running session get the list.

25. **(28 Dec, 20:27 UTC) "Start now, the other session has added the Ship To tests": none are there.** Run 70 = 549 tests, same as before, no text changed since our check; every test made after C10008393 (up to C10008646) belongs to
   Sales by Technician (82, run 90: C10008394 to C10008407, C10008579 to C10008646) or PO and Receiving (167). The writing session holds 14 more Ship To drafts (its `build/founder-mode/ship-to/prd-v43-2026-12-28/CHANGE-LIST.md`, list B),
   not uploaded: they need SV-15114, which is in the backlog and not in the product code. QA site still on v26.52.3-86f0bef. Told the QA lead; he says which one he meant.

26. **(29 Dec) GREEN SIGNAL NEEDED.** QA lead, verbatim: *"wait before we do one more job for SHip To, in the meantime just prepare yourself to verify if all the Ship - To Test cases are build verified, but dont start verification until I give you a green signal to start and then after we are done with this task we will go back to Sales by technician tests."*
   Prepared, not run: `checked_since_change.py 70 <out.json> --walked build/ship-to-bv/walked-not-written.json` (reads only; tells for each test whether its text changed after our check; tried on six known tests). QA site now v26.52.3-6efa9de: 17 files changed since 86f0bef, none about Ship To.
   After the signal: (a) run it on all of run 70; (b) read the site's build again and compare the code; (c) walk what is reworded or never checked; (d) one list, one yes for the ending lines. **Then the 82 Sales by Technician tests (approved 29 Dec): C10008394 to C10008407, C10008579 to C10008646, run 90.**
   **29 Dec, 05:35 UTC: the sign-ins for sv13755 and for staging have both ended** (`sso_required`, same as a nonsense value). Asked the QA lead for a new one for sv13755; staging is needed for Sales by Technician only.

27. **(29 Dec) Signal given.** All 553 tests sorted: 119 reworded after our check and 4 new still need the screen; waits for a sign-in to sv13755. `build/ship-to-bv/ALL-TESTS-CHECK-2026-12-29.md`.
28. **(29 Dec) Done on STAGING** (QA lead: "The Branch for SHip To is staging"). Four new tests seen as written, the reworded ones seen, five points to correct, nothing written. Waits for one yes. `build/ship-to-bv/ALL-TESTS-CHECK-2026-12-29.md`. Next job: the 82 Sales by Technician tests, run 90, sv13755.
29. **(29 Dec) Yes given and written:** wording of 22 tests, last-checked line on 159; run 70 results unchanged; READY for the test-running session (`HANDOVER-TO-TEST-RUNNING-2026-12-29.md`). Only C10008661 to C10008664 were never run.

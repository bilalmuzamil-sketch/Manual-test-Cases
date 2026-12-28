# Brief for a worker: 24 new Ship To tests on Staging (28 Dec 2026)

**Goal.** Follow each of your tests from its own written text on https://app.staging.shopview.com, step by step in a real browser, see with your own eyes what the screen shows for EVERY expected line, and report the result with pictures. The tests: `build/ship-to/e2e/cases/97.json` (id, pre, steps, exp).

**You work only in /home/user/w24** (a separate copy, a git worktree). Never touch /home/user/Manual-test-Cases: another run uses it. Do not commit, push, or run git commands that change anything.

**The runner.** `build/ship-to/e2e/engine.ts` reads the sentences; each sentence is matched to one rule (`pre`, `act` = step, `see` / `E` = expected line) in `rules*.ts`. Read engine.ts's header comments, then the nearest existing rule before you write one: `grep -n "<words>" build/ship-to/e2e/rules*.ts`. Most sentences are covered; the missing ones are in `/tmp/claude-0/shipto/gaps.txt` (made with `./gaps.sh 97`; run it again after adding rules, with the two exports below).
- Put ALL your new rules in your own file (named in your task). It is already imported. Do not edit the other files of the folder; if you must, tell me exactly what and why in your report.
- Helpful files: `st.ts` (H: call, customer, addAddr, openJob, openCustomer, pressSave, field, locked), `jobs.ts` (buildJob, partLine, complete), `rules11.ts` lines 70-82 (a real No Charge work order through the screen), `rules05.ts`/`rules11.ts` (printing and reading the PDF), `rules34.ts` (`boxes`: shapes from the PDF), `../../bill-to/e2e/fixtures/api.ts` (A), `../../bill-to/e2e/tests/23-internal-and-no-charge.spec.ts` (Internal and No Charge).
- Old lessons first: `python3 build/testing-tools/recall.py "<screen or problem words>"` from /home/user/w24 (about 2 s). Use it at every new screen and every failure.

**Run one test:**
```
cd /home/user/w24/build/ship-to/e2e
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt) BT_APP=https://app.staging.shopview.com   # only for gaps.sh; run.sh does it itself. Never print the value
SECT=97 ST_WORKPLACE="Heavy Duty" ST_LIMIT=600 ./run.sh staging <name> tests/run.spec.ts -g "@c10008370" --workers=1
```
`<name>` starts with your prefix. Log `/tmp/claude-0/st-<name>.log`; results, pictures and `result.json` under `/tmp/claude-0/out/st-<name>/`. At most TWO browsers at once in all (another big run is going on this computer). A command over 2 minutes goes to the background; wait for it with an until-loop on the "done" line of `/tmp/claude-0/shipto.status`, never by asking again and again.

**Good to know about the app.** Closing a work order: "Approve" the line, "Complete" (tech story and mileage if asked); Finance tab: "Mark Reviewed" (only if it is there), then "Close Work Order". An Internal customer: tick "Internal customer" AND pick a "Default Internal Category", else the app refuses the work order. "Internal Work Orders" is on at Staging and STAYS on; do not switch it. **Never switch "Legacy invoice layout"**: it would break the other run; the two tests that need it (10008377, 10008391) are only prepared by you, I run them later. On a closed work order the wording of the message on the Ship To field is not judged. "Reopen" needs no judgement of its wording beyond what the test says.

**How to judge.**
- The expected lines come from the requirement; the screen is what you check. Never bend a rule so that a test passes. If the screen differs from the line: repeat with fresh records, find out if your script, your set-up or the app is the cause, and report it with pictures and exact steps. Do not call it a defect yourself.
- A line "nothing shows / not listed / no message" needs a proof that you would have seen it (for example the same list showing another entry; the messages recorded from before the click).
- Every expected line must be checked by a rule on the screen (`ok`), or be looked at by you in the picture; say which.
- LOOK at the pictures of every test (Read the PNG files) before you say Passed: does the picture show what the line says, for this test's own record?
- Would a new tester, reading only the text, get the same result? Note every sentence that does not match the screen (a button name, a missing step, a place), word for word. Do not change any test text.
- Set-up may be made through the server when the text only says "have …", but the state must be real (a really closed work order, read back).

**Forbidden:** writing to the test system (tms.shopview.com), Jira, Slack or any outside service; printing or saving the sign-in value; deleting records that your own run did not make (work orders S2-54998 to S2-55004, "ZZAUTOTEST No Tax Location" and the clock-in on S2-48455 stay as they are); stopping processes you did not start.

**Report back (your last message), nothing else needed:** one block per test: id · Passed / differs / not done · the run folder of the good run · per expected line one short sentence of what was seen (real values) and the picture file that shows it · sentences of the text that do not match the screen · for a difference: exact steps, what was seen, what the line says, how often repeated, pictures. Then: files you added, and new lessons about the app or the runner worth keeping.

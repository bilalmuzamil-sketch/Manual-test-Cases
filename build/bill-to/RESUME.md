# Bill To — RESUME (Rule 150: overwritten at every step; read this first after any pause, restart or new session)

## NOW (21 Dec 16:55 UTC) — PRD v38 work DONE
- 10007759 (library only): passed alone r5b ×2, in real order r5e-1, own-file + 10-min limit r5f ×2 (16:45, 16:49). The 6 old Reverse scripts passed r5c ×2 and r5e ×2. Failures on the way were my script (shared-browser hide leak r5c ×2; 240 s limit r5e-2) — fixed, L0928 addenda 3–4. Nothing open with the QA lead.

## (earlier) 21 Dec 15:55 UTC
- W15 answered: 10007759 stays library-only (not in run 62); the AccountingHub line was added to the 11 M6/M7 tests (results kept). Running /tmp/claude-0/r5c.sh: 10007759 + the 5 scripted tests (10000789, 10000790, 10005909, 10005405, 10005406, 10005408), twice on Staging; status in /tmp/claude-0/stg.status (r5c-1/2). Pictures for him: run62/v38new/annotated/.

## (earlier) 21 Dec 15:35 UTC
- PRD v38 (S11-R5b) checked: one new test 10007759 created (library, folder Reverse and invoice again), passed twice on Staging (Playwright @c10007759, pictures run62/v38new/evidence/). Waiting on W15: (1) add it to run 62 → run62_snapshot.py before, POST /runs/62/items ids [10007759], snapshot --compare, post Passed with the 6 pictures; (2) add the "no AccountingHub live" precondition line to the 11 M6/M7 tests (tms_case_edit.py, preconditions only; scripts already hide AccountingHub, Rule 169 = no script change, say so).
- Staging sign-in saved 15:21 UTC, ends 22 Dec 10:37 UTC.

## NOW (20 Dec 11:10 UTC)
- 20 Dec: QA lead asked me to send the hand-over change note to Mudassir on Slack on his behalf — sent as a direct message (239 tests, pull the latest, README explains).
- 11:10 UTC: W14 closed ("A"). Hand-over set 239 tests in 21 files (3 quick-click tests added after 4 proof runs, 10006545 + 10006548 out). Playbook build/PLAYWRIGHT-PLAYBOOK.md (§A exclusion question, 11 kinds). Status page v13: 392/392 Passed on Staging (2 release-day = 16 Dec pass, cannot be re-run). Nothing queued; nothing open with the QA lead.
- 03:15 UTC 20 Dec: QA lead answered W13 "A" and made RULE 169. 10005401/10005402 reworded (114(c)) and posted Passed (TMS 111005/111006) → run 62 final pass 390 of 392 (the 2 left = release-day, 17 Dec precedent). Six design scripts (10005401/02/03/05/06/08) brought in line with their reworded tests; strict runs on Staging 03:00 and 03:06 UTC: 6/6 and 6/6 (final_rule169.sh). None of the six is in the hand-over set (design is left out), so Mudassir's copy is unaffected by them.
- Same message: hand-over set 251 → 236 — the 15 tests that needed a Staging before-release snapshot taken out (handover_scope.py BEFORE set; README/HANDOVER-PREP updated). Mudassir not yet told (draft offered to the QA lead). Page refreshed 03:07 UTC (v12). Nothing queued, nothing open in WAITING-ON-QA-LEAD.md.
- 00:25 UTC 20 Dec: FINAL PASS (Rule 168 TMS Evidence Run) FINISHED on Staging build v26.50.3-daab6c1. TMS run 62: 388 of 392 Passed in the final pass; 2 Failed (296918, 296919 — Payment Link column, question W13 open); 2 not re-runnable (296851, 309188 — release-day records used up; the 17 Dec Staging pass counts, W4 precedent). Page https://claude.ai/artifact/HYeViExx4YFXRdpVyFgn4u last refreshed 00:22 UTC (staging v11 → /_blob/eaf5d89f…, progress v11 → /_blob/59fa9b90…); its scheduled refresh trig_01XFJrMjgXr2YTSzSHFaYas5 DELETED (testing done). Nothing queued. Only open item: W13 (his answer → if A: reword the two steps under 114(c), re-judge from the 19 Dec pictures, post Passed).
- 614204 (10006526) posted from the 00:02 run; two re-runs to picture the step 11 message were stopped by Stripe's checkout ignoring Pay (hidden robot check) — L0926 addendum 4.

## EARLIER (19 Dec 10:31 UTC)
- 10:31 UTC 19 Dec: HAND-OVER PROOF FINISHED. All 251 ready (round 3 passed, round 4 had nothing left). zz network check 3/3 passed. Last page refresh: parts v14 → /_blob/495ae308…, tests v14 → /_blob/464bd154…, fixes v12 → /_blob/9bbae0ac…. Scheduled refresh task trig_016TYfoQcHyE26QB6GcPYv1D deleted. README 'Hand-over status (19 Dec)' section written. Nothing running on Staging.
- 09:27 UTC 19 Dec: round 2 done, every test passed; 213 of 251 ready (38 passed without a screen, waiting for their on-screen run). Round 3 running (on screen 03,05,10,11), then round 4 via proof_more_rounds.sh. zz network check exit 1 = my launcher lacked the Staging settings (L0925 add. 21); relaunched as /tmp/claude-0/after-chain2.sh, waits for 'proof-more-rounds done'. Page refreshed: parts v13 → /_blob/c7b3a037…, tests v13 → /_blob/1190b4f2…, fixes v11 → /_blob/8751426e… (unchanged). Sign-in ends ~19 Dec 14:19 UTC (estimate).
- 15:28 UTC page refresh: parts v7 → /_blob/845c689b…, tests v7 → /_blob/dc530662…, fixes v6 → /_blob/c6727c40… (old blobs deleted; page check passed). Ready count low by design: all readiness reset by the 13:37 shared change; repair round 1 re-proves every file.

- 15:20 UTC: QA lead sent a NEW Staging sign-in (differs from the saved one; sso-only GET → 401 not_authenticated = alive). Saved to /tmp/qa-cookies/staging-sso.txt (old kept as staging-sso.prev-*.txt). Its end is not in bare values: staging-sso.expires set to an ESTIMATE 19 Dec 14:19 UTC (made ≤1 h before he sent it; fixed ~24 h life). The h4 parts finished 15:07; proof_repair round 1 started 15:07 (headed2-01 first).

- 13:37 commit c54344c74 changed SHARED code (fixtures/test.ts signInAgain, after h4-13 10005342 lost the sign-in on switch-back) — proved by tests/zz-guard-check.spec.ts (BT_ONEOFFS=1). Every READY count resets: all files need a headed + headless part started after 13:37; proof_repair.sh rounds do this after the chain.
- 13:39 AFTER ANY WORKER RESTART: the old chain keeps a dead proxy port (L0925 add. 11) — kill it and relaunch from a fresh shell: `cd build/bill-to/e2e && setsid nohup handover/proof-chain-resumable.sh > /tmp/claude-0/proof/chain.log 2>&1 < /dev/null &`. Relaunched 13:39 (h3-08 first, then h4-14…23, then proof_repair).
- h4-14 went VOID at 13:33 (this container's relay died on a worker restart: "relay: connect ECONNREFUSED 127.0.0.1"), retried by the chain after 13:38. Self-test 41/4 before and after (the 4 are unrelated, pre-existing).

- 17:07: headed2-07 10000734 failed: the connection was cut on the Complete write. Fixed with a read-back retry (commit a55d837b9, fixtures/api.ts). That resets readiness: proof_repair round 2 re-proves all files. If round 2 still leaves files, run another round. Watcher b5uwdszfr.
- 18:28: page refreshed: parts v8 → /_blob/d80911ac4afe8c9a7c43622d0d236b7e, tests v8 → /_blob/18a1d55ef990564b128993dddcd23c78, fixes v7 → /_blob/963c472ab699f2abc3f116cb61045e33. Old blobs deleted.
- 21:28: page refreshed: parts v9 → /_blob/9c5c0a327b69439cd7259347e40917ab, tests v9 → /_blob/c4e87a86ccb1fe5afd125da0e3736732, fixes v8 → /_blob/8bc82714d564ce3254fe6375dd012f1a. Old blobs deleted.
- 22:53: h5-10 two failures fixed in SHARED code (a1412585d): clickCreateInvoice waits for the invoices/create answer (10000780); gotoReady 5 tries, last two after 20 s (10001737, 1-min no-answer gap). ALL files reset; parts started after 22:53:46 count. Gap proof added to zz-network-error-check (runs after the chain via /tmp/claude-0/after-chain.sh). proof_repair stops after round 2 — if files are still not ready, run another round with handover/proof.sh.
- 00:28 (19 Dec): page refreshed: parts v10 → /_blob/36d4a5f1b985c1a01a2058306a9a61cf, tests v10 → /_blob/d0dff9595ebcac46b879dedf3af524ca, fixes v9 → /_blob/b5946c029caa02521618671789c2087d. Old blobs deleted. Container restarted ~23:26; chain relaunched 23:27 (round 1 resumed at h5-08).
- 02:00 (19 Dec): headed3-03 10000686 failed (prefix search pile-up, L0925 add. 16) — fixed in tests/03 (2bb2cd873). Rounds 3–4 queued: handover/proof_more_rounds.sh (detached) waits for "proof-repair done" + the zz check, then runs handover/proof_repair_rounds.sh ROUNDS="3 4" (headed4/h7, headed5/h8). After a container restart relaunch BOTH proof-chain-resumable.sh and proof_more_rounds.sh (and /tmp/claude-0/after-chain.sh).
- 03:28 (19 Dec): page refreshed: parts v11 → /_blob/40bf657ddbd5bef71978950cbeb8f542, tests v11 → /_blob/5fdbdabd66476f2995fc56ddf7d4826e, fixes v10 → /_blob/463051d539f23521f7bc6c8425211932. Old blobs deleted. Ready 6/251; round 2 at headed3-08.
- 19:55: headed2-22 10005352 failed: a one-off "Network Error" (feature-flags request ERR_FAILED). Fixed in tests/22 with a single redo (noErrors). The guard's deliberate-failure proof (abort feature-flags once with page.route) is still to run AFTER the proof chain ends: quick-login would end the chain's session.
- 20:46: h5-03 10005474 failed: the New Line window covered the phone page. tests/03 phone tests now use openJob().

## NOW (18 Dec 11:40 UTC)
- Hand-over proof: run 4 (with a screen, headed-NN) DONE 09:35; run 5 (no screen, h4-NN) in flight, h4-01..07 done (only 10000628 failed in h4-01 -> fixed by topItems in tests/01; file 02 passed, so left unchanged).
- Chain: after-chain10 runs proof-chain-resumable.sh (h3-08, h3-08b) then proof_repair.sh. If the container restarted: `cd build/bill-to/e2e && setsid nohup handover/proof-chain-resumable.sh > /tmp/claude-0/proof/chain.log 2>&1 < /dev/null &`
- Status page refresh every 3 h (trig_016TYfoQcHyE26QB6GcPYv1D, 27 */3 UTC); delete it when the proof ends. Last refresh 12:27 UTC: parts v6 /_blob/5a4f3df9…, tests v6 /_blob/f6d3990a…, fixes v5 /_blob/5f4445cd… (18 ready). Sign-in valid until 19 Dec 07:33 UTC.

## NOW (18 Dec 06:05 UTC)
- chain10 (pid 12074) on Run 4 headed-08 (started 06:01, old code). Then Run 5 h4-01..23, then after-chain10 (pid 18866) → h3-08, h3-08b → proof_repair.sh.
- Shared fixes today: 04:08 Counter Sale, 04:39 New Line every time, 06:02 closeNewLine() (10005940, window closed while still opening) ⇒ every headed
  part before 06:02 is re-run by proof_repair.sh round 1 (headed2-NN). Watcher: /tmp/claude-0/watch2.sh. Page refresh task trig_016TYfoQcHyE26QB6GcPYv1D (06:27, every 3 h).
- Resume if killed: cd build/bill-to/e2e && setsid nohup handover/proof-chain-resumable.sh > /tmp/claude-0/proof/chain.log 2>&1 < /dev/null &

## NOW (18 Dec 04:12 UTC)
- chain10: Run 4 (on screen, headed-NN) in progress → Run 5 (h4-NN) → then /tmp/claude-0/after-chain10.sh runs handover/proof-chain-resumable.sh
  (only h3-08, h3-08b left) which ends with handover/proof_repair.sh (re-runs files until every test has a current pass in both ways; ≤2 rounds).
- 04:08 fixtures change (Counter Sale lookup, L0925) ⇒ all tests "not yet proved" until Run 4 parts started after 04:09 + Run 5 + repair rounds.
- Status page https://claude.ai/artifact/7s6QR1s2LfMynwB91Qos6A — headline "Ready to hand over"; refreshed by the 3-hourly task (trig_016TYfoQcHyE26QB6GcPYv1D).
- After a restart: relaunch `cd build/bill-to/e2e && setsid nohup handover/proof-chain-resumable.sh > /tmp/claude-0/proof/chain.log 2>&1 < /dev/null &`
  (it skips finished parts and ends with the repair rounds).

## NOW (18 Dec 03:05 UTC)
- chain10 running (h3 rest → headed 01–23 → h4 01–23). h3 so far: 193 passed, 2 failed (10000803 in h3-12, 10000812 in h3-13) — both root-caused and
  fixed in c2b77649a (L0923: pace extra pause ends on a pop-up message; openLog waits for the self-opening New Line window). The headed and h4 passes
  run on the fixed code and are the proof. Resume command unchanged (below). Rebuild PROOF.md with `python3 handover/proof_summary.py` (no redirect).

## NOW (18 Dec 01:10 UTC) — hand-over proof passes (task #22)
- h3c (00:59) "failed" 84/96 in 5 min: Staging answered the SIGN-IN with HTTP 502 for a few minutes (83 × "quick-login answered HTTP 502"). Not a test result — moved to /tmp/claude-0/proof/void/. Staging answered again at 01:05 (fresh check).
- proof.sh now voids any pass whose log shows a sign-in refusal (exit 3); the chain retries that part after 5 min (max 4).
- RUNNING: `/tmp/claude-0/proof-chain10.sh` (committed copy e2e/handover/proof-chain-resumable.sh): h3 rest (files 10–23, one file per part h3-NN) → headed-NN (all files) → h4-NN. Parts with JSON are skipped — after ANY restart just start it again: `cd build/bill-to/e2e && setsid nohup handover/proof-chain-resumable.sh > /tmp/claude-0/proof/chain.log 2>&1 < /dev/null &`.
- h3 so far 139/139 passed (files 01–09). Sign-in valid to 18 Dec 14:37 UTC. End: ONE message to the QA lead.

## NOW (18 Dec 01:05 UTC) — hand-over proof passes (task #22)
- Container restarted TWICE (~00:10 at h3 94/251, ~00:56 at h3b 48/159). h3 so far: 139 passed, 0 failed (PROOF.md merges h3+h3b+h3c and reads killed passes from their logs).
- RUNNING: h3c (files 10–23, 96 tests, started 00:59) and, queued behind it, the RESUMABLE chain `/tmp/claude-0/proof-chain9.sh` (copy committed as e2e/handover/proof-chain-resumable.sh): headed then h4, ONE FILE PER PART, skipping parts whose JSON exists.
- After a restart: (1) if h3c's log has no "proof-h3c done" in stg.status, resume it from the file of its last `[n/96]` line: `cd build/bill-to/e2e && setsid nohup handover/proof.sh h3d - tests/NN- … &`; (2) `setsid nohup /tmp/claude-0/proof-chain9.sh &` (or the committed copy) — it continues where it stopped.
- Sign-in valid to 18 Dec 14:37 UTC. End: ONE message to the QA lead.

## NOW (18 Dec 00:15 UTC) — hand-over proof passes (task #22)
- h3 (started 22:56, all fixes incl. pace) reached 94/251 with NO failures, then the CONTAINER RESTARTED (~00:10) and killed every detached process. /tmp survived (sign-in, API key, logs).
- RUNNING: `/tmp/claude-0/proof-chain7.sh` → h3b (files 07–23 = the 159 h3 never reached, 07 again in full; started 00:12) → headed → h4.
- A container restart kills detached chains too (setsid is no protection) — after any restart: `pgrep -af "proof-chain|playwright test"`; if empty, read the last `[n/251]` line of the running pass's log and resume from that FILE (`handover/proof.sh <pass>b - tests/NN- …`).
- Earlier this night: fix6 6/6 on slow Staging; h2's six failures were all Staging speed/stalls (L0920, L0921). Sign-in valid to 18 Dec 14:37 UTC. End: ONE message to the QA lead.

## NOW (17 Dec 22:45 UTC) — hand-over proof passes (task #22)
- h2 cut at 22:05 (old 10000-s limit) at ~215/251: 6 failures — all Staging load/speed (L0920, L0921). Fixes: 2e65f751b (GET retry, gotoReady, load-error handler), 4dcaa139c (reloadPage everywhere, file 14 clearSearch), 20eb2e414 (pace.ts: fixed pauses follow Staging's measured speed, ×1–3).
- Staging measured 3–8× slower from 22:17. fix5 (pre-pace) failed 3 of 6 at random steps. h3 started 22:05 was stopped (old code); chain5 stopped.
- fix6 22:56: 6/6 PASSED on a still-slow Staging (pace ×2–3 fired; load-error guard reloaded once and the test went on). RUNNING detached: `/tmp/claude-0/proof-chain6.sh` → h3 (started 22:56) → headed → h4. A slow Staging can make a pass take up to ~3× longer (6–9 h); sign-in ends 18 Dec 14:37 UTC.
- After a restart: `pgrep -af "proof-chain|playwright test"`; re-launch passes not yet "done": `cd build/bill-to/e2e && setsid nohup handover/proof.sh <pass> [headed|-] [files|--grep …] &`. End: ONE message to the QA lead.

## NOW (17 Dec 21:40 UTC) — hand-over proof passes (task #22)
- h2 (full, started 19:18) at 161/251 by 21:19 with 4 failures (10000728, 10000732, 10000793, 10005341) — all Staging pages/requests that answered late or never (L0920). Fixed in 2e65f751b: GET retry in api.call, gotoReady() re-open in openJob/openCustomer, tab-count wait, worker "could not load" handler. proof.sh limit now 5 h.
- h2 itself runs under the OLD 10000-s limit, so it will be cut at ~22:04 (~220 tests). chain4 then starts h3 (full, NEW code, 5 h) and headed (Xvfb). h3 is the proof of the fixes. Watch for log lines "opening it again", "asking again", "load-error guard" = a recovery fired.
- After a restart: `pgrep -af "proof-chain|playwright test"`; re-launch passes not yet "done": `cd build/bill-to/e2e && setsid nohup handover/proof.sh <pass> [headed|-] [files|--grep …] &`.
- Sign-in valid to 18 Dec 14:37 UTC. h3 ≈ 22:05–01:30, headed ≈ 01:30–05:00. End: ONE message to the QA lead.

## NOW (17 Dec 18:45 UTC) — hand-over proof passes (task #22)
- h1b done 18:34: 83 passed, 6 failed, 7 skipped (Public API, no key). Fixed in 187e61542 (L0919): openJob accepts Internal/No Charge jobs + reloads a stuck page once; file 14 polls; proof.sh exports the key from /tmp/svapi/staging-key.
- fix1 18:47: 12/12 passed. fix2 18:59: 8 passed, 5 failed (openJob union locked on a hidden Bill To — fixed ddaf855da, visible-only). h2 started on the broken code was STOPPED 19:03.
- fix3 19:13: 10/11 (10005349 — location leak from file 14; per-test guard in fixtures/test.ts). h2 stopped again 19:2x.
- fix4: 5/5 passed, the location guard fired once after 10000813 and restored home. RUNNING detached: `/tmp/claude-0/proof-chain4.sh` → h2 (full, started after fix4) → h3 → headed. Status lines in /tmp/claude-0/stg.status; PROOF.md rebuilt after each pass (commit it).
- After a restart: `pgrep -af "proof-chain|playwright test"`; re-launch the passes not yet "done" with `cd build/bill-to/e2e && setsid nohup handover/proof.sh <pass> [headed|-] [files|--grep …] &`.
- Sign-in valid to 18 Dec 14:37 UTC (then Rule 138 ask with https://app.staging.shopview.com + L0917 compare). End: ONE message to the QA lead.

## NOW (17 Dec 17:25 UTC) — Mudassir hand-over proof passes running DETACHED (task #22)
- h1 (15:05) was killed by a 2-h tool limit at 163/251: 12 failed, all root-caused and fixed in ead38e962 (table in e2e/HANDOVER-PREP.md, learning L0918).
- h1b = the remaining 96 tests (files 10–23), running since 16:59 (`/tmp/claude-0/proof/h1b.log`).
- Queued behind it, detached: `/tmp/claude-0/proof-chain.sh` → fix1 (the 12 fixed tests alone) → h2 → h3 (full, headless) → headed (Xvfb). Each line lands in /tmp/claude-0/stg.status ("proof-<pass> done …"); handover/PROOF.md is rebuilt after each pass (commit it).
- After a restart: `pgrep -af "proof-chain|playwright test"`; if nothing runs, re-launch the passes not yet "done": `cd build/bill-to/e2e && setsid nohup handover/proof.sh <pass> [headed|-] [files|--grep …] &`.
- Sign-in (QA lead's export 14:38) valid to 18 Dec 14:37 UTC. After that ask with https://app.staging.shopview.com (Rule 138) and cmp it with the saved one (L0917).
- At the end: ONE message to the QA lead (A few words used below · his question quoted · plain_check · waiting_on_you).

## NOW (17 Dec 14:25 UTC)
- Staging testing COMPLETE: run 62 = 387/387 Passed on Staging (live, 14:18). Status page refreshed (staging v46 /_blob/194f6abe…, progress v41 /_blob/311d7670…). Hourly refresh task already deleted (Rule 167 stop condition).
- Q47 (PRD v37) and W7 handled: 10000626/10005369/10005370/10005403/10005377 rewritten + Passed (TMS 105352–105356). Nothing open in WAITING-ON-QA-LEAD.md.
- NEXT: Mudassir hand-over (task #22, `e2e/HANDOVER-PREP.md`): replace fixed pauses file by file (worst: 07, 10, 03, 05, 22, 11, 08), remove machine paths, prove each file 3x headless + 1x headed. Needs a NEW Staging sign-in — the current one ends ~14:34 UTC 17 Dec (ask with https://app.staging.shopview.com, Rule 138). Static work (pauses, paths, tsc) can go ahead without it.

## NOW — 17 Dec 14:00 UTC — every run-62 test has a Staging result: 382 Passed, 5 Failed (all waiting on a decision)
- Failed, no ticket: 296610, 296886, 296887 ("Change" beside/under the name) → Chris question 47 (sheet row 56, W6); his answer = ticket (a) or Rule 153 rewrite (b). 296920 (payment window columns, Payment Links) + 296894 ("No Charge" box) → W7 to the QA lead (recommended: reword those steps under 114(c)).
- Rewritten today under Rule 153: 10000926, 10005390, 10005397 (Q46, PRD v36 S8-R5), 10005405/06/08, 10000792, 10005481 (capitals decision 11 Dec). Before/after JSON in run62/rewrites-2026-12-17-q46 and -caps.
- Status page refreshed 14:00 (staging v45, progress v40). Hourly task trig_018JN5Y9Axdt5NM7L9q1iK7z DELETED 14:02 UTC (its stop condition met: nothing left un-run on Staging, nothing queued; Rule 167). When Chris/the QA lead decide the 5, refresh the page by hand with the same recipe.
- NEXT: the Mudassir hand-over (build/bill-to/e2e/HANDOVER-PREP.md, scope handover-scope.csv) — offline work first (fixed pauses → waits, machine paths → env vars); Staging runs need a new sign-in after ~14:34 UTC.

## NOW — 17 Dec 12:58 UTC (QA lead travelling: "Continue unattended")
- Design tests on Staging, soft mode: queue 35 (`stg/queues/e2e_stg35.sh`, 4 chunks) — chunks 1–2 done and judged; chunk 3 running (12:50), chunk 4 next. After a restart: re-run e2e_stg35.sh, then e2e_stg36.sh, e2e_stg37.sh, e2e_stg38.sh (each waits for the one before; status lines in /tmp/claude-0/stg.status).
- Judge: `/usr/bin/python3 run62/design_judge_prep.py <chunk>` → /tmp/claude-0/judge/<case>.md; post: `run62/design_post.py <spec.json>` (passed) or a Rule 135 txt + `run62/post_one.py <item> failed …` (failed). Case→item map: report/bill-to-staging-status.csv.
- Posted 17 Dec design: 296872–296884 (Passed, 9), 296886 FAILED (105302), 296887 FAILED (105304), 296888 / 296896 / 296897 / 296899 Passed (105305–105308).
- Queue 36: re-run 10005374 / 10005377 / 10005378 / 10005386 after spec fixes (Staging traps, L0913). Queue 37: @dremit — the 4 print-layout design tests 10005390/91/97/99 (items 296907/296908/296914/296916), evidence /tmp/claude-0/ev-remit/design-remit/, judge PDFs with run62/pdfpic.py vs design pictures. Queue 38: @chg — short vs long payer name, "Change" position (decides whether 296886/296887 become a ticket; Rules 140/165; evidence /tmp/claude-0/ev-change/).
- Staging sign-in expires ~14:34 UTC — anything not run by then waits for a new one (ask with the full address https://app.staging.shopview.com, Rule 138).
- Still to tell the QA lead: 587677 handled as the W4 precedent; design results; possible false pass 296610 (desktop picture 16 Dec shows "Change" under the name — re-judge after queue 38).

## NOW — 17 Dec 12:01 UTC
- Design tests (40, all 'Not yet run on Staging'): resumable queue `build/bill-to/stg/queues/e2e_stg34r.sh` (copy in /tmp/claude-0/) — 4 chunks of 10, each writes `stg34-chunkN done` to /tmp/claude-0/stg.status; after a session restart just run it again (finished chunks are skipped). Outputs /tmp/claude-0/out/stg34-c1..4, logs q-stg34-c1..4.log. Staging build v26.50.3-d69db05.
- Correct count 12:00 UTC: 344 Passed on Staging / 43 left (40 design + 587677 + 296631 (W4) + 296729 (W2)). The 11:20 message said 354/33 — wrong, to be corrected to the QA lead.
- Status page refreshed 12:00 (staging v40, progress v35) by the Rule 167 schedule.

## NOW — 17 Dec 11:20 UTC
- Passed + posted today since 10:15: 296803, 587673 (invoice emails), 296730, 296739, 309184, 309185 (Remit To), 296846, 296857 (release-day / imported), 296705, 296642 (old invoice phone, maintenance). Staging: 354 Passed / 33 left.
- 296631 waits on W4 (old paid-then-Complete record; ask Dipesh?). 296729 waits on Chris Q46 (W2).
- Left: 587677 (deposit check can't reach ShopView), 296631, 296729, 30 design tests (judge from pictures) — then the Playwright hand-over to Mudassir (QUEUED NEXT).
- Rule 167: status page refreshed hourly by trig_018JN5Y9Axdt5NM7L9q1iK7z (Mon–Fri 7–22 Karachi); delete it when Staging testing is complete.

## NOW — 17 Dec 10:15 UTC
- Refund tests 614204/614205/614206 Passed and posted (TMS 105264-6). Live: 334 Passed / 53 not run of 387.
- Status page refreshed 10:07 (progress v33, staging v38).
- Next: portal mailbox tests 296803, 587673; then Remit To 296730/296739/309184/309185; then 296631, 296642, 296705, 296846, 296857; 40 design tests from pictures.
- Staging sign-in expires ~14:34 UTC.
- QUEUED NEXT (QA lead 17 Dec ~10:30 UTC): when every Staging test is done → make the Bill To Playwright suite hand-over ready for Mudassir: runs headless AND headed, on cloud and any machine, NOT flaky at all (no machine-specific paths, no /tmp secrets assumptions without a documented env, stable waits, repeat-run proof).

## NOW (17 Dec ~09:05 UTC) — 331/387 passed on Staging; queue 22 running (3 refund tests)
- Running: `/tmp/claude-0/e2e_stg22.sh` (cases 10006526/27/28 = run 62 items 614204-06, BT_NEW1216=1, evidence /tmp/claude-0/ev1217/<case>/, log /tmp/claude-0/q-stg22.log). Then read Gmail (shop recipient tag btstg1217shop, Fleet contacts) and post with r16_post.py + annotated pictures (bold-green rule is for Jira; TMS bullets "→ Verified (Screenshot N)").
- Done today: QuickBooks 10 passed (worker); SV-14207 all checks passed, QA lead moved it to Ready for Production (precedent: a Staging-passed ticket goes Ready for Production — Blocked offers no way back); 587675 Passed; 10006520 step 6 Expected → PRD v35 (114(c) "A").
- Left: portal mailbox items 296803, 587673 (Gmail works); 587677 (deposit check unreachable — developer or 15 Dec agreement); 40 design (judge from pictures); remit 296730 296739 309184 309185 (two need a long BC custom Remit To location: run62/p62_loc.mjs route; two need "no Remit To"); 296729 waits Chris Q46; 296631 296642 296705 296846 296857.
- Staging sign-in expires ~13:14 UTC 17 Dec — new one asked for ~13:00 (https://app.staging.shopview.com, sv_sso_session).

## NOW (17 Dec ~04:45 UTC) — QuickBooks 10 running (worker); question 46 drafted; SV-14207 queued
- QuickBooks: fresh Intuit session /tmp/intuit/qb-stg-1217.json (works). A background worker runs the 10 QuickBooks tests at Staging Heavy Duty and posts passes; candidates → build/bill-to/stg/qb/CANDIDATES.md. It owns the Staging sign-in while it runs — no other Staging browser work until it reports.
- Question 46 for Chris (Remit To "To this address") ADDED to his sheet 17 Dec ~04:50 UTC (row 55; answer cell E55), QA lead's go-ahead. Run 62 item 296729 (case 10000926) waits on his answer — then run it on Staging (Lethbridge) and, if (a), the Expected change for that case is his ruling (Rule 153).
- QUEUED AFTER CURRENT WORK (QA lead 17 Dec): test SV-14207 https://shopview.atlassian.net/browse/SV-14207 (Bug, status TESTING STAGE, Dipesh, PR merged 16 Dec): portal terminal invoice payment for a refused invoice must return a 4xx with the real reason, never 500 "Unable to create terminal payment. Please try again." Repro: Staging portal, Shop Pay + Point of Sale on, simulated reader (registration code `simulated-wpe`); admin opens an unpaid invoice → pay on terminal → stop before Send to Terminal; portal contact (BT-STG Portal A/B, /tmp/claude-0/portal-stg-run.env) pays it in full with Pay Now; admin clicks Send to Terminal → expect 4xx message (e.g. 400 "Invoice not found."), no PaymentIntent. Also: invoices with different payers (Bill To) in one terminal payment → 422; another shop's invoice → 400. Same reader set-up unblocks portal tests 587675, 614204, 614205, 614206. After: Rule 154/155/162 QA comment on the ticket (inline annotated screenshots), QA Complete + label QAcomplete + QA Assignee if passed.

## NOW (16 Dec ~20:15 UTC) — Staging: 320+ passed; what is left and how
- Posted since 19:00: 309188 Passed (12 pictures), 10000650, 10000709, 10005315, 10000755, 10006523, 10000768, 10005177, 10005175, 10000813 (if poster11 posted), portal 10000832/833/838/839/5188/5956/6519. Live count 19:49: 320 passed, 3 retest, 64 not yet run (`build/bill-to/report/refresh_staging_page.sh`).
- LEFT: Design 40 (automated failures with measurement causes, judge from pictures) · QuickBooks 10 (296806-09, 811, 812, 814-817) WAITING for a new QuickBooks sign-in (asked 19:5x; https://sandbox.qbo.intuit.com, company STAGING Canada; save as /tmp/intuit/qb-stg-<tag>.json) · Remit 5: 296729 (10000926) = QUESTION to the QA lead (Staging = production today: "To this address" prints no Remit Payment To; build/bill-to/stg/remit-2026-12-16/), 10000935/10005339 need "no Remit To" (impossible on screen, as qb1), 10005478/9 need a new location with a custom long BC Remit To (run62/p62_loc.mjs route) · portal 296803/587673 (mailbox), 587675 + 614204-06 (card reader on the Staging portal), 587677 (needs a developer) · 296631 (developer), 296642 (maintenance service), 296705 (pre-release invoice), 296846 (release-day Address 2), 296857 (import file).
- e2e fixes today: boot.ts stores location only on a fresh store (Change Location survives reloads); Charge Account needs its payment method; tier picker filtered; Profile button = location picker; attachments box by data-test-id; portal pictures; card fee. Queues e2e_stg3..13 in /tmp/claude-0.
- Status page not refreshed since 17:16 (worker stopped 18:00): refresh with refresh_staging_page.sh + asset upload (make_staging_csv.py header).

## NOW (16 Dec ~17:20 UTC) — Staging queues 3–5 chained; 309188 steps 7–12 redo; portal seeding next
- **17:14 UTC the Staging sign-in EXPIRED (all spares 401). Queue 3 items after verify-a2b, queue 4 and queue 5 did NOT run. On a new cookie: write it to /tmp/qa-cookies/staging-sso.txt (sv_sso_session=…, chmod 600), then start `/tmp/claude-0/e2e_stg6.sh` + `/tmp/claude-0/stg_poster6.sh` (Bash run_in_background). 309188 steps 1–6 pictures annotated in /tmp/claude-0/stg-relday-pics/i309188v5/post/.**
- Queue 3 `/tmp/claude-0/e2e_stg3.sh` (reruns: 309188 resume [done, 1 passed], verify-a2b, 05 NoSFD, 02 c10000650, 07 c10006523, 09, 08 Heavy Duty, 14 c10000813 → STG3-DONE); poster `/tmp/claude-0/stg_poster3.sh` posts e2e passes until STG3-DONE.
- Queue 4 `/tmp/claude-0/e2e_stg4.sh` waits STG3-DONE → relday test @i309188v5r (steps 7–12 again on S2-43587: delete New's $105 payment, Reverse, New → Taxes Exempt, Create Invoice watching 25 s for the payment window, 100.00, Make Payment) → STG4-DONE. Facts/pictures /tmp/claude-0/stg-relday-pics/i309188v5r/; steps 1–6 pictures from i309188v5/ (16:53 + 17:00 runs). Then post item 309188 by hand with stg/r16_post.py (annotate first, /usr/bin/python3 annotate_v2.py); note the first run paid $105 (New not exempt, L0892).
- Queue 5 `/tmp/claude-0/e2e_stg5.sh` waits STG4-DONE → tests/zz-portal-seed-staging.spec.ts (env /tmp/claude-0/portal-stg.env) → /tmp/claude-0/portal-stg-seed.json. Then: read the two invitation e-mails (Gmail, thread may group), write /tmp/claude-0/portal-invites.json + portal-pass, `cd build/bill-to/run62 && node p89_accept.mjs` (portal = staging.portal.shopview.com), set BT_PORTAL_URL/EMAIL/PASS/CUSTOMER_ID (+ PORTAL2_*) and rerun section 15 + relday 296801; post the 9 Retest portal items (296798 296800 296801 296802 536339 587674 614204 614205 614206).
- Address 2 candidate CLOSED by fresh check 17:1x: verify-a2b reopen 1 s/3 s after Save without reload → Address 2 gone (field shows only "+"), also after reload. No defect.
- Status page worker (agent a7ceade42475cf9f6) refreshes until 18:00 UTC: 312 of 387 tests with a Staging result at 16:56 (302 passed, 10 retest).

## NOW (16 Dec ~10:30 UTC) — Bill To on STAGING: queues + auto-posting into run 62; status page shows Staging only
- QA lead 16 Dec ~10:00: Staging results go into run 62 (Option A); run the release-day ("Staging - …") tests too; the status page shows Staging only.
- 11:15 UTC: queue 1 was killed at the 2-hour background limit during section 11 (sections 01–10 done). Continued as `/tmp/claude-0/e2e_stg1b.sh` (11 12 13 14 20 22 23 → STG1b-DONE) and `/tmp/claude-0/e2e_stg1c.sh` (waits for STG1b-DONE; 17 18 16 15 19 24 → STG1-DONE). Every background job (queue 2, poster, committer) dies after 2 h — restart it from its status line when its notice comes.
- Queue 1 `/tmp/claude-0/e2e_stg1.sh` (sections 02→24, status /tmp/claude-0/stg.status, logs /tmp/claude-0/q-stg-<sec>.log/.sum, output /tmp/claude-0/out/stg-<sec>). Screenshots ON for Staging + a picture at every numbered step (stepShot, commit 3d…); sections 02–05 ran before that → rerun.
- Release-day tests: background worker (prepares now, signs in only after STG1-DONE, writes RELDAY-START/RELDAY-DONE into stg.status, posts results, texts in build/bill-to/run62/results/stg-1216/relday/).
- Queue 2 `/tmp/claude-0/e2e_stg2.sh` waits for RELDAY-DONE → reruns 01–05 (output /tmp/claude-0/out/stg2-<sec>); extra reruns can go in /tmp/claude-0/e2e_stg2_extra.sh (sourced at its end). Rerun list /tmp/claude-0/stg-reruns.txt.
- Auto-poster `/tmp/claude-0/stg_poster2.sh` → `build/bill-to/run62/post_staging.py <outdir> <log>` for every finished section: PASSES only (one bullet per Expected line, picture per step, annotated with /usr/bin/python3 annotate_v2.py), ledger results/stg-1216/posted.json. FAILURES are judged by hand (Rules 135/140/143) — read each .sum.
- Status page https://claude.ai/artifact/SeNDKkFD7BvPfXKHEraShA: dataset "staging" from `build/bill-to/report/make_staging_csv.py` → upload CSV as asset → update datasets/staging source.url + updated → delete the old asset.
- Staging script fixes so far: roles org from /api/workplaces (/api/auth/me 404); names stored with leading spaces sort first (paddedNames); identical names (billToOptionCounts); work order completes itself when its last line completes (completeLines tolerant).

## NOW (15 Dec ~11:10 UTC) — portal fixes retested; e2e queue5 running (detached)
- **15 Dec ~11:25 UTC (QA lead: "put all the evidences … ask dipesh in the ticket … move the ticket to blocked", "Also tag dipesh and chris ward"):** SV-14105 split at the QA lead's request: comment 83734 = "→ QA Status: Passed (checks 1 and 2)" with 3 pictures; comment 83735 = "→ QA Status: Blocked (checks 3, 4 and 5)" opening "Checks 1 and 2 have passed QA and are recorded in the comment below", 2 pictures, @Dipesh (Interac, portal cut-off), @Chris (question 45) and status → **Blocked**. 587675 → Blocked at step 6 (TMS 99528, corrected copy 99529 with matching picture numbers). 587676/587677 unchanged (Blocked on SV-14105). Retest all three when answered. The Slack draft to Dipesh never appeared in his Drafts — the text was given to the QA lead to paste.
- **QA lead 15 Dec ~11:00 UTC on the three portal questions:** (1) ask Chris and WAIT → question 45 added to "Bill To – questions for Chris Ward" (sheet row 53, answer cell E53; 587675 step 6 customer refund email); (2) A → Slack draft Dr0CSV3PTPD2 in Dipesh's thread (C0CMD090CSH / 1797315273.577459) for the QA lead to send: Interac test card path + 10-minute portal cut-off; (3) A → SV-14105 stays Ready for QA; 587675, 587676, 587677 re-tested after Chris (E53) and Dipesh answer. On every check-in: read E53 and that Slack thread.
- Portal (Dipesh, portal-1 = xn74b9, branch SV-12318 6b96c21): 296798 296801 296802 587674 296803 587673 296804 PASSED (TMS 99521–99527); SV-14101 + SV-14102 → QA Complete (comments 83730/83731, QAcomplete, QA Assignee). SV-14105 HELD: questions to the QA lead on 587675 step 6 (reader deposits never email the customer a refund — no contact on reader deposits) and 587676/587677 (Interac card not on the simulator; 587677 needs a developer). 587675 scenario reproduced (sp16t.mjs, capture held): charged, refunded, no deposit; shop refund emails arrive once Payment Notifications are ON (switched on 15 Dec).
- "Collect In Portal" greyed out = no active location in the browser → e2e boot.ts writes localStorage location (L0859).
- e2e: 6 new portal specs (fix25), fixes for 09/10/18/19/22/23 failures (fix26), 07 re-run with evidence (fix27). Queue file /tmp/claude-0/e2e_queue6.sh, restarted 11:56 UTC via the Bash tool run_in_background (L0865: setsid nohup dies when the container restarts on idle) (queue5 died silently at s17, 10:47; append with >> only), status /tmp/claude-0/q4.status, summaries /tmp/claude-0/q-<step>.sum, evidence /tmp/claude-0/out/<step>/. Ends with QUEUE6-DONE3 (fix28 = the four 01/02 role tests, never run). Handover sheet: build/bill-to/e2e/handover/.
- Resume: read each new .sum → fix → append re-runs → when QUEUE5-DONE2: final report (five tables + outstanding), README status, commit.
- Still to do from the portal work: Rule 136 update of the passed portal cases' "Partly checked…/HOLD - portal only on staging" lines (needs the QA lead's go-ahead on wording for Expected-field provenance lines? — 136 is standing 114(c) for linked cases), and 296805 (Skipped) untouched.

## NOW (15 Dec ~08:45 UTC) — Bill To Playwright suite: ALL automatable cases written (335 of 392); verification running unattended
- Written today: sections 15–18, 22–24 (Design 81 of 85), credits, portal sign-in (env-gated), layout cases. Manual-only list + reasons: e2e/README.md.
- In flight: /tmp/claude-0/e2e_queue5.sh (DETACHED with setsid nohup — queue4 was stopped by the background time limit at s07b, 15 Dec ~09:10; one step at a time — role tests switch the shared sign-in): fix6, s20, s06b, s07b, s19, s06c, s06d, s22, s23, s18,
  fix7, fix8, s08b, s09b, s10b, s17, s16, s15, s11b, fix9–fix14, s12b, QUEUE4-END (wakes monitor b1jnooxqf), then d1 (Design), fix15–fix22, s14b, fix19 (portal, env from /tmp).
  Results: /tmp/claude-0/q-<step>.sum; failure pictures /tmp/claude-0/out/<step>/. QA site build moved to v26.50.1-896bd82 at ~08:37 UTC.
- Resume: read each .sum, fix the spec or shared fixture, append a re-run with `>>` (never sed -i the running queue). A spec failing twice for its own reasons → manual (Rule 115).
- Then: final report to the QA lead (Rule 98 tables), then Dipesh's Slack message (queued by him for after everything else).

## NOW (11 Dec 17:51 UTC) — unassigned Bill To defects assigned to Dipesh (QA lead)
- SV-14072, SV-14077, SV-14080, SV-14081 (all Code Review, were unassigned) → Dipesh Changawala (accountId 712020:ae9c04d8-74e7-48c4-91fc-370caedf9615), read back. Left as they are: SV-14073 and SV-14079 (OBSOLETE, unassigned); the other five Bill To tickets already had an owner (Nikola Milosevic ×5, Damjan Veljkovic for SV-14103).

## NOW (11 Dec 17:46 UTC) — automatic checks PAUSED until Monday evening (QA lead)
- QA lead: "You can start these automatic checks from Monday evening now." The hourly check (trig_017nnHfVEke33hHc5mcaYGGG) is set to fire Mon 14 Dec 2026 19:00 Asia/Karachi (14:00 UTC); after that, re-arm hourly as before (run_once_at only).
- Sign-in cookies in /tmp will likely have expired by then: the first Monday check asks for new ones with the full addresses (Rule 138).

## NOW (11 Dec 17:05 UTC) — status page made; Vladimir's 296727 corrected (named go-ahead) and PASSED
- Status page: https://claude.ai/artifact/SeNDKkFD7BvPfXKHEraShA (Skipped excluded). Refresh: `cd build/bill-to/report && python3 make_status_csv.py`, upload the CSV as an asset, update datasets/tests `source.url` + `updated.at`.
- Run 62 now: 344 Passed · 18 Failed (waiting on 6 Ready-to-Fix tickets) · 15 Untested (Staging) · 7 Skipped · 0 Blocked.
- Not done (not named by the QA lead): ticket prefix on Vladimir's 296801 title.

## NOW (11 Dec 16:26 UTC) — Credit Terms Rule 153 sweep DONE (run 66)
- 10 tests rewritten and read back (333862, 333886, 333887, 333897, 333921, 333965, 333930, 334075, 334087, 333969); 333916 is deleted in TMS (retired 7 Dec), left alone; 8 already fine (333880, 333885, 333899, 333900, 333917, 333935, 333968, 334106). Specs: `build/bill-to/rule153/run66-edits/`; L0829.
- Next: report the list to the QA lead (Rule 151 glossary, plain_check); then the hourly check (Staging Bill To arrival, fixed tickets, Chris's sheet, Dipesh thread); re-arm trig_017nnHfVEke33hHc5mcaYGGG with run_once_at only.

## NOW (11 Dec ~15:50 UTC) — new QA + Staging sign-ins from the QA lead (~15:25 UTC; values in /tmp/qa-cookies only)
- 296631 Passed 94117 (old-data add-a-line; S12289-20321 made; steps/preconditions reworded). 296686 Passed 94118 against PRD v31 (own steps/Expected predate v31). Run 62: 343 Passed · 18 Failed · 15 Untested (Staging) · 7 Skipped · 1 Blocked (296727 Vladimir's).
- Q22 (Expected updates 296631/296686/296672/296760) written in OUTSTANDING-QUESTIONS-2026-12-11.md for the QA lead's morning.
- Staging before-release records re-read (BEFORE-VALUES-STAGING.md §7): unchanged. Hourly check continues (trig_017nnHfVEke33hHc5mcaYGGG 16:21 UTC): Staging Bill To → the 15 tests; fixed tickets → retests.
- Result times in 94117/94118 are off (estimates); real ~15:30–15:40 UTC (L0826).

## NOW (11 Dec ~15:25 UTC) — QA lead asleep; continue unattended. Chris answered Q44 → PRD v31 (14:48 UTC)
- v31 S6-R1: "If the Bill To was the old customer or the old customer's saved default, it follows to the new customer's saved default, else the new customer." S6-N1 now ends: "After Reverse, Change Customer follows S6-R1 as on any open document." (copy /tmp/claude-0/prd-billto-v31.md, never committed).
- 296686 (C10005322): its Expected (steps 8, 10: "not BT-S6-14 Default Payer") now disagrees with v31 → Rule 131: run reverse-first (`cd build/bill-to/run62 && ONLY=296686 node s21.mjs`, then q1_finish.py), judge against v31 + Chris Q44; if the build bills "BT-S6-14 Default Payer" → Passed with both quotes (Expected untouched), then ASK the QA lead per test to update 296686's title/Expected to v31.
- 296672 / 296760 (Passed) quote the removed v30 S6-N1 sentence; outcome unchanged (new customers have no saved default) — report to the QA lead, Expected untouched.
- Waiting on NEW QA + Staging sign-ins (expired ~14:40 UTC) for: 296631 (read S12289-20317 first), 296686.

## STANDING (QA lead 11 Dec ~15:10 UTC) — read before any ticket, and the LAST job
- Any Story Defect / Bug I create → also in the Slack thread; a Bug starts by tagging Chris "found while testing Bill To"; not Bill To-related → no Bill To story; repro steps from Staging or production only (L0825).
- LAST, after Bill To is fully done: sweep every test passed on the QA lead's decision (Bill To run 62 + Credit Terms run 66) so a new manual tester passes it from preconditions/steps/expected alone; update cases where needed (114(d)).

## NOW (11 Dec ~15:05 UTC) — QA and Staging sign-ins ENDED (~14:40 UTC, 401); asked the QA lead for new ones
- Credit Terms run 66: the 8 production tests done (7 Passed 94108–94114, 333942 Blocked 94115 + Q21 to the QA lead). STAGING-READY.md.
- Bill To 296631: Dipesh set S12289-20317 to Complete (invoice + payment kept). p119 probe: Complete, Bill To BT-S3-10 Payer, "New Line" + "Create Invoice" buttons. p120 (add a line) was cut by the sign-in ending — **first thing after new cookies: read S12289-20317 (did a line get added? any new work order for BT-S3-10 Shop?)**, then run the add-a-line flow with pictures, reword steps (preconditions/steps only; Expected untouched — ask the QA lead if Expected must change).
- QuickBooks STAGING Canada baseline taken (stg/BEFORE-VALUES-STAGING.md §5–§6). QuickBooks session /tmp/intuit/qb-billto-1211.json (given 11 Dec ~14:05 UTC).
- Then: hourly checks (trig_017nnHfVEke33hHc5mcaYGGG 15:20 UTC); Chris Q44 → 296686; Staging Bill To → 15 "Staging -" tests.

## NOW (11 Dec ~13:30 UTC) — the QA lead's answers (Q11–Q18) all applied
- Run 62 live: 341 Passed · 18 Failed (all with tickets) · 15 Untested (all "Staging -", wait for Bill To on Staging) · 7 Skipped · 3 Blocked.
- Q17: dev request SENT to Dipesh (Chris FYI) in the dev thread: https://shopview.slack.com/archives/C0CMD090CSH/p1796994998992239?thread_ts=1796895039.171419 — set S12289-20317 to Complete keeping invoice+payment. When done: reword 296631 to "add a line" (Chris Q42) and run it.
- Q16: 7 Expected rewrites applied (296752/757/767/770/763/764/873). Q18: 296711/296703 reworded (both already Passed). Q15: 296796 edited, Passed 94092. Q13: 296716 edited to tech plan D20, re-run on fresh WO S12289-20320, Passed 94093.
- Q11: 296805/370913/396664/396665 retired (Skipped 94094–94097); Vladimir's 296727 Blocked note 94098 (case untouched).
- Q12: question 44 on Chris's sheet (row 51; S6-R1 vs S6-N1). 296686 stays Blocked until he answers.
- Blocked left: 296631 (waits on dev) · 296686 (waits on Chris Q44) · 296727 (Vladimir's).
- 11 Dec ~13:55 UTC (QA lead: "continue with the remaining testing" while waiting): nothing in run 62 can run now — 15 "Staging -" tests wait for Bill To on Staging (still v26.50.1-8b2eb72, no Bill To); 18 Failed wait on fixes (SV-14092/14093/14101/14102/14105 Ready to Fix, SV-14103 Open; qb1 still 8cd0422); 3 Blocked wait on Chris Q44 / Dipesh / Vladimir. Pre-release QuickBooks snapshot for 296813 (stg/BEFORE-VALUES-STAGING.md §3) needs a fresh QuickBooks sign-in (10 Dec export expired, L0822) — asked. Asked whether to start the 8 Credit Terms production tests now (postponed "until Bill To is done").
- Next check-in trig_017nnHfVEke33hHc5mcaYGGG (hourly): dev reply / Chris Q44 answer / Staging Bill To (search code for "change-bill-to").

## NOW (10 Dec ~19:58 UTC) — tonight's queue finished; waiting on the QA lead's answers and on Staging
- Run 62 live: 339 Passed · 18 Failed (all with tickets) · 15 Untested (all "Staging -", wait for Bill To on Staging; marker still 12d4bd9) · 8 Blocked · 3 Skipped · 1 Retest (296796).
- Passed tonight on 8cd0422: 296672 91460 · 296675 91461 · 296678 91462 · 296679 91464 · 296717 91465 · 296757 91466 · 296789 91467 · 296726 91468 · 296711 91469 (PRD v30) · 296703 91470 (PRD v30) · 296760 91471 · 396670 91472. 296631 Blocked 91473 (old data, dev request drafted).
- Blocked left: 296631 (Q17 dev draft) · 296686 (Q12) · 296716 (Q13) · 296727 Vladimir's · 296805/370913/396664/396665 (Q11).
- Ready to apply on his yes: q16/*.spec.json (7 tests), q18/*.spec.json (2 tests), 296716 (Q13), 296796 (Q15).
- Slack: two drafts in #fs-bill-to-ship-to (Story Defects thread: SV-14101/14102/14105/14103; dev thread: old-data request) — he sends them (L0774, L0817).
- 12:02 check (11 Dec): Staging moved to v26.50.1-8b2eb72 but STILL has no Bill To (its code has no "change-bill-to"; the QA site's code has it). Everything else unchanged. 13:04 check: no change; next trig_017nnHfVEke33hHc5mcaYGGG 14:06 UTC. - 00:44–11:00 checks: no change. Open questions restated plainly: build/bill-to/OUTSTANDING-QUESTIONS-2026-12-11.md (Q11–Q13, Q15–Q18). - 23:42 check: sign-in STILL valid (estimate was wrong, L0818); nothing else changed. - 22:38 check: Story Defects draft SENT by the QA lead (4 tickets in the thread); dev draft (old data) still unsent; S12289-20317 still Paid; builds unchanged; sign-in OK, reminder sent (ends ~23:40, estimate). (Slack replies, sign-in until ~23:40, build markers; Staging Bill To → start the 15 staging tests).

## NOW (10 Dec ~19:50 UTC) — working through the QA lead's ten rulings
- Done: Q4 296814 reworded + Passed (91456) · Q10 296598 reworded + Passed (91455) · Q7 296712 and Q9 296728 retired (Skipped, 91453/91454) · Q5/Q6 questions 42/43 on Chris's sheet · Q2 296754/296759 step reworded to Chris Q37 + Passed (91458/91459) · Q3 296757 title + step 4 reworded to Chris Q39; step 3 Blocked (91457): the $40 credit CM12289-4401 sits on the PAYER's account while PRD v29 S10-R8 says "never the payer" → put to the QA lead (Rule 149). · Q8 296716: tech plan D20 says no refusal; a stale page invoices the current Bill To → build right, test wrong → ask his word to correct Expected.
- 18 retests posted (16 Passed; 296887 Failed SV-14092; 296796 Failed heading shift, no ticket); tickets SV-14072/77/80/81 commented; prefixes synced.
- NEXT: Q1 — rewrite the 15 invoiced Change Customer tests to Chris Q36 (reverse first) and run them; then list every older test passed on the QA lead's decision (Rule 114(d)) and ask how he wants them approved (one at a time per the 12 Oct rule, or as a batch per his 10 Dec words).
- Rewrite tool: run62/rewrites-2026-12-10/edit_case.py (before/after copies kept).

## QA lead, 10 Dec ~18:30 UTC — "Go with your recommendations for all ten" (OPEN-QUESTIONS-2026-12-10.md)
- Q1 (A) rewrite the 15 invoiced Change Customer tests to Chris Q36 (reverse first, change, invoice again) and run · Q2 (A) 296754/296759 step to the server check, Passed with proof · Q3 (A) 296757 Expected to Chris Q39, run · Q4 (A) 296814 Passed with the sideways-scroll note · Q5 (A) question to Chris for 296631 · Q6 (A) question to Chris for 296703/296711 · Q7 (A) retire 296712 · Q8 (A) judge 296716 against tech plan D20 (uploaded: D20 = no refusal, a stale page invoices the current Bill To → build right, test wrong) · Q9 (A) retire 296728 · Q10 (A) 296598 Expected line to PRD S3-R3, Passed. This is his 114(c) instruction for exactly these named cases.
- Same message (Rule 114(d) restated): every test passed on HIS decision must be rewritten so a future manual tester passes it from the steps alone, without needing his decision; every edit keeps the case runnable by a manual tester.
- Tech plan copy (rev 4, 2026-11-24/27) uploaded by him: /root/.claude/uploads/126e0959-…/a197040c-Bill-To-Technical-Implementation-Plan_2.md (not committed — internal document; quote only).

## NOW (10 Dec ~18:10 UTC) — build changed; retesting fixed tickets
- qb1/sv12289 build is now **v26.48.3-8cd0422** (fixes SV-14072/14077/14080/14081; tickets in Code Review). Today's results say eb29626 (cannot edit) — tell the QA lead. L0812.
- RUNNING: `/tmp/claude-0/retest.sh` → log /tmp/claude-0/retest.log (296610, 296609, 296612/613, 296878/885/886/887, 296696/697/698, 296904/947, 296652, 296790, 296796, 296929/932). Old evidence in ev/<item>-failed-eb29626. Then post results with build 8cd0422 (Passed ⇒ prefix off).
- Blocked today (Change Customer on invoiced, Chris Q36 / PRD v29 S6-N1): 396664 (91431), 396665 (91432), 370913 (91433), 296805 (91434). Staging still has no Bill To (12d4bd9) → staging-after-release tests wait.

## NOW (10 Dec ~17:55 UTC) — portal deposit tests done
- 296799 Passed (91429; a corrected Screenshot 6 added beside the first — TMS cannot delete attachments). 296804 Failed at step 7 → **SV-14105** (91430; https://shopview.atlassian.net/browse/SV-14105, Open; gate-portal-deposit-billto passed; reproduced twice). Both "Staging - " moves undone. Portal-bound shop steps must run on sv12289 (L0811, s20.mjs).
- Open for the QA lead: 296814 (pass with a sideways-scroll note vs leave Failed); Chris Q36/Q37/Q39 rewording (114(c)).
- Next: sweep run 62 for anything still Untested/Retest/Blocked that the build can now run (portal, AccountingHub now live) → then Credit Terms production tests.

## NOW (10 Dec ~17:25 UTC) — batch invoice tests passed; portal deposit tests next
- Posted Passed: 296724 (91426), 296730 (91427), 396674 (91428) — `run62/s19.mjs`. Customer page print icon = account statement; batch invoice = AccountingHub › Sales › Invoices "Print N selected" (L0810). Step wording fixed on cases 10000764 / 10000935 / 10005946 (Expected unchanged), "Staging - " and the Staging line removed (tms_unstage.py, regex widened). New records: seedD90.json (BT-D-90 Customer / Payer, S12289-20315).
- The four AccountingHub cases' "On hold" lines were already gone (read live).
- Next: portal deposit tests 296799 / 296804 on sv12289 (portal card checkout, p91_portal_pay.mjs) → defects only through genuine_gate.py, Chris tagged. Then: open question 296814 (pass with note vs leave Failed), Chris Q36/Q37/Q39 rewording awaiting the QA lead (114(c)), Credit Terms production tests.
- QA sign-in expires ~23:40 UTC unless refreshed.

## NOW (10 Dec 16:50 UTC) — tickets filed, AccountingHub passing
- QA lead 10 Dec ~16:10: developers say the portal branch is fully built → file portal defects, tag Chris; non-Bill-To faults → regular Bugs, Chris tagged, Staging/production evidence only (Rule 140 amendment points 3–4).
- Filed: SV-14101 (portal: billed-to invoice shown to the work's customer with Pay Now, hidden from the payer; 296798/296801/296802 Failed 91416–91418), SV-14102 (portal "New Invoice Ready" to the wrong contact; 296803 Failed 91419), SV-14103 (regular Bug, Staging: first QuickBooks send of a new customer's invoice fails "System Failure"; 296815 Failed 91420). NOT filed: QB Unexported width (scrolls sideways, app standard).
- AccountingHub after the first sync (16:41): 296818 Passed 91421, 296820 Passed 91422. s18d still running 296822b + 296819b (log /tmp/claude-0/s18d.log); 296821 lists S-20309-V1 Void under BT-S18-2 Payer and S-20309 under BT-S18-2 New Payer (customer pages in s18d) → curate (python3 curate.py <item> <keep> [fixes]) and post. AR aging shows BT-S18-5 Payer $80 = credit arrived (296819).
- Next: batch print 296724/296730/396674 in AccountingHub Invoices ("Print N selected"; invoices from 9 Dec, unpaid → imported); portal deposit tests 296799/296804 now runnable (developers say ready) — need the portal card checkout (p91_portal_pay.mjs probe).
- 296818/296820/296821/296822 preconditions still carry this morning's "On hold … nothing reached it yet" line → precondition fix (not Expected) when convenient; 296819/296724/296730/396674 carry "Staging - " → tms_unstage.py once run on qb1.

## NOW (10 Dec 15:55 UTC) — AccountingHub + portal + QA lead rulings
- QA lead 10 Dec ~15:30: (1) YES — check production for 296814/296815, then ask one ticket at a time; (2) AccountingHub + Customer Portal defects: do NOT wait for Dipesh/Nikola, file them with complete evidence, but only real ones → every defect must pass `genuine_gate.py --check <folder>` (Rule 140 amendment 2026-12-10, review build/obsolete-review-2026-12-10/).
- Production check (prod/pr11, pr12): production's QB Unexported report also clips its last column at 1440 px with short names (296814 = not caused by Bill To); production QuickBooks is not connected, Staging (no Bill To) had the same first-send "System Failure" 9 Dec (296815 = not caused by Bill To). Recommendation to him: no Bill To ticket for either.
- Portal: the customer portal repo has NO Bill To code on any recent branch (gates/portal-no-billto-code.md) → 296803 (email went to the Fleet contact), 296799, 296804 Blocked (91413–91415); no portal defect (C11).
- AccountingHub: live; first sync done 15:40 but new invoices still queue (S-20307/S-20308 missing at 15:51). s18b running (ShopView side of 296820/296822/296821); watcher → when S-20307+S-20308 appear runs `ONLY=296818b,296820b,296822b,296821b,296819b node s18.mjs` (log /tmp/claude-0/s18d.log, /tmp/claude-0/accwait.log). Then curate pictures (old AH pictures from the slow period are void) and post. 296819: credit issued in ShopView 15:4x (Issue Credit, untick "Parts are being returned").
- Batch tests 296724/296730/396674: print lives in AccountingHub's Invoices list ("Print N selected"); their invoices (9 Dec, unpaid) should arrive with the sync — run after AH re-checks; steps' route needs wording to AccountingHub (Expected untouched).

## NOW (10 Dec 15:20 UTC) — QuickBooks results
- Posted: 296809 Passed (91410) · 296815 Failed at step 10, no ticket (91411; first Export = QuickBooks "System Failure", second Export sends invoice + payment; leftover "Customer Update" row noted). Pictures for 296815 renumbered in ev/296815r (s16 '296815e' took the after-second-Export report picture; old picture 24 was at the wrong location).
- In flight: qbfix8 done → run 8 = 296812 (`/tmp/claude-0/s16run8.log`), then p94 go-live + `INVOICE=1 seedacct.mjs` (`/tmp/claude-0/p94.log`), then AccountingHub tests 296818–296822 (+ batch 296724 296730 396674) on qb1 /accounting.
- Ask the QA lead with 296814: the first-send "System Failure" (296815 step 10) has no ticket — propose production check, then a Bug.

## QA lead, 10 Dec ~15:20 UTC — AccountingHub site
- AccountingHub tests run on https://qb1.qa.shopview.com/accounting (switched on there by Dipesh). If anything looks wrong, compare with the same AccountingHub page before judging; if qb1's /accounting shows the expected results, test there. Queue: p94_golive.mjs (Sync catalogs → Go live) then `INVOICE=1 node seedacct.mjs` start automatically after the QuickBooks runs (log /tmp/claude-0/p94.log).

## Chris answered Q35–Q41 (sheet, read 10 Dec 14:10 UTC)
- Q36 (a) no Change Customer on an invoiced work order (S6-N1/S5-R1a being reworded) → 296717 296726 296727 296789 296760 396670 + portal 296805 370913 need their steps/expected rewritten — asked the QA lead (114(c)).
- Q37 (a) M3 is a server check only; test by sending the payment straight to the server → 296754 296759 (needs the QA sign-in + permission to reword the step).
- Q38 (a) fix SV-14080 as filed. Q39 (a) Sales By Customer stays as today → 296757's expected drop is wrong; asked to correct the case.
- Q40 (b) points 1,2,3,4,6,7,8 → ONE defect (12 design tests: 296875 296880 296881 296883 296887 296922 296923 296925 296926 296940 296943 + 296873's colour?); point 5 accepted → **296873 Passed 91395**.
- Q41 (a) hover shows the full name, then the message → 370914 becomes a defect. Both defects asked one at a time (Rule 113); stories read "Open" live but the 9 Dec standing order says "create defects as needed (stories Open)".
- Hourly check-in of the Slack thread + sign-in set (trigger trig_01WdnrUHxb1a7Y4cowShztmb, 15:13 UTC).

## NOW (10 Dec 14:08 UTC, from `date -u`) — QA sign-in EXPIRED at 14:00 UTC (401 sso_required): asked the QA lead for new qb1 cookies
- Posted today: 296811 P 91386 · 296808 P 91387 · 296814 F 91388 (report layout, no ticket, question) · 296817 P 91389 · 296816 P 91390 · portal 296800 P 91391 · 296798/296801/296802 Blocked 91392–91394 (portal build lacks S16, L0805).
- Waiting on the sign-in, then in order: `ONLY=296815c node s16.mjs` (2nd Export of S12289-20301, steps 11–12) → write 296815 (step 10 first Export = System Failure, L0805) · `ONLY=296806b,296807,296809` (296806 stopped after step 7 — add a '296806b' entry for steps 8–11 or re-run whole: its WO invoice S12289-20263 is ALREADY made; part sale P12289-476 not yet) · 296812: seed16 ONLY=296812 (twin link-wo failed on the expired sign-in) then qbfix IDS=<owner id> · AccountingHub (enabled 13:03 UTC by Dipesh: onboarding + Go Live AFTER all QuickBooks tests) → unstage 296724 296730 296818–296822 396674 · portal shop-side tests 296799 296803 296804 296805 370913 (records in seedP.json).
- Set-up wording fixed (L0804 twin recipe) in 296808 296814 296815 296816 296817 (fix_twin_recipe.py); 296812 is Vladimir's — left.

## NOW (10 Dec 13:24 UTC, from `date -u`) — QA lead: QuickBooks first (his nine), then Customer Portal on sv12289
- 296811 **Passed 91386** (QuickBooks invoice on its own linked customer, $174.04 both sides).
- RUNNING: `cd build/bill-to/run62 && ONLY=296808,296814,296817,296815,296816,296806,296807,296809 node s16.mjs` (log /tmp/claude-0/s16run.log; facts ev/<item>/facts16.json; QuickBooks pictures QB-*.png git-ignored). Resume: re-run with ONLY= the items whose facts16.json has no last step.
- Twin fix done (L0804): a ShopView rename renames the QuickBooks customer too, so twins were rebuilt by renaming inside QuickBooks (qbfix.mjs). The case preconditions' "How to reach it" for 296808/296814/296815/296816/296817/296812 must be reworded (preconditions only) after the run.
- Records: seed16.json (S17-1…S17-11; 10-1 S12289-20275 held, 10-2 S12289-20284 sent, 11 S12289-20285 held + paid; QuickBooks "BT-S17-2 Payer" id 70 made in QuickBooks).
- Next: post the eight; 296812/296813; then Customer Portal on sv12289 (296798–296805, 370913; cookies /tmp/qa-cookies/sv12289-sso.txt).

## NOW (10 Dec 11:46 UTC, from `date -u`) — QA lead: "keep unblocking yourself … then retest what you could not"
- Done this round: Rule 133 in TMS (`tms_prefix_sweep.py`; runs 62/66 clean) · every committed note/script searchable (`check_recall_coverage.py`) · Public API switched ON for qb1 (p81) → 296830–296833, 296835–296837 Passed (91353–91359) · email tests 296742/296743 Passed via plus-addresses + Gmail (91377/91378) · SV-14079 proved our artefact (296739 Passed, 296729 Blocked).
- Waiting on the QA lead: QuickBooks session (9 tests) · SV-14079 withdraw · 296716 / 296631 / 296728 / 296907 / 296914 / 296729 rewording or retiring (code findings in L0802) · lettering · long-name hover · accounting service on qb1 (redeploy is the developers' call).
- Waiting on Chris: Q36 (Change Customer on invoiced, 10 tests), Q37 (296754/296759), Q39 (296757), Q40 (design colours).
- Staging/release items unchanged.
- Credit Terms release reached production 10 Dec (v26.50.0); its 8 production tests are POSTPONED until Bill To is done (QA lead) — see credit-terms/run66/STAGING-READY.md.

## NOW (10 Dec 10:52 UTC, from `date -u`)
- Design section DONE and posted (incl. 370914 Failed no ticket 91315, 296920 Passed 91316, 296907/296914 Blocked + 296908/296916 Passed 91317–91320).
- QA lead's priority list (10 Dec): QuickBooks 296806, 296807, 296808, 296809, 296811, 296814, 296815, 296816, 296817 (company "QA 1 CA"), then 296810. **296810 Passed 91321** at South Dallas (no QuickBooks link). The nine QuickBooks tests WAIT on a fresh QuickBooks session export (asked 10 Dec) — the 9 Dec export has expired.
- **SV-14079 proved false** (L0796, Fort Worth side by side): asked the QA lead to withdraw it (not transitioned). 296739 → Passed 91324, 296729 → Blocked 91325 (same retire/reword question as 296907/296914). Fort Worth remit restored to Custom.

## Live run state (read from the run, 10 Dec ~08:00 UTC)
194 Passed · 19 Blocked · 11 Failed · 1 Retest · 1 Skipped · **158 not yet run**.

## In flight now
- Section 15 DONE 10 Dec: all 11 Passed (results 91192–91202). Records seed15.json; script `s15.mjs`; categories made by `p55_mkcat.mjs`. Case edits: 296868 preconditions (internal shop needs a contact), 396632 step 6 (close with X). 296866/296867 work orders are now converted back (re-priced) — re-running them needs fresh work orders (delete keys BT-S15-2 / BT-S15-3 in seed15.json, rerun seed15.mjs).
- 10 Dec ~09:15 UTC: 296724, 296730, 296818–296822 moved to Staging (Rule 144, AccountingHub service 502 on qb1 — proof `run62/gates/accounting-service-down-qb1.json`), Retest results 91203–91209. 296731 is a Staging release test (left untested).
- 309184/309185 Passed (91210/91211) — locations BT-S8-22/23 Coast made (p62), records seed08d.json, script s08d.mjs.
- 296742/296743 (email arrives): yopmail now CAPTCHA, outside mail service refused — question put to the QA lead (A his plus-addresses via Gmail / B a test mailbox / C Blocked); window steps can run meanwhile. 296748, 396664, 396665, 370913 are Staging tests (left untested).
- 10 Dec ~10:45 UTC: API 296830–296833, 296835–296837 → Staging (Rule 144, Public API not enabled on qb1 — `run62/gates/public-api-not-enabled-qb1.json`), Retest 91212–91218.
- 10 Dec ~11:40 UTC: 296823–296827 Passed (91219–91223; IBS works without a connection, L0792). 296828/296829 are Staging-after-release tests.
- What must not change: records ready (seedreg.json via seedreg.mjs/seedreg2/seedreg3; imported invoice ZZBT-REG6-0001 $210 via p70_import.mjs; sales rep staff "BT-REG-12 Rep"). $100 lines are LABOUR lines (said in results). 296864 = Staging. 10 Dec ~12:30 UTC: 296852 296853 296854 296855 296859 Passed (91224–91228), 296857 Blocked step 1 (91229; imported invoices not on the customer Invoices tab, same on production — wording question to the QA lead). 10 Dec ~13:15 UTC: 296856 296858 296860 296862 296863 Passed (91230–91234). What-must-not-change done except 296864 (Staging). NEXT: Release day (296845–296851, 309188, 396671), then Design (85).

- 10 Dec (before 10:17 UTC): Design group A 296872–296887 DONE (script `run62/sdA.mjs`, records seedD.json, marks `run62/fixmarksA.py`, design pictures cached in /tmp/claude-0/designref from TMS attachments). Passed 296872 296874 296876 296877 296879 296882 296884; Failed on SV-14072 (card line not under IBS) 296878 296885 296886 296887; Failed with NO ticket (design-picture-only styling: grey help lines, blue Pays for number, bullet + grey Close, list opening above) 296873 296875 296880 296881 296883 (+296887) → sheet question 40 (row 45).
- Design posted so far (10 Dec): group B 296888–296896 Passed; group C 296897–296902, 296936, 296938 Passed; group D 296903/296945/296946 Passed, 296904/296947 Failed on SV-14077; documents Passed: 296905 296909 296910 296913 296917 370917 396673 (modern), 296906 296911 296912 296915 370916 396672 (legacy). Results 91252–91286.
- RUNNING: `/tmp/claude-0/queue.sh` (one browser job at a time, done-marker files): p75 re-probe (done) → sdF (Invoices tab / send window / reverse 296918–296925, 296948; seedF.json) → sdG (delete payer windows 296926–296928, 296940; 296939; upward list 296944/309190; 296943; 370915) → sdE ONLY=296907,296914,296908,296916 (South Dallas reprints: the records were RE-SEEDED with a South Dallas session; old FW ones kept as "old D-xx" in seedE.json) → sdH (asset tab 296929–296935, 296942, 296949, 309189; seedH.json). Then `/tmp/claude-0/queue2.sh`: p60 Accounting re-check (for 396674 → Staging, Rule 144) and p75b_control.mjs (positive control for 370914).
- 370914 (locked long Bill To): hovering the name shows ONLY "Invoiced. Reverse the invoice…", never the full name (p75 probe) — PRD S3-R10 (full name on hover) vs S5-R1 (M4 is the tooltip) → question for the QA lead (Rule 149), result Failed at step 3 without ticket once the control passes.
- 396674 batch invoice → Staging (Rule 144, AccountingHub) after the p60 re-check.
## Held for an answer (do not redo)
- 296757 waits on sheet question 39; 296754 and 296759 wait on Q37; Change Customer on invoiced work orders (296717/296726/296727/296789/296760/396670) wait on Q36. Sheet: https://docs.google.com/spreadsheets/d/1o55Q5O5kFNV1JWcBX2pFZy741A1enT8BomHWzJH_Vi8 (questions ONLY there, never Slack).
- Design styling (296873 296875 296880 296881 296883 296887 colour part) — Q40.
- SV-14080 — Q38. 296778 retired (Skipped).

## Queue (not yet run, in order)
2. Email 296742/296743 — waits on the QA lead's inbox answer.
4. Release day 296845–296851, 309188, 396671 (Staging after release) · Design remaining: 296897–296949 groups (lock, Credit Hold, documents, Invoices tab, send window, reverse, delete, asset tab, misc), 309189, 309190, 370914–370917, 396672–396674.
5. Staging: Customer portal 296798–296805, 296758, 296731, 296748, 296828, 296829, 396664, 396665, 370913, the API Retests 296830–296837, and the AccountingHub Retests 296724/296730/296818–296822.
6. QuickBooks 296806–296817 LAST.

## How to resume in one go
1. `cd build/bill-to/run62` · secrets in /tmp (qa cookies `/tmp/qa-cookies/qb1-*.{json,txt}`, TMS `/tmp/tms/token`); if a container restart wiped them, re-login per `build/APP-ACTIONS-PLAYBOOK.md` §A.
2. Detached runners: `/tmp/claude-0/runner.sh A|B` read `/tmp/claude-0/q.txt` ("tag|command"); never queue a line twice.
3. Post results: `/usr/bin/python3 ../../credit-terms/run66/tms_plain_result.py <item> <passed|blocked|failed|retest> results/<item>.txt v26.48.3-eb29626 pics…` (use `/usr/bin/python3` — `python3` on PATH is 3.11 with a broken Pillow).

## 2026-12-14 — step in flight
- DONE: SV-14072/77/80/81 re-verified on qb1 (16 tests pass) and Rule 154 comments 83599–83602 posted with inline annotated pictures; gate OK on all four. All four tickets read live as "Ready for QA".
- HOURLY CHECK OFF (QA lead 14 Dec: "DO not start an hourly check until I ask"): trig_017nnHfVEke33hHc5mcaYGGG and trig_01TgPreoSUimgKvMQR1rHYoo disabled. Do not re-arm until he asks. Waiting: 15 Staging tests (Bill To not on Staging yet); 18 failed tests on SV-14092/93/101/102/103/105.
- Re-run command: bash build/bill-to/run62/qa154/reverify-2026-12-14.sh (needs /tmp/qa-cookies/qb1-sso.txt).

## 2026-12-14 (later) — step in flight: retest SV-14092 + SV-14093 (both Ready for QA, Dipesh comments 83604/83605)
- Running: bash /tmp/claude-0/rv1409293.sh (sdA 296875,296880,296881,296883,296887 · sdF 296922,296923,296925 · sdG 296926,296940,296943 · sdC 370914). Old evidence kept as ev/<item>-failed-2026-12-10.
- Then: judge each against its test's Expected + earlier result text (results/<item>-SV-*.txt), annotate.py, post results with tms_plain_result.py (pictures), tms_prefix_sweep.py --run 62, Rule 154 comment per ticket, Rule 155 (QA Assignee, QA Complete, label QAcomplete) only if every check passes; refresh status page.

## 2026-12-14 09:10 UTC — SV-14092/14093 retest done
- SV-14093 → QA Complete (comment 83609, QA Assignee, label). 9 results posted Passed (96809–96817), 3 Blocked (96818–96820: 296922/23/25, Reverse blocked by Accounting Hub). Status page refreshed (355 passed · 6 failed · 3 blocked · 15 waiting for Staging).
- SV-14092 stays Ready for QA, no comment yet: question to the QA lead on how to treat its point 4 (Warning window unreachable while Accounting Hub is live).

## 2026-12-14 09:15 UTC — SV-14092 and SV-14093 both QA Complete
- All 12 linked tests Passed on v26.50.1-3fedf87 (296922/23/25 via NOACCT=1, Rule 157). Comments 83609 (SV-14093) and 83610 (SV-14092). Status page refreshed.
- Remaining Bill To work: 6 failed tests wait on SV-14101/02/03/05 (Ready to Fix); 15 Staging tests wait for Bill To on Staging. Hourly check OFF until the QA lead asks.

## Watch item (14 Dec 2026) — Tiered Pricing question
- Dipesh asked Chris in the Bill To Slack thread (https://shopview.slack.com/archives/C0CMD090CSH/p1797031428718689): price on the work customer's tier (as built) or the Bill To's tier? No answer yet; no test covers it. When answered: new test on qb1 (L0845).

## 14 Dec 2026 15:10 UTC — PRD v33 tests (L0848)
- Six new tests in TMS folder Bill To and run 62 (items 587672–587677), added losslessly (386 → 392, 486 results kept). 587672 (pricing tier) Passed. 587673–587677 (portal) Untested — wait for the portal Bill To release (SV-14101/14102 In Progress, SV-14105 Ready to Fix).
- Status page refreshed (tests v8, tickets v5).
- Next: nothing queued for Bill To on qb1; portal tests run when the portal build has S16. Hourly checks stay OFF until the QA lead asks.
- 16:05 UTC (L0849): the five portal tests were run on today's portal: 587673 Failed (SV-14102), 587674 Failed (SV-14101), 587675 Failed (SV-14105), 587676 + 587677 Blocked (SV-14105). Re-test all five when those tickets move to Ready for QA.


## 15 Dec 2026 ~14:00 UTC
- SV-14105 check 5 PASSED with Nemanja's core outage (L0868); comments 83734/83735 updated; TMS 587677 Passed (99530). Ticket stays Blocked only on check 3 (Chris, Q45 in his sheet). Check 4 (Interac) not tested by agreement with Dipesh; test 587676 still Blocked pending the QA lead's choice (Skipped vs Blocked).
- Playwright queue: /tmp/claude-0/e2e_queue7.sh (started ~13:58 UTC under the Bash tool run_in_background, 2 h limit), remaining fixes then fix30–33, design (d1) last; ends with QUEUE7-DONE in /tmp/claude-0/q4.status.
- 15 Dec 2026: QA lead named case 10006521 (test 587676) for a 114(c) Expected change: S16-E1 quote moved to PRD v34 wording (before/after in run62/rule153-1215/).
- 15 Dec 2026 ~15:36 UTC: SV-14205 closed OBSOLETE on the QA lead's instruction; comment 83768 (QA Passed, 7 annotated pictures) now tags Dipesh (mention added to the same comment — no result changed).
- 15 Dec 2026: QA lead chose to leave SV-14103 unlinked from SV-12319 (option B).

## 15 Dec 2026 ~16:07 UTC — all 19 Bill To stories moved to QA Complete (QA lead's order)
- Order: "Assign all the stories of Bill to to bilal muzamil as QA / Put the label QAcomplete / And the story status should be Testing QA -> QA Complete".
- SV-12304…SV-12321 (18): QA Assignee (customfield_10385) set to the QA lead, label QAcomplete added (no labels existed before), Ready for QA → TESTING QA → QA Complete. SV-12303 was already done.
- Read back by JQL `parent = SV-12289 AND issuetype = Story`: 19/19 QA Complete, label QAcomplete, QA Assignee = QA lead. Developer assignee left unchanged.
- No comments were added to the stories (not asked for). Queue8 still running (fix29 onward).

## 15 Dec 2026 18:30 UTC — e2e runner chain + design batch result
- Runner chain: queue8 (killed 17:26) → queue9 (d1 + fix38–43, killed 18:25 during fix38) → queue10 (started 18:25: fix38–fix43, then the AccountingHub diagnostic) → continue3 (task bjjic75e8) builds queue11 from whatever is left after ~19:28.
- d1 (24-design, 81 tests, v26.50.2-ab9ad31): 44 passed, 37 failed. Design scripts are excluded from the hand-off count (QA lead). Not reworked yet.
- FINDING TO CHECK (not a ticket — Rule 140/143 gates open): the reverse Warning window's buttons now read "Open Payments" / "Close" in title case (innerText, screenshot ev/design-1215/10005405-warning-buttons-title-case.png). PRD Story 11 R6: "The window shows its buttons in capitals, as it does today." Earlier builds showed capitals. Next: check whether every app button changed (global style) and what production shows, before any Failed result or question.

- 18:50 UTC — button-case finding checked in the public app code (no sign-in): the reverse Warning window (InvoiceWarningDialog) gives "Open Payments" and "Close" the class text-uppercase on BOTH sv12289 (v26.50.2) and production (app.shopview.com); BOTH sites' global CSS has `.q-btn .block{text-transform:capitalize!important}`, which wins — so both show "Open Payments" / "Close". ⇒ same as production: NOT a Bill To regression, no ticket (Rules 121/140/146). Not yet seen on the production SCREEN (Rule 143) — code evidence only; the design scripts 10005405/06/08 expect capitals from the PRD wording ("in capitals, as it does today"), which today's product does not do anywhere.

## 16 Dec 2026 ~04:40 UTC — fixing the 17 hand-over scripts (QA lead: "1. a")
- QA lead answers 16 Dec: 1(a) fix the 17 failing scripts now; 2(a) he had already asked Dipesh in the Bill To thread about Accounting Hub (no reply yet at 03:55 UTC; service still 502 at 03:56).
- Fixed and passing alone: 07 badges (5 of 7 — the left card is OUTSIDE the <main> tag), 23 10000826 (fixtures setCustomer forced internal:false — the internal customer was never internal).
- FINDING (not Bill To, same on production): "Add Deposit" is offered only while a work order is estimate / approved / in_progress / ready_for_review — never Complete. Identical condition in InvoiceActionBar on sv12289 (v26.50.2) and production (public code, 16 Dec). Case 10000737 Expected says the Finance toolbar "still shows Customer PO, "Add Deposit" and "Create Invoice"" on a Complete work order (last checked v26.48.3, 9 Dec). Expected untouched (Rule 114); put to the QA lead. Evidence: ev/deposit-1216/ (approved vs complete).
- Re-run queue12 (g1: 07/11/14/20/22 fixes, g2: whole 23, g3: 10000778 with a self-stocked part).

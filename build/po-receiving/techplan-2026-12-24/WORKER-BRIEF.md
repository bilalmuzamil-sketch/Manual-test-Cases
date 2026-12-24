# Worker brief: PO and Receiving, tech plan + Ammar's comment answers against the live tests (24 Dec 2026)

You only READ and DRAFT. No writes to TMS, TestRail, Jira, Confluence, Slack, Google or any artifact; no git add, commit or push; never read or
print anything under /tmp except your own scratch files. Write only inside `build/po-receiving/techplan-2026-12-24/out/`.
Working folder for all paths below: /home/user/Manual-test-Cases/build/po-receiving

## What happened
The suite (1,216 live tests) was written from PRD v146 (20 Dec). Since then came (a) 20 answers by the product owner, Ammar Mughamis, as
comments on the PRD (22-23 Dec), and (b) the engineering tech plan. No story text changed. The PRD page itself does not carry the answers.
Authority: Ammar's answers are the newest PO word and win over the PRD text they change. The tech plan informs: where the PRD is silent and
the plan states a clear on-screen behaviour, a test may follow the plan; where the plan differs from a clear PRD sentence, the test follows
the PRD and the difference becomes a PO question. The build is never a source.

## Read first
1. `techplan-2026-12-24/FINDINGS.json`: F.. = Ammar's answers, P.. = plan points, with my one-line rules. My rules are summaries: for every
   test you change, check the exact words in `sources/CONFLUENCE-943128585-comments-read-2026-12-24.md` (read it in full, it is short).
2. The plan, `sources/TECH-PLAN-PO-and-Receiving-2026-12-24.md` (3,154 lines): §1 "Clarifications" lines 116-197, §3 decisions 1141-1170,
   the phases listed for your group (behaviour, tests and "Verify" parts), §7 2321-2370 and §8 feedback table 2371-2500 for your stories.
3. PRD v146, `sources/CONFLUENCE-943128585-v146-read-2026-12-21.md`: grep each requirement id you need and read the whole sentence.
4. `PO-QUESTIONS-ALL-2026-12-21.md`: the open questions for your stories (numbers 1-118) and which tests they hold.
5. Rule 117 fourteenth to seventeenth amendments in `build/rules/RULES-61-96.md` (grep), and `build/LESSONS-REGISTER.md`.

## Your tests
`techplan-2026-12-24/cases-<GROUP>.txt` holds every live test of your group (key, TMS number, title, refs, preconditions, steps, results).
Read ALL of it, in chunks, line ranges stated at the end. The same tests as structured drafts are in `drafts/ALL-DRAFTS-2026-12-21.json`
(proven identical to the live text); use them as the base for rewrites (load by key with a script).

## Output 1: `out/VERDICTS-<GROUP>.json`
One entry per test of your group: {"key","id","verdict","findings":[..],"why"}.
- CONFIRMED: nothing in the answers or the plan makes any part untrue or unrunnable (why may be empty).
- CHANGE: a result, step or precondition is no longer true, or a held test can now be released, or a small addition is the natural place for
  an answer. Quote the test's words that must change and the source words.
- RETIRE: the behaviour is gone (rare; say which test still covers what remains).
Do not change a test for style. A test that is merely silent on the new point stays CONFIRMED; the new point becomes a NEW test.

## Output 2: `out/DRAFTS-<GROUP>.json`
A list with the schema of ALL-DRAFTS (key, action "update"/"create", tms_id, folder_path, title, preconditions, steps,
expected [{step, results}], automation, refs, pictures, held, hold_reason, basis, no_manual) plus "source" (the exact sentence and where:
"PRD comment Q3" / "tech plan line N" / "PRD S2-R29") and "change_note" (one plain sentence: what changes and why).
- CHANGE: the full test rewritten top to bottom; every part re-checked, not only the line that prompted it. Same key; tms_id = the live number.
- NEW: key PR-TP-<GROUP>-01 onwards; action "create"; tms_id null; folder_path = an existing folder path copied from a sibling draft.
  First search the whole group (and `live-compact.json` for other groups) so no test duplicates one that exists; name what you searched in
  "change_note". Aim for one behaviour per test. Look at every F and P finding for your stories, every "Couldn't..."/failure message, every
  "race"/two-people line in your phases and every worked example with numbers: each is either already covered (name the test), a NEW test,
  or not reachable from the screens (say so in the notes).
- Format, same as the live tests: title in plain words, at most 80 characters, no semicolon; "Sign in as a user whose role has '...'" with
  only the exact permissions the steps need; every record named after the test key ("PR-TP-A-03 Vendor"); preconditions only what the steps
  need; one action per step; every step has its result; results are what the tester SEES, with the arithmetic shown; the app's own labels;
  no test numbers, no requirement ids, no "ask your QA lead", no "mark this test Blocked", no vague look words, no API or code words in
  steps (except the Open API tests that already exist in that shape).
- A test must be possible by hand in the app. Two people = two browser sessions with two users. If it cannot be done by hand, do not
  draft it; list it in the notes with why.
- "Not available" line for a released or new test: "AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026". A test still
  waiting keeps "AUTOMATION: HOLD - waiting on the PO (question N)"; a new question uses N as "NEW-<GROUP>-1" and so on.
- refs: "SV-<story> (S.. S..)" as the live tests do.

## Output 3: `out/NOTES-<GROUP>.md`
a. Open questions 1-118 of your stories: which are now settled by Ammar's answers (quote his words), which the plan states a behaviour for
   (quote, with line number; the question stays for Ammar to confirm but the test can be released), which stay open. A question is settled
   only when the words really answer what it asks.
b. Differences between the plan and the PRD, or the plan and Ammar's answers, that need the PO: plain words, both sentences quoted with
   their place, a worked example, options with our recommendation first and why, tests affected. Neutral wording, no blame.
c. Differences sheet rows: for every F and P finding of your stories and every b item: topic, example, what the PRD said, what the
   plan/answer said, how settled, what a suite following only the PRD would have done, what only the plan would have done, tests changed,
   risk (High/Medium/Low).
d. Not reachable by hand, with why. e. Reading coverage: file, line ranges, 100% yes/no.
f. Risk lines: for the plan lines given for your group (below), one line each: line number, and the test key(s) covering it, or "no
   on-screen behaviour" with a few words.

Quality comes first: a test is CONFIRMED only after you have read it. Do not guess; an unclear point goes to section b.
Check your JSON loads and every CHANGE draft differs from the old one before you finish.
Final message under 250 words: counts, settled questions, new questions, anything surprising.

## Groups
| Group | Tests | Plan phases (lines) | Risk lines |
|---|---|---|---|
| A | cases-A.txt: stories 1-5 (Tasks, New PO, drafts, ordering, undo/cancel) | phases 1 (1317-1405), 3 (1465-1573), 4 (1574-1642) | 239 330 381 1147 1149 1225 1467 1544 1546 1565 1576 1619 1635 2374 2376 2412 2416 2417 2427 2433 2355 |
| B | cases-B.txt: stories 6, 7, 8, 12, 14, 16, and cases-E.txt: the design tests (PR-D) | phases 1 (1317-1405), 2 (1406-1464), 5 (1643-1754) | 992 1127 1183 1232 1268 1444 1456 1717 1725 1731 2344 |
| C | cases-C.txt: stories 9, 10, 11, 13 | phases 6 (1755-1835), 7 (1836-1904), 8 (1905-1974), 9 (1975-2052) | 160 854 1062 1234 1266 1827 1828 1897 1967 2024 2025 2044 2045 2336 2338 2357 2390 2396 2401 2404 2405 2440 2456 |
| D | cases-D.txt: stories 15, 17, 18, 19 and the "unchanged behaviour" tests (PR-INV) | phases 10 (2053-2148), 11 (2149-2208), 12 (2209-2320), §8 2504-2522 | 132 925 1020 1023 1058 1059 1062 1154 2070 2142 2147 2160 2164 2190 2192 2202 2203 2207 2310 2325 2363 2366 2468 2491 2495 2497 2498 2513 2537 2538 |

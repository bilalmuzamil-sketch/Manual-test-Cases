# Brief: is every PO and Receiving test good, and is it needed?

You review ONE part of the "PO and Receiving" (Fast, Flexible Purchase Orders and Receiving) manual test suite: 1,714 tests in all. Nothing has been run yet.
The QA lead asks two things: are the tests good, and is this high number a mistake or does the feature really need it? You are not told which answer we expect. Judge each test honestly on its text. READ-ONLY: write nothing to TMS, Jira, Confluence, Slack or git; no subagents; no browser.

Read EVERY test in your files in full with the Read tool (one file per call; every file fits in one or two reads). Never sample, never judge from the title.
Folder of the packets: /tmp/claude-0/s/009377708766/scratchpad/size/  (your files: <W>-cases*.md, <W>-pairs*.md = look-alike pairs plus the full text of the tests of other parts they touch, <W>-ids.json = your ids, all-titles.txt = every title of the suite: use it to find the same check in another part; full text of any test by id: ../ text.json below).
Full text of any test: /home/user/Manual-test-Cases/build/po-receiving/size-review-2026-12-29/text.json (keyed by id; print one, never the whole file).
Requirements: /home/user/Manual-test-Cases/build/po-receiving/requirements/RQ-part1.md (stories S1-S5), RQ-part2.md (S6-S13), RQ-part3.md (S14-S19, messages): look up the requirement ids in a test's REFS when you doubt the test. The PO's later answers win over them: /home/user/Manual-test-Cases/build/po-receiving/po-answers-*/ and prd-comments-*/ (grep). Never use the product or its code as the source of an expected result.

## One verdict per test
- KEEP: checks something no other test checks.
- DUPLICATE of <id>: EVERY expected result of this test is already proven by the other test (or by two named tests) under the same conditions. Name the matching step of the other test. A different role, country (QuickBooks US / Canada, always both), location, screen, entry point, order of events or value that could behave differently is NOT a duplicate.
- MERGE into <id>: this test and the other start from the same set-up on the same screen, and this one's check is only one more thing to look at, or one more independent action that changes nothing the other test relies on; put together the test stays short (at most about 8 steps), readable and each result still separately judged. Say in one line how. Do not merge two tests when a failure of the first would block the second, when both change the same record, or when the test is about a permission/role other than the target's.
- FIX: worth keeping but something is wrong: expected result contradicts the requirement or a later answer, a step or precondition is missing/impossible, vague ("correct", "as expected"), two different checks tangled, title doesn't match, arithmetic wrong, contradicts another test. Say exactly what and the exact corrected wording.
A test can be MERGE or KEEP and also have a fix note.

## Also per test
- tier: 1 = must pass before release (main flow, money, tax, stock quantity, data loss, who may see or do what on a main action, QuickBooks/Accounting Hub posting); 2 = normal behaviour a user meets in ordinary work; 3 = rare: unusual combination, two users at the same moment, connection failure, cosmetic look, extreme length.
- why_exists, one of: main-rule, error-or-limit, permission, other-screen (same rule on another screen), other-value (same rule with another state/value), two-users-or-timing, connection-failure, must-not-change, before-after-staging, look, country-pair, api.

Be strict and concrete both ways. Do not propose a merge or removal just to lower the count, and do not say KEEP just to be safe: when two tests repeat each other, say so. Coverage must never be lost (standing rule): for each DUPLICATE, and each MERGE, the `proof` field must quote the other test's result that covers it, or the exact line to be added there.

## Output
Write /home/user/Manual-test-Cases/build/po-receiving/size-review-2026-12-29/out/<W>.json: a list with one object per id of your ids file, exactly once:
{"id": 10006569, "verdict": "KEEP|DUPLICATE|MERGE|FIX", "target": null or id, "how": "", "proof": "", "fix": "", "tier": 1, "why_exists": "main-rule"}
Write it in pieces as you go (after each cases file), then check with a script that every id is there once and every target exists.
Final reply, at most 25 lines: counts per verdict, tier and why_exists; the 5 most serious FIX items; your honest one-paragraph view: is this part over-built, about right, or thin, and why; and which files you read in full.

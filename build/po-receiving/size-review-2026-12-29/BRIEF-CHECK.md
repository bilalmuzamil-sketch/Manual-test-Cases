# Brief: second, independent check (PO and Receiving size review)
READ-ONLY except your one output file. No TMS, Jira, Slack, git, browser, subagents. Read every one of your files in full with the Read tool.
Sources: requirements /home/user/Manual-test-Cases/build/po-receiving/requirements/RQ-part1.md (S1-S5), RQ-part2.md (S6-S13), RQ-part3.md (S14-S19, messages); the PRD itself ../sources/CONFLUENCE-943128585-v146-read-2026-12-21.md; the PO's later answers win: ../po-answers-*/, ../prd-comments-2026-12-28/, ../prd-comments-2026-12-28b/COMMENT-1105920184-2026-12-28.md (the newest, wins over all). Any test's full text: text.json here (print one id, never the whole file). Never take an expected result from the app or its code.

## C parts (C1 to C4): is the proposed removal safe?
Files /tmp/claude-0/s/009377708766/scratchpad/size/C<k>-*.md, ids C<k>-ids.json. Each pair: a test to drop and the test that would stay. TRY TO DISPROVE the first reviewer. Go through the dropped test's expected results one by one, with their conditions (role, screen, state, value, location, country, order of events), and look for each in the kept test. Verdict per dropped id:
- REPEAT: every result, under conditions that can't behave differently, is already in the kept test as it stands.
- LOOK: safe once named lines are added to EXISTING steps of the kept test: only something more to look at, or a precondition record; no new click. Give the exact lines and the step number.
- ACTION: safe only if new action steps are added to the kept test. Under our standing rule such checks stay separate tests, so this means "leave it as it is".
- LOST: something is not covered or could behave differently. Name it.
When in doubt: LOST.
Output out/C<k>.json: [{"id":..., "target":..., "verdict":"REPEAT|LOOK|ACTION|LOST", "add":"step N: exact line(s)", "reason":"one line"}]

## F parts (F1 to F3): is the correction right?
Files F<k>-*.md, ids F<k>-ids.json in the same folder. Each has a first reviewer's fix note and the test. Check each against the source text (find and quote it). Verdict per id:
- VALID: the test really has the fault and the proposed wording is right; give severity: "wrong" (a correct app would fail it, or a broken app would pass it), "stuck" (a tester can't do or judge it), "wording" (small).
- VALID-OTHER-TEXT: the fault is real but the right wording differs: give it.
- INVALID: the test is fine as it is; say why with the source.
- PO: the sources don't settle it: give the question.
If the note says the test has a new text in the eighth list, look the id up in ../eighth-list-2026-12-28/EIGHTH-LIST.json ("tms_id") and set "in_eighth": true when that text already fixes it.
Output out/F<k>.json: [{"id":..., "verdict":..., "severity":..., "text":"final correction, exact", "source":"id + short quote", "in_eighth": false}]

Write as you go; check with a script that every id is there once. Final reply at most 15 lines: counts, the most serious ones, what you read in full.

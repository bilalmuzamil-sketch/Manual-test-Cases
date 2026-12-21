# Worker brief: PO and Receiving fix pass and merge (21 Dec 2026)

Read `drafts/WORKER-BRIEF-CASES.md` first (case format, rules, token charter — all bind you). HERE = build/po-receiving. All nine drafting
workers are finished; their files are `drafts/DRAFTS-W1..W9-2026-12-21.json`, `CODE-COVERAGE-W*.md`, `PO-QUESTIONS-W*.md`,
`SETUP-NOTES-W*.md`, `PATH-MAP-W*.md`, plus `drafts/CODE-COVERAGE-S8-MESSAGES.md`, `DESIGN-DIVERGENCE-REGISTER.json` and
`design-2026-12-21/PICTURE-MAP.json`. **You only edit files in HERE.** No TMS/Jira/Slack/Google/artifact writes, no git commands, nothing in /tmp.
You may edit any DRAFTS-W*.json in place (keep keys stable; new keys only for new cases). `drafts/merge_drafts.py` rebuilds
`drafts/ALL-DRAFTS-2026-12-21.json` and `authoring/proposals.json` from them — rerun it after every edit round.

## Tasks, in order
1. **Readiness check hard problems.** Run `python3 build/testing-tools/tester_readiness_check.py build/po-receiving --sample 0` (from the repo
   root, after the merge). Fix every PROBLEM in the drafts:
   - Rule 141 (39 cases): read `build/testing-tools/rule141_gate.py` and Rule 141 in `build/rules/RULES-61-96.md`. Where a result only says
     "as today" / "must not change" about something the tester can see on the build, prefer stating the concrete expected result instead of
     a comparison (the tester never sees "today" on a build that has the feature). Where it is a real before/after comparison, add the
     preconditions/steps the rule needs (same location, same user, app time-zone setting and browser time zone, same as-of date, both sides
     opened in one sitting, both screenshotted; on staging for both sides, Rule 149). Where a result judges a date, name the time zone and add
     a control record (e.g. a control PO created at midday). Rule 134: a changed case is re-checked top to bottom.
   - "not manual" wording (PR-S15-42, PR-S15-43): keep them as no_manual cases but word the AUTOMATION line without the banned phrases, e.g.
     `AUTOMATION: HOLD - the page cannot be made to fail to load by a tester; developer or automated check` is still banned ("cannot be
     loaded"?) — check the check's HARD patterns and pick plain words that pass and are honest.
2. **"Does not appear" results (315).** The check lists every result that says something does not appear/happen. Read EVERY one in full in
   its case (script the listing; read in batches). Each needs a visible control in the same case (e.g. the row is listed but without the
   badge; another record that does show it; the count reads N). Add a control where missing. Report how many you changed.
3. **One question list for Ammar Mughamis.** Merge all PO-QUESTIONS-W1..W9.md into `PO-QUESTIONS-ALL-2026-12-21.md`: drop withdrawn ones
   (keep them in a "Withdrawn" appendix), merge duplicates across workers (e.g. price after receipt raised by both W4-Q1 and W8-Q1; check all
   pairs on the same PRD id), number 1..N, each with: feature squad "PO and Receiving", the PRD ids, what is unclear (plain, neutral, never
   "wrong"/"stale"/blame), why it matters, options a/b/c, our recommendation with its reason, the held case keys. Never name, ask about or
   label Tiered Pricing cases. Write `QUESTION-NUMBER-MAP.json` (old id → new number). Then update EVERY held draft's automation line to
   `AUTOMATION: HOLD - waiting on the PO (question N)` and its hold_reason, and the hold references in DESIGN-DIVERGENCE-REGISTER.json. Check:
   every held draft points at an open question, every open question that holds cases lists exactly those keys.
   Also add to the register: design board 19.10 shows "Picked" where review decision OQ-41 says "Received" (W8 found it), with a question
   or a note that the PRD already settles it — check PRD v146 first.
4. **Merged support files:** `SETUP-FILE-PO-AND-RECEIVING.md` (one section per record type; merge all SETUP-NOTES; fill gaps, e.g. how to add
   a location (Settings) — find it in `build/APP-ACTIONS-PLAYBOOK.md` or V1-BASELINE; if not found say "to confirm on the first build"),
   `PATH-MAP.md` (merge all PATH-MAP-W*; one section per changed flow), and `CODE-COVERAGE-2026-12-21.md`: every one of the 510 requirement ids
   (lists in `requirements/RQ-part1..3.md` "Requirement id list" sections) → draft keys or "not testable by hand: reason"; every §8 row →
   draft key; every INVARIANTS row → key or story. Script it; any id with no draft and no reason is a gap you fill with a new draft.
5. **Gates:** `python3 build/testing-tools/timing_coverage_check.py build/po-receiving --prd build/po-receiving/sources/CONFLUENCE-943128585-v146-read-2026-12-21.md --proposals`
   must pass (exit 0); write `TECH-PLAN-RISK-MAP.json` as `{}` with a note in PATH-MAP.md that the tech plan is not yet provided. The
   readiness check must show 0 hard problems. Then print 10 random cases' tester text (`--sample 10 --seed 21`) into
   `drafts/READINESS-SAMPLE-2026-12-21.txt` and read each; fix anything a manual tester could not run.

Final message under 300 words: problems fixed, controls added, questions before/after merge (open, withdrawn, merged), held cases, coverage
gaps filled, gate results (exit codes).

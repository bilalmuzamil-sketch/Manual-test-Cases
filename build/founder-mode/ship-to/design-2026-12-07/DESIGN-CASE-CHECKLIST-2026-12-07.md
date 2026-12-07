# Design-case checklist — Ship To (7 Dec 2026), skill 21 §6d, Rule 133

Case keys are in `../DRAFTS-DESIGN-2026-12-07.json` (78 drafts: 76 runnable, 2 held design-version cases). Lessons applied: every row of
`build/LESSONS-REGISTER.md` (L-01 … L-23), noted below.

| # | Checklist line | Status | Evidence |
|---|---|---|---|
| 1 | Every screen and state the design draws has a "Design: …" case with the picture attached | ✅ | Visual inventory §A: 56 drawn screen/state rows, all COVERED; all 120 figures and all 64 boards are attached to at least one case (checked by script). States drawn: rest, open list, hover tooltip, click toast, errors, read-only (invoiced, view-only), limited roles (3 test roles), Counter Sale, phone 390 px, dark mode, documents modern/legacy × invoice/estimate/part sale/batch/credit/part sale credit/Print Work Order, report, release day. Not drawn (loading, server errors, history mode, long text, + / x tooltips): register ST-B-N01..N14. L-01, L-05 |
| 2 | Every menu, dialog, tooltip, toast, prompt and empty state listed by hand, compared row by row with the PRD | ✅ | Visual inventory §B: 15 elements with title, rows and buttons in order; differences ST-B-D01, ST-B-D02; agreements ST-B-S01..S06. L-02 |
| 3 | Every label compared letter for letter | ✅ | Visual inventory §C; `spec_to_design_check.py`: 0 letter-case-only rows. L-04 |
| 4 | Every design behaviour that differs from the PRD has a held design-version case and a SENT question | ⚠️ partly | Held cases ST-D-76 (Q-B1) and ST-D-77 (Q-B2) written with `AUTOMATION: HOLD - waiting on the PO (design question)`. **Questions drafted in `../PO-QUESTIONS-DRAFT-B.md`, 0 sent** (worker B writes to no external system; the coordinator sends). Closes when sent (Rule 126.6: unsent must be 0). |
| 5 | Both directions: design → cases and PRD → design | ✅ / ⚠️ | Design → cases: `DESIGN-TEXT-INVENTORY.json` 525 rows (COVERED 229, DATA 132, OUT-OF-SCOPE 160, SPEC-CONFLICT 4), 0 unclassified. PRD → design: `spec_to_design_check.py` 22 PRD phrases not literally in the files: 21 closed in the register (17 shown filled, 4 design-silent), **1 open (S11-R2, question Q-B1 not yet sent) → the tool exits 1 until it is sent**. L-02 |
| 6 | Sizes, spacing, colours, icons, column order, widths 1440/1536, no overlap or truncation; library always/never sentences | ✅ | Visual inventory §D (colours from the tokens board as eye comparisons, 320 px list, 1536 px steps in ST-D-01, ST-D-06, ST-D-75, phone ST-D-29). The canvas uses no design system (`designSystems: []`), so there are no library sentences to classify. |
| 7 | Every PRD look sentence has a design case | ✅ | S1-R1/R2, S1-N2/N3, S2-R1..R4, S3-R1..R3/R5/R14..R17, S4-R1/R3/N1, S5-R1..R6/N1/N3/N4/N5, S6-R1..R4/R8/R12/R13/N4, S7-R1..R3/R6/R8/N1, S10-R1/R2/N1/N2, S11-R1..R10/N1/N3, S12-R1/R4: ST-D-nn per `PICTURE-MAP.json`. Look sentences with no picture (S3-R3 tooltips, S6-R5 fewer than 3 characters, S9-R5 toast, S11-R5 wrap) are covered by stress cases or library cases and listed in the register. |
| 8 | The result is written down | ✅ | `../DESIGN-DIVERGENCE-REGISTER.json`, `DESIGN-READING-RECORD.md`, `DESIGN-TEXT-INVENTORY.json/.md`, `DESIGN-VISUAL-INVENTORY.md`, `FLOWS.md`, `PICTURE-MAP.json`, this file. Not committed (worker B does not commit). |
| 9 | Stress data wherever typed text shows | ✅ | Ship To list and card (ST-D-33: long with spaces, long without spaces, & ' < > "), suggestions (ST-D-74), printouts (ST-D-66), report column (ST-D-75). Customer page line and Work Order Log long text: ST-D-01 and ST-D-41 check wrapping inside the card / Details column. L-21 |
| 10 | Layout stays put when the screen changes state | ✅ | Design pictures compared state against state (visual inventory §E): nothing moves. Cases ST-D-73 (list open/close, screenshot compare), ST-D-68 (sort keeps columns and total), ST-D-10 (suggestion list over the fields). L-21 |

Lessons register rows applied: L-01 (look per screen, visual inventory) · L-02 (both directions, held cases) · L-03 (no Jira write here) ·
L-04 (letter case) · L-05 (this checklist) · L-06 (cases written whole) · L-07 (no secrets; `work/tooling/` holds 13.7 MB of claude.ai viewer
code: do not commit it) · L-08 (one action per step: Change Customer split into three steps) · L-09 (cases per state) · L-10 (preconditions
say what is needed, "an admin does this setup" where the tester's role cannot) · L-11 (every precondition record is used; each case has
its own ST-D-n records) · L-12 (no background job claimed) · L-13 (readiness sample read: ST-D-21, ST-D-68 and one more, plus all 18
"does not / never" results checked for a visible control) · L-14 (nothing a tester cannot set up: server refusals left to library cases) ·
L-15 (negative results sit beside a visible control, e.g. ST-D-02 lists the card lines that are there) · L-16 (results name colours,
positions and exact words; one "same style" phrase replaced after the readiness check) · L-17 (format = Bill To live shape, no Blocked
line) · L-18/L-19 (no TMS write) · L-20 (only 2 questions, each checked against PRD, tickets, design notes and the Bill To facts) ·
L-21 (lines 9, 10) · L-22 (ST-D-73 and ST-D-68 compare both states in one sitting with a screenshot / noted total) · L-23 (no sheet edits).

Readiness check: `build/testing-tools/tester_readiness_check.py work/readiness` → **exit 0** (78 cases, 0 hard problems, 18 negative
results read; each has a visible control in the same step).

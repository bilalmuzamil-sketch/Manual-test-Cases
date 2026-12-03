# Skill 23 — The Tech plan vs PRD sheet (for every new testing suite that has a tech plan)

**Ordered by the QA lead, 3 Dec 2026** (Credit Terms): *"Good save this as an example of Tech plan VS PRD sample to create for other new upcoming
testing suites."* Context: a developer said following the PRD alone would have caused no loss, ignoring the tech plan. The QA lead asked
what in the tech plan differed from the PRD and other sources, what it made us change, what would have gone wrong without the change, who
was right, and examples where the PRD was right and the plan was wrong.

**Worked example (the sample — copy it, never edit it):**
- Frozen sample: https://docs.google.com/spreadsheets/d/1zK3Hgzo_w_S3dyzIA8gvHlHnCD4Vux28_02BQ_TVJHM ("SAMPLE – Tech plan vs PRD sheet … do not edit")
- The live Credit Terms sheet it was copied from: https://docs.google.com/spreadsheets/d/1Lj6A1VrB8DXe-adWxM9qhD2k-DxDfKHQxgxZqHZQKco
- Its evidence in the repo: `build/credit-terms/tms-2026-12-03/TECH-PLAN-FINDINGS-2026-12-03.md` (every plan row, verbatim),
  `build/credit-terms/po-answers-2026-12-03/CHRIS-ANSWERS-2026-12-03.md`, `build/credit-terms/sources/PRD-DIFF-v10-to-v11…`, `…v11-to-v12…`,
  `build/credit-terms/TECH-PLAN-IMPACT-SHEET-2026-12-03.md`.

## When
For every new testing suite (and every V1 update pass) where an engineering tech plan exists, once the plan has been read in full against the
PRD (Rules 30, 115, 119), the plan-vs-PRD contradictions are on the PO sheet (Rule 144) and the PO has answered. Build it when the cases
reflect the answers, so every row can say what was changed. If the PO has not answered yet, build it anyway with "Who was right" =
"Waiting on the PO (question N)" and update it when the answers come.

## Inputs (all read in full, Rule 119)
1. The tech plan (every line) and the PRD version the plan was compared with, plus any later PRD versions published with the answers.
2. A findings table, one row per plan item: plan sentence (verbatim), PRD sentence (verbatim or "silent"), verdict CONFIRM / ADD / DIVERGE /
   FYI (Skill 01 and Rule 115). Only ADD, DIVERGE and FYI rows go on the sheet; CONFIRM rows are counted on the Summary only.
3. The PO's answers (verbatim) and the PRD versions that wrote them in.
4. The TMS case numbers changed, added, deleted or held because of each row (from the pass's write results).
5. The design, where it took a side (for example a design caption that agreed with the old PRD text).

## The sheet: three tabs, in this order (copy the sample and replace the rows)
Title: "<Feature> – what the tech plan showed that the PRD did not (<date>)". Owner: the QA lead's account. Plain words for a non-technical reader
(Rules 7, 9): no code names, no file paths, no API paths in tester-facing columns; TMS numbers are fine and are written with the link pattern
once in the header (https://tms.shopview.com/cases/NUMBER).

**Tab 1 · Summary** (two columns, label | value): what the sheet answers; differences found; questions asked and answered (numbers); test cases
corrected (TMS numbers); test cases added (TMS numbers); High / Medium / Low counts with the High ones named; which rows are most likely to find
real defects (the build follows the plan, the PO chose the PRD); the two kinds of damage avoided — (1) a wrong build passing our old cases,
(2) a correct build being reported as a bug; what is still open; where the evidence is; the question sheet link.

**Tab 2 · PRD vs Tech Plan – who was right** (one row per finding, grouped and colour-coded in column A):
- **A. PRD correct, tech plan wrong** (green) — the PO kept the PRD. Following only the plan would have given cases that pass defects.
- **B. Tech plan correct, PRD wrong or out of date** (red) — the PO changed the PRD to match the plan. Following only the PRD would have given
  false bug reports on correct code.
- **C. PRD silent, tech plan filled the gap** (orange) — the PO confirmed the plan (or there was no disagreement). Following only the PRD would
  have left built behaviour untested.
- **D. Neither** (grey) — the same thing in different words, or our own case was wrong.
A finding that is partly A and partly B (Credit Terms finding 1) gets a row in each group, marked "(partly)".
Columns: Group · Finding (row number on the Findings tab) · Topic · **Example: what a tester does and sees** (a concrete, made-up scenario with
values and dates a tester could run) · What the PRD said · What the tech plan said · Who was right (and the question number / PRD version that
settled it) · If we had followed ONLY the PRD · If we had followed ONLY the tech plan. Last row: Totals per group and the two "only" verdicts.

**Tab 3 · Findings** (one row per finding, numbered): # · Topic · What the tech plan said · What the PRD or other sources said · How it was
settled · What we changed in the test cases (TMS numbers, changed / new / deleted / held) · What could have gone wrong without the change ·
Risk (High / Medium / Low, conditional colours) · Kind of difference (plan behind the PRD, plan differs from PRD, stale line inside the plan,
plan contradicted itself, plan adds behaviour the PRD did not state, plan stricter than the PRD, PRD out of date, different words for the same
thing, plan showed our case was wrong, plan gave the detail a tester needs, plan names a screen the PRD covers only in general).

## Risk rating (the same scale every time)
- **High** — without the change a wrong build passes on money, dates, customer data or an integration (QuickBooks, AccountingHub, payments),
  or a safety check (Credit Hold) disappears unnoticed.
- **Medium** — a user-visible rule is untested or a false bug would cost a developer and QA cycle.
- **Low** — wording, a message, or something no manual case can reach.

## Honesty rules for this sheet
- "Who was right" comes only from the PO's written answer or a PRD version — never from the build and never from our opinion (Rules 57, 58).
- Say plainly where the PRD alone was enough (group A) — the sheet is not an argument for the plan; its point is that differences go to the PO.
- "What could have gone wrong" describes what a test would have done (pass a wrong build / fail a correct one / not exist) and the user-visible
  effect; it never claims a defect exists until a build check observed it (Rule 12). "Likely to find a real defect" is allowed when the plan
  documents the build's behaviour and the PO chose the PRD.
- Read the sheet back after writing (every tab, column A and B at least) and record its link in `build/<suite>/TECH-PLAN-IMPACT-SHEET-<date>.md`.

## Steps (about one hour for a suite the size of Credit Terms)
1. Copy the sample with Drive `copy_file` (title as above). 2. Clear the rows below the headers on tabs 2 and 3 (keep the formatting).
3. Fill tab 3 from the findings table and the answers, then tab 2 by grouping the same rows, then tab 1's counts from tabs 2 and 3.
4. Re-check every count against tabs 2 and 3; re-read the conditional colours. 5. Commit the record file; give the QA lead the link in the report.

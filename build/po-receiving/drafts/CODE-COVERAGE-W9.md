# W9 design worker — coverage record (PO and Receiving, 21 Dec 2026)

**Context**
- Feature squad: **PO and Receiving** (epic SV-13714).
- PRD: Confluence 943128585 v146 "Draft v1.3", 20 Dec 2026, PO Ammar Mughamis.
- Design: claude.ai artifact EGZySpWd8PyEb7DSxmiHsV, version 1797792174-b3a8, driven earlier today (not driven again).

**Nothing was written** to TMS, TestRail, Jira, Slack, Confluence, Google or any artifact. Nothing was committed.

## 1 · Outputs

| File | What |
|---|---|
| `drafts/DRAFTS-W9-2026-12-21.json` | 83 "Design:" cases, PR-D-01…PR-D-83, folder "Design — how it looks": 61 runnable, 22 held |
| `drafts/PO-QUESTIONS-W9.md` | 26 questions W9-Q1…W9-Q26, neutral words, recommended option first, for the claude.ai question page. **Not sent.** |
| `DESIGN-DIVERGENCE-REGISTER.json` | 47 differences, 8 settled groups, 5 not-shown rows, 26 questions. This replaced the earlier file of the same name. |
| `design-2026-12-21/TEXT-INVENTORY-CLASSIFIED.json` + `-SUMMARY.md` | 3,042 rows, 0 unclassified |
| `design-2026-12-21/DESIGN-CASE-CHECKLIST-2026-12-21.md` | §6d lines 1–10 and lessons L-01…L-29 |
| `design-2026-12-21/PICTURE-MAP.json` | PRD id → design pictures, 116 of 510 ids |

## 2 · Text inventory classes

| Class | Rows |
|---|---|
| PRD (cited ids) | 663 |
| PRD:AS-TODAY | 277 |
| CASE-NEEDED | 367, across 40 case keys |
| SPEC-CONFLICT | 112, across 18 register ids |
| DATA | 443 |
| OUT-OF-SCOPE | 1,180 |

## 3 · Register → cases

Each difference is closed by a question (Rule 130).

| Register rows | Question | Held case |
|---|---|---|
| D-01.01–.12 ("Try again." on 12 failure messages) | W9-Q1 | PR-D-60 |
| D-02, D-03 | W9-Q2 | PR-D-61 |
| D-04 | W9-Q3 | PR-D-62 |
| D-05 | W9-Q4 | PR-D-63 |
| D-06–D-09 | W9-Q5 | PR-D-64 |
| D-11 | W9-Q7 | PR-D-65 |
| D-12 | W9-Q8 | PR-D-66 |
| D-13 | W9-Q9 | PR-D-67 |
| D-14 | W9-Q10 | PR-D-68 |
| D-15 | W9-Q11 | PR-D-69 |
| D-16, D-16b | W9-Q12 | PR-D-70 |
| D-17 | W9-Q13 | PR-D-71 |
| D-18, D-19 | W9-Q14 | PR-D-72 |
| D-20 | W9-Q15 | PR-D-73 |
| D-21 | W9-Q16 | PR-D-74 |
| D-22 | W9-Q17 | PR-D-75 |
| D-23 | W9-Q18 | PR-D-76 |
| D-24 | W9-Q19 | PR-D-77 |
| D-27 | W9-Q22 | PR-D-80 |
| D-28 | W9-Q23 | PR-D-81 |
| D-29 | W9-Q24 | PR-D-82 |
| D-30 | W9-Q25 | PR-D-83 |

Some differences have a question but no held case:
- **D-10 and D-32–D-35** (W9-Q6): PRD texts no board draws. Nothing in the design can be checked, so the story workers' PRD cases carry them.
- **D-25** (W9-Q20): left-over code texts the tester never sees.
- **D-26** (W9-Q21): stock pill colours. The PRD does not name them; the story cases check the pill text.
- **D-31** (W9-Q26): "Add to This Vendor Invoice". The story cases follow the PRD wording.

## 4 · Checks run

- `work/w9/selfcheck_w9.py` found **0 problems in 83 cases**. It checks:
  - the "Design: " prefix, a title of 80 characters or less, and no ";";
  - that every step has its "Step N:" result;
  - the automation line, with the held cases' HOLD line;
  - the banned words ({}, "For example:", "Scenario:", "Blocked", "ask your QA lead", PRD ids, C-ids, W9-Q in tester text, vague look words);
  - that record names are per case (PR-D-n);
  - that no step bundles two actions;
  - that every picture path exists;
  - the refs per story ticket.
- `classify_final.py` asserts two things:
  - every CASE-NEEDED key exists among the drafts;
  - every SPEC-CONFLICT id exists in the register.

## 5 · Reading coverage (Rule 119)

| Source | Size | Read |
|---|---|---|
| `TEXT-INVENTORY.json` | 1,158,662 B, 3,042 rows | 100%, by script. The 314 rows no rule decided were read and decided by hand |
| `DESIGN-VS-PRD.md` | 103,854 B | 100% |
| `DESIGN-VISUAL-INVENTORY.md` | 18,511 B | 100% |
| `FLOWS.md` | 54,168 B | 100% |
| `DESIGN-READING-RECORD.md` | 34,229 B | 100% |
| `work/captions.md` (board captions) | — | 100% |
| `work/spec-to-design-check.json` (43 rows) | — | 100% |
| `work/design-vs-prd-final.json`, `screens.json` | — | by script, 100% |
| Board pictures named in cases | — | each one opened |
| PRD v146 requirement text (the RQ files used by the squad) | 510 ids | **parsed in full by script** (`prd-corpus.json`). Read by hand only where a case, row or question cites an id |

**Honest limit:** the PRD requirement text was not read line by line by eye. It was matched in full by script and read by hand per cited id. The full read of the PRD belongs to the story workers' briefs. Under Rule 119, only the QA lead can call this enough.

**Not used:** `TEXT-INVENTORY.md` is the same content as the JSON, which was read in full. The design export under the scratchpad (/tmp) was not opened, by instruction.

## 6 · Helper files (`design-2026-12-21/work/w9/`)

- **Classification:** `prd_corpus.py`, `classify_pass1.py`, `rules.py`, `extra_rules.py`, `manual_overrides.py`, `classify_final.py`.
- **Cases:** `cases_lib.py`, `cases_runnable.py`, `cases_held.py`.
- **Outputs:** `gen_outputs.py`, which writes the drafts, register and questions.
- **Picture map:** `picture_map.py`.
- **Checks:** `selfcheck_w9.py`.
- **Intermediate data:** `pass1.json`, `prd-corpus.json`, and the `*-rows.txt` / `*-open.txt` / `left.txt` listings used while deciding rows by hand.

To rebuild everything, run these in order:

```
python3 gen_outputs.py && python3 selfcheck_w9.py && python3 classify_final.py && python3 picture_map.py
```

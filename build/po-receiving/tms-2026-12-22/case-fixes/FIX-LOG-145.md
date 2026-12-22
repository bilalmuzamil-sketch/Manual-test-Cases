# PO and Receiving — fix of 145 more cases (drafts only), 22 Dec 2026

QA lead, 22 Dec 2026: "2. Yes" (fix the same gaps in 145 more cases). **Drafts only, no TMS write**: the coordinator writes with
`fix_cases.py`. Script: `edit_drafts_145.py` (re-runnable from the committed drafts; every replacement asserted). Per-case detail:
`FIX-LOG-145.json` (fix_set, changes, other_changes_rule134, source_lines, unchanged_reason, staging_note).

Edited identically in `drafts/ALL-DRAFTS-2026-12-21.json` and the worker file holding each key (W1 14, W2 65, W3 15, W4 3, W6 2, W7 12, W8 29);
`authoring/proposals.json` re-rendered for the 140 changed keys; `SETUP-FILE-PO-AND-RECEIVING.md` §2, §8, §10 updated (rights that need
other rights, what each screen needs, View History Logs hidden, "Add" in the New PO recipes, "Invoicing & payments" label).

## Counts (146 keys; the named sets overlap by one)

| Set | Cases | Changed | Not changed |
|---|---|---|---|
| role (See Financial Data with Order parts) | 132 | 126 | 6 — PR-INV-051 and PR-S3-15 (decision below); PR-S4-11, PR-S12-02, PR-S16-01, PR-S16-16 (Order parts is only in what the role does NOT have, so the fix does not apply; read in full, nothing else wrong) |
| add ('Click "Add".' step) | 11 | 11 | 0 |
| finance | 5 | 5 | 0 |
| parthistory | 2 | 2 | 0 |
| pick | 1 | 1 | 0 |
| **Total** | **146** | **140** | **6** |

Held cases keep their hold and "waiting on the PO (question N)" lines exactly (12 held keys in the set). No case outside the set was edited.

## Changed beyond the named fix (Rule 134) — 77 cases

- **'Work orders → View' added (68 cases):** "Order parts" cannot be ticked while Work orders → View is off (WoSettingsRow.vue:149), so the
  role as written could not be made.
- **'Vendor and order management → View' added (11):** the steps open Tasks (S16-R11) or a PO / the Purchase Orders list (S16-R1) and the role
  had no right that shows them.
- **Steps split, one action each (Rule 135):** "Open the work order and its Parts tab." → two steps (PR-S3-07, 09, 12, 14, 24, 39, 42, 47);
  PR-S3-06 (Parts tab step added after each work order); PR-S14-18 ("Reopen the work order from the Finance tab." → ⋮ menu / "Reopen Work
  Order" / confirm, plus 'Work orders → Delete' and 'Invoicing & payments → View'); results that were on a screen no step opened got their own
  step: PR-INV-042 (Parts tab), PR-S16-09 and PR-S16-15 (open the work order; S16-15 also gets 'Work orders → View').
- **"Create invoice":** PR-S1-14 and PR-S8-05 create an invoice → 'Invoicing & payments → Create & Edit' added; button named "Create invoice"
  (also PR-INV-042).
- **Labels:** 'Invoicing and payments' → 'Invoicing & payments' (PR-INV-042, 065-2, 066-5); PR-INV-018 "the right to delete work orders" →
  'Work orders → Delete' (hold on question 88 kept); PR-S15-26 path "Parts → Vendors → Purchase Orders" → "Purchase Orders list (Parts →
  Purchase Orders)" + 'Part Library and Inventory → View' (its steps open Inventory) and vague results made concrete.
- **PR-S3-10, PR-S16-12:** 'See Financial Data' added — Part sales rights cannot exist without it (cascade.ts:255-285).
- **Add set:** "The row shows …" → "The part line shows …"; PR-S3-52 / PR-S4-28 quantity results no longer repeat the part step; PR-S4-28's
  three-fact result split into three bullets.

## For the coordinator's decision

1. **PR-INV-051** — tests receiving by a user WITHOUT See Financial Data whose role has Order parts. The role editor forces See Financial Data
   on with Order parts (PermissionEditor.vue:590-609, SV-8176): the role cannot be saved. **Recommended:** PO question (S9-R1/S16-R5 say staff
   without See Financial Data can receive) and hold the case on it. Not changed.
2. **PR-S3-15** — vendor copy for a user without See Financial Data; its role lists Order parts, which no step uses. **Recommended:** drop
   'Work orders → Order parts' from its role (the state then exists; nothing else changes). Not changed.
3. **Staging before pictures (Rule 141/149):** PR-INV-015, PR-INV-021, PR-INV-041-3, PR-INV-054-3, PR-INV-093 now say See Financial Data
   (their staging roles were made without it). The retake must use exactly the role now in each case's first line. Not yet on staging (v26.50.3).
4. **View History Logs is hidden in the role editor** (CrossTogglesSection.vue:52-75; existing roles keep it). PR-S15-26 and PR-INV-003 need it;
   a tester may not be able to create that role. **Recommended:** use / copy an existing role that has it; if none can be made, a PO/dev question.
5. **"Which line is this part for?" on New PO (S3-R27)** — the PRD does not say whether it opens on "Add" or on "Save & Close". PR-S3-07 keeps
   it on "Save & Close". **Recommended:** add a PO question (none exists).
6. **Same gaps outside the named set (not edited; ask before fixing):**
   - Order parts AND deliberately no See Financial Data (state cannot be saved, like PR-INV-051): PR-S6-53, PR-S6-78, PR-S16-17, PR-S16-18, PR-S16-34, PR-INV-051-2.
   - Order parts without any Work orders view right (48): PR-S5-11, PR-S5-12, PR-S5-15, PR-S5-36, PR-S6-53, PR-S6-54, PR-S6-57, PR-S6-70, PR-S6-78, PR-S7-01, PR-S8-03, PR-S8-09, PR-S14-01, PR-S14-04, PR-S14-08, PR-S14-14, PR-S14-15, PR-S14-19, PR-S14-45, PR-S14-46, PR-S15-02, PR-S15-07, PR-S15-12, PR-S15-19, PR-S15-22, PR-S15-23, PR-S15-27, PR-S15-28, PR-S15-30, PR-S15-31, PR-S15-36, PR-S15-37, PR-S15-48, PR-S15-51, PR-S15-S03, PR-S15-S04, PR-S15-S05, PR-S15-S10, PR-S15-S11, PR-S15-S15, PR-S16-17, PR-S16-18, PR-S16-19, PR-S16-34, PR-S17-06, PR-S17-16, PR-S18-02, PR-S18-05.
   - Part sales / Invoicing rights without See Financial Data (10): PR-S1-19, PR-S1-65, PR-S3-13, PR-S3-48, PR-S4-03, PR-S6-36, PR-S8-08, PR-S9-58, PR-INV-006-2, PR-INV-014-2.
   - 'Invoicing and payments' label (9): PR-S14-05, PR-S14-06, PR-S14-07, PR-S14-16, PR-S14-47, PR-INV-041-4, PR-INV-045, PR-INV-060, PR-INV-064-2.
   - Path "Parts → Vendors → Purchase Orders", which does not exist (Purchase Orders is under "Supply Chain") (55): PR-S14-01, PR-S14-02, PR-S14-03, PR-S14-08, PR-S14-10, PR-S14-12, PR-S14-13, PR-S14-27, PR-S14-30, PR-S14-45, PR-S15-01, PR-S15-05, PR-S15-06, PR-S15-07, PR-S15-08, PR-S15-09, PR-S15-10, PR-S15-11, PR-S15-12, PR-S15-13, PR-S15-14, PR-S15-15, PR-S15-16, PR-S15-17, PR-S15-18, PR-S15-19, PR-S15-20, PR-S15-33, PR-S15-35, PR-S15-36, PR-S15-37, PR-S15-38, PR-S15-39, PR-S15-40, PR-S15-41, PR-S15-42, PR-S15-43, PR-S15-44, PR-S15-45, PR-S15-46, PR-S15-47, PR-S15-49, PR-S15-55, PR-S15-56, PR-S15-57, PR-S15-S02, PR-S15-S03, PR-S15-S04, PR-S15-S07, PR-S15-S11, PR-S15-S12, PR-S15-S13, PR-S15-S14, PR-S15-S15, PR-S15-S17.

## Checks

- `tester_readiness_check.py build/po-receiving --sample 0`: exit 0 (1,189 cases, 0 hard problems).
- `timing_coverage_check.py build/po-receiving --prd …v146… --proposals`: RESULT PASS, exit 0.
- Code facts (ShopView develop 9bacf397) are labels and gates only, never expected results (Rule 57).

# Ship To — Technical Implementation Plan

<!-- tech-plan-readiness:start -->
> ✅ **READY FOR IMPLEMENTATION.** The /tech-plan readiness check passed on 2026-12-23 (73/73 checks) against PRD page version 36. Verification tickets: SV-13940, SV-13851, SV-13852, SV-13853, SV-13854, SV-13855, SV-13856, SV-13857, SV-13858. Implementation gates carried in the plan: Bill To branch pushed.
<!-- tech-plan-readiness:end -->

**Date:** 2026-12-04
**PRD:** [Ship To — "Ready for tech plan 2026-12-01"](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1044676610/Ship+To) (Confluence page version 36; the page's status now reads "In development - 2026-12-11")
**Jira epic:** [SV-13430](https://shopview.atlassian.net/browse/SV-13430) — stories SV-13627 to SV-13641
**Design:** [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL) — design authority Nenad Vasic
_(see the 🎨 Design access note in Section 0)_
**Depends on:** Bill To — [SV-12289](https://shopview.atlassian.net/browse/SV-12289), [Bill To PRD](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1003585538/Bill+To) (the contract for every shared piece; see Section 2.3)
**Tech stack:** Symfony 7.4 / PHP 8.5 / Doctrine (api), Vue 3 + Quasar + TanStack Query (app), Twig + WeasyPrint (printed documents)
**Estimated complexity:** High — 190 requirements across 15 stories; touches tax resolution, invoicing, QuickBooks, printed documents and five existing windows

---

## 0. Execution State

_Keep this block current so any agent (or person) can resume mid-flight — this plan may be executed by someone who did not write it._

- **Status:** Phases 1–8 done; Phase 0 shipped separately as PR #4870. **Phase 9 done** 2026-12-21 @ `07c1c1788a` (code `b08f1d421a` + review fixes `07c1c1788a`, both pushed): review round 2 left only SR-1, which the user closed on 2026-12-21 as "keep as is" after Chris Ward's Q8 answer (PRD v33, no build change). **Phase 10 done** (PRD v32 follow-up, plan revision 9) @ `819cb38307`, pushed 2026-12-19. **PR #5170** open against `develop` since 2026-12-21 (work ticket SV-14691, E2E owned by QA). Next: finish the story-by-story checks, then `/pr-ship 5170`.
- **Current phase:** — (Phase 11 done and pushed 2026-12-23; all 11 phases built). Next: `/e2e-after-change` for the Phase 11 UI changes, then `/pr-ship 5170` round 5 (renew the 10 decisions on the new head). PR #5170 in review.
- **Last completed:** Phase 11 (2026-12-23) @ `c9e7e74126` (start SHA `2d5350a86a`, the develop merge after Phase 10). Review approved after 2 rounds: round 1 changes requested (no blockers); SR-1 fixed (the tax hint hides only while the field still holds its own pre-select, D46, user decision); SR-2 deferred by the user ("Needs two users deleting the last two documents with the same Ship To tax at the same moment; the flag only errs toward 'in use', the real delete re-checks live, and the next recheck corrects it. A fix means new row locks in the delete path, which risks deadlocks for a rare cosmetic case."); round 2 (delta) approved. Follow-ups, not blocking: SR-3 (pre-existing: work order delete removes attachment files before the transaction commits), SR-7 (pre-existing: the pre-select watcher can overwrite a copied tax equal to its old pre-select), SR-6 (M2 buttons scroll out of view under 480 px); suggestions SR-4, SR-5 left open. Gates: BE cs-fix, phpstan, 128 unit + 133 functional tests; FE vitest on the three specs and eslint; vue-tsc left to CI (user's choice); smoke 0/71 500s; Vite compiles the three components. Not pushed. Browser check done by the user 2026-12-23: all five cases pass (S9-E1 tax delete; S10-R9 list with 100 temporary rows, reverted; S10-N5 by description; S5-N2 history version, same and different; S4-R3 hint in Edit Address and after the user's own pick). E2E coverage owed (`/e2e-after-change`).
- **Branch:** `SV-13430-ship-to-feature` (main checkout, no worktree) _(one branch and one PR for Phases 1–8, cut from `origin/SV-12289-bill-to-feature`; Phase 0 is its own small PR off `develop` (D32) — never from `origin/SV-13430-ship-to` or `origin/SV-12289-bill-to` (one word shorter), which are Chris's prototypes. Bill To (#4807) is merged into develop and its branch deleted (2026-12-16), so the Ship To PR's base is `develop`; merge the latest `origin/develop` in before a phase instead. The branch's first commit adds this plan file under `docs/tech-plans/`; it is untracked in the main checkout.)_ **PR #5170** (opened 2026-12-21 against `develop` at `6d4121cafb`; work ticket SV-14691 under the epic; E2E override: QA (Bilal) owns the Ship To specs; `fleececannon` requested for the ACL change).
- **Read Bill To's code, not develop's.** The plan's paths and code claims were checked on develop @ `7c23f9f3b1` (2026-12-04) and re-checked on the Bill To branch on 2026-12-07: every file the plan modifies exists there. Bill To rewrote several of them heavily: `CustomerCard.vue`, `CustomerDialog.vue`, `ChangeCustomer/ChangeCommandHandler.php` (a new deposit rule), `InvoiceBuilder.php` and the invoice templates. Implementer agents read the branch's version of a file before planning an edit to it.
- **Phase commits:** Phase 1: done @ `6eb3409eeb`; Phase 2: done @ `a14779b961`; Phase 3: done @ `a49ce354c2`; Phase 4: done @ `b53fa1f62a`; Phase 5: done @ `06339d94b9`; Phase 6: done @ `10b49156ad`; Phase 7: done @ `ccdea27065`; Phase 8: done @ `1ceb7a6978`; Phase 9: committed @ `b08f1d421a` and pushed 2026-12-18 (start SHA `f750492b2e`; FE pre-commit hook skipped at the user's request, so eslint/vitest/vue-tsc on the full suite are left to CI; dual-engine review and runtime gates still owed; review fixes land as follow-up commits, no force-push). Review round 1 (2026-12-18): changes requested, SR-1 blocker waiting on Q8, SR-2 to SR-5 fixed @ `07c1c1788a` (pushed, FE hook skipped at the user's request); smoke test and FE compile passed. Round 2 (delta, 2026-12-18): SR-2 to SR-5 confirmed fixed, no new findings; status still changes_requested only because SR-1 was open pending Q8 (Chris Ward, PRD comment 1092583426; answered 2026-12-21). Optional suggestions SR-6, SR-7, SR-8 left open. SR-1 closed by the user on 2026-12-21 as keep-as-is (Q8 answered in comment 1097236495, PRD v33: fees stay taxed). The round files under the temp folder were already cleared, so the closure is recorded here instead of a `local-status --accept` re-run; PR #5170's `/pr-ship` review covers Phase 9's diff again. Phase 9: done @ `07c1c1788a` _(`Phase N: done @ <sha>`, one commit per phase; the last SHA is where the next phase starts)_ Phase 10: done @ `819cb38307` (2026-12-19, start `12870a6d57`, pushed). Develop merges: `12870a6d57` (by the user, 2026-12-18); `6d4121cafb` (2026-12-21, 22 conflicts resolved, pushed 2026-12-21: both sides' new arguments and fields kept; `WorkOrderSnapshotDataProvider` follows develop's SV-14338 restructure with the Ship To keys added after it; the invoice email capture in `InvoicePreviewDataProvider` now records `ship_to` / `ship_to_prints`, so a sent version replays the Ship To it printed; `sent-version-snapshot-shape.json` gained the Ship To keys). The user ran the 16 develop migrations; schema check on the Ship To tables clean, smoke test 0/68 500s. PR CI fix @ `c1859e7e4a` (pushed 2026-12-21): Ship To suggestions moved to their own reader-only query repository (the save path held the replica connection), the customer page profile returns `default_ship_to_address_id`, the tier write test passes the new Customer edit argument, and CustomerDialog's close guard waits for `beforeShow` (race with the lazy dialog shell); the entry-bundle overage clears against develop's 114 kB budget. Follow-up fix @ `b6a895811f` (pushed 2026-12-22, the user browser-checked it): the Add Address window's duplicate checks keep the saved-address list as it was at Save, so a new address saved to the customer no longer flags itself ("Name already used" / "Already saved as") while the Customer card re-reads the lists and the work order. Phase 11: done @ `c9e7e74126` (start `2d5350a86a`; pushed 2026-12-23).
- **Release line:** decided at branch cut; Ship To ships in the release after Bill To (epic SV-13430).
- **Bug fix B2 (code fix, not a PRD change; found by Bilal, QA, reading `42e22d681c` on 2026-12-17):** `WorkOrderRepository::clearShipToAddressPointer()`, called from `ClearShipToPointerOnShipToAddressDeleted`, also stamps `wo.updatedAt` and `wo.updatedBy` on every work order that used the deleted address, Invoiced and Paid ones included, with no status filter. The Public API documents `updated_at` as the incremental-sync cursor that moves only when a returned field changes, and it returns no Ship To, so integrations would re-pull old documents for nothing; S10-R7 says deleting a saved address never changes a document. Fix in Phase 9: clear the pointer without touching `updated_at` / `updated_by`, as the pricing-tier bulk update in the same file does, with a test. Nothing else reads the stamp (no optimistic lock on `work_order.updated_at`).
- **Open questions / blockers:** None blocking. Q9 answered in PRD v36 (S10-R9, S10-N5). Q10 (what S10-N5's 500 counts) and Q11 (the 500 is per address) are carried as assumptions with the user's OK (D41, D43). Q8 answered by Chris Ward on 2026-12-21 (PRD comment 1097236495) and written into PRD v33's S9-N2: a fee or discount is taxed as set on it, so an all-settings-off customer still pays their own tax on a taxable fee at a Ship To; this is what the code does (see Clarifications Q8). Q7 answered by PRD v31 (2026-12-18). PRD v32's timing rules (S5-E3 to S5-E5, S11-R9) are planned as Bill To's rule without a PRD comment, by the user's choice (D40). Product answered Q2, Q3, Q4 and Q5 on 2026-12-08 (PRD comment 1064534026) and wrote all four into PRD v24; Q1 was answered in comment 1056538632 (S8-R9). Phase 0 is done: SV-13940 shipped in PR #4870, merged to develop on 2026-12-08, so a release that carries it must be live before Ship To (Section 8).

### PRD baseline

| | |
|---|---|
| **PRD version this plan is built on** | "In development - 2026-12-11" — Confluence page version **36** (Chris Ward, "Update All: Show all list + 500 limit (Dipesh)", 2026-12-22), diffed against page 33 on 2026-12-23 (`diffConfluenceContentVersions` 33 → 36: 14 hunks matching the change-log rows v34, v35 and v36, listed in revision 11) |
| **Exact baseline text** | [page version 36](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=1044676610&pageVersion=36) (Confluence keeps every version; diff it against the current one in the page history → Compare) |
| **Last audited against** | page version 36 (2026-12-23, focused fresh-eyes audit of the 33→36 delta: 15 requirements verbatim, 190/190 IDs traced both ways, 10 code claims verified; 2 major (Section 9 still said a delete doesn't refresh; D43's per-address reading had no sign-off, now Q11) and 9 minor, all fixed). Before that: page version 33 (2026-12-21, focused fresh-eyes audit of the 32 → 33 delta, the rest of the page being byte-identical to page 32: S9-N2 covered, Section 1 verbatim, 188 IDs, code claim verified; 1 major (SV-13852's checklist still had the v29 "stays tax-free" wording) + 5 minor, all resolved); before that: page version 32 (2026-12-19, full fresh-eyes audit: 186/188 covered, 2 partial (S5-E3, S11-R9's wait), 0 missing; 1 major + 9 minor, all resolved — the two partials are D40's Bill To reading, kept by the user); before that: page version 29 (2026-12-18, full fresh-eyes audit: 184/185 covered, 1 partial, 0 missing; all findings resolved, S15-R1's portal note moved to Q7); before that: page version 25 (2026-12-08, full audit), page version 26 (2026-12-09, delta check only) |
| **Design baseline** | Ship To design canvas, version `1796614122-dde8` (boards address-\*, customer-\*, asset-\*, wo-\*, ps-\*, doc-\*, tax-\*, report-sales-tax, rd-\*, dark-\*). The plan was written against the canvas of 2026-12-04, and the version id was recorded on 2026-12-07; the canvas shows no edit dates. If the live version differs, diff the boards a phase cites before building that phase. |

**When the PRD changes:** compare the current page version with the baseline above. If it moved, diff baseline → current, re-check every changed requirement against Sections 1, 3, 6, 10 and the appendices, re-run the fresh-eyes audit, then add a row to the revision history below and move the baseline. A comment reply or the PRD's change-log line is never a substitute for the diff — other people edit the page without notice.

### Plan revision history

| Rev | Date | PRD (page version) | Audited | What changed in the plan |
|---|---|---|---|---|
| 1 | 2026-12-04 | Ready for tech plan 2026-12-01 (20) | — | First plan |
| 2 | 2026-12-04 | Ready for tech plan 2026-12-01 (21) | page 21 | Q1 answered: a Public API work order takes the S8-R1 to S8-R3 default (S8-R9 rewritten). D10 decided. Fresh-eyes audit fixes: Sales Tax export stack and mapper named (S12-R4), picker typing filter (S5-R11), autocomplete wiring (S3-R13), country default source (S3-R19), S3-E1/S3-E2 behavior, word-start search shape (S6-R6), every creation path named through `ServiceWorkOrderOpener` (S8-R7), deposits (S9-R7), S1-R5 credited to Phase 2, M2 sentence rules, invoice reversal, M3 not M1 on "Update All", asset-editor access to the picker, phone mask per country (D22), pointer and tax FKs settled, unused address-book index dropped, wrong code claims corrected. Second audit: Customers-edit gate on customer saves and `save_to_customer` (D27), Public API asset update leaves the Ship To alone (D6), no log entry for a creation default (D21), legacy no-charge template (D29), M2 `kind`, word-start search in SQL, Phase 1 no longer needs Phase 2's columns. A proposed decision to make the export follow the list's sort was withdrawn as outside the PRD. Third audit: cross-context writes moved to events and published ports (D31), permission atoms stated (D30), credit and snapshot documents carry the Ship To, Sales Tax sort reuses the existing pagination sort, split/reopen copy the pointer, Change Customer's three exit paths, State/Province stored as the full name, explicit pointer clearing, FK index and online FK add, rollback-window list completed. Fourth audit: Ship To tax gated on the work-order edit bundle check, not the broad atom (D30 rewritten); "Update All" and the M2 list use Change Customer's type-aware edit check; Sales Tax sort matches the snake_cased key; cross-context events are integration events and held ops publish them; Invoicing resolver in Application; online index syntax. |
| 3 | 2026-12-07 | Ready for tech plan 2026-12-01 (21) | page 21 | Pre-implementation review against the PRD and Nikola's Bill To branch (PR #4807). No requirement changed. Gate met; the branch named exactly, with PR base and code-reading rules. New Phase 0 (D32): a one-line prep PR off develop strips `company.default_ship_to_address_id` from the Customers list's `c.*`, released before Ship To. Section 8 is corrected: the previous release does read that column. Counter Sale flag: reuse Bill To's `is_system_default` (D18 rewritten). Address 2: Bill To built the control inline in `CustomerDialog.vue`, so Phase 6 extracts it for both windows. Credit templates have no Bill To address row to build on. Phone-width browser-walk added for the mobile-optimized Stories 3–6, 8 and 9 (Phase 7). Design version id recorded. |
| 4 | 2026-12-08 | Ready for tech plan 2026-12-01 (23) | page 23 | PRD v21 → v23 (Chris's QA-question rulings of 2026-12-07, SV-13430 comment 83022): 15 requirements reworded, 2 added (S6-N5, S10-N4), none removed; 181 IDs. Plan changes: the tax toast now reports the rule that applied, not a rate move (D33, S9-R4, S9-R5, S9-N3); suggestions also skip the walk-in Counter Sale customer and main addresses with no street (S6-N1); a deleted customer's saved addresses go with it (D35, S10-N4); the Ship To rule named on all three merge paths, work-order VIN change included (S7-R10); the city-line break rule is already met by Bill To's address macro, so the Bill To blocks don't change and only Ship To's four-block banner keeps a city whole (D34, S11-R2); credit rows in the Sales Tax list show no Ship To (S12-R4, Q2 still open at that revision); the customer page line wraps instead of being cut off (S2-R1); an address with no tax shows the city line alone (S6-R2). Already matched and left alone: S1-N1 (D27), S3-R11 (D22), S4-N1, S6-N5, S9-R3, S11-R7, S12-R1. Fresh-eyes audit against page 23 (175/181 covered, 6 partial, 0 missing; 3 major, 7 minor), all resolved: the S11-N1 comparison baseline is Bill To's branch, not develop; D33 follows S9-R5's "whenever" literally; S6-R7's saved-address order and S5-R9's Phase 1 side written in; D3, D23, D28 and D29 cross-references fixed; `WorkOrderHistorySearch.php` named in Phase 2; Bill To head updated. S12-R4 stayed open on Q2 at that revision. Focused re-check of those fixes (1 major, 12 minor), all resolved: D34 rewritten, because `keep_city` at Nikola's five Bill To call sites gained nothing and changed documents without a Ship To, so only the banner uses it; the no-charge template's own Bill To block flagged as a Bill To gap; the S11-N1 test compares a golden file with whitespace collapsed; D33's open points sent to Product as Q3 and Q4 (comment 1063878732), with the `edit_one_off` rule and the `null`-first order written in; S4-N1's one-off side traced to Phase 2; `WorkOrderHistoryDto` named; S6-R7's saved-address order in the batch query and its test; D22 and D24 wording; Phase 0 ticket SV-13940 created; ADD-1 (the shared Address 2 control) signed off. Phase 0 merged to develop as PR #4870 (2026-12-08): self-review moved the column into the list's existing `unset(...)` instead of the strip line, and added a test; D32, Phase 0, Phase 1 and the risk note now say so. Q5 (same name on two saved Ship Tos) sent to Product, comment 1064501250. Bill To's branch fixed its No Charge Bill To block (`d4a2247471`); D34 and Phase 4 no longer carry that fix. |
| 5 | 2026-12-08 | Ready for tech plan 2026-12-01 (24) | page 24 | PRD v23 → v24 (Chris Ward's rulings on the tech plan's questions, PRD comment 1064534026): 3 requirements reworded (S9-R4, S9-R5, S12-R4), 3 added (S3-N6, S9-N4, S9-N5), none removed; 184 IDs. All four open questions closed. Q4 came back against the plan's reading: the tax toast now shows only when the document's tax actually changes, so D33 is rewritten around the before/after comparison the changer already makes, and Phase 2's changer, its handler tests, the endpoint's `tax_change` contract and Phase 7's phone walk follow. Q5 came back as a new rule: S3-N6 refuses a Name another saved address of this customer already has ("Name already used"), planned on the server in Phase 1 and in the Address window in Phase 6, with tests both sides and a traceability row. Q2 and Q3 confirmed what the plan already built, so their ⏸ markers were simply cleared (D15, Phase 4, Phase 7, S12-R4; S9-N5 named on Change Customer). Also: Phase 0 shipped (PR #4870, merged — the column is dropped in the Customers list's existing `unset(...)`, with a test, so D32, Phase 0, Phase 1 and the Section 8 risk note match the merged code), and Bill To's branch closed the no-charge Bill To gap (commit `d4a2247471`), so D34 and Phase 4 no longer carry that fix. Fresh-eyes audit against page 24: 182/184 covered, 2 partial, 0 missing; 12 code claims verified on develop and Bill To's branch; 2 major + 9 minor. Fixed: S4-R1's "[total rate]" named as `Tax::getRateTotal()` / `rateTotal` in Section 5 and the Taxes field; S3-N4's match ignores capitals and extra spaces only (commas count; only S5-N6's same-address rule drops them, as the PRD and Chris's prototype do), with `nameKey()` / `sameName()` for S3-N6; the window checks S3-N3 and S3-N6 itself in every mode that writes to the book; S9-N4 on Phase 7; "Name already used" in Section 5's errors; the section 8 toast row restored to the PRD's words; the 181 count and the title's page version updated; the snapshot row traced to S11-R7 / S11-R10. The stale readiness stamp is rewritten at run exit. Kept, for the plan review: D30 (a Schedule editor carries the same customer-edit permission atom, so can manage saved addresses through the API, as with customers today) and D34 (the Legacy Ship To block prints "City, ST ZIP" per S11-R2, next to Bill To's own "City, ST, ZIP"). |
| 6 | 2026-12-08 | Ready for tech plan 2026-12-01 (25) | page 25 | PRD v24 → v25 (Chris Ward's ruling on QA question 27 from Bilal): S3-N6 reworded, nothing added or removed; 184 IDs. An address held until the window's Save counts and is checked when it is added; a one-off may use any Name. The plan already checked held addresses in the window and skipped one-offs; now Phase 3 replays held ops in held order with a flush between each, so two held addresses with the same Name in one customer or asset save are refused on the server too. S3-N6 traced to Phase 3, with tests. Focused audit against page 25 (fresh agent): coverage and version bookkeeping clean; 2 major + 5 minor, all fixed: D36 makes held changes an append-only list replayed in order (the app sends one op per action, `client_id` on change and delete of a still-held address); the field rules split out of the saved-address validator into `ShipToAddressFieldRules`, so a one-off skips the Name check and Counter Sale refusal on the server while `save_to_customer` is name-checked, with Phase 2 tests; the window's checks run against its current book (held deletes and changes applied); `edit-one-off` refused when it matches a saved address (S5-R10) on both sides; card-mode name tests; the S3 refusals listed on the customer, default-Ship-To and vehicle endpoints; the suggestion payload carries `tax_rate` and "[tax]" renders "[tax_name] ([tax_rate]%)" everywhere; the Q5 row updated for v25. Focused re-check of those fixes (fresh agent): 1 major + 6 minor, all fixed: D36 carves out the asset window, which can only add and edit or delete what it holds, so there an edit folds into its held create, a delete drops it, and the save sends final creates only; the rejected-diff example is now a name swap; the State/Province full name moved into `ShipToAddressFieldRules`, so one-offs store it too; the one-off path refuses a deleted tax; S4's two tax refusals listed on the customer, default-Ship-To, vehicle and work-order endpoints (vehicle also Counter Sale); `ShipToAddressFieldRules` is an injected domain service; `client_id` on every create, `id` wins over `client_id`; the S4-R3 hint and the one-off row render "[tax]"; S5-R10 traced to Phase 6. |
| 7 | 2026-12-09 | Ready for tech plan 2026-12-01 (26) | page 26 (delta) | PRD v25 → v26 (Chris Ward's ruling on QA question 28 from Bilal): one sentence added to S3-N6, nothing else added, removed or reworded (all requirement IDs compared; 184 IDs). The window's list as it stands is what counts: a held delete or rename frees the old Name at once, and Save applies it before the new address. No plan change: D36 already replays held ops in the order made, so a held delete or rename runs before a later held create, and Phase 3 ("a held delete of Yard followed by a held create of Yard saves") and Phase 6 ("add North Yard, delete Yard, rename North Yard to Yard") already test it. Baseline moved to page 26; the PRD copy of S3-N6 updated. Verification ticket descriptions (SV-13852, SV-13853) were not re-checked against v26. |
| 8 | 2026-12-18 | In development 2026-12-11 (29) | page 29 | PRD v26 → v29 (Chris Ward's rulings of 2026-12-17: Bilal's QA question 47 → v27; the Counter Sale question from comment 1088847876 → v28; Bilal's QA questions of 2026-12-17 → v29). Diffed with `diffConfluenceContentVersions`: 10 hunks, matching the PRD change log; 9 requirements reworded (S1-N2, S2-R2, S5-N6, S8-R5, S9-R3, S9-N2, S9-E1, S11-R9, S12-R3), 1 added (S9-R8), none removed: 185 IDs. The tax Key Decision's precedence line now names "the customer's own tax when it charges nothing" in place of "the customer's Exempt tax" (carried by D4). Plan changes: new **Phase 9** for the three build changes the PRD marks: S9-R8 and S9-N2 in `WorkOrderTaxCalculator` through a new `TaxService::getCustomerTaxSettings()` (D37; D4 rewritten), S1-N2 hides the field in `CustomerDialog.vue`, S11-R9 hides a Print Work Order Ship To equal to the customer's own address via `sameAddress()` (D38). The Phase 2 key-code block, the Phase 7 `CustomerDialog.vue` and `CustomerLeftSection.vue` rows and the Phase 8 `buildPrintModel.ts` row are marked as superseded where v27–v29 changed them. Checked against the branch (`f750492b2e`) and already met, no plan change: S2-R2 (built in the 2026-12-15 Bill To merge), S8-R5, S9-E1 (D20), S12-R3 (the changer's before-tax hand-off), S11-R9's header wrapping (Phase 8 SR-1). Also recorded: bug fix B2 (S10-R7, `updated_at` stamped on pointer clear), carried by Phase 9 but not a PRD change. New Clarifications rows for the three 2026-12-17 rulings. Fresh-eyes audit against page 29 (fresh agent): 185 IDs, 184 covered, 1 partial (S15-R1), 0 missing; Section 1 verbatim except S15-R1; traceability clean; 10 code claims verified; Phase 9's S9-R8/S9-N2 logic matches the v29 sentences. 1 major + 9 minor, all resolved: S15-R1 restored verbatim and its 2026-12-10 portal note moved to Clarifications as Q7 (a confirmation for Product); stale readiness stamp; branch note now says the PR base is `develop`; D33, §5 and Phase 2 no longer say only "Exempt"; §7 order; SV-14040's Change Customer paths; B2 also drops `AuditUserIdResolver`; history mode's `narrowCompany()` hides the customer address from `sameAddress()` (S5-N2 fix added to Phase 9); the two other Counter Sale props in `CustomerDialog.vue`; Phase 2's code block marked superseded; a preload parity case. |
| 9 | 2026-12-19 | In development 2026-12-11 (32) | page 32 | PRD v29 → v32 (Chris Ward, 2026-12-18: Bilal's QA questions → v30; our Q7 → v31; Bilal's QA questions 30–33 → v32). Diffed with `diffConfluenceContentVersions` 29→30 (4 hunks), 30→31 (3), 31→32 (3), matching the change log; 5 requirements reworded (S8-R5, S12-R4, S13-R3, S15-R1, and S11-R9 in two versions), 3 added (S5-E3, S5-E4, S5-E5), none removed: 188 IDs; the release-day list gains the export column shift and the Print Work Order header line. Checked against the branch @ `12870a6d57` (after the 2026-12-19 develop merge) and already met, no plan change: S8-R5 (split, part sale split and reopen call `copyShipToFrom()`, which never copies `tax_id`), S12-R4 (`SalesTaxReportMapper` puts Ship To after Customer; the search matches invoice number and customer name only), S13-R3 (`InvoiceCreateSyncService` sends the invoice's own tax; `ShipAddr` only fills the address), S15-R1 (Q7 answered, Phase 4's templates). New **Phase 10** for S5-E3 (Create Invoice and Continue wait for a Ship To save, as SV-14445 did for Bill To; D39 adds a `changeShipTo` mutation key, D40 adopts Bill To's behaviour for all four v32 rules); S11-R9's wait, S5-E4 and S5-E5 already hold (print gate, locked field, Edit Address window) and get tests. Q7 closed; Q8 carried as an assumption (user, 2026-12-19). Fresh-eyes audit against page 32 (fresh agent): 188 IDs, Section 1 verbatim, traceability complete, 10 code claims verified; 186 covered, 2 partial (S5-E3 and S11-R9's v32 wait: Bill To's busy-button rule vs the PRD's "waits"); 1 major + 9 minor, all resolved: the user kept Bill To's rule and D40, Section 10 and the walk now say a click during a save is not taken; header page version, 188 in Section 10, status line, Phase 7's Implements (S5-E4, S5-E5), S5-E4/S5-E5 walk steps, revision count, print-gate location, §8 message note. |
| 10 | 2026-12-21 | In development 2026-12-11 (33) | page 33 | PRD v32 → v33 (Chris Ward, 2026-12-21, answering our Q8). Diffed with `diffConfluenceContentVersions` 32→33: 2 hunks, matching the change log: S9-N2 reworded (a customer whose own tax charges nothing keeps their own tax at a Ship To; a fee or discount is taxed as set on it, so a taxable fee on an all-settings-off customer is still taxed at the customer's tax) and its change-log row; no requirement added or removed: 188 IDs. Already met by Phase 9's `shipToOrActiveTax()` (checked @ `6d4121cafb`), no code or phase change. Q8 answered (comment 1097236495). Section 1 S9-N2 verbatim to v33; Clarifications Q8; Section 0 status, open questions and the 2026-12-21 merge note (pushed, migrations run, PR #5170); manual checklist step 2; Section 10's S9-N2 row. Focused fresh-eyes audit against page 33 (fresh agent, 32 → 33 delta): S9-N2 covered, Section 1 byte-identical to v33, 188 IDs, the no-build-change claim verified in code (`WorkOrderTaxCalculator::shipToOrActiveTax()` keeps the customer's tax; `WorkOrderAdjustmentResolver::foldTax()` → `TaxService::calculateAndAddTaxAmount()` taxes a taxable fee at every rate, ignoring the three settings); 1 major + 5 minor, all resolved: SV-13852's tax check reworded to v33 (Section 11), stale SR-1 fork on the Phase commits line, Q8 answer scoped to charges-nothing customers, D37 wording, Section 10 names the two unit tests that cover the example; the stamp is rewritten at run exit. SV-13852's description updated to v33 with the user's approval (Section 11). |
| 11 | 2026-12-23 | In development 2026-12-11 (36) | ✅ page 36 | PRD v33 → v36 (Chris Ward, 2026-12-22: Bilal's QA review → v34; Bilal's QA questions 34–39 → v35; our Slack questions on the long M2 list and the 500 limit, Q9 → v36). Diffed with `diffConfluenceContentVersions` 33→36: 14 hunks, matching the three change-log rows. 2 added (S10-R9, S10-N5); 13 reworded (S1-R7, S1-R11, S4-R2, S5-N2, S5-E3, S5-E4, S5-E5, S8-R5, S9-N2, S9-E1, S11-R9, S11-N2, S15-R2); the release-day and out-of-scope lines drop Edit Work Order; three User Feedback Summary rows added; 190 IDs. New Phase 11: S9-E1 (deleting a document refreshes its Ship To tax's flag, D42), S5-N2 (a history version without the customer's address compares with the customer as now, D45), S10-R9 (can't-edit first, the first 10 and "Show all", D44), S10-N5 (the exact message on both refusal paths and a check in Edit Address, D43; counted per D41/Q10) and an S4-R3 gap the code check found (the hint was hidden when nothing was pre-selected, D46). Checked in the code, no build change: S1-R7, S1-R11, S4-R2, S5-E3 (both messages match), S5-E4, S5-E5, S11-R9, S8-R5, S15-R2, S11-N2, S9-N2 (v34 "on labor, parts and shop supplies"). The PRD now says what D40 built (S5-E3 to S5-E5 and S11-R9 reworded, the two messages in S5-E3 and §8). Q9 answered; Q10 and Q11 carried with the user's OK. Audit (page 36): 2 major, 9 minor, all fixed (Section 9's delete line, Q11, D40's stale wording, S9-N2's v34 check recorded, S4-R2's trace, the M2 volume line, D39's key after Nikola's refactor, header version). ADD-2 and ADD-3 proposed by the planners and left out by the user. |

> 🛑 **About to implement this plan? Run it as `/loop /implement <this-file>`.** This plan is meant to be executed by the `/implement` orchestrator inside a `/loop` — that combination is what adds the code-review loop, the Phase 5 runtime gates (migration / compile / smoke / browser-walk), and phase-by-phase hands-off execution. Free-hand implementation skips all of it.
>
> - **Check the readiness stamp under the title first.** If it says ⛔ NOT READY, stop and tell the user: the plan isn't finished, and building it means building on open questions. Implement only a ✅ READY plan, unless the user in this session explicitly tells you to go ahead anyway.
> - **Check the implementation gate.** Ship To is built on Nikola Milosevic's Bill To branch, `origin/SV-12289-bill-to-feature` (PR https://github.com/ShopView/shopview/pull/4807). If #4807 has merged, cut from `develop` instead. If neither holds, stop and say so.
> - **Build only what the plan lists.** Its scope is the PRD plus the signed-off additions in Section 1. Anything else you think should change is a question for the user, not an edit.
> - **However you were handed this** — "implement it", "here's the path, do it", or a single phase — do **not** start editing code directly. Route through `/loop /implement <this-file>` (or `/loop /implement Phase N from <this-file>` for one phase). That *is* "doing the implementation" — just with the gates. Announce that you're routing through `/loop /implement` and proceed; no need to ask.
> - **If you are ALREADY running under `/loop /implement`**, ignore the routing part of this note and continue — you're in the right place. But the `/loop` session is **orchestrator-only**: every code edit, including a one-line review or runtime-gate fix, goes through `be-implementer` / `fe-implementer` (or the matching test-writer). You dispatch, run the runtime gates, and keep this Execution State current, but you never edit code yourself.
> - **If you are a sub-agent** (`be-implementer`, `fe-implementer`, …) without orchestration tools, do **not** invoke `/loop` or `/implement` — that's the orchestrator's job. Execute only the scope you were handed and report back.
> - **Precedence:** only a *live, explicit* user instruction to the contrary wins — if the user in this session says to implement directly or skip the loop, honor that. Being handed just the plan path is **not** such an instruction; absent one, default to `/loop /implement` without asking.

> 🎨 **Design access.** Design files are never copied into the repo or shipped with this plan; open them from the link. The design is a `claude.ai/artifact/<id>` canvas: read it with the claude-artifacts tools (`read_shared_artifact` for the board list, `read_file` with a path such as `project/doc-modern-four.dc.html` for one board — each board is annotated screenshots whose captions state the rule). A `claude.ai/design/p/<projectId>` link would open with **DesignSync** (`ToolSearch` `select:DesignSync`). WebFetch and curl return 403. Project sub-agents (`be-*`, `fe-*`) don't have these tools, so the orchestrator opens the boards a phase cites and passes what it needs into the agent's prompt. Boards by story: address-\* (Stories 3, 4, 10), customer-\* (1, 2), asset-\* (7), wo-\* and ps-\* (5, 6, 12), tax-\* (4, 9), doc-\* (11), report-sales-tax (12).

> 🧪 **Prototype branches are not code.** `origin/SV-13430-ship-to` and `origin/SV-12289-bill-to` are Chris's prototypes, cut from develop on 2026-11-19 (develop was 1,655 commits ahead on 2026-12-04). Read them with `git show` / `git diff` only to see intended UI behavior. Never check them out, port, fix or cite them as existing code.

> ⚡🔒 **Performance and security are top priorities for every phase.** Before writing code, read §9. Every new read path must be paginated or bounded, tenant-scoped, and backed by an index, with no N+1 or per-row fan-out. Every new endpoint must enforce authorization. Where §9 says data is derived or backfilled, keep it up to date on the write paths it lists. When a phase is dispatched, the orchestrator includes the §9 items that phase touches in the implementer's prompt.

---

## 1. Requirements (extracted from PRD)

**Requirement IDs.** The PRD already gives every requirement a stable, story-scoped ID (`S<story>-R<n>`, `-N<n>` for negative cases, `-E<n>` for edge cases). This plan uses those 190 IDs as its requirement set instead of inventing a parallel `FR-xxx` numbering (decision D1). Story *n* maps one-to-one to its Jira story, shown in each heading. The text below is the PRD's, verbatim, without the Design lines (see the 🎨 note).

**Non-functional requirements.** The PRD has no NFR IDs, and this plan introduces none. The performance, security and rollback rules it follows are build decisions (Section 3, Section 9), not new requirements.

#### Story 1 (SV-13627): Ship To in New Customer and Edit Customer
As an office manager, I want to keep a customer's Ship To addresses and its default where I set every other customer setting, so that new jobs start at the right address.

**Form factor:** Desktop only by rule: this is a customer settings window.

**Prerequisites:**

- 'Customers → Create & Edit'.

**Requirements:**

- **S1-R1:** New Customer and Edit Customer show a searchable "Ship To" field after "Bill Invoices To" and before Sales Representative, reading "This customer" until a saved address is picked.
- **S1-R2:** Edit Customer shows the help line "New work orders and part sales ship to this address. Existing ones don't change." under the field.
- **S1-R3:** The field's list is the picker in Story 6, ending with "Add Address".
- **S1-R4:** Picking a saved address makes it the customer's default when the window is saved; picking the customer's own row ("This customer") clears the default.
- **S1-R5:** Saving a default applies only to work orders and part sales created afterwards.
- **S1-R6:** Every saved-address change in New Customer and Edit Customer (Add Address, an edit from a row's edit icon, Delete in Edit Address, a copy of another customer's address) is held and saved only with the window's Save.
- **S1-R7:** The close X discards every held change; nothing is saved.
- **S1-R8:** Editing an address that Open documents use still asks M2 (Story 10) in Edit Address; the answer is applied at the window's Save.
- **S1-R9:** If the customer's own save fails, the held addresses it created are removed again; nothing is half saved.
- **S1-R10:** A new saved address is never the default until it is picked.
- **S1-R11:** The close X or Escape closes New Customer, Edit Customer and New Work Order at once when nothing changed, held Ship To changes included; with a change, it asks "Are you sure you want to close this dialog?" first.

**Negative Cases:**

- **S1-N1:** Without 'Customers → Create & Edit', New Customer and Edit Customer do not open from the Customers pages, as today; where New Customer opens from New Work Order or New Part Sale, it opens as today with the Ship To field hidden.
- **S1-N2:** On Counter Sale, Edit Customer shows no Ship To field; Counter Sale keeps no saved addresses.
- **S1-N3:** New Customer shows no help line.

**Error Handling:**

- Saving a Ship To address on Counter Sale is refused with "Counter Sale has no saved Ship To addresses. Type a one-off Ship To on the document instead."
- If a save fails, the app's standard error toast shows and the window stays open.

#### Story 2 (SV-13628): Default Ship To on the customer page
As an office manager, I want to see and change a customer's default Ship To from its page, so that I don't have to open Edit Customer.

**Form factor:** Desktop only by rule: this is a customer settings surface.

**Prerequisites:**

- The user can view the customer.
- To change the default: 'Customers → Create & Edit'.

**Requirements:**

- **S2-R1:** When the customer has a default Ship To, the customer page left card shows "Ship To" with the address as one joined line: name · street \[Address 2\] · city, State/Province ZIP/Postal (Address 2 only when filled). A long line wraps inside the card; it is never cut off.
- **S2-R2:** Users who may change it see "Change" on its own line under the address, on a computer and on a phone; it opens a window titled "Ship To".
- **S2-R3:** The window shows the help line "New work orders and part sales for \[customer\] will ship to this address. Existing ones don't change." above the field.
- **S2-R4:** The window has the Ship To field from Story 1 and a "Save" button.
- **S2-R5:** Saving sets the picked default, or clears it for "This customer"; the window closes and the card reloads, with no toast.
- **S2-R6:** Address changes made in this window are held and saved only with its Save, as in Edit Customer (S1-R6 to S1-R8); closing without Save discards them.
- **S2-R7:** The close X, "Cancel" or Escape closes the window at once when nothing changed; with a new pick or a held address change, it asks "Are you sure you want to close this dialog?" first.

**Negative Cases:**

- **S2-N1:** A customer with no default Ship To shows no "Ship To" line on the card; the default is set in Edit Customer (Story 1).
- **S2-N2:** Without 'Customers → Create & Edit', "Change" is hidden; the line still shows.
- **S2-N3:** On Counter Sale, no line and no "Change" show.

**Error Handling:**

- If saving fails, the app's standard error toast shows and the window stays open.

#### Story 3 (SV-13629): Add Address and Edit Address window
As a service writer, I want to enter a Ship To address in the same window I use for customer addresses, so that I don't have to learn a new form.

**Form factor:** Mobile-optimized: one column on phones; the footer buttons stack full width; no hover-only control.

**Prerequisites:**

- The window is opened from "Add Address" or an address row's edit icon (Stories 1, 5, 6, 7).

**Requirements:**

- **S3-R1:** The window is titled "Add Address" for a new address and "Edit Address" for an existing one, with a close X in its header.
- **S3-R2:** Fields, in order: Name \*, Address 1 \*, City \* beside ZIP/Postal Code \*, State/Province \* beside Country, Contact Phone, Taxes.
- **S3-R3:** An empty Address 2 is hidden behind a + beside Address 1 (tooltip "Add Address 2"); an x beside a shown Address 2 (tooltip "Remove Address 2") clears and hides it.
- **S3-R4:** An address with Address 2 filled opens with Address 2 showing.
- **S3-R5:** Country lists every country of the app's list, with Canada, then United States, then a divider, then the rest A to Z; typing searches all of them.
- **S3-R6:** An existing address keeps its own country; a new address starts as S3-R19 says.
- **S3-R7:** For a country with a State/Province list, State/Province is a searchable pick from that list and required.
- **S3-R8:** For a country without a list, State/Province is free text and optional.
- **S3-R9:** ZIP/Postal Code is always required. Canada must read A1A 1A1 and the United States 12345 or 12345-6789; other countries have no format check.
- **S3-R10:** On leaving the field, a Canadian code is shown in capitals with one space (t2c4m5 reads T2C 4M5) and a nine-digit US code with a hyphen.
- **S3-R11:** Contact Phone is optional and uses the app's phone format for Canada, the United States, New Zealand and Australia; any other country keeps the digits as typed.
- **S3-R12:** Typing in Country after a country is picked starts a new search. This applies to every window that uses the shared country picker.
- **S3-R13:** Address 1 offers address suggestions near the shop's location; picking one fills Address 1, City, State/Province, ZIP/Postal Code and Country, and Name when empty. In Edit Address, Name offers the same suggestions; in Add Address, Name suggests other customers' addresses instead (Story 6).
- **S3-R14:** The footer shows "Cancel" and "Save". Editing a saved address the user may delete, or an address held in the asset window, adds a red "Delete" at the bottom left.
- **S3-R15:** "Delete" asks "Are you sure you want to delete the Ship To address "\[name\]"? Documents that already use it keep it." before deleting.
- **S3-R16:** The close X, "Cancel" or Escape closes at once when nothing changed; with a change, it asks "Are you sure you want to close this dialog?" first. Clicking outside the window never closes it.
- **S3-R17:** Saving an address whose street, Address 2, city, State/Province and ZIP/Postal match the customer's own address (the S5-N6 rule) shows "This is the customer's own address. Use This customer instead?" with "Keep This Address" and "Use This Customer".
- **S3-R18:** "Use This Customer" sets the field to "This customer" and closes; "Keep This Address" saves the address as typed.
- **S3-R19:** A new address's Country starts as the customer's country, else the location's country. In New Customer, the customer's country is the Country chosen in that window so far. Picking a suggestion (Story 6) fills the suggestion's country instead.

**Negative Cases:**

- **S3-N1:** A missing required field shows "Required" under it and nothing is saved.
- **S3-N2:** A ZIP/Postal Code of the wrong shape shows "Enter a valid ZIP code" (United States) or "Enter a valid postal code" (Canada) under it.
- **S3-N3:** An address whose street, city and ZIP/Postal match another saved address of this customer shows "Already saved as \[name\]" under Address 1 and is not saved.
- **S3-N4:** Matching ignores capitals and extra spaces, and every space in ZIP/Postal.
- **S3-N5:** Editing a document's one-off address (from its row's edit icon) shows no "Delete".
- **S3-N6:** A Name that another saved address of this customer already has shows "Name already used" under Name and is not saved. Matching ignores capitals and extra spaces (S3-N4). An address added but held until the window's Save (S1-R6, S7-R5) counts as one of the customer's addresses and is checked when it is added; a one-off address (S5-R5) may use any Name. The window's list as it stands is what counts: a held delete or rename frees the old Name at once, and Save applies it before the new address.

**Edge Cases:**

- **S3-E1:** An address saved before these checks with a State/Province outside its country's list opens with State/Province empty and must be picked again before saving.
- **S3-E2:** An address saved without a country opens in Canada or the United States when its State/Province or ZIP/Postal shape says so.

**Error Handling:**

- The server refuses the same rules with "Enter the Ship To name, Address 1, City, State/Province and ZIP/Postal.", "Choose a country.", "Choose a State/Province in the chosen country.", "Enter a valid ZIP code", "Enter a valid postal code", "Already saved as \[name\]" and "Name already used"; the message shows in the window in red and the window stays open.

#### Story 4 (SV-13630): Tax on a Ship To address
As an owner, I want each Ship To address to carry the tax that applies there, so that the right tax comes with the address.

**Form factor:** Mobile-optimized: the same window as Story 3.

**Prerequisites:**

- The Add Address or Edit Address window is open (Story 3).
- To set or change the tax: 'Work orders → Create & Edit'.

**Requirements:**

- **S4-R1:** "Taxes" lists "Default Tax Settings" first, then the organization's taxes as "\[tax name\] (\[total rate\]%)". "Default Tax Settings" means no Ship To tax.
- **S4-R2:** When the same street, city and ZIP/Postal (ignoring capitals and extra spaces, and every space in ZIP/Postal) is the Ship To of a work order, estimate or part sale in the organization with a Ship To tax that still exists, the most recently updated one's tax is pre-selected in Add Address, only if no tax is picked yet. In Edit Address a saved "Default Tax Settings" counts as a choice: it is kept, and only the hint shows.
- **S4-R3:** When the same ZIP/Postal was the Ship To ZIP/Postal of a document with a Ship To tax on another street, a gray hint "Used before in \[ZIP/Postal\]: \[tax\]" shows under Taxes; nothing is selected. The hint never shows when its tax is the one S4-R2 pre-selected.

**Negative Cases:**

- **S4-N1:** Without 'Work orders → Create & Edit', Taxes is disabled: no tax is pre-selected (S4-R2), the S4-R3 hint does not show, and the user cannot set or change a tax; saving other changes to an address that already has a tax keeps that tax.
- **S4-N2:** A tax deleted in Settings is never listed; an address that held it shows "Default Tax Settings".

**Error Handling:**

- Setting a tax without the permission is refused with "You need permission to change a work order's tax to set the tax on a Ship To."
- Saving a tax deleted meanwhile is refused with "That tax no longer exists. Choose another tax."

#### Story 5 (SV-13631): Ship To on the work order and part sale Customer card
As a service writer, I want to pick where the work is done on the Customer card, so that the document prints that address and takes its tax.

**Form factor:** Mobile-optimized: the same Customer card on phones; the field is a standard searchable select with no hover-only control.

**Prerequisites:**

- The work order, estimate or part sale is Open.
- Work order or estimate: 'Work orders → Create & Edit'. Part sale: 'Part sales → Create & Edit' or 'Work orders → Create & Edit'.

**Requirements:**

- **S5-R1:** The card's expanded section shows a "Ship To" field under Bill To.
- **S5-R2:** The field reads "This customer", or the Ship To's name with a hint line under it: street, city.
- **S5-R3:** The list is the picker in Story 6. Picking a saved address or the customer's own row saves at once.
- **S5-R4:** "Add Address" opens the window in Story 3 with "Save to this customer's Ship To addresses", ticked by default.
- **S5-R5:** Ticked, the address is saved to the customer and used on this document; unticked, it is a one-off for this document only.
- **S5-R6:** A document's one-off address (typed, or the copy of a saved address deleted since) is listed right after the customer's row: name, "\[City\], \[State/Province\] · \[tax\]", a check mark and an edit icon.
- **S5-R7:** The one-off row's edit icon opens Edit Address, which fixes the address on this document only.
- **S5-R8:** Users with 'Customers → Create & Edit' see an edit icon on each saved address; Delete is in that address's Edit Address window.
- **S5-R9:** On the Customer card, adding, editing or deleting a saved address saves at once.
- **S5-R10:** A one-off address that matches a saved address of this customer is refused with "Already saved as \[name\]".
- **S5-R11:** The field takes typing like Bill To: Backspace clears the shown text and typing narrows the saved addresses by name, street or city.

**Negative Cases:**

- **S5-N1:** Users without the permission see the field only when the Ship To differs from the customer's own address, read-only with its hint line.
- **S5-N2:** In history mode the field is read-only and shown only when it differs from the customer's own address. A saved version that does not hold the customer's address is compared with the customer's address as it is now.
- **S5-N3:** When Invoiced, the field is read-only; M1 shows as its tooltip on hover and as an error toast on click or tap.
- **S5-N4:** Without 'Customers → Create & Edit', "Add Address" makes a one-off only and saved addresses show no edit icon; the document's one-off row keeps its edit icon (S5-R7).
- **S5-N5:** On Counter Sale, "Add Address" makes a one-off only.
- **S5-N6:** A Ship To whose street, Address 2, city, State/Province and ZIP/Postal match the customer's own (ignoring capitals, commas and extra spaces, and every space in ZIP/Postal) counts as not different (S5-N1); the printed documents (S11-N2) and the Print Work Order printout (S11-R9) use the same rule.

**Edge Cases:**

- **S5-E1:** A document whose saved address was later deleted keeps its copy, listed as its one-off row (S5-R6).
- **S5-E2:** If the document is invoiced while the page is open, a change is refused with M1.
- **S5-E3:** While a Ship To change is saving, Create Invoice can't be used; once it finishes, the invoice takes the newly picked Ship To and its tax. Continue in the "Discount exceeds subtotal" window waits for the save, then creates the invoice. If the Ship To change could not be saved, no invoice is created and the message reads "Invoice not created. The Ship To change could not be saved." If the change is waiting for a connection, no invoice is created and the message reads "Invoice not created. The Ship To change is waiting for a connection." If the invoice itself cannot be created, the app's standard error message shows.
- **S5-E4:** While a Ship To change is saving, the Ship To field can't be used. A second Ship To can be picked once the first has saved: the field, the tax and the printouts then show the second address. A tax toast shows for each pick that moves the tax; the last one names the final tax.
- **S5-E5:** The Edit Address window stays open until the edit has saved, so the address can only be picked after that. When a saved address edited on the Customer card (S5-R9) is picked, the work order takes the edited address and its tax, the tax toast names the new tax, and a reload shows the same. If that cannot happen, a message says why.

**Error Handling:**

- If a save fails, the app's standard error toast shows and the field keeps its previous value.

#### Story 6 (SV-13632): The Ship To picker and copying another customer's address
As a service writer, I want one list with this customer's addresses, and another customer's address suggested as I type a name, so that I rarely type an address.

**Form factor:** Mobile-optimized: a standard dropdown; tap does what click does.

**Prerequisites:**

- The Ship To field is editable in Stories 1, 2, 5 or 7.

**Requirements:**

- **S6-R1:** The list shows the customer's name with "This customer" under it, the document's one-off address when it has one (S5-R6), then the saved addresses, then a divider and "Add Address" last.
- **S6-R2:** Each saved address shows its name, and under it "\[City\], \[State/Province\] · \[tax\]", e.g. "Kelowna, BC · HST BC (12%)". With no tax ("Default Tax Settings") the line is "\[City\], \[State/Province\]" alone, e.g. "Kelowna, BC". Canada and the United States use the two-letter code. On the work order and part sale card the list is 320px wide; a long name ends in "…" and the line under it wraps, so the tax always shows.
- **S6-R3:** The current pick shows a check mark.
- **S6-R4:** In the Add Address window (Story 3 and Story 5), typing in Name suggests other customers' addresses under the field, headed "From other customers". Nothing else in the window changes; Name still takes any text.
- **S6-R5:** Suggestions appear once at least three characters other than spaces are typed, 250 milliseconds after typing stops. With fewer, or no match, nothing shows.
- **S6-R6:** A customer matches when the typed text matches the start of a word in its name, or the start of the whole name, ignoring capitals. A word starts at the beginning of the name or after a space, hyphen, slash, ampersand, comma, period or opening parenthesis. Streets and cities are not searched. This customer is never suggested.
- **S6-R7:** At most 5 suggestions show: customers A to Z, each customer's main address first, then its saved addresses by name.
- **S6-R8:** Each suggestion has two lines. Line 1: the customer's name in bold, followed by " · \[saved address name\]" for a saved address; a long line 1 ends in "…". Line 2, in gray: "\[street\], \[city\], \[State/Province\]" (Canada and the United States use the two-letter code), then " · Tax: \[tax\]" when it has one; line 2 wraps and is never cut off.
- **S6-R9:** Picking a suggestion fills every field from it, and the saved address's tax when it has one; a customer's main address brings no tax. Name becomes the customer's name for a main address, or the saved address's name. Every field stays editable before Save.
- **S6-R10:** Save follows the window's own rules: on a document the address is a one-off unless "Save to this customer's Ship To addresses" is ticked; in the customer or asset window it is held as a new saved address of this customer and saved with that window's Save.
- **S6-R11:** The other customer never changes and nothing links the two customers.
- **S6-R12:** After a pick, a gray line under Name reads "Copied from \[customer\]. Edit anything; \[customer\] won't change." until the window closes or Name is cleared.
- **S6-R13:** Nothing is highlighted when the suggestions open. Enter, Tab or moving to another field keeps what was typed and closes them; Arrow Down or Arrow Up highlights a suggestion and Enter picks it; a click picks it; Escape closes the suggestions, not the window.
- **S6-R14:** The suggestions show only in Add Address, never in Edit Address.

**Negative Cases:**

- **S6-N1:** No address of this customer (its main address or any of its saved addresses) and no address of the walk-in Counter Sale customer is ever suggested, nor a main address with no street, nor another customer's address at the same street, city and ZIP/Postal (matched as S3-N4 says) as an address this customer already has.
- **S6-N2:** A main address with no ZIP/Postal, or with a State/Province outside its country's list, is not listed.
- **S6-N3:** Without 'Work orders → Create & Edit', the copy brings no tax.
- **S6-N4:** "Add Address" is hidden where the user may not add an address (the asset window without 'Customers → Create & Edit').
- **S6-N5:** Only customers of the same organization are ever suggested.

**Error Handling:**

- If the suggestions cannot load, nothing shows and Name keeps working as a plain field.

#### Story 7 (SV-13633): Ship To on the asset
As a service writer, I want an asset to remember the site it is serviced at, so that new work orders for it start there.

**Form factor:** Desktop only by rule: the asset window is a settings window.

**Prerequisites:**

- The user can open New Asset or Edit Asset, as today.
- To add an address ("Add Address") or edit an unsaved one: 'Customers → Create & Edit'.

**Requirements:**

- **S7-R1:** New Asset and Edit Asset show a "Ship To" field, reading "This customer" until one of the customer's saved addresses is picked.
- **S7-R1a:** Anyone who can edit the asset can pick from the customer's saved addresses.
- **S7-R2:** The help line under it reads "New work orders and part sales with this asset ship to this address. Existing ones don't change."
- **S7-R3:** The customer's row reads its name with "This customer" under it, or "This customer · \[default name\]" when the customer has a default Ship To.
- **S7-R4:** The asset only points at a saved address of the customer it is created or edited under; it never holds an address of its own.
- **S7-R5:** "Add Address" holds a new address for the customer, including a copy of another customer's (Story 6), and points the asset at it; both are saved only with the asset's Save.
- **S7-R6:** Until Save, a held address shows an edit icon that opens Edit Address, with "Delete"; the customer's saved addresses are edited in Edit Customer, not here.
- **S7-R7:** If the asset's save fails, the held addresses created for it are removed again.
- **S7-R8:** The asset page shows "Ship To: \[name\]" in the asset's details, after Drivetrain, when the asset has one for that customer.
- **S7-R9:** Deleting the saved address puts every asset that pointed at it back on "This customer".
- **S7-R10:** A VIN change with no merge keeps the asset's Ship To. Merging two assets of one customer keeps the kept asset's Ship To; it takes the merged asset's only when it has none. This holds on all three merges: Merge on the asset page, editing an asset's VIN to one another asset has, and changing the VIN on a work order. When a VIN is changed to one another asset of the customer has, the asset that already had the VIN is kept and the edited asset is merged into it.

**Negative Cases:**

- **S7-N1:** The field is hidden when the customer has no saved addresses, the asset has no Ship To and the user lacks 'Customers → Create & Edit'.
- **S7-N2:** Without 'Customers → Create & Edit', "Add Address" and the edit icon on unsaved rows are absent, and the server refuses adding an address.
- **S7-N3:** An asset moved to another customer has no Ship To for the new customer.
- **S7-N4:** Changing an asset's Ship To never changes an existing document.

**Error Handling:**

- Pointing an asset at another customer's address is refused with "Choose one of this customer's saved Ship To addresses, or This customer."

#### Story 8 (SV-13634): Which Ship To a new document starts with
As a service writer, I want a new work order or part sale to start at the right site without a click, so that I only change it when the job is somewhere else.

**Form factor:** Mobile-optimized: no new controls.

**Prerequisites:**

- A work order, estimate or part sale is created, or its customer is changed.

**Requirements:**

- **S8-R1:** A new document with an asset takes the asset's Ship To for that customer, else the customer's default, else "This customer".
- **S8-R2:** A new document without an asset takes the customer's default, else "This customer".
- **S8-R3:** A default filled in this way brings its tax.
- **S8-R4:** Changing an Open document to a different customer resets the Ship To to the new customer's default, else "This customer", with the tax rule in S8-R3. Changing only the contact keeps the Ship To and its tax.
- **S8-R5:** Splitting a work order, splitting a part sale, or reopening a paid work order onto a new one copies the parent's Ship To and its tax; no default applies. If that tax was deleted since, the new document has no Ship To tax and its tax falls back as in S9-R3, with no message and no extra Work Order Log entry. A tax picked by hand on the parent is not copied, as today: the new document takes the copied Ship To's tax. The same applies when an invoice is reversed after its Ship To's tax was deleted (S9-E1): the work order keeps its Ship To, and its tax falls back as in S9-R3, with no message and no extra Work Order Log entry.
- **S8-R6:** New Work Order and New Part Sale show no Ship To; it shows on the Customer card after creation.
- **S8-R7:** S8-R1 to S8-R3 apply to every way a document is created: New Work Order (including from an appointment), from Maintenance, from Inspections, and New Part Sale.
- **S8-R8:** An estimate is a new work order in Estimate status and follows the same rules.
- **S8-R9:** A work order created through the Public API takes the same default as New Work Order (S8-R1 to S8-R3); no Public API path creates a part sale. The Public API neither returns nor sets a Ship To (S15-R2).
- **S8-R10:** Change Customer re-defaults from the new customer, never from the asset (S8-R4).

**Negative Cases:**

- **S8-N1:** Changing a customer's default, an asset's Ship To or a saved address never changes an existing document (Story 10 is the only way).
- **S8-N2:** Change Customer on an Invoiced document keeps its Ship To.
- **S8-N3:** A default whose tax was deleted brings no tax.

#### Story 9 (SV-13635): Ship To and the document's tax
As an owner, I want the tax to follow a Ship To I pick, so that the invoice charges the tax that applies there.

**Form factor:** Mobile-optimized: no new controls; the message is a toast.

**Prerequisites:**

- The document is Open.

**Requirements:**

- **S9-R1:** Picking a saved address by hand applies its tax.
- **S9-R2:** A one-off address, or a copy of another customer's address, applies the tax chosen with it.
- **S9-R3:** The document's tax is, in order: a manual tax change on the document, the customer's own tax when it charges nothing (S9-N2), the Ship To's tax (S9-R8), the customer's tax, then the location's tax, then the organization's default tax. The manual, customer, location and organization steps work as today; the charges-nothing step and the Ship To step are new.
- **S9-R4:** When a Ship To change applies that Ship To's own tax and the document's tax changes, a success toast reads "Tax changed to \[tax name\] (\[rate\]%)." and fades on its own.
- **S9-R5:** When the tax falls back (picking "This customer" or a Ship To with no tax of its own) and the document's tax changes, the toast reads "Tax changed back to your usual tax."
- **S9-R6:** "This customer" removes the Ship To's tax; the tax falls back as in S9-R3.
- **S9-R7:** Deposits are not touched; only the balance moves.
- **S9-R8:** When the Ship To's tax applies, it uses its own Tax Labor, Tax Parts and Tax Shop Supplies settings, except that anything turned off for the customer stays untaxed. Turned off means the setting is on in the customer's own tax and off on the customer. A setting that is off in both is not turned off for the customer, so the Ship To's tax decides it. Example: the customer's own tax charges labor and the customer has Tax Labor off, so labor stays untaxed at every Ship To.

**Negative Cases:**

- **S9-N1:** A document whose tax was changed by hand keeps that tax whatever the Ship To.
- **S9-N2:** A customer whose own tax charges nothing on labor, parts and shop supplies keeps their own tax whatever the Ship To, so they are taxed exactly as they are without a Ship To. That is a customer whose own tax is Exempt, or has a total rate of 0% under any name, or who has Tax Labor, Tax Parts and Tax Shop Supplies all off. A customer with no tax of their own is not included. A fee or discount is taxed or not as set on that fee or discount, as today: a taxable fee on a customer with Tax Labor, Tax Parts and Tax Shop Supplies all off is still taxed at the customer’s own tax (customer tax 5%, Ship To tax 0%, $100 taxable fee: tax $5.00).
- **S9-N3:** A Ship To with no tax ("Default Tax Settings") has no tax of its own: picking it removes the previous Ship To's tax, and the tax falls back as in S9-R6 (toast S9-R5).
- **S9-N4:** A Ship To change that leaves the document's tax the same shows no toast.
- **S9-N5:** Change Customer resetting the Ship To (S8-R4) shows no toast, even when the tax changes; the Work Order Log records it (S12-R3).

**Edge Cases:**

- **S9-E1:** A tax used by an Open document's Ship To counts as in use and cannot be deleted in Settings. Once no Open document uses it, for example right after the only one is deleted, it can be deleted straight away. Once the document is Invoiced, its Ship To no longer blocks deleting the tax; the invoice keeps the tax it was created with.

#### Story 10 (SV-13636): Editing or deleting a saved address that documents use
As an office manager, I want to choose whether a corrected address reaches the open jobs that use it, so that nothing changes behind my back.

**Form factor:** Desktop only by rule: address book maintenance.

**Prerequisites:**

- 'Customers → Create & Edit'.
- The saved address is used by at least one Open document in any location of the organization.

**Requirements:**

- **S10-R1:** Saving an edit asks M2, listing each document as "Work order \[number\]", "Estimate \[number\]" or "Part sale \[number\]".
- **S10-R2:** The window shows "Invoiced documents never change." under the list.
- **S10-R3:** "Just The Saved Address" saves only the address; documents keep their copy.
- **S10-R4:** "Update All" also updates every listed document the user may edit, in one save.
- **S10-R5:** On an updated document, the tax follows the address only when the document's Ship To tax was the address's old tax.
- **S10-R6:** Each updated document gets its Work Order Log entries (Story 12).
- **S10-R7:** Deleting a saved address never changes a document; each keeps its copy.
- **S10-R8:** Deleting the customer's default leaves the customer with no default.
- **S10-R9:** The list shows documents the user can't edit first. With more than 10 documents, it shows the first 10, then a blue "Show all" link that lists every document; the list scrolls inside the window and the buttons stay in view.

**Negative Cases:**

- **S10-N1:** A document the user may not edit, or at a location the user cannot access, is listed with "(you can't edit it, so it keeps the old address)" and is skipped.
- **S10-N2:** When no listed document can be edited, "Update All" is hidden.
- **S10-N3:** With no Open document using the address, the edit saves without asking.
- **S10-N4:** Deleting a customer removes its saved addresses: they are never suggested under "From other customers", and documents that used them keep their copies.
- **S10-N5:** "Update All" changes at most 500 documents in one save. When more than 500 Open documents use the address, the save is refused, nothing changes, and the window shows "Update All can change up to 500 documents at once. Choose Just The Saved Address."

#### Story 11 (SV-13637): Ship To on printed documents
As a customer's accounts clerk, I want the document to say where the work was done or the parts went, so that I can match it to the site.

**Form factor:** Desktop only by rule: printed and PDF documents.

**Prerequisites:**

- The document has a Ship To whose address differs from the Customer block's and the Bill To's address.

**Requirements:**

- **S11-R1:** The address row prints at most three blocks, ordered Customer, Bill To, Ship To, Remit Payment To; when all four are needed, S11-R5 applies (Bill To S8-R1).
- **S11-R2:** The Ship To block is headed "Ship To" and prints its name, street, Address 2 when filled, "City, State/Province ZIP/Postal" and the phone when filled, one per line. The ZIP/Postal never breaks and always stays on the same line as the State/Province; a long city line breaks only before the State/Province (e.g. "Kelowna," / "British Columbia V1X 7K5"). The Bill To block follows the same rule.
- **S11-R3:** Modern design: Ship To is its own white box with rounded corners and a thin gray border, like the Bill To block.
- **S11-R4:** Modern design: when a Ship To prints, Bill To and Remit Payment To print as separate boxes instead of today's joined box.
- **S11-R5:** When a fourth block would be needed (Customer, Bill To, Ship To and Remit Payment To), Ship To prints as a full-width banner under the row: name · street · city line · phone, on both designs, on one line unless it is too long, then wrapping onto a second.
- **S11-R6:** Legacy design and batch invoice: Ship To is added to the row; with three blocks the middle block's text is centered (Bill To S8-R6).
- **S11-R7:** Applies to the modern and legacy invoice and estimate, the part sale invoice, the batch invoice, the credit memo and the part sale credit. A $0 invoice prints it like any invoice.
- **S11-R8:** A credit prints its original invoice's Ship To.
- **S11-R9:** The Print Work Order printout shows a "Ship To" row after Company, only when a Ship To is set and it differs from the customer's own address (S5-N6): the address as one line. One that matches only the Bill To still prints, because this printout shows no Bill To. In the printout's header every label stays on one line and a long value wraps beside it, with or without a Ship To. While a Ship To change is saving, Print Work Order can't be used; once it finishes, the printout shows the newly picked Ship To.
- **S11-R10:** An invoice prints the Ship To it was created with; an estimate prints the current one.

**Negative Cases:**

- **S11-N1:** A document with "This customer" prints exactly as without Ship To.
- **S11-N2:** A Ship To whose street, Address 2, city, State/Province and ZIP/Postal match the Customer block's or the Bill To's (ignoring capitals, commas and extra spaces, and every space in ZIP/Postal) prints no block. A credit prints neither block, only Credit To, so a credit's Ship To is compared with its Credit To.
- **S11-N3:** On the legacy design no existing block is moved, hidden or relabeled.
- **S11-N4:** Statements, purchase orders and invoices created before release never print a Ship To.

#### Story 12 (SV-13638): Work Order Log and Sales Tax report
As an owner, I want to see when a Ship To changed and which invoices were for jobs where, so that I can explain the tax.

**Form factor:** Desktop only by rule: a log and a detailed report.

**Prerequisites:**

- None beyond today's access to the Work Order Log and the Sales Tax report.

**Requirements:**

- **S12-R1:** Every Ship To change writes one Work Order Log entry "Ship To changed" showing "\[old\] → \[new\]", where each side is "\[name\] · \[street\] \[Address 2\] · \[City\], \[State/Province\] \[ZIP/Postal\]" or "This customer". The log's search finds the entry by "Ship To" or a word of either address.
- **S12-R2:** A Ship To change that moves the tax also writes the tax change entry a manual tax change writes.
- **S12-R3:** Change Customer resetting the Ship To writes the same entries. When the tax moves, one tax change entry covers the whole change, from the tax before Change Customer to the tax after, including any part caused by the new customer's own tax. When the Ship To does not change, Change Customer writes no tax change entry, as today.
- **S12-R4:** The Sales Tax report's invoice list and its export gain a "Ship To" column right after Customer: "\[City\], \[State/Province full name\]" of the invoice's Ship To (e.g. "Kelowna, British Columbia"), blank when it has none, sortable. The list keeps its rows as today: invoice rows, and the row for an earlier invoice with a credit applied or reversed in the period. That credit row shows a blank Ship To. In the export, every column from Labor Total on moves one place right. The report's search still finds invoices by invoice number and customer name only; it does not search the Ship To.

**Negative Cases:**

- **S12-N1:** Saving the same Ship To again writes nothing.
- **S12-N2:** "Ship To" is blank on invoices without one.

#### Story 13 (SV-13639): QuickBooks sync
As an owner, I want QuickBooks to show where the order went, so that QuickBooks matches the invoice the customer got.

**Form factor:** Desktop only by rule: no screen.

**Trigger:** When an invoice with a Ship To is created (S11-R10), or a credit is issued from one (S11-R8).

**Prerequisites:**

- The QuickBooks Online integration is connected.

**Requirements:**

- **S13-R1:** The invoice is sent with its Ship To as the QuickBooks shipping address: street, Address 2, city, State/Province by full name, ZIP/Postal and country.
- **S13-R2:** A credit sent to QuickBooks as a credit memo, including a part sale credit, carries its original invoice's Ship To. A credit refunded as a refund receipt is sent as today, with no shipping address.
- **S13-R3:** The tax code and tax amount sent are the invoice's own tax, worked out by ShopView as in Story 9; the shipping address never changes ShopView's tax.

  **S13-R4:** In a QuickBooks company with Automated Sales Tax on, QuickBooks keeps ShopView's tax total. It only splits that total across the tax agencies of the shipping address, or of the customer's address when none is sent.

  **S13-R5:** A Ship To in a state where that QuickBooks company does not collect tax keeps ShopView's tax total; QuickBooks files it under its "Out of scope" tax agency.

**Negative Cases:**

- **S13-N1:** With "This customer", no shipping address is sent, as today; QuickBooks may fill in the QuickBooks customer's own shipping address, as it does today.
- **S13-N2:** If QuickBooks is not connected, nothing is sent and invoicing works as without the integration.
- **S13-N3:** Invoices created before release are not re-sent.

**Error Handling:**

- A failed sync follows today's failure path (the Unexported report).

#### Story 14 (SV-13640): AccountingHub
As an owner, I want AccountingHub to keep working exactly as today, so that the books do not move because of Ship To.

**Form factor:** Desktop only by rule: no screen in ShopView.

**Trigger:** When an invoice is created (S11-R10).

**Requirements:**

- **S14-R1:** What AccountingHub receives keeps its current format and fields; no Ship To address is sent.
- **S14-R2:** When a Ship To set the invoice's tax, the invoice arrives with that tax, as it does today after a manual tax change.
- **S14-R3:** Ship To needs no AccountingHub change and no AccountingHub sign-off.

**Negative Cases:**

- **S14-N1:** An invoice with "This customer" reaches AccountingHub exactly as today.
- **S14-N2:** AccountingHub manual invoices have no Ship To.

#### Story 15 (SV-13641): Customer portal and Public API
As an owner, I want the portal and our API users to stay right, so that nothing downstream breaks.

**Form factor:** Desktop only by rule: integrations.

**Trigger:** When an invoice with a Ship To is created (S11-R10).

**Requirements:**

- **S15-R1:** The invoice data the customer portal reads includes the invoice's Ship To, read-only. The portal's invoice page shows the printed invoice, so it includes the Ship To when the invoice prints one. A Ship To field or column of its own in the portal is out of scope (portal follow-up).
- **S15-R2:** The Public API neither returns nor sets a Ship To. Changing an Open document's customer through the Public API resets its Ship To, as any customer change does (S8-R4).
- **S15-R3:** Updating an asset through the Public API never changes the asset's Ship To.

**Negative Cases:**

- **S15-N1:** Portal users can never set or change a Ship To.

### Release day (PRD §2, verbatim)

Nothing is migrated. No customer has a saved Ship To address and every existing document is "This customer", so every document, total, tax, report and QuickBooks invoice matches the day before. Ship To has no feature flag. These are the only changes a shop can see on release day:

- Users who can change a work order's or part sale's customer see a "Ship To" field reading "This customer" on every work order and part sale Customer card, under Bill To (Story 5).
- Users with 'Customers → Create & Edit' see a "Ship To" field in New Customer and Edit Customer, after "Bill Invoices To" (Story 1).
- Users with 'Customers → Create & Edit' see a "Ship To" field in New Asset and Edit Asset (Story 7).
- The Sales Tax report's invoice list and its export gain a "Ship To" column after Customer, blank on every invoice. In the export, every column from Labor Total on moves one place right (Story 12).
- The Print Work Order header keeps each label on one line and wraps long values beside it, on every work order, with or without a Ship To (S11-R9).
- In every window that uses the shared country picker (Customer, Vendor, Location, Remit To address, Organization, IBS Remit To), typing after a country is picked starts a new search instead of adding to the picked name (S3-R12).
- New Customer, Edit Customer and New Work Order no longer ask "Are you sure you want to close this dialog?" when nothing changed; the close X, "Cancel" or Escape closes them at once. With a change they still ask (S1-R11).

### State by action (PRD §2, verbatim)

| **Action** | **Open** | **Invoiced** | **History mode** |
| --- | --- | --- | --- |
| Pick, add, copy or clear the Ship To | Allowed (Story 5) | Read-only, M1 tooltip | Read-only, shown only when it differs from the customer |
| Edit a saved address the document uses | The document changes only with "Update All" (Story 10) | Never changes | Never changes |
| Delete a saved address the document uses | The document keeps its copy | Keeps its copy | Keeps its copy |
| Change Customer | Ship To resets to the new customer's default, else "This customer" (S8-R4) | Keeps its Ship To | n/a |
| Create the invoice | The invoice keeps a copy of the Ship To | n/a | n/a |
| Reverse the invoice | n/a | The work order is Open again; the Ship To is changeable again | n/a |
| Split, or reopen a paid work order onto a new one | The new document copies the Ship To and its tax | Reopen copies the Ship To and its tax | n/a |

### User Feedback Summary (PRD §8, verbatim)

Toasts fade on their own. Server refusals show as the app's standard error toast unless the table says otherwise. Buttons are listed as they render (Title Case).

| **Id** | **Trigger** | **Message** | **Behavior** |
| --- | --- | --- | --- |
| M1 | Change the Ship To on an Invoiced document | "This document is invoiced, so its Ship To can no longer change." | Field tooltip; server refusal |
| M2 | Save an edit to a saved address used by Open documents | "\[N\] open \[kind\], \[N\] \[kind\] and \[N\] \[kind\] use \[name\]. Update them too?" Kinds are named in the order work orders, estimates, part sales, only those present; "open" goes before the first kind named; a kind is singular for 1; exactly one document reads "…uses \[name\]. Update it too?". Example: "2 open work orders and 1 estimate use Yard 2. Update them too?" | Step in the Edit Address window with "Just The Saved Address" and "Update All" |
| M3 | A listed document the user cannot edit | "(you can't edit it, so it keeps the old address)" | Gray text after the document |
| Delete | Delete a saved address | "Are you sure you want to delete the Ship To address "\[name\]"? Documents that already use it keep it." | Delete confirmation |
| Close | Close the window with changes | "Are you sure you want to close this dialog?" | Close confirmation |
| Own | Address equals the customer's own | "This is the customer's own address. Use This customer instead?" | Step with "Keep This Address" and "Use This Customer" |
| Field | Missing required field | "Required" | Under the field, until corrected |
| Field | Wrong ZIP/Postal shape | "Enter a valid ZIP code" / "Enter a valid postal code" | Under the field |
| Field | Duplicate saved address | "Already saved as \[name\]" | Under Address 1; also a server refusal |
| Field | Saved address name already used by another of this customer's saved addresses | "Name already used" | Under Name; also a server refusal |
| Server | Missing field / country / region | "Enter the Ship To name, Address 1, City, State/Province and ZIP/Postal." / "Choose a country." / "Choose a State/Province in the chosen country." | Red text in the window |
| Tax | Tax without permission | "You need permission to change a work order's tax to set the tax on a Ship To." | Server refusal |
| Tax | Tax deleted meanwhile | "That tax no longer exists. Choose another tax." | Server refusal |
| Counter | Saved address on Counter Sale | "Counter Sale has no saved Ship To addresses. Type a one-off Ship To on the document instead." | Server refusal |
| Asset | Asset pointed at another customer's address | "Choose one of this customer's saved Ship To addresses, or This customer." | Server refusal |
| Toast | Ship To change moved the tax | "Tax changed to \[tax name\] (\[rate\]%)." / "Tax changed back to your usual tax." | Success toast |
| Hint | Same ZIP/Postal used before | "Used before in \[ZIP/Postal\]: \[tax\]" | Gray line under Taxes |
| Help | Edit Customer field | "New work orders and part sales ship to this address. Existing ones don't change." | Static line |
| Help | Customer page "Ship To" window | "New work orders and part sales for \[customer\] will ship to this address. Existing ones don't change." | Static line above the field |
| Help | Asset window field | "New work orders and part sales with this asset ship to this address. Existing ones don't change." | Static line |
| Picker | Name suggestions (Add Address) | "From other customers" / "Copied from \[customer\]. Edit anything; \[customer\] won't change." | Heading over the suggestions; gray line under Name after a pick |
| Invoice | Create Invoice after the Ship To change failed to save (S5-E3) | "Invoice not created. The Ship To change could not be saved." | Error message; no invoice is created |
| Edit Address | Update All with more than 500 Open documents using the address (S10-N5) | "Update All can change up to 500 documents at once. Choose Just The Saved Address." | Error message in the window; nothing changes |
| Invoice | Create Invoice while the Ship To change waits for a connection (S5-E3) | "Invoice not created. The Ship To change is waiting for a connection." | Error message; no invoice is created |

### Clarifications & PRD comment outcomes

| Question | Asked via | Answer |
|----------|-----------|--------|
| Intake directive 1 — "Bill To (SV-12289) is not in develop yet. Nikola Milosevic is building it now, and Ship To will be built on top of his Bill To branch/PR. Treat the Bill To PRD and the SV-12289 ticket as the contract for every shared piece: the Customer card field under Bill To, the Add/Edit Address window, the address row on printed documents, and the customer/asset default patterns. Do not plan Bill To work; plan only Ship To, and list each Bill To piece Ship To depends on as a dependency." | intake | Applied. Section 2.3 lists every Bill To dependency by Bill To requirement ID. Note: the Bill To PRD defines no Add/Edit Address window — only the Address 2 on-demand pattern in New/Edit Customer (Bill To S2-R6 to S2-R8). The window itself is Ship To scope (Story 3); only that pattern is a dependency. |
| Intake directive 2 — "Chris built prototypes on origin/SV-12289-bill-to and origin/SV-13430-ship-to (based on develop from 2026-11-19, now far behind). They are not production-ready. Read them only to understand intent and UI behavior (use git show / git diff on those refs; don't check them out). Don't plan to reuse or fix their code, and don't treat anything in them as existing code. The plan must be written against develop." | intake | Applied. Every path in this plan was verified on `origin/develop` @ `7c23f9f3b1` (2026-12-04). |
| Intake directive 3 — "Implementation will happen on a new branch on top of Nikola's Bill To branch, not on Chris's SV-13430-ship-to branch." | intake | Applied as the implementation gate (D24). |
| Product's `🔎 PRD Review · v19 · READY · PRD + codebase` — Accepted by Product: S5-N4 one-off row keeps its edit icon; S3-R17 uses the five-field S5-N6 rule; Title Case button labels; S11-R9 / S15-R2 / S2-R1 / "ignoring spaces" wording; S8-N3 deleted-tax check stays a plain lookup; stories SV-13627 to SV-13641 match. | prd-review | Settled; not re-asked. Its "For engineering" notes are folded in: M2 index + batch load (Phase 3, §9), filter before capping to 5 (Phase 1), Sales Tax State/Province full name server-side (D15 — the stored value is already the full name), printout uses the card's per-field rule (D8), "remove the unused tax override on a saved-address pick" (D4: a pick writes `ship_to_tax_id`, never `tax_id`), QA retests QuickBooks automated sales tax before release (Phase 4 verification), AccountingHub no change (Phase 4). |
| Q1 — S8-R9 says no Public API path creates a work order, but `POST /api/v1/work-orders` (SV-12731) reached develop after the review's 2026-11-19 code snapshot. Does a work order created through the Public API take the S8-R1 to S8-R3 default? We suggested yes. | Confluence comment 1056538632 | **Yes** (Chris Ward, 2026-12-04): "A work order created through the Public API starts on the same Ship To and tax as New Work Order." S8-R9 was rewritten in PRD page version 21 and SV-13634 updated to match. Planned as D10. |
| Q2 — S12-R4 (v23) says the Sales Tax list "has invoice rows only; credits lower the totals and show no Ship To", but since SV-11116 the list also carries a credit row for an invoice sold in an earlier period. Do those rows stay with a blank Ship To, or go? | Confluence comment 1064173605, answered 2026-12-08 | **(a)**, as suggested: the credit rows stay in the list with a blank Ship To, so the rows still add up to the totals. S12-R4 reworded in v24. |
| Q3 — When Change Customer resets the Ship To to "This customer" (Story 8) and that moves the tax, does "Tax changed back to your usual tax." show? We suggested no toast: Story 9 is about a Ship To the user picks, and the log still records it (S12-R3). | Confluence comment 1063878732 (reply on the Q2 thread), answered 2026-12-08 | **No toast**, as suggested, even when the reset moves the tax; the Work Order Log records it. New S9-N5. |
| Q4 — S9-R5 says the usual-tax toast shows *whenever* the user picks "This customer" or a no-tax Ship To; the User Feedback Summary (PRD section 8) says it shows when a Ship To change *moved the tax*. If the document is already on its usual tax, does it still show? Same for a Ship To whose tax is already the one applied. We suggested yes, following S9-R5. | Confluence comment 1063878732, answered 2026-12-08 | **Not as suggested.** The toast shows only when the document's tax actually changes. S9-R4 and S9-R5 reworded in v24, new S9-N4: a Ship To change that leaves the tax the same shows no toast. D33 rewritten around the tax moving. |
| Q5 — The PRD refuses a saved address only when its street, city and ZIP/Postal match another of the customer's (S3-N3); it doesn't say whether two saved Ship Tos of the same customer can have the same name. In the list, two such rows in the same city with the same tax look the same (S6-R2). Asked with no suggestion, and asked to write the answer into the PRD. | Confluence comment 1064501250, answered 2026-12-08 | **Not allowed.** New S3-N6: a Name another saved address of this customer already has shows "Name already used" under Name and is not saved, matched ignoring capitals and extra spaces (S3-N4). Added to the server refusal list and the section 8 messages. Refined in v25 (QA question 27, Bilal; Chris's ruling): an address held until the window's Save counts and is checked when it is added, and a one-off may use any Name. Planned in Phase 1 (saved-address rules), Phase 2 (one-offs exempt; `save_to_customer` checked), Phase 3 (held addresses saved together, D36) and Phase 6 (the window). |
| Q6 — On Counter Sale, Edit Customer showed Ship To greyed out as "This customer" with the help line under it, which tells the user little there. Options offered: drop the line, reword it, hide the field as Bill Invoices To is hidden, or keep it. | Confluence comment 1088847876 (2026-12-17) | **Hide the field** (Chris Ward, PRD v28, 2026-12-17): S1-N2 now reads "On Counter Sale, Edit Customer shows no Ship To field". Built in Phase 9. |
| QA question 47 (Bilal, asked to Product directly) — where "Change" sits on the customer page. | QA → Product, PRD change log 2026-12-17 | S2-R2 (v27): "Change" on its own line under the address, as Bill To. Already built. |
| QA questions of 2026-12-17 (Bilal, asked to Product directly) — tax settings under a Ship To, which customers stay tax-free, the Print Work Order Ship To row, deleting a tax used by an invoiced document, a split copying a deleted tax, Change Customer's tax entry. | QA → Product, PRD change log 2026-12-17 | PRD v29: S9-R8 added; S9-N2, S9-R3 and the tax Key Decision ("charges nothing", not only Exempt); S11-R9 and S5-N6 (same-address rule on the printout); S9-E1, S8-R5, S12-R3 clarified. Build changes in Phase 9 (S9-R8, S9-N2, S11-R9); the others were already met. |
| Q7 — S15-R1 and Release day say the customer portal has "no display change in this release", but the portal's invoice page (`htmlContent`) and its PDF download are rendered from the shared invoice templates, so once Ship To prints on the invoice (Story 11) it also shows on that page. Phase 4 review SR-5 (user decision, 2026-12-10) accepted that, reading the Out of Scope line "The printed invoice and its PDF already show it" as covering it; a dedicated portal UI stays a follow-up. Moved here from Section 1 on 2026-12-18 so Section 1 stays verbatim. | Confluence comment 1092517893 (2026-12-18, reply on the tech-plan thread, @Chris Ward) | **Accepted** (Chris Ward, PRD v31, 2026-12-18): S15-R1 now reads "The portal's invoice page shows the printed invoice, so it includes the Ship To when the invoice prints one. A Ship To field or column of its own in the portal is out of scope (portal follow-up)." The release-day portal line says the same. Already built (Phase 4's shared templates); no change. |
| Q8 — S9-N2 (v29) says a customer with Tax Labor, Tax Parts and Tax Shop Supplies all off "stays tax-free whatever the Ship To". Fees have no such setting, so that customer's own tax still charges taxable fees, as it does without a Ship To; before Phase 9 a 0% Ship To tax applied and fee tax was $0. Raised by Phase 9 review SR-1. | Confluence comment 1092583426 (2026-12-18, reply on the tech-plan thread, @Chris Ward); reminder 1097039879 (2026-12-21) | **Answered** by Chris Ward, 2026-12-21 (comment 1097236495): keep it as built. For a customer whose own tax charges nothing, a Ship To never changes how they are taxed, so a taxable fee stays taxed at the customer's own tax (the example's tax stays $5.00); whether a fee or discount is taxable is set on the fee or discount. Written into S9-N2 in PRD v33; SV-13635 updated. No build change: `shipToOrActiveTax()` already returns the customer's own tax. Phase 9 review SR-1 can close as "keep as is". (Carried as an assumption with the user's OK from 2026-12-19 until then.) |
| Q9 — The Edit Address list of Open documents (M2, Story 10) had no rule for a long list (a GIF with 100 test work orders showed every row, the list scrolling inside the window with the buttons in view), and Update All already refused more than 500 documents in one save with a generic message. Options sent: keep the full list, first 10 plus "and N more", or first 10 plus "Show all"; and confirm the 500 limit. | Slack, #fs-bill-to-ship-to thread to Chris Ward (2026-12-22, posted by the user) | **Answered** by Chris Ward, 2026-12-22, written into PRD v36: S10-R9 (documents the user can't edit first; more than 10 shows the first 10, then a blue "Show all" link; the list scrolls and the buttons stay in view) and S10-N5 (at most 500 documents in one save; more is refused, nothing changes, and the window shows "Update All can change up to 500 documents at once. Choose Just The Saved Address."). Built in Phase 11. |
| Q10 — S10-N5 says the save is refused "when more than 500 Open documents use the address". The app sends only the documents the user can edit, and the limit is on that list: an address used by 600 Open documents of which the user can edit 450 saves the 450. | The user (2026-12-23); an informational Slack note to Chris Ward, not awaited | **Carried as an assumption with the user's OK (2026-12-23):** "we should not block on this, chris will allow it. so we just inform him." The limit counts the documents Update All would change (D41), which matches S10-N5's first sentence ("changes at most 500 documents in one save") and its message ("can change up to 500"). If Chris rules otherwise, a plan revision changes the count. |
| Q11 — S10-N5 says Update All "changes at most 500 documents in one save". In Edit Customer the address changes are held and written at the window's Save, so one save can hold several addresses: the limit applies to each address's Update All answer (each up to 500), not to their total, because the refusal ("Choose Just The Saved Address") is about one address and Edit Address is where it shows. | The user (2026-12-23), from the Phase 8 audit; told to Chris Ward in the same informational note as Q10, not awaited | **Carried as an assumption with the user's OK (2026-12-23).** D43 builds it. If Product rules a per-save total, a plan revision changes D43. |
| QA questions of 2026-12-18 (Bilal, asked to Product directly) — copying a hand-picked tax on split, the Sales Tax export's columns and search, the QuickBooks tax, and four timing cases: Create Invoice, a second pick, an edited address and Print Work Order while a Ship To change is still saving. | QA → Product, PRD change log 2026-12-18 | PRD v30: S8-R5, S12-R4, S13-R3 and the release-day list clarified, no build change (all three checked against the branch @ `12870a6d57`, 2026-12-19). PRD v32: S5-E3, S5-E4, S5-E5 added and S11-R9 extended, "Same rule as the Bill To fix SV-14445": built in Phase 10 (D39, D40). |

### Additions (not in the PRD)

| ID | What | Why | Asked by / signed off | Status |
|----|------|-----|------------------------|--------|
| ADD-1 | Phase 6 moves Bill To's inline Address 2 `+` / `×` control out of `CustomerDialog.vue` into `useAddress2Toggle` + `Address2Input`, so the Customer window and the Ship To window share one control. | S3-R3 and S3-R4 only need the control in the Ship To window; one shared control avoids two copies that drift apart, and Bill To's own Address 2 tests prove the Customer window unchanged. | Wizard proposal (fresh-eyes audit, 2026-12-08); signed off by Dipesh Changawala, 2026-12-08 | Signed off |

Two problems in existing windows were found and surfaced, not planned (your no-blast-radius rule): `StateSelect` doesn't refresh its region list on a country change in the six existing address forms, and the Customer and Vendor windows apply the Canadian phone mask to countries other than CA/US/NZ/AU. The new Ship To window avoids both locally (D13, D22) without touching the shared code.

---

## 2. Architecture Overview

### 2.1 Data model

```
company ─┬─ default_ship_to_address_id ─────────────┐
         │                                          ▼
         └─< company_ship_to_address (NEW) ──── tax_id ──> tax   (saved address book, ≤ tens per customer)
                    ▲            ▲
                    │            └── vehicle_company.ship_to_address_id (NEW)   (asset Ship To, per customer link)
                    │
work_order ── ship_to_address_id (source pointer, nulled on delete)
           ── ship_to_* copy (name, address 1/2, city, state, ZIP, country, phone)   ← the document's own copy
           ── ship_to_tax_id ──> tax                                              ← the Ship To's tax (NOT tax_id)
           ── ship_to_match_key, ship_to_postal_normalized                        ← for S4-R2/S4-R3
           ── tax_id ──> tax                                                       ← manual tax change (unchanged)

invoice ── ship_to_* frozen copy (incl. country, phone)   ← written once in InvoiceBuilder::createInvoice()
```

"This customer" is every `ship_to_*` column NULL. A one-off address is a copy with `ship_to_address_id` NULL. A saved address deleted later leaves its copy behind with the pointer nulled, so it shows as the document's one-off row (S5-E1).

### 2.2 Flows

```
Customer card pick ──POST /api/work-orders/{id}/ship-to──> ChangeWorkOrderShipToCommandHandler
   (or Add Address, one-off,                                  ├─ assertShipToUnlocked() + row lock re-check (M1, S5-E2)
    "save to customer")                                       ├─ WorkOrderShipToChanger: copy, ship_to_tax_id, log
                                                              └─ WorkOrderTaxCalculator before/after → recordTaxOverridden; toast by rule (D33)

New WO / part sale / Maintenance / Inspection ──> WorkOrderShipToDefaulter (asset link → customer default → none)
Change Customer ──> WorkOrderShipToDefaulter (customer default → none)      Split / reopen ──> copy parent

Customer window Save / "Ship To" window Save / asset Save ──> one request carrying held address ops ──> one transaction

Saved address deleted ──> Customer publishes ShipToAddressDeletedEvent ──> VehicleService subscribers null asset + document pointers
"Update All" answer   ──> Customer publishes ShipToAddressChangedEvent ──> VehicleService subscriber applies it through WorkOrderShipToChanger
   (integration events: synchronous and in-process, so the subscribers run inside the publisher's transaction and a failure rolls the whole save back)

Invoice created ──> InvoiceBuilder::createInvoice() freezes Ship To ──┬─ Twig documents (address row)
                                                                      ├─ QuickBooks ShipAddr (invoice, credit memo)
                                                                      ├─ Sales Tax report column
                                                                      └─ customer portal InvoiceResource (read-only)
AccountingHub payload: unchanged (tax already arrives via the frozen invoice.tax)
```

**Context boundaries (D31).** Saved addresses belong to `Customer`; the document's copy, the asset pointer and the tax rule belong to `VehicleService`; the frozen copy belongs to `Invoicing`. No context loads or saves another context's entity (`api/.claude/reference/architecture.md` → Cross-Context Access):
- VehicleService reads saved addresses and the customer default through Customer's published `ShipToAddressQueryRepositoryInterface`, which returns DTOs.
- Customer never writes `work_order` or `vehicle_company`. Deleting an address and "Update All" publish an integration event (`Customer/Customers/Application/Integration/Event/`, on the integration event bus; it crosses contexts and carries request data, so it isn't an aggregate's domain event); VehicleService `IntegrationEventSubscriber`s do those writes in the same transaction (the handler flushes before it publishes). Precedent: `VehicleService/WorkOrders/Application/Integration/EventSubscriber/RenameOpenPartRequestsOnCataloguePartRenamed.php`.
- VehicleService creates saved addresses (`save_to_customer`, the asset's held creates) through Customer's `CreateShipToAddressCommand`, carrying an id the caller generates so it can point at the new address. A command handler can't inject `CommandBus` (the handler locator builds every handler, so the bus recurses), so the caller injects Customer's handler and calls it; it joins the caller's transaction as a savepoint.
- Invoicing reads the document's copy through VehicleService's published `WorkOrderShipToQueryRepositoryInterface`. The credit PDF providers and the QuickBooks sync read an invoice's frozen copy through Invoicing's `InvoiceShipToQueryRepositoryInterface`. `InvoiceBuilder`, the credit PDF providers and the sync services already hold other contexts' entities (legacy, SV-12051); the new reads go through these ports, so the plan adds nothing to that.

### 2.3 Bill To dependencies (built by SV-12289, consumed here)

Ship To builds none of these, apart from one optional argument on Bill To's address macro that only Ship To's four-block banner uses (D34); every phase that needs one names it. The Bill To PRD is the contract. All of them sit behind ⏸ GATE Bill To branch pushed.

| Ship To needs | Bill To requirement | Where |
|---|---|---|
| The "Bill To" field under Authorizer on the Customer card; Ship To sits under it (S5-R1) | Bill To S3-R1 | `CustomerCard.vue` |
| Bill To field typing behavior Ship To copies (S5-R11) | Bill To S3-R3 | the Bill To select |
| Immediate save on pick (S5-R3) | Bill To S3-R5 | `CustomerCard.vue` |
| New Work Order / New Part Sale show no field (S8-R6) | Bill To S3-R8 | — |
| Split / reopen copy sites (S8-R5) | Bill To S3-R7 | `SplitWorkOrderCommandHandler`, `SplitPartSaleCommandHandler`, `PayedWorkOrderReopenedSubscriber` |
| Invoiced read-only field + message tooltip + error toast on click (S5-N3, M1) | Bill To S5-R1, S5-R2 | `CustomerCard.vue` |
| Change Customer re-default pattern (S8-R4, S8-R10, S8-N2) | Bill To S6-R1, S6-N1 | `ChangeCustomer/ChangeCommandHandler` (since SV-14040: `Application/Handler/ChangeCustomer/ChangeCustomerCommandHandler.php` + `Application/Service/WorkOrder/WorkOrderCustomerChanger.php`) |
| "Bill Invoices To" field in New/Edit Customer; Ship To sits after it (S1-R1) | Bill To S2-R1, S2-R2 | `CustomerDialog.vue` |
| Address 2 on-demand `+` / `×` (S3-R3, S3-R4) | Bill To S2-R6, S2-R7, S2-R8 | Inline in Bill To's `CustomerDialog.vue`, not a component. Phase 6 extracts it so both windows share one control (ADD-1). |
| Customer page card line + "Change" + window (S2-R1 to S2-R5, S2-N2) | Bill To S1-R1 to S1-R4, S1-N2 | `CustomerLeftSection.vue` |
| Address row: at most three blocks, order Customer, Bill To, Ship To, Remit Payment To (S11-R1) | Bill To S8-R1 | Twig templates |
| Modern boxes; Bill To and Remit Payment To split out of the joined box (S11-R3, S11-R4) | Bill To S8-R5, S8-N1 | Twig templates |
| Legacy/batch three-block centering (S11-R6) | Bill To S8-R6 | Twig templates |
| Block line format, State + ZIP kept together (S11-R2) | Bill To S8-R3, S8-R3a | `api/templates/invoices/macros/address.html.twig` — Bill To's shared macro. Its State/Province + ZIP join already gives S11-R2's break for the Bill To and Ship To blocks. Ship To adds only an optional `keep_city` for its banner (D34). Bill To's branch moved the no-charge template's Bill To city line onto `legacy_conditional()` on 2026-12-08 (commit `d4a2247471`, D34). |
| Four-block banner layout rule (S11-R5) | Bill To S8-R9 — layout contract only; Ship To renders it (D14) | Twig templates |
| Invoice freezes addresses at creation; estimate prints current (S11-R10) | Bill To S8-R10, S7-R1 | `InvoiceBuilder::createInvoice()` |
| "Bill To changed" log row Ship To's sits beside (S12-R1) | Bill To S13-R1, S13-R2 | `AuditLogDialog.vue` |
| Counter Sale knowledge on the FE (S1-N2, S2-N3, S5-N5) | Bill To S1-N3, S2-N3, S3-R9 | Bill To's `is_system_default` on the customer view and the customer page profile; the work-order view payload doesn't carry it yet (D18) |

Must not regress: Bill To S8-R7 (legacy "Remit Payment To" heading) and Bill To S8-N3 (no legacy block moved, hidden or relabeled).

---

## 3. Technical Decisions

Every decision is recorded with who made it. `agent` decisions were straightforward (one clearly best option); `user` decisions were real trade-offs or sign-offs you own.

| ID | Decision | Rationale | By |
|----|----------|-----------|----|
| D1 | Use the PRD's IDs (184 at page versions 25 and 26, 185 from page version 29 with S9-R8, 188 from page version 32 with S5-E3, S5-E4 and S5-E5, 190 from page version 36 with S10-R9 and S10-N5) as the requirement set; Story n ↔ SV-136(26+n). | The PRD's IDs are stable and cited by Product's review. | agent |
| D2 | New `company_ship_to_address` aggregate in `Customer/Customers`, modelled on `Organization/RemitToAddress`; `company.default_ship_to_address_id`. | Closest named-saved-address aggregate; one book per customer. | agent |
| D3 | The document keeps a frozen `ship_to_*` copy on `work_order` plus `ship_to_address_id` (source pointer, nulled on delete) and `ship_to_tax_id`. | Documents keep their own copy (Key Decisions, S5-E1); the pointer drives M2 and the one-off row. | agent |
| D4 | Tax precedence lives in `WorkOrderTaxCalculator::initializeTax()`: invoice frozen tax → `tax_id` (manual) → customer tax if it charges nothing (S9-N2, v29: Exempt name, 0% total or all three settings off; was "if `Exempt`" until v29) → `ship_to_tax_id`, with the customer's turned-off settings applied (S9-R8, D37) → customer tax → location tax → organization default. Only the non-manual branch changes; the rounding-mode and the load-bearing `setRates()` → `resetRateAmounts()` tail (SV-8815, SV-8859) stay as they are. The customer tax is looked up once, and only for a document that has a Ship To tax. `TaxService::getActiveTax()` and its six other callers are unchanged. A pick or default writes `ship_to_tax_id`, never `tax_id`. | `work_order.tax_id` *is* today's manual-change flag, so the Ship To tax needs its own column or S9-N1 can't hold. Extending `getActiveTax()` would change the tax shown on the Delivery, Returns, Parts Requests, Invoice view, Vendor import and Location tax-info paths. | agent |
| D5 | `invoice` gets a frozen Ship To embeddable (incl. `country_code`, phone), written only in `InvoiceBuilder::createInvoice()`. | That create-only funnel already freezes the `customer`, `organization`, `workplace` and `remitTo` embeddables (`Invoice.orm.xml`); the customer snapshot has no country column, and QuickBooks needs one. | agent |
| D6 | Asset Ship To on `vehicle_company.ship_to_address_id` (per customer link). S7-R10's three merges are two code paths: `MergeCommandHandler` (Merge on the asset page) and `VehicleManager::mergeVehicles()`, which both the asset's VIN edit (`Vehicles/Application/Handler/Change/ChangeCommandHandler::merge()`) and the work order's VIN change (`WorkOrders/Application/HTTP/ChangeVin/ChangeVinCommandHandler`) call. Putting the rule in `mergeVehicles()` covers the last two at once. Which asset survives is already today's behavior and doesn't change: on a VIN collision the asset that already had the VIN is kept and the edited one merges into it. Don't copy `MergeCommand`'s combined RequestDto/Command shape. The asset `ChangeCommand` carries the Ship To with a "sent" flag, like `internalCategoryKey` / `internalCategoryKeySent`: not sent means unchanged. The Public API asset update builds the same command and never sends it (S15-R3); the asset window doesn't send it while the field is hidden (S7-N1). A Ship To sent in a save that also splits or merges the asset by VIN lands on the link that save leaves for that customer. | An asset links to many customers; S7-R4, S8-R1 and S7-N3 are per customer. | agent |
| D7 | Backend country/region reference data: a JSON copy of `app/src/utils/countryRegion.ts`, regenerated by a script, guarded by a parity test. The stored State/Province is the full name (as `StateSelect` stores it); QuickBooks `ShipAddr` sends the stored value, exactly as `BillAddr` does today. | The backend has no region list; `CountryCode` is a CA/US enum; `symfony/intl` has no subdivisions. S13-R1 already matches today's BillAddr (verified: `StateSelect` `optionValue: 'name'`). | agent |
| D8 | Two address-match rules, each implemented once per side with mirrored test vectors: *same location* (street, city, ZIP — S3-N3/N4, S4-R2, S6-N1, S5-R10; capitals and extra spaces ignored, commas count) and *same address* (five fields — S5-N6, S3-R17, S11-N2; commas ignored too, as S5-N6 says). The S3-N6 name check uses the same-location normalization on the Name (`nameKey()` / `sameName()`). `work_order` stores `ship_to_match_key` and `ship_to_postal_normalized`; only `(organization_id, ship_to_postal_normalized)` is indexed, and the match key is compared on the rows that index finds (S4-R2/S4-R3). Amended 2026-12-09 (user, Phase 1 review SR-17): every stored match key (`company_ship_to_address.match_key`, `work_order.ship_to_match_key`) is the sha256 hex (64 characters) of the normalized key that `AddressMatchKey` builds, so the column width never limits the address fields, which keep the customer address lengths (255). Keys are only compared for equality, never searched or shown. | S4-R2/S4-R3 scan the largest table; normalized matching can't use a plain index. | agent |
| D9 | Held changes (customer windows, the "Ship To" window, the asset window) travel in the window's own save request and commit in one server transaction, including S1-R8's "Update All" answers. No FE compensation. | The only way to guarantee "nothing is half saved" (S1-R9, S7-R7). | agent |
| D10 | `POST /api/v1/work-orders` needs no Ship To code of its own: it reuses `CreateWorkOrderCommandHandler`, so the defaulter called there covers it. No "no default" flag, and the Public API request and response stay unchanged (S15-R2). | Q1 answered yes; S8-R9 (page version 21) makes the API path identical to New Work Order. | agent |
| D11 | Close guard: a new opt-in `useCloseGuard` composable (dirty baseline taken after the window settles); `BaseFormDialog` untouched; wired into `CustomerDialog`, `WorkOrderDialog` and the new Ship To windows. `VehicleDialog` unchanged. | Additive; one implementation of the settle-then-snapshot logic. | agent _Phase 5 (user decision 2026-12-10): `:persistent="false"` also makes QDialog close on a route change; the two windows add `no-route-dismiss` through attribute fallthrough (BaseFormDialog stays untouched) to keep today's "never closes on a route change"._ |
| D12 | Google autocomplete: an additive per-session API in `utils/autocomplete.ts` (address-only init, independent handle); `initializeGoogleMapsAutocomplete` and its callers unchanged. | Module-global state would kill New/Edit Customer's autocomplete when Add Address opens over it; Add Address needs Google on Address 1 only. | agent |
| D13 | The Ship To window remounts its `StateSelect` on country change (`:key`); the shared component is untouched. | Local fix, zero blast radius. | agent |
| D14 | Ship To renders the four-block banner; Bill To S8-R9 is the layout contract only. | Bill To ships with no document printing a Ship To. If Nikola's branch already renders it, Phase 4 shrinks. | agent |
| D15 | Sales Tax report: select the invoice's frozen Ship To (no join), and nothing on a credit row (S12-R4, v24: the credit rows stay in the list with a blank Ship To, Q2); server-side sort on one key, read from the `pagination.sortBy` / `descending` the list request already carries (`PaginationData::getSortBy()`). The FE column is `shipTo`, but `#[Pagination]` converts the key to snake_case (`Paginator::fromRequest()`), so the server matches `ship_to`; any other key keeps the default order; FE `sortable` on that column only, no new request parameter. The column goes through `SalesTaxReportMapper` into both the screen rows and the CSV. Stays on the reader. | The report pages and sorts server-side (`useTableQuery`); the fetcher is already `#[ReadReplica]`. | agent |
| D16 | Reader: Sales Tax report (already), other-customer suggestions. Writer: Ship To picker list, M2 lookup, S4-R2/R3 lookup, customer page profile, work-order view, portal invoice list. | See §9. | agent |
| D17 | A credit with no origin invoice has no Ship To; prints and syncs as today. | Plain reading of S11-R8 / S13-R2 (`CreditMemo::getOriginInvoiceId()` is nullable). | agent |
| D18 | Reuse Bill To's Counter Sale flag, `is_system_default`, which its branch returns on the customer view (`ViewQueryHandler`) and the customer page profile (`DbalCustomerPageQueryRepository`). Ship To adds it under the same name only to the work-order / part sale view payload, the one payload Ship To reads that lacks it. | One name for one fact across payloads. The backend keys on `company.is_system_default` (`Company::isSystemDefault()` on Bill To's branch); Bill To added the flag to the FE in its Phase 2 (`d6ca1e153d`). | agent |
| D19 | New `WorkOrder::assertShipToUnlocked()` on `Status::isInvoicedOrPaid()` for every document type, with Change Customer's row-lock → refresh → re-assert race check. Reversing the invoice returns the document to Open, so the lock lifts on its own (PRD State by action); re-invoicing runs `buildInvoice()` → `createInvoice()` again, which writes a fresh frozen copy (`updateInvoice()` never touches it). Tax on an invoiced *service* work order stays editable as today. | M1 applies to every invoiced document; the existing tax/customer locks cover part sales only. The divergence is pre-existing and out of scope. | agent |
| D20 | `TaxService::isDeletable()` also blocks on `work_order.ship_to_tax_id` of Open documents; a tax held only by a saved address never blocks and resolves as "no tax". | S9-E1 names Open documents; S4-N2 says an address holding a deleted tax shows "Default Tax Settings". | agent |
| D21 | Work Order Log: `WorkOrderHistoryEvents::SHIP_TO_CHANGED` + `recordShipToChanged()`; a tax move reuses `recordTaxOverridden()`; `AuditLogDialog` gets a Ship To block; an unchanged save writes nothing. Only changes are logged: a card change, a Change Customer reset (S12-R3) and "Update All" (S10-R6). A new document's starting Ship To and a split or reopen copy write no entry, since the document had no earlier Ship To to change from. | `AuditLogDialog` reads the same `entity_event` payload. | agent |
| D22 | S3-R11: the Ship To window applies `phoneNumberFormatByCode()`'s mask only for the countries that helper knows (CA, US, NZ, AU); any other country gets a plain, unmasked phone field. The shared helper is untouched. | S3-R11 (v23) asks for the app's phone format for Canada, the United States, New Zealand and Australia, and the digits as typed for any other country. The helper falls back to the Canadian mask for a country it doesn't know, so calling it unguarded would mask those. | agent |
| D23 | S3-R8 (free-text State/Province), S3-E1 and S3-E2 are built as written but are defensive. Every country in `countryRegion.ts` has a region list (S3-R8), and no saved Ship To address exists before release (S3-E1). S3-E2 can still meet a customer's main address with no country, copied in through Story 6. No QA scenario for S3-R8 or S3-E1. | Verified on develop. | agent |
| D24 | Phases 1–8 carry ⏸ GATE Bill To branch pushed; Phase 0 is off develop with no gate (D32). The Ship To branch is cut from Nikola's Bill To branch. Rejected: starting backend phases on develop and rebasing. | Intake directive 3. | user |
| D25 | Record a sixth sanctioned Escape exception in `app/docs/patterns/dialogs.md` in the same PR. Rejected: a code comment only. | S1-R11, S2-R7, S3-R16 require Escape. The repo's pattern doc lists every sanctioned deviation and says Escape isn't supported otherwise, so building these requirements includes recording them there (part of how they are built, not extra scope). | user |
| D26 | Change the shared `CountrySelect` for all six consumers (S3-R12), with a regression pass on each consumer's spec; S3-R5's CA/US pinning is an opt-in prop. Rejected: Ship To window only. | PRD-mandated release-day change; explicit breadth sign-off. | user |
| D27 | The Ship To keys in `POST /api/customers/create`, and `save_to_customer` on a document's Ship To, need 'Customers → Create & Edit' (`/change` already requires it on the route). New/Edit Customer shows the Ship To field only to users who have it. | Release day ("Users with 'Customers → Create & Edit' see a 'Ship To' field in New Customer and Edit Customer") and Key Decisions (saved addresses need that permission). On develop, New Customer also opens from New Work Order and New Part Sale for Work-orders editors, and the create route admits `ROLE_WORK_ORDER_CREATE_AND_EDIT`, so S1-N1's "the window does not open" doesn't hold there; hiding the field gives the outcome the PRD describes. | agent |
| D28 | The pointers to a saved address on `company` and `vehicle_company` are foreign keys with `ON DELETE SET NULL`. The delete still clears both itself (Customer its own default, S10-R8; a VehicleService subscriber the asset pointers, S7-R9, D31), because the SQLite test schema doesn't enforce hand-written foreign keys; the keys are the safety net, for example when the previous release deletes a customer and its addresses cascade away. `work_order.ship_to_address_id` has no foreign key: a second subscriber, in WorkOrders (`ClearShipToPointerOnShipToAddressDeleted`, Phase 2), nulls it in one set-based `UPDATE` on `wo__ship_to_address_id_idx` (S10-R7), and every reader treats a pointer that matches no saved address as a one-off (S5-E1). The tax columns (`company_ship_to_address.tax_id`, `work_order.ship_to_tax_id`) have no foreign key, like `tax_company.tax_id`: taxes are hard-deleted (`TaxService::deleteTax()`), and every reader treats a tax id that no longer resolves as no tax (S4-N2, S8-N3). | A foreign key on `work_order`, the largest table, is a heavier migration for no gain; the one-off reading also covers a pointer left behind during a rollback window. A tax key that restricted deletes would block the previous release's tax delete. | agent |
| D29 | `invoices/legacy/no-charge-work-order.html.twig` gets the same add-only Ship To block as `legacy/invoice.html.twig`. It is what S11-R7's "legacy invoice and estimate" resolves to for a non-billable document, so it traces to S11-R7. | It is the Legacy design of an internal or no-charge work order's invoice and estimate (`InvoiceTemplateResolver::LEGACY_NON_BILLABLE_TEMPLATE`); the Modern design prints those through `invoice.html.twig`, which S11-R7 already changes. Without it the same document would print a Ship To in one design and not the other. | agent |
| D30 | A Ship To tax (on a saved address, a one-off, a copied suggestion, and the tax suggestion itself) needs `is_granted(EDIT_WORK_ORDER)`: `WorkOrderEditVoter` reads the role's bundles and grants exactly 'Work orders → Create & Edit' (or the Delete bundle that implies it), the same rule as the app's `canEdit('workOrders')`. Not the `ROLE_WORK_ORDER_CREATE_AND_EDIT` atom, which about fourteen bundles carry, view-only ones included. Saved addresses need `ROLE_CUSTOMER_CREATE_AND_EDIT`, as the customer create and change routes do; only 'Customers → Create & Edit' and 'Schedule → Create & Edit' carry it, so a Schedule editor, who can already create and edit customers, can also manage saved addresses through the API (the app shows them only with `canEdit('customers')`). | The PRD names bundles. A bundle check exists for work orders and is what Change Customer already uses; there is none for Customers, and the atom is carried by only one other bundle. | agent |
| D31 | Cross-context shape (Section 2.2): Customer owns saved addresses and publishes `ShipToAddressQueryRepositoryInterface`, `CreateShipToAddressCommand` and the `ShipToAddressDeletedEvent` / `ShipToAddressChangedEvent` integration events; VehicleService owns every write to `work_order` and `vehicle_company` and does them in subscribers inside the publisher's transaction; VehicleService and Invoicing publish read ports for the document's and the invoice's copies. VehicleService calls Customer's create handler directly (injected), never through `CommandBus`. | The architecture rules forbid one context loading, saving or writing another's model; a command handler that injects `CommandBus` recurses at boot. | agent (Added 2026-12-09, user-accepted SR-11: VehicleService's asset save also calls Customer's `ShipToAddressBookLock` directly, the customer row lock every address-book write takes, so the asset save locks the customer before any read it decides on.) |
| D32 | Phase 0: a one-line prep PR off `develop` adds `'default_ship_to_address_id'` to the Customers list's existing `unset(...)`, released before Ship To. Done: PR #4870, merged 2026-12-08. The first version named it in the `AuditStampColumns::strip(...)` call; self-review moved it to the `unset(...)`, which Bill To's branch doesn't touch, so develop merges into Bill To with no conflict there. Rejected: the line only in the Ship To PR (it would ship with Ship To, so the release Ship To rolls back to wouldn't have it); a commit pushed into Bill To's PR #4807 (another developer's PR, and it ties Ship To's safety to Bill To's review). | The previous release must keep working (`api/.claude/reference/database.md` → Rollback-safe schema changes); the Customers list selects `c.*` and `json_encode` fails on the new BINARY(16). `unset` of a key that doesn't exist yet does nothing, so the line is safe to ship ahead. Same shape as Bill To's D22 / Phase 0. | agent |
| D33 | The tax toast follows the document's tax actually changing (Q4, v24). The changer compares the document's tax before and after the Ship To change; when it is the same tax, nothing shows (S9-N4), whatever the pick was. When it changed, the message follows the rule that applied: "Tax changed to [name] ([rate]%)." when the Ship To's own tax decided the new tax (S9-R4), "Tax changed back to your usual tax." when the pick was "This customer" or a Ship To with no tax of its own (S9-R5, S9-N3). So a Ship To whose tax equals the one already applied shows nothing, and so does picking "This customer" on a document already on its usual tax. Neither message can fire while a manual tax (S9-N1) or a customer whose own tax charges nothing (S9-N2; until v29, only the Exempt name) decides the tax: that tax doesn't move, so the before/after comparison already returns nothing. Picking the value already set writes nothing and shows nothing (S12-N1). Editing a one-off (`edit_one_off`) shows a message only when its tax change moves the document's tax; fixing its street shows nothing. Change Customer's reset shows no toast, even when it moves the tax, and `POST work-orders/change-customer` stays as it is (S9-N5, Q3). | Chris Ward answered Q3 and Q4 on 2026-12-08 (comment 1064534026) and wrote both into v24: S9-R4 and S9-R5 now say "and the document's tax changes", new S9-N4 says no toast when the tax stays the same, and new S9-N5 says none on Change Customer. This matches the PRD's section 8 wording the plan's first draft read as a conflict. | agent |
| D34 | S11-R2's line-break rule is already met by Bill To's shared `api/templates/invoices/macros/address.html.twig`: every macro joins the State/Province and ZIP with `&nbsp;`, and a city line that starts its own line is filled as far as it fits, so it breaks only before the State/Province ("Kelowna," / "British Columbia V1X 7K5"). The Ship To block uses `modern()` on both designs, so its line reads "City, State/Province ZIP/Postal" as S11-R2 words it (the legacy Bill To block's "City, ST, POSTAL" is Bill To's format, not S11-R2's). The five Bill To call sites, the Customer and Remit blocks and their output don't change (S11-N1, Release day). The one place a city shares its line with other text is the four-block banner (S11-R5: name · street · city line · phone), so `modern()` gains an optional last argument `keep_city`, default `false`, and only the banner passes `true`: the city is escaped, then its spaces become `&nbsp;`, so the banner never breaks inside a city name. Rejected: `keep_city` at the Bill To call sites (this decision's first draft). It changes nothing for a city that fits its column, splits a city wider than its column mid-word under `overflow-wrap: break-word`, and changes documents without a Ship To. Bill To gap, now closed: `legacy/no-charge-work-order.html.twig` printed its own inline Bill To block, not through the macro, so its State/Province and ZIP could split, against Bill To's S8-R3a ("every address block") and S11-R2's last sentence. Nikola Milosevic fixed it on Bill To's branch on 2026-12-08 (commit `d4a2247471`: the city line now goes through `legacy_conditional()`, same text), so Phase 4 changes nothing there. | A fresh-eyes re-check of the first draft (2026-12-08) showed it bought nothing for the Bill To blocks and broke S11-N1. | Dipesh Changawala, 2026-12-08 |
| D35 | Deleting a customer deletes its saved addresses in the same transaction, through the address repository, with `company_ship_to_address`'s `ON DELETE CASCADE` kept as the safety net (S10-N4). | Same reason as D28: the SQLite test schema doesn't enforce hand-written foreign keys, so a CASCADE-only delete is untested and the suggestion query would still find the rows in a functional test. | agent |
| D36 | In the customer window and the "Ship To" window, held Ship To changes travel as an append-only list: one op per user action, in the order the user made them, never merged, folded or reordered. Every `create` carries a `client_id`. Editing or deleting an address that is itself still held is its own `change` / `delete` op naming that address's `client_id`, which the server resolves exactly as it does for the default; a `change` or `delete` of a saved address names its `id`, and when an op carries both, `id` wins. The server replays the list in that order, flushing each op, so its S3-N3 and S3-N6 checks run against the same book, step by step, that the window checked when each action was made. The asset window is the one exception: it can only add addresses and change or delete the ones it is still holding, never a saved one (S7-R5, S7-R6). There an edit folds into its held create and a delete drops it, and the asset save sends the held addresses as they stand at Save, as creates only. That is safe because the window keeps the book free of duplicates after every step and the saved addresses can't change in that window, so the final creates are valid in any order. Rejected for the customer and "Ship To" windows: folding an edit into its held create (it moves the edit back to where the address was added, so "add North Yard, delete Yard, rename North Yard to Yard" would create a second "Yard" before the delete runs and be refused on the server); rebuilding the ops by comparing the book at Save (a name swap, A "X" to "Z", B "Y" to "X", then A "Z" to "Y", becomes two changes, A to "Y" and B to "X", that clash in either order); checking only the end state on the server (the window checks each step as it happens, S3-N6, so the server would then accept books the window can't produce and the per-op handlers would need a second, unchecked mode). | S3-N6 (v25) checks a held address when it is added; where saved addresses can change too, replaying the same steps in the same order is the only way the server and the window give the same answer. | agent |
| D37 | S9-R8 and S9-N2 (v29) read one new `TaxService::getCustomerTaxSettings()`, returning the customer's tax as `getTaxForCompany()` does plus three "turned off for the customer" bits (on in the tax row, off on the customer's `tax_company` row) and `chargesNothing()` (Exempt name, `getRateTotal()` 0, or all three customer settings off). The calculator applies the Ship To tax through `withTaxability()` with each of its settings kept unless turned off, so the result is an unmanaged copy. `getTaxForCompany()` keeps its contract and callers. A customer with no `tax_company` row is never "charges nothing" (S9-N2) and turns nothing off. | `getTaxForCompany()` returns only the customer's settings, having already replaced the tax row's, so the turned-off rule (which needs both) can't be read from it. A separate method keeps the other callers of `getTaxForCompany()` untouched. `withTaxability()` is how the company branch already avoids writing to a shared tax row (SV-8859). `WorkOrderShipToChanger` compares settings in `sameEffectiveTax()` already, so the toast and log follow without a change. | agent |
| D38 | S11-R9 (v29): the Print Work Order decides "differs from the customer's own address" on the FE with the shared `sameAddress()` (D8, the Customer card's `shipToDiffers` rule), fed the customer's address from the `company` computed `WorkOrder.vue` already provides to the card. No backend or payload change. | The printout is built on the FE from data the page already holds; the card and the printout then use one rule, as S5-N6 asks. | agent |
| D39 | The Ship To change mutation gets its own key, `workOrderKeys.changeShipTo(id)` (built as `[...workOrderKeys.all, 'change-ship-to', id]`; since Nikola Milosevic's refactor `aace248961` it is `[...workOrderKeys.invoiceInputSaves(id), 'ship-to']`, beside Bill To's `'bill-to'` under one prefix), set by `useChangeWorkOrderShipToMutation(workOrderId)`. Every place that holds Create Invoice for a Bill To save (`Invoice.vue`'s busy flag and both backstops, `WorkOrder.vue`'s `runCreateInvoice` guard and busy flag) checks this key as well, and `prepareDiscountedInvoice()` waits for the newest Ship To save as it does for Bill To. `workOrderKeys.changeBillTo` keeps its shape. | Additive: SV-14445's merged Bill To key and its tests stay as they are (the FE planner's alternative, one parent key that both keys sit under, reshapes Bill To's key). `POST /api/invoices/create` reads neither payer nor address (`CreateInvoiceRequestDto`), so waiting for the save is enough; no backend change. | agent |
| D40 | S5-E3, S5-E4, S5-E5 and the S11-R9 sentence (v32) follow Bill To's behaviour as SV-14445 built it, per the PRD change log ("Same rule as the Bill To fix SV-14445"): Create Invoice shows busy and can't be pressed while a Ship To change saves; Continue in the "Discount exceeds subtotal" window waits for the save, then creates the invoice, or shows "Invoice not created. The Ship To change could not be saved." / "Invoice not created. The Ship To change is waiting for a connection." (Bill To's messages with "Ship To"; since PRD v35 both are in S5-E3 and PRD §8 word for word); Print Work Order stays unavailable until the save and the re-read finish (`printGate.ts`, already built); the Ship To field stays locked while a pick saves and during a Create Invoice run (`useIsInvoiceRunHeld`, as Bill To's field), so a second pick (S5-E4) waits for the first and each pick toasts its own tax move; the Edit Address window stays over the page until the edit and the re-read finish (already built), so S5-E5's edited address is picked only after it saved. Not asked of Product. **How this read against the v32 wording (v34 and v35 reworded the PRD to this behavior):** S5-E3 and S11-R9 said a click during a save "waits for the save"; here a Create Invoice or Print Work Order click during a save is not taken — the control is busy or unavailable and is pressed again once the save finishes; only Continue in the discount window waits and then creates the invoice by itself. The user kept this on 2026-12-19 after the v32 audit raised it (rejected: remembering the click and creating the invoice or printout by itself, which would also make the shared Create Invoice button act differently for a Ship To save than for a Bill To save).  **Since PRD v34/v35 the PRD says the same:** S5-E3, S5-E4, S5-E5 and S11-R9 were reworded to this behavior, and S5-E3 and PRD §8 now carry the two messages word for word (Chris Ward, "No build change"), so no gap remains between D40 and the PRD. | The user chose to plan it as Bill To's rule without a PRD comment (2026-12-19). Rejected: a pick queue that keeps the field usable during a save (the planner's D-B) — not what Bill To does. | Dipesh Changawala, 2026-12-19 |
| D41 | S10-N5's 500 limit counts the documents Update All would change: the ids the app sends, which are only the documents the user can edit. An address used by 600 Open documents of which the user can edit 450 saves the 450; with 501 or more editable documents the save is refused with S10-N5's message. | The limit bounds the size of one all-or-nothing save and the row locks it takes; documents the save leaves untouched don't make it bigger. It matches S10-N5's first sentence and its message. The PRD's "when more than 500 Open documents use the address" reads wider; Q10 carries this reading with the user's OK. Rejected: counting every Open document that uses the address, which would refuse a save that changes fewer than 500. | Dipesh Changawala, 2026-12-23 |
| D42 | S9-E1 (v35): deleting a work order, estimate or part sale refreshes the tax flags when it had a Ship To tax. `DeleteCommandHandler` (the only delete path: no bulk delete, no Public API delete) keeps the document's `ship_to_tax_id` and organization before `delete()`, then calls the refresher's new `refreshForShipToTaxOf(?Uuid, Uuid)` after `dispatch()` and before `commit()`; `refreshFor(WorkOrder)` delegates to it. The refresher's `flush()` runs the DELETE on the same connection, so the recompute reads the state after the delete, and the flags commit with it. Every other way an Open document stops using a Ship To tax already refreshes (Change Customer in the app and the Public API, the card, Update All, Create Invoice and Close, reversal and reopen), or needs no refresh (Just The Saved Address, a deleted saved address keeps `ship_to_tax_id`, a manual tax change). | One place covers every delete and runs after every `WorkOrderDeletedEvent` subscriber; the live check (`TaxService::isDeletable`) already blocks a wrong delete, so only the Settings button was stale. Rejected: an event subscriber (needs a priority and the tax on the event), the Domain deletion service (legacy EntityManager class), a per-tax recompute (a second home for the rule). Left out: an Open status set to INVOICED without an invoice event (`CreateLineCommandHandler`, `WorkOrderStatusRefresher`), which needs a legacy VOID invoice nothing writes now; the flag errs on "in use". | agent |
| D43 | S10-N5's refusal: the text lives once, in `HeldShipToAddressChangesPayloadParser::UPDATE_ALL_LIMIT` with the public `MAX_OPEN_DOCUMENT_IDS` (500). The direct save (`ChangeShipToAddressRequestDto`'s `Assert\Count` with `maxMessage`) and a held `change` op (parser, `DomainError`) both answer 400 `{"errors":[{"error": text}]}`. (Planned as the key `updateOpenDocumentIds` on the direct path; Phase 11 found that `RequestPayloadValueResolver` validates each DTO parameter with `validatePropertyValue()`, whose violation has an empty property path, which `ErrorJsonResponse` writes as `error`, like every request-DTO `Assert`. The shared resolver stays as it is; the user sees the same text either way.) The limit applies per Update All answer, i.e. per address (S10-N5: "use the address"; carried as Q11 with the user's OK); a held save may carry several, each up to 500. The app checks first: Edit Address refuses more than `UPDATE_ALL_MAX_DOCUMENTS` editable ids (D41) with the same text (`ShipToModel.ts` constants) before it saves or holds anything; on the M2 step the message shows in the sticky action bar above the two buttons, and Update All stays so the user can pick Just The Saved Address. A server refusal on the direct path goes through `showRefusal()` and shows under the form, as every refusal there does. Both server answers must stay 400: Edit Customer shows a 422 as its generic save error. | One constant per side, and the app's check means the held path's refusal only shows if the check is bypassed (then the interceptor toasts the server's text). Rejected: one key for both paths by moving the direct check into the handler (more code moved, no visible difference); a per-save total in the held path (refuses a save whose every answer was allowed, with a message that names no address). | agent |
| D44 | S10-R9: the M2 list is split stably into the documents the user can't edit, then the rest, keeping the server's order (`created_at`, `id`) in each group. More than 10 shows the first 10 and a "Show all" link, a `<button type="button">` styled as a link in `var(--sv-accent-text)` (the design system's text blue, with a dark tier), `data-test-id="button_ship_to_open_documents_show_all"`. It resets when the window opens and each time the step is entered; there is no "Show less". The question and the ids sent still count every document. Scrolling is already met: the dialog card scrolls and its action bar is sticky. | The exact text "Show all" needs a plain button: a `Button`/`q-btn` label is title-cased by `app.scss` ("Show All"). No design board covers v36. | agent |
| D45 | S5-N2 (v35): in history mode, when the version's customer has none of the five address fields (street, Address 2, city, State/Province, ZIP/Postal), `CustomerCard` compares the Ship To with that customer as they are now, read with `useCompanyQuery(liveWorkOrder.company_id)` and enabled only in that case. The field stays hidden while the read loads, and shows read-only (as differing) if the read fails. `WorkOrder.vue`'s injected `company` keeps the version's data. Part sales have no history mode. | The version's own customer, not the store's `customers.company`: a history URL opened directly never loads it, and after a Change Customer it is another customer. Hiding while loading avoids a flash; showing on failure matches the printout rule (no customer address → the row prints). | agent |
| D46 | S4-R3 after v35's S4-R2: the hint hides only when its tax is the one S4-R2 pre-selected. The server (`ViewShipToTaxSuggestionQueryHandler`) returns the hint whenever a tax was used before in the ZIP/Postal on another street, now with its `tax_id`, also when it equals the same-street match's tax; `ShipToTaxSelect` hides it when `hint.tax_id` equals `autoPickedTaxId` (the tax this field pre-selected). So Edit Address (no pre-select since v35) and a window where the user picked a tax first show the hint. Once the user picks a tax, the field forgets its pre-select (`markPicked()` clears `autoPickedTaxId`), so a later hint naming the tax it once pre-selected shows too: the hint hides only while the field still holds the tax it pre-selected (user's decision, 2026-12-23, Phase 11). S4-R2's "only the hint shows" is read as S4-R3's hint, the only hint the PRD defines: in Edit Address, when only a document on the same street used a tax, nothing shows. A hint may name the tax the field already holds (a copied tax, or the user's own pick); S4-R3 allows it. | Found by the v36 code check: the server dropped the hint whenever its tax matched the same-street match's tax, even when nothing was pre-selected, which S4-R3 doesn't allow and which hid the hint Chris's v35 note says Edit Address shows. Only the app knows whether it pre-selected. | agent |

**New dependencies:** none. No Composer or npm package is added.

---

## 4. Database Changes

### New tables / Modified tables

All changes are additive and nullable. The previous release ignores every new column and the new table, with one exception: the Customers list reads `company` with `c.*`, so it returns `default_ship_to_address_id` too (Phase 1, Section 8).

| Table | Change | Doctrine mapping |
|---|---|---|
| `company_ship_to_address` **(new)** | `id BINARY(16)`, `organization_id`, `company_id` (FK → `company`, ON DELETE CASCADE), `name`, `address_1`, `address_2`, `city`, `state_or_province`, `postal_code`, `country_code VARCHAR(4)`, `phone`, `tax_id` (nullable, no FK — D28), `match_key` (the same-location key for S3-N3 and S5-R10, stored as the sha256 hex of the normalized key — D8, user decision 2026-12-09), audit stamps. Index `(company_id)`. | New `ShipToAddress` entity, `Infrastructure/Doctrine/ShipToAddress.orm.xml`; address columns mapped through a `ShipToAddressLines` embeddable with `use-column-prefix="false"` (the `CompanyAddress` shape plus nothing else). |
| `company` | `default_ship_to_address_id BINARY(16) NULL` (FK → `company_ship_to_address`, ON DELETE SET NULL) + index `(default_ship_to_address_id)`. | `Company.orm.xml` field and index (the schema manager needs every FK-backing index declared in the mapping) + `Company::setDefaultShipToAddress()` / `clearDefaultShipToAddress()`. |
| `vehicle_company` | `ship_to_address_id BINARY(16) NULL` (FK, ON DELETE SET NULL) + index `(ship_to_address_id)`. | `VehicleCompany.orm.xml` field and index; `VehicleCompany::pointShipToAt()` / `clearShipTo()`. |
| `work_order` | `ship_to_address_id`, `ship_to_name`, `ship_to_address_1`, `ship_to_address_2`, `ship_to_city`, `ship_to_state_or_province`, `ship_to_postal_code`, `ship_to_country_code`, `ship_to_phone`, `ship_to_tax_id`, `ship_to_match_key`, `ship_to_postal_normalized` — all NULL. No foreign key on `ship_to_address_id` (D28). Index `wo__ship_to_address_id_idx (ship_to_address_id)`; index `(organization_id, ship_to_postal_normalized)`. | `WorkOrder.orm.xml`: a `WorkOrderShipTo` embeddable (Domain) for the copy; scalar fields for the pointer, tax and keys. The copy + pointer + `ship_to_tax_id` shape is D3. |
| `invoice` | `ship_to_name`, `ship_to_address_1`, `ship_to_address_2`, `ship_to_city`, `ship_to_state_or_province`, `ship_to_postal_code`, `ship_to_country_code`, `ship_to_phone` — all NULL. | `Invoice.orm.xml`: new `Invoice\Domain\ShipTo` embeddable beside the existing `customer`, `organization`, `workplace` and `remitTo` embeddables. |

```sql
-- Illustrative shape only, NOT the migration to copy-paste
ALTER TABLE work_order
  ADD COLUMN ship_to_address_id BINARY(16) NULL,
  ADD COLUMN ship_to_tax_id BINARY(16) NULL,
  ADD COLUMN ship_to_postal_normalized VARCHAR(16) NULL,
  -- … the copy columns …
  ALGORITHM=INSTANT;
CREATE INDEX wo__ship_to_address_id_idx ON work_order (ship_to_address_id) ALGORITHM=INPLACE LOCK=NONE;
-- (organization_id, ship_to_postal_normalized) for the tax suggestion, and (decided 2026-12-09, Phase 2 gap)
-- (organization_id, ship_to_tax_id) for the D20 "is an Open document using this tax as its Ship To tax?" check.
CREATE INDEX wo__organization_id_ship_to_tax_id_idx ON work_order (organization_id, ship_to_tax_id) ALGORITHM=INPLACE LOCK=NONE;
```

> ⚠️ Migrations are written **by hand** and verified as a no-op with `bin/console doctrine:migrations:diff --allow-empty-diff` ("No changes detected"). DBAL's schema tools choke on functional/expression indexes in this repo, so the real migration is produced by the implementer against the live schema. Hand-authored FKs must be registered in `MANUALLY_MANAGED_FOREIGN_KEYS`. The plan never picks a migration version: the implementer creates the file with `bin/console doctrine:migrations:generate`, which stamps the real time — a hand-picked round version like `…120000` collides with other branches. See `api/.claude/reference/database.md`. Recent precedents for nullable `work_order` columns added `ALGORITHM=INSTANT`: `Version20261124221301`, `Version20261130163015`. Index creation on `work_order` (~30 indexes already) must be online: `CREATE INDEX … ALGORITHM=INPLACE LOCK=NONE` (space-separated; the comma form is a syntax error on `CREATE INDEX` and `MigrationOnlineDdlSyntaxTest` fails the build on it), or `ALTER TABLE … ADD INDEX …, ALGORITHM=INPLACE, LOCK=NONE`. The two foreign keys on `company` and `vehicle_company` are added with `SET SESSION foreign_key_checks = 0` around the `ALTER`, which lets MySQL add them `ALGORITHM=INPLACE` instead of copying the table; nothing needs validating because the columns are new and all NULL. Precedent: `Version20261001150000`.

### Data migrations

None. No customer has a saved address on release day and every existing document is "This customer" (PRD Release day). There is no backfill: the normalized columns are written by the code that writes the copy, so they're never stale. Their single writer is `WorkOrderShipTo` construction, which every path that sets a document's Ship To uses: `WorkOrderShipToChanger` (the card, Change Customer, "Update All"; these also log, D21) and the creation default and split/reopen copy (no log entry). `company_ship_to_address.match_key` is written only by `ShipToAddress` construction. Every Ship To write stores the State/Province as the region's full name (`CountryRegionCatalog::regionFullName()`, which accepts a full name or a short code), so the Sales Tax column (S12-R4) and QuickBooks `ShipAddr` (S13-R1) always get the full name.

---

## 5. API Changes

All new controllers use `#[IsGranted(PermissionEnum::…)]` (or the expression form below); all reads are organization-scoped (`OrganizationDecorator`). Payload keys follow the DB column names.

### New endpoints

| Method & path | Controller (folder) | Auth | Body / query → response | Errors |
|---|---|---|---|---|
| `GET /api/customers/{company}/ship-to-addresses` | `ShipToAddressListController` (`Customer/Customers/UI/HTTP/ShipToAddress/`) | Anyone who can open a Ship To picker: `is_granted(EDIT_WORK_ORDER) or is_granted(EDIT_PART_SALE)` (the documents, as Change Customer's route gate) `or ROLE_CUSTOMER_CREATE_AND_EDIT` (customer windows) `or ROLE_VEHICLE_CREATE_AND_EDIT or ROLE_WORK_ORDER_CREATE_AND_EDIT` (the asset window, S7-R1a, as the asset create route allows) | → `[{id, name, address_1, address_2, city, state_or_province, postal_code, country_code, phone, tax_id, tax_name, tax_rate, is_default}]`, sorted by name; bounded by the customer's book (≤ tens; no pagination, PRD S6-R1 lists all). `tax_rate` is the tax's **total** rate (`Tax::getRateTotal()`, the sum of its rates, which the app already shows as `rateTotal` in `TaxSelect.vue`), never one rate row; the same goes for `tax_rate` in the tax-suggestion hint and the view payload, and for `rate` in `tax_change` (S4-R1, S4-R3, S6-R2, S9-R4). | 404 company outside organization |
| `POST /api/customers/{company}/ship-to-addresses` | `CreateShipToAddressController` | `ROLE_CUSTOMER_CREATE_AND_EDIT`; `tax_id` additionally needs `is_granted(EDIT_WORK_ORDER)` (D30) | address fields + `tax_id` → the row | S3 server messages; Counter Sale; tax permission; deleted tax; "Already saved as [name]" (S3-N3); "Name already used" (S3-N6) |
| `POST /api/customers/{company}/ship-to-addresses/{shipToAddress}/change` | `ChangeShipToAddressController` | `ROLE_CUSTOMER_CREATE_AND_EDIT`; the tax permission applies only when `tax_id` changes, so a Customers-only user can still edit an address that carries a tax | address fields + `tax_id` + `update_open_document_ids[]` (S10-R4) → the row | as above; the ids are re-filtered on the server (this address, Open, this organization) and each is checked with Change Customer's type-aware check (`is_granted(EDIT_WORK_ORDER)` with no subject, or `is_granted(EDIT_PART_SALE, $document)`; `WorkOrderEditVoter` abstains when given a subject, and the organization voter would then grant it to everyone in the organization); a document the user can't edit is skipped and keeps the old address (M3, S10-N1); an Invoiced one never changes |
| `POST /api/customers/{company}/ship-to-addresses/{shipToAddress}/delete` | `DeleteShipToAddressController` | `ROLE_CUSTOMER_CREATE_AND_EDIT` | → 204; clears the default (S10-R8) and asset pointers (S7-R9); nulls document pointers, copies kept (S10-R7) | — |
| `GET /api/customers/{company}/ship-to-addresses/{shipToAddress}/open-documents` | `ShipToAddressOpenDocumentListController` (`VehicleService/WorkOrders/UI/HTTP/ShipToAddressOpenDocuments/`: it lists documents and needs their edit voters) | `ROLE_CUSTOMER_CREATE_AND_EDIT` | → `[{work_order_id, kind: "work_order"\|"estimate"\|"part_sale", number, can_edit}]`; `kind` is `part_sale` for a part sale, `estimate` for a work order in Estimate status, else `work_order` (S10-R1, M2, S10-N1) | — |
| `POST /api/customers/{company}/default-ship-to` | `ChangeDefaultShipToAddressController` (the "Ship To" window, S2) | `ROLE_CUSTOMER_CREATE_AND_EDIT` | `default_ship_to_address_id` (or `null`) + held `ship_to_address_changes` (as on customer change, D36) → 204 | Counter Sale; the S3 server messages, including "Already saved as [name]" (S3-N3) and "Name already used" (S3-N6); S4's two tax refusals ("You need permission to change a work order's tax to set the tax on a Ship To." and "That tax no longer exists. Choose another tax.") |
| `GET /api/ship-to-addresses/suggestions?query=&company_id=` | `ShipToAddressSuggestionListController` | Whoever can open Add Address: `is_granted(EDIT_WORK_ORDER) or is_granted(EDIT_PART_SALE) or ROLE_CUSTOMER_CREATE_AND_EDIT` | → ≤5 `[{company_id, company_name, ship_to_address_id\|null, name, address_1, address_2, city, state_or_province, postal_code, country_code, phone, tax_id\|null, tax_name, tax_rate}]` (tax omitted without `is_granted(EDIT_WORK_ORDER)`, S6-N3, D30; `tax_rate` is the total rate, as in the list above) | `query` under 3 non-space chars → `[]` |
| `GET /api/ship-to-addresses/tax-suggestion?address_1=&city=&postal_code=` | `ViewShipToTaxSuggestionController` (`VehicleService/WorkOrders/UI/HTTP/ShipToTaxSuggestion/`) | `is_granted(EDIT_WORK_ORDER)` (D30) | → `{preselect_tax_id\|null, hint: {postal_code, tax_name, tax_rate}\|null}` (S4-R2, S4-R3) | — |
| `POST /api/work-orders/{workOrder}/ship-to` | `ChangeWorkOrderShipToController` (`VehicleService/WorkOrders/UI/HTTP/ChangeShipTo/`) | Change Customer's gate: `is_granted(EDIT_WORK_ORDER) or is_granted(EDIT_PART_SALE)` on the route, type-aware re-check in the body (copy `ChangeCustomer/ChangeController`) | one of: `{mode: "customer"}`, `{mode: "saved", ship_to_address_id}`, `{mode: "one_off", address…, tax_id, save_to_customer: bool}`, `{mode: "edit_one_off", address…, tax_id}` → `{ship_to, tax_change}`. A `tax_id` in `one_off` needs `is_granted(EDIT_WORK_ORDER)`; in `edit_one_off` only when it differs from the one-off's current tax (D30). `tax_change` is `null` whenever the document's tax is the same tax after the change as before (S9-N4), which covers a Ship To whose tax equals the one already applied, "This customer" on a document already on its usual tax, a manual tax (S9-N1) or a customer whose own tax charges nothing (S9-N2, v29) deciding the tax, an `edit_one_off` that left the one-off's tax as it was, and nothing changing at all. When the document's tax did change it is `{name, rate}` if the Ship To's own tax decided the new tax (S9-R4), or `"usual"` if the pick was "This customer" or a Ship To with no tax of its own (S9-R5, S9-N3). See D33. `save_to_customer: true` also needs 'Customers → Create & Edit' and is refused on Counter Sale (S5-N4, S5-N5, D27). | M1 (409); "Already saved as [name]" when a `one_off` or `edit_one_off` matches a saved address of this customer (S5-R10); the S3 field messages (required fields, country, State/Province, ZIP/Postal shape) but never "Name already used": a one-off may use any Name (S3-N6); with `save_to_customer: true`, the saved-address rules too, "Name already used" included (S3-N6); S4's two tax refusals ("You need permission to change a work order's tax to set the tax on a Ship To." and "That tax no longer exists. Choose another tax."); Customers permission for `save_to_customer` |

### Modified endpoints

| Endpoint | Change |
|---|---|
| `POST /api/customers/create`, `POST /api/customers/change` (`CreateRequestDto`, `ChangeRequestDto`) | Accept `default_ship_to_address_id` (a held id or saved id) and `ship_to_address_changes: [{op: create\|change\|delete, client_id, id?, …fields, update_open_document_ids?}]`: one op per user action, in the order made. Every `create` sends a `client_id`; a `change` or `delete` of a still-held address sends that `client_id`, and one of a saved address sends its `id`; when both are sent, `id` wins (D36). Applied in the customer save's transaction (D9), op by op in that order. Errors: the S3 server messages, including "Already saved as [name]" (S3-N3) and "Name already used" (S3-N6), and S4's two tax refusals ("You need permission to change a work order's tax to set the tax on a Ship To." and "That tax no longer exists. Choose another tax."). Counter Sale refused. On create, either key without `ROLE_CUSTOMER_CREATE_AND_EDIT` is refused: that route also admits Work-orders editors (D27); `/change` already requires it. |
| Vehicle create / change (`VehicleService/Vehicles/UI/HTTP/{Create,Change}`) | Accept `ship_to_address_id` (must belong to the customer, else the S7 message) with a sent flag (D6: not sent = unchanged), and held `ship_to_address_changes` (creates only, S7-R5: the held addresses as they stand at Save, since in the asset window an edit folds into its held create and a delete drops it, D36); errors: the S7 message, Counter Sale, the S3 server messages, including "Already saved as [name]" (S3-N3) and "Name already used" (S3-N6), and S4's two tax refusals ("You need permission to change a work order's tax to set the tax on a Ship To." and "That tax no longer exists. Choose another tax."). |
| Customer view (`GET /api/customers/view/{companyId}`, `Customer/Customers/Application/View/ViewController.php`) — what Edit Customer loads | Add `default_ship_to_address_id`. S1-N2 reads Bill To's `is_system_default`, already in this payload (D18). |
| Work order / part sale view payload (`WorkOrderDetailsFetcher`) | Add `ship_to: {address_id, name, address_1, address_2, city, state_or_province, postal_code, country_code, phone, tax_id, tax_name, tax_rate} \| null` and the customer's `is_system_default` (S5-N5, D18). |
| Customer page profile (`DbalCustomerPageQueryRepository::profile()`) | Add `default_ship_to` (one-line fields for S2-R1). `is_system_default` is already there (Bill To, D18). |
| Asset page payload (`VehicleService/Vehicles/Application/HTTP/ListVehicleInvoices/ListingQueryHandler.php`, `vehicle_info`) | Add `ship_to_name` from the asset's link with the page's customer (S7-R8). |
| Sales Tax report (`SalesTaxReportRequestDto`) and its export | Screen rows and CSV rows gain `ship_to` (`"[City], [State/Province full name]"` or empty), the CSV column headed "Ship To" right after Customer. The list request's existing `pagination.sortBy` / `descending` sort by Ship To (`shipTo` from the app, `ship_to` on the server, D15); no new parameter; the export keeps today's order. |
| Work Order Log payload (`WorkOrderAuditHistoryEntry` source) | `eventName` "Ship To changed" + `originalShipTo` / `newShipTo` one-line strings. |
| Customer portal `InvoiceResource` | Add a read-only `shipTo` block alongside the raw keys (S15-R1). |
| Public API | No contract change (S15-R2). The asset update (`OpenApi/Asset/UI/HTTP/Update/UpdateAssetCommandFactory.php`) builds the asset `ChangeCommand` Phase 3 extends, and leaves the Ship To unchanged because it never sends it (S15-R3, D6). |
| `POST /api/customers/{company}/ship-to-addresses/{shipToAddress}/change` | S10-N5 (Phase 11, D43): more than 500 `update_open_document_ids` → 400 `{"errors":[{"error":"Update All can change up to 500 documents at once. Choose Just The Saved Address."}]}` (was Symfony's default text; the key is `error`, as for every request-DTO constraint, see D43). |
| Held `ship_to_address_changes` on `POST /api/customers/create`, `POST /api/customers/change` and `POST /api/customers/{company}/default-ship-to` | S10-N5 (Phase 11, D43): a `change` op with more than 500 `update_open_document_ids` → 400 `{"errors":[{"error":"<the same text>"}]}` (was "Invalid Ship To address change."). The limit is per op, i.e. per address. |
| `GET /api/ship-to-addresses/tax-suggestion` | S4-R3 (Phase 11, D46): `hint` comes back whenever a tax was used before in the ZIP/Postal on another street, now with `tax_id`; the app hides it when that tax is the one it pre-selected. |
| `POST /api/work-orders/delete` | S9-E1 (Phase 11, D42): no contract change; deleting a document with a Ship To tax recomputes the organization's tax `is_deletable` flags in the same transaction. |

Pagination: the suggestion list is capped at 5 (S6-R7), the M2 list is bounded by one address's Open documents, the picker by one customer's book. No new unbounded list.

---

## 6. Implementation Phases

Phases 1–8 carry ⏸ GATE Bill To branch pushed, decision D24. Phase 0 is a small prep PR off `develop` with no gate (D32). Phases 1–4 are backend, 5–8 frontend; each FE phase depends on the BE phase that serves it.

### Phase 0: Prep PR — Customers list rollback safety (off develop, D32)

**Implements:** no requirement; rollback safety for Phase 1's `company.default_ship_to_address_id` (Section 8)
**Depends on:** Nothing. This is a separate branch and PR off `develop`, not the Ship To branch. Ticket SV-13940; the branch is named after it. It must be released before Ship To.

| File | Action | Description |
|------|--------|-------------|
| `api/src/Customer/Customers/Application/Listing/ListingQueryHandler.php` | Modify | ✅ Done (PR #4870, merged 2026-12-08). `'default_ship_to_address_id'` added to the existing `unset(...)` that drops `customer_id`, `tax_id` and the others, with a one-line comment. The `AuditStampColumns::strip($element)` call is unchanged, so it doesn't collide with Bill To's strip line; a trial merge of develop into Bill To's branch keeps both lines with no conflict in this file. |

#### Unit / Integration tests:
- ✅ Done (PR #4870). `CustomersListingAuditStampLeakTest` gained a test that adds the column to the test database when it's missing, fills it with bytes `json_encode` can't represent, and checks the list and `?search=` both load without the key. It fails if the `unset` line is reverted. When develop is next merged into Bill To's branch, this test file conflicts with Bill To's own new test (`testACustomerWithADefaultBillToIsListedWithNoNewKey`), added at the same spot; keep both methods and both helpers (trial merge, 2026-12-08).

#### Verification (Definition of Done gates):
- **Static (scoped):** `composer cs-fix`, `phpstan`, `pest` on the changed file.
- **Smoke:** the Customers list returns 200.

---

### Phase 1: Backend — address book, reference data, matching

**Implements:** S3-R7, S3-R8, S3-R9, S3-N1, S3-N2, S3-N3, S3-N4, S3-N6, S3-E1 (server side), S4-N1, S4-N2 (server side), S5-N6 (rule), S6-R4, S6-R5, S6-R6, S6-R7, S6-R8, S6-R9, S6-R11, S6-N1, S6-N2, S6-N3 (server side), S6-N5, S10-N4, S5-R9 (edit and delete from the card), S1-N2 / S5-N5 refusal, S10-R8, S7-R9 (delete effects)
**Depends on:** Nothing (starting point, on the Bill To branch)

#### Database changes:
| Migration/Change | Description |
|-----------------|-------------|
| New migration (version from `doctrine:migrations:generate`) | `company_ship_to_address` table; `company.default_ship_to_address_id`; `vehicle_company.ship_to_address_id`. |

#### Backend changes (`api/`):
| File | Action | Description |
|------|--------|-------------|
| `api/src/Shared/Infrastructure/Address/country-regions.json` | Create | Country list + per-country regions `{name, shortCode}`, generated from `app/src/utils/countryRegion.ts` (D7). |
| `tools/country-regions/export-country-regions.mjs` | Create | Regenerates the JSON from the TS list. It also writes `api/src/Shared/Infrastructure/Address/country-regions.json.sha256` (the JSON's sha256), and a backend unit test fails when the JSON no longer matches it, so a hand edit to the JSON fails backend CI, which runs on `api/**` changes (Phase 1 review SR-13, user decision 2026-12-09: no `.github/` change). |
| `api/src/Shared/Domain/Address/CountryRegionCatalog.php` (interface) + `api/src/Shared/Infrastructure/Address/JsonCountryRegionCatalog.php` | Create | `countryExists()`, `regionsOf()`, `hasRegion()`, `regionShortCode()`, `regionFullName()`. `hasRegion()` and `regionFullName()` accept the full name or the short code, so a copied address or an API value in either form is accepted and stored as the full name. |
| `api/src/Shared/Domain/Address/AddressMatchKey.php` | Create | Pure value logic for D8: `sameLocationKey(street, city, postal)` and `nameKey(name)` (S3-N4: capitals and extra spaces ignored, commas count), `normalizedPostal()` (every space stripped), `sameAddress(a, b)` (S5-N6: capitals, commas and extra spaces ignored, every space in ZIP/Postal stripped). |
| `api/src/Customer/Customers/Domain/ShipToAddress/ShipToAddress.php`, `ShipToAddressLines.php`, `ShipToAddressId.php`, `ShipToAddressRepository.php` | Create | Aggregate (D2). Factory refuses Counter Sale; computes `match_key`. |
| `api/src/Shared/Domain/Address/ShipToAddressFieldRules.php` | Create | The field half of Story 3's Error Handling, a domain service injected with `CountryRegionCatalog`: the required fields, "Choose a country.", "Choose a State/Province in the chosen country." and the ZIP/Postal shapes, each a `DomainError` with the PRD text. It also turns the State/Province into its full name (`regionFullName()`) before the address is built, so saved and one-off addresses alike store the full name (S12-R4, S13-R1). Shared, so Phase 2's one-off path runs the same field rules without reaching into Customer (D31). It knows nothing about a customer's book, so it never says "Already saved as [name]" or "Name already used". |
| `api/src/Customer/Customers/Domain/ShipToAddress/ShipToAddressValidator.php` | Create | The saved-address rules: runs `ShipToAddressFieldRules` first, then S4's two tax refusals, Counter Sale, "Already saved as [name]" (S3-N3 within the customer's book) and "Name already used" (S3-N6: a Name another saved address of this customer already has, compared with the S3-N4 normalization — capitals and extra spaces ignored — and skipping the address being edited). Used only for saved addresses; a one-off never goes through it (S3-N6: a one-off may use any Name). Both checks run over the customer's own saved addresses only, off the one `ShipToAddressRepository` read the address check already makes, so the name check adds no query. Throws `DomainError` with the PRD text. The State/Province full name comes from `ShipToAddressFieldRules`. Whether a tax still exists is read through the Tax context's query side, not its repository. |
| `api/src/Customer/Customers/Infrastructure/Doctrine/ShipToAddress.orm.xml`, `ShipToAddressLines.orm.xml` | Create | Mapping. |
| `api/src/Customer/Customers/Infrastructure/Persistence/DoctrineShipToAddressRepository.php` | Create | Writer repository. |
| `api/src/Customer/Customers/Application/Integration/Event/ShipToAddressDeletedEvent.php`, `ShipToAddressChangedEvent.php` | Create | Published integration events (D31). The delete handler clears `company.default_ship_to_address_id` itself (S10-R8), flushes, then publishes `ShipToAddressDeletedEvent` inside its transaction. `ShipToAddressChangedEvent` carries the address's new values, its old tax and the `update_open_document_ids` (Phase 3 subscribes). |
| `api/src/VehicleService/VehicleCompany/Application/Integration/EventSubscriber/ClearShipToOnShipToAddressDeleted.php` + a set-based method on the `vehicle_company` writer repository | Create | `IntegrationEventSubscriber`: nulls `vehicle_company.ship_to_address_id` for the deleted address in one `UPDATE` (S7-R9). |
| `api/src/Customer/Customers/Application/Query/ShipToAddress/ShipToAddressQueryRepositoryInterface.php` + `ShipToAddressView.php` | Create | Customer's published read port (D31): `listForCompany()`, `findForCompany(id, companyId)`, `defaultForCompany(companyId)`, all returning `ShipToAddressView` DTOs with the tax id. |
| `api/src/Customer/Customers/Infrastructure/Persistence/Query/Dbal/DbalShipToAddressQueryRepository.php` | Create | Implements the port on the writer. Reader (`#[ReadReplica]`): `suggestions(query, excludeCompanyId)`. SQL does the word-start match itself (S6-R6), portably: `c.name LIKE 'term%'` OR `LIKE '% term%'`, `'%-term%'`, `'%/term%'`, `'%&term%'`, `'%,term%'`, `'%.term%'`, `'%(term%'` (`%` and `_` in the term escaped; capitals ignored by the column's collation), organization-scoped (S6-N5), this customer and the walk-in Counter Sale customer excluded (S6-N1; Counter Sale is Bill To's `company.is_system_default`, D18), `ORDER BY c.name, c.id` on `c__organization_id_name_idx`, read in keyset batches of 50 customers with each batch's saved addresses loaded in one `company_id IN (…)` query, `ORDER BY company_id, name`. PHP then drops S6-N1 (a main address with no street; and any address at the same location as one this customer already has — its own main address or any address in its book — by `AddressMatchKey`) and S6-N2 (no ZIP/Postal, or a State/Province outside its country's list, `CountryRegionCatalog`) **before** counting to 5 (Product's review note), and reads the next batch until 5 survive or the matches run out: customers A–Z, each customer's main address first, then its saved addresses by name (S6-R7). User decision 2026-12-09 (Phase 1 review SR-5): the cheap filters (this customer, Counter Sale, a main address with no street or no ZIP/Postal) move into the SQL, and the loop keeps a safety cap of 20 batches (1,000 customers). |
| `api/src/Customer/Customers/Application/{Command,Handler,Query,DTO}/ShipToAddress/*` | Create | `CreateShipToAddressCommand`/`Handler` (the command carries a caller-generated `ShipToAddressId`, so VehicleService can point at the address it creates), `ChangeShipToAddressCommand`/`Handler` (open-document update is Phase 3), `DeleteShipToAddressCommand`/`Handler`, `ShipToAddressListQuery`/`Handler`, `ShipToAddressSuggestionListQuery`/`Handler`. |
| `api/src/Customer/Customers/UI/HTTP/ShipToAddress/*` + `DTO/` | Create | The five controllers from Section 5 that this phase serves. |
| `api/src/Customer/Customers/Domain/Company.php`, `Company.orm.xml` | Modify | `default_ship_to_address_id`. |
| `api/src/Customer/Customers/Application/Delete/DeleteCommandHandler.php` | Modify | Before `CompanyRepository::delete()`, delete the customer's saved addresses through the address repository, in the same transaction (S10-N4, D35). A customer with documents can't be deleted at all, so no document's copy is affected; `company_ship_to_address`'s `ON DELETE CASCADE` stays as the safety net (D28). |
| `api/src/VehicleService/VehicleCompany/Domain/VehicleCompany.php`, its `.orm.xml` | Modify | `ship_to_address_id`. |
| `api/src/Shared/Infrastructure/Doctrine/Schema/ExpressionIndexFilteringMySQLSchemaManager.php` (`MANUALLY_MANAGED_FOREIGN_KEYS`) | Modify | Register the hand-authored FKs. |
| `api/config/packages/doctrine.yaml` | Modify | Added in implementation, accepted by the user (Phase 1 review SR-4, 2026-12-09): a `Customer_ShipToAddress` mapping entry, because the mapping files live in `Infrastructure/Doctrine/ShipToAddress/` (Deposit precedent). |
| `api/src/Tax/Domain/Repository/TaxExistenceQueryRepositoryInterface.php` + `api/src/Tax/Infrastructure/Persistence/Query/Dbal/DbalTaxExistenceQueryRepository.php` | Create | Added in implementation, accepted by the user (SR-4): the Tax context's query side for "does this tax still exist" (S4-N2), which didn't exist; organization-scoped, writer. |
| `api/src/Shared/Domain/Address/ShipToAddressFields.php` | Create | Added in implementation, accepted by the user (SR-4): the value object `ShipToAddressFieldRules` returns and the aggregate and change event take. |
| `api/src/Customer/Customers/Application/Listing/ListingQueryHandler.php` | Check | The list selects `c.*`, and `json_encode` can't represent a raw BINARY(16), so without dropping it the Customers list fails for an organization as soon as one of its customers has a default Ship To (the SV-9682 class). Phase 0 (PR #4870) already drops `default_ship_to_address_id` in the list's `unset(...)`; once develop has reached this branch (develop → Bill To's branch → here), confirm it's there and add nothing. Leave the `AuditStampColumns::strip(...)` call as Bill To has it. Before closing the phase, search the branch for any other whole-row read of `company`, `vehicle_company` or `work_order` (`c.*`, `vc.*`, `wo.*`) that reaches `json_encode`, and strip the new BINARY(16) columns there too; none existed on 2026-12-07. |

#### Key code changes:

```php
// api/src/Shared/Domain/Address/AddressMatchKey.php — one rule, used by every match in the feature
final class AddressMatchKey
{
    public static function normalizedPostal(?string $postal): string
    {
        return strtoupper(preg_replace('/\s+/', '', (string) $postal));
    }

    // S3-N3 with S3-N4 (also S4-R2, S5-R10, S6-N1)
    public static function sameLocationKey(?string $street, ?string $city, ?string $postal): string
    {
        return self::words($street).'|'.self::words($city).'|'.self::normalizedPostal($postal);
    }

    // S3-N6 with S3-N4: a saved address's Name
    public static function nameKey(?string $name): string
    {
        return self::words($name);
    }

    // S3-N4 ignores capitals and extra spaces only; commas still count. sameAddress() (S5-N6) is the one rule that also drops commas.
    private static function words(?string $value): string
    {
        return trim(preg_replace('/\s+/u', ' ', mb_strtolower((string) $value)));
    }
}
```

#### Unit / Integration tests:
- Handler tests (not command/controller tests): create/change/delete, Counter Sale refusal, tax permission (a role with only 'Work orders → View' is refused) and deleted-tax refusals, duplicate-address refusal (S3-N3), duplicate-name refusal (S3-N6: "yard" refused against a saved "Yard", and "Yard  2" against "Yard 2"; an edit that keeps the address's own name is allowed; another customer's name is allowed), out-of-list State/Province refused (S3-E1), delete clears the default and, through the subscriber, the asset pointers; a State/Province sent as a short code is stored as the full name.
- Suggestions: word-start on each of the seven delimiters and not mid-word ("son" doesn't find "Johnson"); every S6-N1 case (own main address, own book, same location as one of them, a main address with no street, the Counter Sale customer) and S6-N2 filtered before the cap, so 5 are returned even when the first matches are filtered out; customers A–Z, each customer's main address first, then its saved addresses by name (S6-R7).
- `AddressMatchKey`, `ShipToAddressFieldRules` and `JsonCountryRegionCatalog` unit tests; the shared vector file (`app` and `api` both run it) for D8.
- Functional: the five endpoints, incl. tenant isolation (another organization's company → 404) and suggestions honoring S6-N1/S6-N2 before the cap; suggestions never return the Counter Sale customer, a main address with no street, or a customer of another organization (S6-N1, S6-N5).
- Deleting a customer deletes its saved addresses, and a later suggestion search no longer finds them (S10-N4, D35).
- Functional: the Customers list returns 200 when a customer has a default Ship To, and no row has a `default_ship_to_address_id` key.
- Parity: a Vitest spec in `app/src/utils/tests/` that loads the backend JSON and compares it with `getCountries()` / `getRegions()` (`fe-ci-checks.yml` checks out the whole repository, so the spec reads the JSON from `api/` directly).

#### Verification (Definition of Done gates):
- **Static (scoped):** `composer cs-fix`, `phpstan`, `pest` on the changed files.
- **Migration gate:** `doctrine:migrations:migrate`, then `migrations:diff --allow-empty-diff` reports no changes.
- **Smoke:** `bin/smoke-test.sh` — no 500s.

---

### Phase 2: Backend — the document's Ship To, tax, defaults, log

**Implements:** S1-R5, S5-R3, S5-R5, S5-R7, S5-R9, S5-R10, S5-N3, S5-E1, S5-E2 (server side), S4-R2, S4-R3 (lookup), S8-R1, S8-R2, S8-R3, S8-R4, S8-R5, S8-R7, S8-R8, S8-R10, S8-N1, S8-N2, S8-N3, S8-R9, S10-R7, S9-R1, S9-R2, S9-R3, S9-R4, S9-R5, S9-R6, S9-R7, S9-N1, S9-N2, S9-N3, S9-N4, S9-N5, S9-E1, S3-N6 (a one-off may use any Name; `save_to_customer` is name-checked), S12-R1, S12-R2, S12-R3, S12-N1 (server side), S11-R9 / S11-R10 estimate data (view payload), S4-N1 (one-off side: `edit_one_off` keeps the tax)
**Depends on:** Phase 1

#### Database changes:
| Migration/Change | Description |
|-----------------|-------------|
| New migration | `work_order` Ship To columns + two indexes (Section 4). |

#### Backend changes (`api/`):
| File | Action | Description |
|------|--------|-------------|
| `api/src/VehicleService/WorkOrders/Domain/WorkOrderShipTo.php` + `.orm.xml` | Create | The copy embeddable; builds the match keys. |
| `api/src/VehicleService/WorkOrders/Domain/WorkOrder.php`, `WorkOrder.orm.xml` | Modify | Fields; `changeShipTo()`; `assertShipToUnlocked()` (D19); `getShipToTaxId()`. |
| `api/src/VehicleService/WorkOrders/Application/Service/WorkOrder/WorkOrderShipToChanger.php` | Create | The one rule for setting a Ship To (mirrors `WorkOrderTaxChanger`): lock check, copy, `ship_to_tax_id`, no-op on same value (S12-N1), `recordShipToChanged()`, `updateIsDeletableForAllTaxes()` when `ship_to_tax_id` changes (as `WorkOrderTaxChanger` does), then compares `initializeTax()` before/after to call `recordTaxOverridden()` (S12-R2), which still turns on the tax actually moving. The toast it returns follows the document's tax actually moving (S9-R4, S9-R5, S9-N3, S9-N4, D33). It reuses the `initializeTax()` before/after comparison it already makes for `recordTaxOverridden()`: same tax after as before → `null`; changed → `{name, rate}` when the Ship To's own tax decided the new tax, `"usual"` when the pick was "This customer" or a Ship To with no tax of its own. So a Ship To whose tax equals the one already applied shows nothing, "This customer" on a document already on its usual tax shows nothing, a manual tax and a customer whose own tax charges nothing (S9-N2, v29) never toast (their tax doesn't move), and an `edit_one_off` toasts only when its tax change moves the document's tax. It writes only the document's Ship To and `ship_to_tax_id`: deposits (payments held on the document) are never read or written, so a tax move changes the total and the balance only (S9-R7). |
| `api/src/VehicleService/WorkOrders/Application/Service/WorkOrder/WorkOrderShipToDefaulter.php` | Create | S8-R1 to S8-R3, S8-N3: asset link's pointer → customer default → none; brings the address's tax unless it no longer exists. Reads the address and the default through Customer's `ShipToAddressQueryRepositoryInterface` (D31). A pointer to an address that isn't this customer's (left behind by Change Customer during a rollback window) is skipped. Returns the value; at creation it is set with no log entry (D21), while Change Customer applies it through `WorkOrderShipToChanger`, which logs (S12-R3). |
| `api/src/VehicleService/WorkOrders/Application/Integration/EventSubscriber/ClearShipToPointerOnShipToAddressDeleted.php` + a set-based method on a `work_order` writer repository | Create | `IntegrationEventSubscriber` on `ShipToAddressDeletedEvent`: nulls `work_order.ship_to_address_id` in one `UPDATE` on `wo__ship_to_address_id_idx`, in the delete's transaction: documents keep their copies and show them as one-offs (S10-R7, D28). |
| `api/src/VehicleService/WorkOrders/Domain/Service/WorkOrderTaxCalculator.php` | Modify | D4 precedence. |
| `api/src/VehicleService/WorkOrders/Infrastructure/Persistence/PartSaleListPricing/DoctrinePartSaleListPricingPreloader.php`, `PreloadedTaxService` | Modify | Preload `ship_to_tax_id` with the page's taxes (no N+1); extend `PartSaleListPricingPreloadParityTest`. |
| `api/src/Tax/Domain/Service/TaxService.php` + a new Tax query repository | Modify / Create | `isDeletable()` also asks a new Tax query repository whether an Open document's `ship_to_tax_id` holds the tax (read-side SQL on `work_order` by its `TABLE_NAME`) (D20). `workOrdersUsingTaxExists()` and `getActiveTax()` are unchanged. |
| `api/src/VehicleService/WorkOrders/UI/HTTP/ChangeShipTo/ChangeWorkOrderShipToController.php` + `DTO/ChangeWorkOrderShipToRequestDto.php` | Create | Section 5 gate and contract. |
| `api/src/VehicleService/WorkOrders/Application/Handler/ChangeShipTo/ChangeWorkOrderShipToCommandHandler.php` (+ command) | Create | Check → `WorkOrderRowLocker::lockForUpdate()` → refresh → re-assert (S5-E2) → changer. `saved` reads the address through Customer's port and refuses one that isn't this customer's. `save_to_customer` creates the saved address in the same transaction through Customer's create handler, injected directly (S5-R5, D31), and is refused without 'Customers → Create & Edit' or on Counter Sale (S5-N4, S5-N5, D27). A `one_off` or `edit_one_off` address runs `ShipToAddressFieldRules` (which also stores the State/Province as its full name), the tax checks (D30, and "That tax no longer exists. Choose another tax." for a tax deleted meanwhile, read through the Tax context's query side) and the S5-R10 refusal via `AddressMatchKey` against this customer's saved addresses (read through Customer's port), and nothing else: no Name check (S3-N6: a one-off may use any Name) and no Counter Sale refusal (S5-N5: Counter Sale takes one-offs). With `save_to_customer: true`, Customer's create handler then runs the full saved-address rules, so a used Name is refused with "Name already used" (S3-N6) and nothing is written. |
| `api/src/VehicleService/WorkOrders/UI/HTTP/ShipToTaxSuggestion/ViewShipToTaxSuggestionController.php` + query/handler + DBAL query on the writer | Create | S4-R2: most recently updated document with the same location key and a Ship To tax that still exists; S4-R3: same postal elsewhere, suppressed when equal to the pre-select. Uses `(organization_id, ship_to_postal_normalized)`. |
| `api/src/VehicleService/WorkOrders/Application/Service/ServiceWorkOrderOpener.php` (`open()`) | Modify | The single funnel every service work order is opened through, so the defaulter is called here once (S8-R7, S8-R8): New Work Order, including one opened from the schedule with an appointment (`CreateWorkOrderController` → `CreateWorkOrderCommandHandler`); Maintenance (`VehicleService/Maintenance/Application/Handler/WorkOrder/CreateWorkOrderForEnrolledServiceCommandHandler.php`); Inspections (`VehicleService/Inspections/Infrastructure/WorkOrder/WorkOrdersBuildTargetWorkOrderCreator.php`, via `CreateWorkOrderCommand`); and the Public API (`POST /api/v1/work-orders` → `CreateWorkOrderCommandFactory` → the same command), which takes the default with no change to its request or response (S8-R9, D10). The defaulter runs only at creation, so saving a customer default never reaches existing documents (S1-R5, S8-N1). |
| `api/src/VehicleService/WorkOrders/Application/PartSale/Create/CreateCommandHandler.php` | Modify | New Part Sale: same defaulter call (S8-R7). |
| `api/src/VehicleService/WorkOrders/Application/ChangeCustomer/ChangeCommandHandler.php` (since SV-14040: `Application/Handler/ChangeCustomer/ChangeCustomerCommandHandler.php` + `Application/Service/WorkOrder/WorkOrderCustomerChanger.php`) | Modify | On an Open document with a new customer: defaulter from the new customer only (S8-R4, S8-R10), log entries (S12-R3), no toast and the response unchanged, even when the reset moves the tax (S9-N5, D33); contact-only change keeps it; Invoiced keeps it (S8-N2). After the customer switch the handler leaves by one of three paths (a part sale moved to Counter Sale, a document with no asset, a document with an asset); the reset runs once, before they branch, so none of them skips it. |
| `Application/SplitWorkOrder/SplitWorkOrderCommandHandler.php`, `Domain/PartSale/Split/Service/PartSaleSplitter.php` (called by `SplitPartSaleCommandHandler`), `Domain/PayedWorkOrderReopenedSubscriber.php` | Modify | Where the new document is constructed: copy the parent's Ship To copy, `ship_to_address_id` and `ship_to_tax_id`, no default (S8-R5), so the new document still counts as using the saved address (M2). None of them goes through `ServiceWorkOrderOpener`, so the defaulter never runs on a split or reopen. |
| `api/src/VehicleService/WorkOrders/Domain/Event/WorkOrder/WorkOrderHistoryEvents.php`, `Application/Service/WorkOrder/WorkOrderEventDispatcher.php`, `Application/DTO/WorkOrderHistoryPayloadDto.php`, `Application/DTO/WorkOrderHistoryDto.php` (the search reads its fields; Bill To added its log fields to both DTOs), `Infrastructure/Persistence/History/WorkOrderHistoryResolver`, `Application/Service/History/WorkOrderHistorySearch.php` | Modify | `SHIP_TO_CHANGED` + label "Ship To changed"; `recordShipToChanged()` composes `"[name] · [street] [Address 2] · [City], [State] [ZIP]"` or "This customer" (S12-R1) in the dispatcher, not the DTO. `originalShipTo` / `newShipTo` join `WorkOrderHistorySearch::SEARCHED`, because the log's search box covers every value the dialog shows (SV-10981); left out, this would be the one entry the search can't find. |
| `WorkOrderDetailsFetcher` | Modify | `ship_to` block in the view payload (stays on the writer). |
| `api/src/VehicleService/WorkOrders/Application/Query/ShipTo/WorkOrderShipToQueryRepositoryInterface.php` + DBAL implementation | Create | VehicleService's published read port for a document's Ship To copy, used by Invoicing (D31). |
| `api/src/VehicleService/WorkOrders/Application/Service/WorkOrder/ShipToTaxDeletabilityRefresher.php` | Create | (Added in review, user-accepted 2026-12-09, SR-16.) Recomputes `tax.is_deletable` for the organization when a document carrying a Ship To tax changes lifecycle: at creation (opener and part-sale create), and from the two invoice subscribers below. `PayedWorkOrderReopenedSubscriber` calls `TaxService::updateIsDeletableForAllTaxes` directly. |
| `api/src/VehicleService/WorkOrders/Application/Integration/EventSubscriber/RefreshShipToTaxDeletabilityOnInvoiceCreated.php`, `RefreshShipToTaxDeletabilityOnInvoiceReversed.php` | Create | (SR-16, user-accepted.) Integration subscribers on `InvoiceCreatedEvent` (Create Invoice and Close) and `InvoiceReversedEvent` (reversal and Close reopen) that call the refresher. |
| `api/src/VehicleService/WorkOrders/Application/DTO/ShipTo/EffectiveTaxSnapshot.php` | Create | (SR-16, user-accepted.) The document's tax before a change (id, name, rate, three taxability flags). Change Customer takes it before moving the customer, so the changer compares against the old customer's tax (SR-6). |
| `api/src/Tax/Domain/Service/TaxService.php` (`findInOrganization()`) | Modify | (SR-16, user-accepted.) The calculator's Ship To tax lookup, scoped to the organization; `PreloadedTaxService` answers it from the part-sale page, explicit misses included (SR-9). |

#### Key code changes:

```php
// api/src/VehicleService/WorkOrders/Domain/Service/WorkOrderTaxCalculator.php — D4
// Only the non-manual branch changes. The workplace lookup before it and the tail after it
// (setRoundingMode(), then setRates() BEFORE resetRateAmounts(), SV-8815 / SV-8859) stay as they are.
public function initializeTax(WorkOrder $workOrder, ?Invoice $invoice = null): Tax
{
    if ($invoice instanceof Invoice) {
        return $invoice->getTax();
    }

    $workplace = $this->workplaceFetcher->fetchWorkplace($workOrder->getWorkplaceIdentifier());

    if ($workOrder->getTaxId() instanceof Uuid) {                    // manual change wins (S9-N1)
        $tax = $this->taxFetcher->getOneById($workOrder->getTaxId());
    } else {
        $tax = $this->shipToOrActiveTax($workOrder, $workplace);      // was: getActiveTax(...)
    }

    // … unchanged: setRoundingMode(), setRates(), resetRateAmounts(), return $tax …
}

// Superseded by Phase 9's block (PRD v29, D37). As built, shipToTax() also takes the work order: shipToTax($workOrder, $shipToTaxId).
private function shipToOrActiveTax(WorkOrder $workOrder, ?Workplace $workplace): Tax
{
    $shipToTaxId = $workOrder->getShipToTaxId();
    if (null !== $shipToTaxId) {
        // Looked up only when there is a Ship To tax, and reused below, so a document
        // without one costs nothing extra.
        $customerTax = $this->taxService->getTaxForCompany($workOrder->getCompanyId());
        // Superseded by Phase 9 (PRD v29, D37): "charges nothing", not only the Exempt name, and S9-R8.
        if (null !== $customerTax && Tax::EXEMPT_NAME === $customerTax->getName()) {
            return $customerTax;                                      // Exempt stays exempt (S9-N2, until v29)
        }
        $shipToTax = $this->shipToTax($shipToTaxId);                  // null once deleted (S8-N3)
        if (null !== $shipToTax) {
            return $shipToTax;                                        // S9-R3
        }
        if (null !== $customerTax) {
            return $customerTax;                                      // what getActiveTax() returns first
        }
    }

    return $this->taxService->getActiveTax(
        $workOrder->getCompanyId(),
        $workplace,
        $workOrder->getOrganizationIdentifier(),
    );
}
```

#### Unit / Integration tests:
- `WorkOrderTaxCalculator`: every rung of D4, incl. manual beats Ship To, Exempt beats Ship To, deleted Ship To tax falls through. (Phase 9 extends these for S9-R8 and the v29 S9-N2.)
- `ChangeWorkOrderShipToCommandHandler`: each mode; Invoiced refused with M1 for a service work order and a part sale; race (invoiced between check and lock); same value writes nothing; a tax move writes both entries; `tax_change` follows the document's tax moving (D33): a Ship To whose own tax becomes the document's tax returns `{name, rate}`; a Ship To whose tax equals the one already applied returns `null` (S9-N4); "This customer" and a no-tax Ship To return `"usual"` when that moves the tax, and `null` on a document already on its usual tax (S9-N4); a manual tax and a customer whose own tax charges nothing (Exempt until v29; Phase 9 adds the 0% and all-settings-off cases) return `null`, "This customer" included; an `edit_one_off` that fixes only the street returns `null`, and one whose tax change doesn't move the document's tax returns `null` too; a user without 'Work orders → Create & Edit' edits a one-off's street on a part sale and its tax is kept (S4-N1, D30); a `one_off` and an `edit_one_off` matching a saved address refused (S5-R10); a `one_off` and an `edit_one_off` using a saved address's Name accepted, and a one-off on Counter Sale accepted (S3-N6, S5-N5); `save_to_customer` with a Name the customer's saved addresses already have refused with "Name already used" and nothing written (S3-N6); `save_to_customer` refused without Customers edit and on Counter Sale; a new document's starting Ship To and a split copy write no log entry.
- Deleting a saved address nulls the pointer on every document and asset that used it and leaves the documents' copies (S10-R7, S7-R9); a subscriber failure rolls the delete back.
- A Ship To tax change makes the old tax deletable again when nothing else holds it.
- Defaulter through `ServiceWorkOrderOpener` for New Work Order (with and without an appointment), Maintenance, Inspections and the Public API, and through the part-sale create handler; an existing document keeps its Ship To when the customer's default is saved later (S1-R5); Change Customer reset on each of its three paths; split/reopen copy (pointer included) with no default.
- A tax-moving Ship To change on a document holding a deposit: the deposit is unchanged and only the balance moves (S9-R7).
- Reverse the invoice → the document is Open and its Ship To can change again (PRD State by action).
- `TaxService::isDeletable()` with a Ship To tax on an Open vs Invoiced document; a saved-address-only tax stays deletable.
- Functional: `POST /api/work-orders/{id}/ship-to` permission matrix (Work orders only / Part sales only on a WO vs a part sale).

#### Verification (Definition of Done gates):
- **Static (scoped)**; **Migration gate**; **Smoke** (`bin/smoke-test.sh`).

---

### Phase 3: Backend — customer and asset windows, editing addresses that documents use

**Implements:** S3-N6 (held addresses saved together), S1-R4, S1-R5, S1-R6, S1-R7, S1-R8, S1-R9, S1-R10, S1-N2 (server side), S2-R1, S2-R5, S2-R6 (server side), S7-R1a, S7-R4, S7-R5, S7-R7, S7-R8, S7-R9, S7-R10, S7-N2, S7-N3, S7-N4 (server side), S10-R1, S10-R3, S10-R4, S10-R5, S10-R6, S10-R7, S10-R8, S10-N1, S10-N2, S10-N3 (server side), S15-R3 (asset update leaves the Ship To)
**Depends on:** Phases 1, 2

#### Backend changes (`api/`):
| File | Action | Description |
|------|--------|-------------|
| `api/src/Customer/Customers/Application/Service/ShipToAddressBookChanges.php` | Create | Applies a list of held ops (create/change/delete + default + per-change "Update All" ids) inside the caller's transaction; maps `client_id`s of held creates to real ids so the default, and any later `change` or `delete` op on a still-held address, can point at one (S1-R4, S1-R10, D36). Runs each held op through the Create / Change / Delete handlers (same context, injected directly), so their events are published and held deletes and "Update All" answers reach VehicleService (S1-R8, S7-R9, S10-R7). The ops run in the order they were held, which is the order the window checked them in, and each one is flushed before the next runs, so the S3-N3 and S3-N6 checks see the addresses added, changed or deleted earlier in the same save: two held addresses with the same Name are refused (S3-N6), and deleting "Yard" then adding a new "Yard" saves. Used by customer create, customer change and the "Ship To" window; the asset save uses Customer's create handler instead (D31). Saving a default writes only `company.default_ship_to_address_id` and touches no document (S1-R5). |
| `api/src/Customer/Customers/UI/HTTP/Create/*RequestDto`, `UI/HTTP/Change/*RequestDto`, their handlers | Modify | Accept `default_ship_to_address_id` + `ship_to_address_changes`; one transaction: if the customer save fails nothing persists (S1-R9). Either key without `ROLE_CUSTOMER_CREATE_AND_EDIT` is refused, because the create route also admits Work-orders editors (D27). |
| `ChangeDefaultShipToAddressController` + command/handler | Create | The S2 window (S2-R5, S2-R6). |
| `DbalCustomerPageQueryRepository::profile()` | Modify | `default_ship_to` one-line fields (writer). `is_system_default` is already returned (Bill To, D18). |
| `api/src/Customer/Customers/Application/Handler/ShipToAddress/ChangeShipToAddressCommandHandler.php` | Modify | Builds `ShipToAddressChangedEvent` with the new values, the old tax and the "Update All" ids; flushes, then publishes it inside its transaction (D31). |
| `api/src/VehicleService/WorkOrders/Application/Integration/EventSubscriber/UpdateOpenDocumentsOnShipToAddressChanged.php` | Create | `IntegrationEventSubscriber`, "Update All" (S10-R4): re-filters the ids to documents whose `ship_to_address_id` is this address, Open, in this organization; loads them in one `WorkOrderRepository::findOrgScopedByIds()`; skips any the user can't edit, using Change Customer's type-aware check (`is_granted(EDIT_WORK_ORDER)` with no subject, or `is_granted(EDIT_PART_SALE, $document)`; `WorkOrderEditVoter` abstains when given a subject, and the organization voter would then grant it to everyone in the organization) plus location access (S10-N1); applies each through `WorkOrderShipToChanger` (log, S10-R6) with S10-R5's tax rule. |
| `ShipToAddressOpenDocumentListController` + query on the writer | Create | M2 list: `work_order` where `ship_to_address_id = :id` and status Open, organization-scoped; `kind` from type and status (part sale / Estimate / work order, S10-R1); `can_edit` per row from the same voters and location access the subscriber uses (S10-N1). Uses `wo__ship_to_address_id_idx`. Lives in VehicleService (Section 5). |
| `VehicleService/Vehicles/Application/Handler/Create`, `…/Change` (+ request DTOs), `Application/Command/Change/ChangeCommand.php` | Modify | Pointer must be one of this customer's saved addresses, checked through Customer's port (S7-R4 message); held creates (S7-R5) go through Customer's create handler, injected directly, with ids the asset save generates, in the same transaction (S7-R7, D31), in the order they were held and flushed one by one, so S3-N3 and S3-N6 see each other (S3-N6); "Add Address" needs `ROLE_CUSTOMER_CREATE_AND_EDIT` (S7-N2). `ChangeCommand` gets `shipToAddressId` + `shipToAddressIdSent` (D6), so the Public API asset update, which builds the same command in `OpenApi/Asset/UI/HTTP/Update/UpdateAssetCommandFactory.php`, never changes it (S15-R3). `ChangeCommandHandler::createNewVehicle()` (a VIN change on an asset shared by several customers re-creates the link) carries the pointer onto the new link; a Ship To sent in that same save lands on the link the save leaves (D6). |
| `VehicleService/Vehicles/Application/HTTP/Merge/MergeCommandHandler.php` | Modify | S7-R10 before `unlinkVehicleFromCompany()` using the already-resolved `getDestinationLink()`. |
| `VehicleService/Vehicles/Domain/Service/VehicleManager::mergeVehicles()` | Modify | Same rule on the VIN-collision path, incl. the branch that creates the destination link. This one method serves both remaining merges in S7-R10 (D6): the asset's VIN edit (`Change/ChangeCommandHandler::merge()`) and the work order's VIN change (`WorkOrders/Application/HTTP/ChangeVin/ChangeVinCommandHandler`), which passes `movingWorkOrderIds` so only that work order moves. The asset that already holds the VIN is the kept one, as today. |
| `VehicleService/Vehicles/Application/HTTP/ListVehicleInvoices/ListingQueryHandler.php` | Modify | `vehicle_info.ship_to_name` from the asset's link with the page's customer (S7-R8). |
| Customer view (`GET /api/customers/view/{companyId}`, `Customer/Customers/Application/View/…`) | Modify | (Added 2026-12-09: Section 5 lists it, but no phase's file list did.) `default_ship_to_address_id`, which Edit Customer loads. |
| The payload Edit Asset (`app/src/components/customers/ts/VehicleDialog.vue`, its `selectedVehicle`) opens from: the asset page's `GET /api/vehicle/invoices/{vehicleId}?company_id=` → `vehicle_info` (`VehicleInvoices.vue`; the customer page opens VehicleDialog in create mode only) | Modify | (User decision 2026-12-09, Phase 3 gap.) `vehicle_info.ship_to_address_id` and `ship_to_name` of the asset's link with this customer (null = "This customer"), so S7-R1 can show and preselect the current Ship To. Organization-scoped, writer (as the payload already was). |
| `api/src/Customer/Customers/Application/Service/ShipToAddressBookLock.php` | Create | (Review SR-11, user-accepted 2026-12-09.) Takes the customer row lock every address-book write takes (`lockOrgScopedRowsInIdOrder`), 404 for an unknown or foreign customer. VehicleService's `AssetShipToAddressResolver` calls it first in asset create/change/merge/split when a Ship To key is sent (D31), so the order is customer → asset → link → work orders. |
| "Update All" ids (`update_open_document_ids` on the saved-address change) | Rule | (User decision 2026-12-09.) An id that isn't a document of this organization fails the whole save with a 404 (the database rule "one unowned id fails the whole request"; the UI never sends one). Ids the user can't edit, at a location they can't use, no longer on this address, or no longer Open are skipped silently (S10-N1, S10-R4). |

#### Unit / Integration tests:
- Customer create with held addresses + default → all saved; forced customer failure → nothing saved (S1-R9); a Work-orders-only user creating a customer with any Ship To key is refused (D27).
- `ShipToAddressBookChanges` client-id mapping; default on a held create; a `change` and a `delete` addressed by `client_id` to an address created earlier in the same list; two held creates with the same Name (capitals and extra spaces ignored) in one customer save are refused with "Name already used" and nothing is saved; a held delete of "Yard" followed by a held create of "Yard" saves; the same Name check on two addresses held in one asset save (S3-N6).
- "Update All": updates editable documents, skips others (a user with only 'Work orders → View' updates none), moves tax only when it was the old tax (S10-R5), writes log entries; an id that isn't Open, isn't on this address or is in another organization is ignored; a subscriber failure rolls the address change back.
- M2 list scope: other-location document listed with `can_edit = false`.
- Asset pointer validation; held create on asset save failure rolls back; all three merges of S7-R10 — Merge on the asset page, an asset's VIN edited to one another asset has, and a VIN changed on a work order — each keeping the kept asset's Ship To and taking the merged asset's only when it has none, with the asset that already had the VIN kept; a change that doesn't send the Ship To leaves it alone; a Public API asset update (`UpdateAssetCommandFactory`) leaves it alone (S15-R3); a VIN change keeps it.
- M2 list `kind`: a work order, an estimate and a part sale each reported as such.

#### Verification (Definition of Done gates):
- **Static (scoped)**; **Smoke**.

---

### Phase 4: Backend — invoice copy, printed documents, QuickBooks, reports, portal

**Implements:** S11-R1, S11-R2, S11-R3, S11-R4, S11-R5, S11-R6, S11-R7, S11-R8, S11-R10, S11-N1, S11-N2, S11-N3, S11-N4, S12-R4, S12-N2 (server side), S13-R1, S13-R2, S13-R3, S13-R4, S13-R5, S13-N1, S13-N2, S13-N3, S14-R1, S14-R2, S14-R3, S14-N1, S14-N2, S15-R1, S15-R2, S15-R3, S15-N1
**Depends on:** Phase 2

#### Database changes:
| Migration/Change | Description |
|-----------------|-------------|
| New migration | `invoice` Ship To columns (Section 4). |

#### Backend changes (`api/`):
| File | Action | Description |
|------|--------|-------------|
| `api/src/Invoicing/Invoice/Domain/ShipTo.php` + `Infrastructure/Doctrine/ShipTo.orm.xml`, `Invoice.orm.xml` | Create / Modify | Frozen embeddable (D5). |
| `api/src/Invoicing/Invoice/Application/HTTP/Builder/InvoiceBuilder.php` + `api/src/Invoicing/Invoice/Application/Service/InvoiceShipToResolver.php` | Modify / Create | `createInvoice()` delegates to the resolver, which reads the document's copy through `WorkOrderShipToQueryRepositoryInterface` (D31) and builds the embeddable; `updateInvoice()` never touches it (S11-R10). |
| `api/src/Invoicing/Invoice/Application/Query/ShipTo/InvoiceShipToQueryRepositoryInterface.php` + DBAL implementation | Create | Invoicing's published read port for an invoice's frozen Ship To, by invoice id, with a batch form (D31). |
| `Invoice/Application/Preview/Dto/InvoicePreviewDto.php`, `Invoice/Application/Estimate/View/Dto/InvoiceEstimateDto.php` | Modify | `getShipTo…()` getters; an invoice reads its frozen copy, the estimate the work order's live copy (S11-R10). `shipToPrints()` applies the same-address rule against the Customer and Bill To blocks (S11-N2, D8). |
| `api/templates/invoices/macros/address.html.twig` | Modify | Bill To's shared address macro (D34). `modern()` gains an optional last argument `keep_city = false`; when `true` the city goes through `e('html')` and then `replace({' ': '&nbsp;'})` before `raw`, exactly as the State/Province + ZIP tail already does — escaping first, or `raw` would print the city unescaped. Only the four-block banner passes `true`, so a city never breaks inside its name on the banner's shared line (S11-R2, S11-R5). No existing call site changes, so Bill To's output is unchanged (S11-N1). Nikola Milosevic's file on an open PR: tell him this lands. | Phase 4 review (user decision 2026-12-10): in the four-block banner the phone is kept on one line too (its spaces become `&nbsp;` after escaping), so "(250) 555-0100" never splits.
| `api/templates/invoices/invoice.html.twig`, `part-sale-invoice.html.twig`, `batch-invoice.html.twig`, `credit-invoice.html.twig`, `legacy/invoice.html.twig`, `legacy/part-sale-invoice.html.twig`, `legacy/credit-invoice.html.twig`, `legacy/no-charge-work-order.html.twig` (D29) | Modify | On top of Bill To's address row: Ship To block printed through the shared macro, `modern()` on both designs (S11-R2, R3, D34), Bill To / Remit split boxes when it prints (S11-R4), four-block banner (S11-R5, D14), legacy/batch add-only (S11-R6, S11-N3). Bill To left the two credit templates (`credit-invoice.html.twig`, `legacy/credit-invoice.html.twig`) unchanged, so on those the Ship To block is added to today's address row under the same rules. The Ship To CSS is unconditional, not wrapped in a Ship To check: a package of invoices (`InvoicesPdfQueryHandler`) takes the `<style>` block from its first document only. Every Ship To variable is guarded (`is defined`), because a document rendered from an older snapshot has none and `strict_variables` is on in test and dev. Watch WeasyPrint quirks (flex, SVG `currentColor`). On `legacy/no-charge-work-order.html.twig`, Bill To's own block already goes through `legacy_conditional()` (Bill To commit `d4a2247471`, D34); leave it. |
| `api/src/VehicleService/WorkOrders/Application/DTO/PartSaleCredit/PartSaleCreditPdfDto.php`, `api/src/VehicleService/WorkOrders/Application/Service/PartSaleCredit/PartSaleCreditPdfDataProvider.php`, `api/src/Customer/Customers/Application/Service/CreditMemo/CreditMemoPdfDataProvider.php` | Modify | The part sale credit and the credit memo print their origin invoice's frozen Ship To (S11-R8), read through `InvoiceShipToQueryRepositoryInterface`; a credit with no origin invoice prints none (D17). |
| `api/src/VehicleService/WorkOrders/Domain/Service/Snapshot/WorkOrderSnapshotDataProvider.php`, `api/src/Invoicing/Invoice/Domain/Service/InvoiceSnapshotDataProvider.php`, `api/src/Invoicing/Invoice/Application/Snapshot/Dto/InvoiceSnapshotDto.php` | Modify | The snapshot blob gains the Ship To and the snapshot DTO exposes it, so a document rendered from its snapshot prints the same Ship To as the live one (S11-R7, S11-R10: every printed document carries the Ship To, whichever render path produces it). A blob written before release has no Ship To key and reads as none. |
| `api/src/Bookkeeping/Domain/Service/Dto/InvoiceDto.php`, `CreditMemoDto.php` | Modify | `?AddressDto $shipAddress`. |
| `api/src/Bookkeeping/Application/Service/Sync/InvoiceCreateSyncService.php` | Modify | Build `shipAddress` from the **invoice's frozen copy** (not a live lookup), read through `InvoiceShipToQueryRepositoryInterface`; null for "This customer" (S13-N1). |
| `api/src/Bookkeeping/Domain/Service/EntityMap/QuickBooks/InvoiceEntityMap.php`, `CreditMemoEntityMap.php` | Modify | `$packedData['ShipAddr'] = QuickBooksAddress::packForExternal(...)` beside `BillAddr` when set; tax path untouched (S13-R3). |
| `Bookkeeping/Application/BookkeepingCreditMemo/Service/Builder/Phase2CreditMemoBuilder.php`, `BookkeepingPartSaleCredit/Service/CreditMemoSyncer.php` | Modify | Credit memo carries the origin invoice's Ship To, read through the same port (S13-R2); refund-receipt builders unchanged. |
| `api/src/Reporting/Dashboard/Infrastructure/Doctrine/SalesTaxReport/SalesTaxReportFetcher.php` | Modify | `rowColumns()` gains `ship_to` = `CONCAT_WS(', ', i.ship_to_city, i.ship_to_state_or_province)` on the invoice branch, and a literal empty string on the credit branch, so a credit row shows no Ship To (S12-R4, v24: the credit rows stay in the list, Q2 — the branch that produces them is unchanged, and `SalesTaxReportCreditShareNetter` keeps netting them into the totals); sort on `ship_to` (`PaginationData::getSortBy()` / `getDescending()`; the app's `shipTo` arrives snake_cased, D15) applied in both query shapes (the plain `i.`-ordered query and the credit-rows `UNION` ordered on `u.`), with a stable tiebreak (`invoice_id`); `totalsColumns()` untouched. |
| `api/src/Reporting/Dashboard/Application/SalesTaxReport/SalesTaxReportMapper.php`, `api/src/Reporting/Dashboard/Domain/SalesTaxReport/ReportInvoice.php` | Modify | `mapDatabaseRowToReportInvoice()` puts `ship_to` on `ReportInvoice` for the screen; `mapDatabaseRowToExportInvoice()` adds the CSV's "Ship To" column right after Customer (S12-R4). `fetchReportDataForExport()` runs the same `rowColumns()`, so the export gets the value with no second query. |
| `api/src/External/CustomerPortal/Http/Controllers/InvoiceResource.php`, `InvoicesQueryBuilder.php` | Modify | Additive read-only `shipTo` (S15-R1). |
| `api/src/Invoicing/Invoice/Domain/Invoice.php` | Modify | Holds the frozen `ShipTo` embeddable (`freezeShipTo()` once, `getShipTo()`), D5. Added in review (SR-5, user-accepted 2026-12-10). |
| `api/src/Invoicing/Invoice/Application/Query/ShipTo/InvoiceShipToView.php` | Create | The read port's result; holds the S11-N2 same-address rule (`printsOn`/`printsBeside` via `AddressMatchKey::sameAddress`) so every document shares one rule. Added in review (SR-5, user-accepted 2026-12-10). |
| `api/src/Invoicing/Invoice/Application/Estimate/View/Dto/ShipToDocumentAware.php` | Create | Small interface (`getShipTo`, `shipToPrints`) kept off `InvoiceDtoInterface` so existing implementations don't break. Added in review (SR-5, user-accepted 2026-12-10). |
| `api/src/Invoicing/Invoice/Domain/Service/InvoicePreviewDataProvider.php`, `InvoiceEstimateDataProvider.php` | Modify | Feed the DTOs: preview the invoice's frozen copy; estimate frozen if invoiced, else the work order's live copy. Their Application dependencies are deferred under SV-12051 (SR-3, user decision 2026-12-10). Added in review (SR-5, user-accepted 2026-12-10). |
| `api/src/Bookkeeping/Application/Service/ShipAddressResolver.php` | Create | Builds the QuickBooks `AddressDto` from the invoice port once for the three sync paths. Added in review (SR-5, user-accepted 2026-12-10). |
| `api/src/Accounting/Outbox/Application/Service/PayloadBuilder/InvoiceCreatedPayloadBuilder.php` | No change | S14: schema is `additionalProperties: false`; add a regression test that an invoice with a Ship To produces a schema-valid, address-free payload whose tax equals the frozen tax. |

**AccountingHub (two repos):** checked the ShopView side (payload builder, `api/docs/integration/accounting-events/invoice_created.v4.schema.json`). The `shopview-accounting` consumer needs no change because the payload shape doesn't change; no contract edit, no hub sign-off (S14-R3).

#### Unit / Integration tests:
- `InvoiceBuilder`: copy frozen at creation, unchanged by a later Ship To edit; part sale credit and credit memo print the origin invoice's, none without one; a package of invoices whose first document has no Ship To still styles a later one's; a document rendered from a pre-release snapshot prints none; after a reversal, re-invoicing creates a new invoice carrying the document's current Ship To (PRD State by action).
- Twig render tests per template: "This customer" output identical to Bill To's (S11-N1). Baseline: render each template on `origin/SV-12289-bill-to-feature` (the address macro exists only there, and Bill To changed the address row itself) and keep the output as a golden file next to the test; refresh it each time Bill To's branch is merged in. Compare the address row and the body with whitespace collapsed, not the whole document: the Ship To CSS is unconditional and the new `{% if %}` lines add whitespace. Then: three blocks; four blocks → banner; same-as-customer prints nothing; an invoice totalling $0 prints the Ship To like any other (S11-R7); a long multi-word city in the Ship To block breaks only before the State/Province, with the ZIP on the State/Province's line, on both designs and the batch invoice (S11-R2; confirm with one WeasyPrint render); the banner keeps a multi-word city whole (D34); the Bill To, Customer and Remit blocks print exactly as on Bill To's branch, multi-word city included (S11-N1, D34); a city holding `&` or `<` prints escaped in the banner; the no-charge template's Bill To block keeps its State/Province and ZIP together (D34); pre-release invoice prints none.
- `InvoiceEntityMap` / `CreditMemoEntityMap`: `ShipAddr` present with Ship To, absent without; tax fields identical in both cases.
- `SalesTaxReportFetcher` + `SalesTaxReportMapper`: the column filled on an invoice row and empty on a credit row, with the credit row still listed (S12-R4), blank on an invoice without a Ship To (S12-N2), sort by Ship To both directions, through an endpoint test that sends the sort as the app does (`sortBy: shipTo`), totals unchanged; the export's CSV has "Ship To" right after Customer, in today's order.
- Portal `InvoiceResource` shape; Public API asset update and work-order DTOs have no Ship To (S15-R2, S15-R3).

#### Verification (Definition of Done gates):
- **Static (scoped)**; **Migration gate**; **Smoke**.
- QuickBooks: QA retests Automated Sales Tax in a QuickBooks QA company before release (Product's review note; S13-R4, S13-R5).

---

### Phase 5: Frontend — shared building blocks

**Implements:** S3-R5, S3-R10, S3-R12, S1-R11, S5-N6 (FE rule)
**Depends on:** Phases 1, 2, 3 (the API module types every endpoint in Section 5)

#### Frontend changes (`app/`):
| File | Action | Description |
|------|--------|-------------|
| `app/src/components/ts/shared/CountrySelect.vue` | Modify | S3-R12 for all six consumers (D26): hide the picked label while there is typed text (`hide-selected` driven by `@input-value`). New opt-in `pinCanadaUs` prop (S3-R5): CA, US, divider, rest A–Z, via an `#option` slot that re-renders the wrapper's option markup (`forms/Select.vue`). |
| `app/src/composables/useCloseGuard.ts` | Create | D11: snapshot after open + `nextTick` → macrotask → `nextTick`; `requestClose()` closes at once when clean, else opens `CloseConfirmationDialog`; Escape routed through it (`:persistent="false" :no-backdrop-dismiss="true"` + `@escape-key`). |
| `app/src/components/ts/customers/CustomerDialog.vue`, `app/src/components/work-orders/ts/WorkOrderDialog.vue` | Modify | Replace the always-ask setter with `useCloseGuard` (S1-R11). Watch the masked phone, `formatHTML()` notes and `CurrencyInput` reformatting — they must not make a fresh window dirty. |
| `app/docs/patterns/dialogs.md` | Modify | Sixth sanctioned Escape deviation: the form windows named in S1-R11/S2-R7/S3-R16 (D25). |
| `app/src/utils/autocomplete.ts` | Modify (additive) | `createAddressAutocompleteSession({ addressInput, nameInput?, fields, location })` returning `{ destroy }`, independent of the module-global pair (D12). Existing exports unchanged. |
| `app/src/utils/address.ts` | Create | `sameLocation()`, `sameName()` (S3-N6), `sameAddress()` (D8, mirrored vectors, including a comma case for each rule), `formatAddressOneLine()` (S2-R1, S12-R1 shapes), `regionShortCode(country, name)`. |
| `app/src/utils/validations.ts` | Modify | `validatePostalCode(countryCode)` — "Enter a valid ZIP code" / "Enter a valid postal code" (S3-R9, S3-N2). |
| `app/src/utils/helpers.ts` | Modify | `formatPostalCode(value, countryCode)` for blur (S3-R10). |
| `app/src/api/companies/ShipToModel.ts`, `app/src/api/companies/shipTo.ts`, `queries.ts`, `keys.ts` | Create / Modify | Types and TanStack queries/mutations for Section 5; keys under `companyKeys` so customer mutations invalidate them. |
| `app/src/api/companies/tests/shipToQueries.spec.ts` | Create | Test-only: queryFn unwrapping, URLs, bodies and invalidations of the Ship To API layer. Added in Phase 5 (implementer). |

#### Unit / Integration tests:
- `app/src/components/ts/shared/tests/CountrySelect.spec.ts` (exists; add: new-search typing, pinned order only with the prop) + each consumer's spec still green: `CustomerDialog.spec.ts`, `VendorDialog.spec.ts`, `WorkplaceDialog.spec.ts`, `IBSRemitToCard.spec.ts`, and the Organization and Remit To specs.
- `useCloseGuard`: clean close, dirty asks, reformatting fields don't count as a change, Escape.
- `CustomerDialog.spec.ts` / `WorkOrderDialog.spec.ts`: no prompt when unchanged; prompt when changed.
- `address.ts`, `validatePostalCode`, `formatPostalCode` (`t2c4m5` → `T2C 4M5`; 9-digit US → `12345-6789`); `autocomplete.spec.ts` for the session API and that the global pair survives a session.

#### Verification (Definition of Done gates):
- **Static (scoped):** `eslint`, `vitest related`, `vue-tsc`.
- **Compile:** quasar/Vite up, no errors.
- **Browser-walk:** admin; open Edit Customer, Vendor, Location, Organization, Remit To and IBS Remit To — pick a country, type, confirm a new search starts; open and close New/Edit Customer and New/Edit Work Order (PRD v35 dropped Edit Work Order from S1-R11: no screen opens it) unchanged (no prompt) and changed (prompt), via X, Cancel and Escape.

---

### Phase 6: Frontend — Add/Edit Address window, picker, other-customer suggestions

**Implements:** S3-R1, S3-R2, S3-R3, S3-R4, S3-R6, S3-R7, S3-R8, S3-R9, S3-R11, S3-R13, S3-R14, S3-R15, S3-R16, S3-R17, S3-R18, S3-R19, S3-N1, S3-N2, S3-N3, S3-N4, S3-N5, S3-N6, S3-E1, S3-E2, S4-R1, S4-R2, S4-R3, S4-N1, S4-N2, S6-R1, S6-R2, S6-R3, S6-R4, S6-R5, S6-R6, S6-R7, S6-R8, S6-R9, S6-R10, S6-R11, S6-R12, S6-R13, S6-R14, S6-N1, S6-N2, S6-N3, S6-N4, S5-R10 (the window refuses a one-off matching a saved address), S5-R11 (picker typing), ADD-1 (the shared Address 2 control)
**Depends on:** Phases 1, 2, 5

#### Frontend changes (`app/`):
| File | Action | Description |
|------|--------|-------------|
| `app/src/components/ts/customers/ship-to/ShipToAddressDialog.vue` | Create | `BaseFormDialog`, modelled on `parts/dialogs/VendorDialog.vue`, with its own form state and every close (X, Cancel, Escape) decided by `useCloseGuard`, not `useFormDialog` (user decision, Phase 6 review SR-6) (template refs, **not** `document.getElementById`). Modes: `card` (with "Save to this customer's Ship To addresses", S5-R4), `held` (customer/asset windows, S6-R10), `edit-one-off` (no Delete, S3-N5). Fields per S3-R2; Address 2 via the shared `+`/`×` control extracted in this phase (next rows); `CountrySelect pin-canada-us`; `StateSelect` keyed on country (D13), required only when the country has regions; ZIP rules; phone mask from `phoneNumberFormatByCode()` only for CA/US/NZ/AU, unmasked otherwise (S3-R11, D22); Taxes; red Delete (S3-R14, S3-R15); own-address step (S3-R17, S3-R18); no M2 placeholder: Save runs the own-address step, then `asyncSave`, and Phase 7 inserts its M2 step in front of `asyncSave` (user decision, SR-7); `useCloseGuard` (S3-R16). Google suggestions (S3-R13): one `createAddressAutocompleteSession()` per open window on Address 1, plus Name in Edit Address only; in Add Address, Name shows `OtherCustomerAddressSuggestions` instead; the session is destroyed on close. Country default (S3-R19): the customer's `country_code` (customer payload; in New Customer, the Country picked in that window so far), else the current location's `country_code` from `useWorkplacesQuery()`, as `VendorDialog` and `CustomerDialog` read it; a suggestion's country wins. On open, a State/Province outside the country's list is cleared and required again (S3-E1), and an address with no country opens in Canada or the United States when its State/Province (name or short code) or ZIP/Postal shape matches one of them (S3-E2). The window checks S3-N3 itself, with `sameLocation()`, and shows "Already saved as [name]" under Address 1. It checks against the window's current book: the customer's saved addresses, and in held mode with the held changes and deletes applied plus the other held addresses. It does this in held mode, in card mode and in `edit-one-off` (a one-off matching a saved address is refused the same way, S5-R10, on add and on edit alike), and in Edit Address on a saved address. In every mode that writes to the customer's book — held mode, card mode with "Save to this customer's Ship To addresses" ticked, and Edit Address on a saved address — it also checks the Name (S3-N6) with `sameName()`: a Name another of those addresses already has, skipping the address being edited, shows "Name already used" under Name and blocks Save; in held mode that is when the address is added to the window's held list, against that same current book (S3-N6), so "delete Yard, then add a new Yard" is allowed and two held "Yard"s are not. A one-off may use any Name (S3-N6), so it isn't checked for its Name. The customer's book comes from the picker's list query the window already has; the server repeats both checks, and a server refusal shows in the window in red. The own-address check (S3-R17) compares with the customer's saved address, or in New Customer with the address typed in that window so far. |
| `app/src/composables/useAddress2Toggle.ts`, `app/src/components/ts/shared/address/Address2Input.vue` | Create | ADD-1. Bill To's Address 2 control, moved out of `CustomerDialog.vue` unchanged. The composable holds the shown state and the focus moves (+ focuses Address 2; × clears it and focuses +); a filled Address 2, typed or autofilled, always shows (Bill To S2-R8). `Address2Input` is the Address 2 input with its ×; while collapsed it stays in the DOM so autofill can fill it, but it is out of the tab order and `aria-hidden`, with the `.address-2--collapsed` style moved with it. The + stays in each window's markup, because it sits in Address 1's `#append` slot. `data-test-id`s come in as props. |
| `app/src/components/ts/customers/CustomerDialog.vue` | Modify | Use the composable and `Address2Input` in place of the inline control, with the same `data-test-id`s (`input_customer_address_2`, `button_add_address_2`, `button_remove_address_2`) and no change in behavior. |
| `app/src/components/ts/customers/ship-to/ShipToTaxSelect.vue` | Create | "Default Tax Settings" first, then "[name] ([total rate]%)" from the tax's `rateTotal`, as `TaxSelect.vue` renders it (S4-R1); pre-select only when empty — in Add Address only; on Edit Address a saved "Default Tax Settings" is a choice and gets the hint alone, and a Default the user picks in the window is always a choice (user decision, SR-10/SR-1) — + gray hint "Used before in [ZIP/Postal]: [tax]", with "[tax]" as "[tax_name] ([tax_rate]%)" (S4-R2, S4-R3, via the tax-suggestion endpoint); disabled without Work orders edit (S4-N1). The suggestion is requested only when the user can edit taxes (`canEdit('workOrders')`), with `failsSilently`, so a disabled field is never pre-filled and a user without the permission never sees an error. Reuse `TaxSelect.vue`'s pinned-sentinel pattern. |
| `app/src/components/ts/customers/ship-to/OtherCustomerAddressSuggestions.vue` | Create | Under Name in Add Address only (S6-R14): 3 non-space chars, 250 ms (S6-R5); 2-line rows (S6-R8; line 2's "· Tax: [tax]" renders "[tax_name] ([tax_rate]%)", as the picker rows do); keyboard model copied from `utils/autocomplete.ts` (S6-R13); fills every field, tax only with permission (S6-R9, S6-N3); "Copied from [customer]…" line (S6-R12); silent on load failure. |
| `app/src/components/ts/customers/ship-to/ShipToSelect.vue` | Create | Modelled on `work-orders/PartSelect.vue`: customer row with "This customer" (pinned like `TaxSelect`), one-off row with name, "[City], [ST] · [tax]" in the same format as the saved rows (or "[City], [ST]" alone with no tax, no dangling separator), check + edit icon (S5-R6), saved rows "[City], [ST] · [tax]" where "[tax]" is "[tax_name] ([tax_rate]%)", the total rate (S6-R2's "HST BC (12%)"), or "[City], [ST]" alone when the address has no tax, with no dangling separator (S6-R2), with edit icons when allowed, `#after-options` divider + "Add Address" (S6-R1, S6-N4); unscoped 320px popup class; `ShortText` truncation on line 1, wrapping line 2. Typing (S5-R11, Bill To S3-R3's behavior): Backspace clears the shown text, and the typed text narrows the saved addresses by name, street or city, case-insensitive; the "This customer" row and "Add Address" stay. |
| `app/src/components/ts/customers/ship-to/ShipToModel.ts` | Create | Component-local types for the window, picks and saves, and the row-text helpers (Golden Rule #4). Added in Phase 6 (user decision, SR-5). |
| `app/src/boot/axios.ts`, `app/src/boot/tests/axios-silent-fail.spec.ts` | Modify | One `silentFailEndpoints` entry for `ship-to-addresses/(tax-suggestion|suggestions)`: this is how "failsSilently" works here, for the tax suggestion (S4-N1) and the other-customer suggestions (S6, silent on load failure); a 401 still logs out. Added in Phase 6 (user decision, SR-5). |
| `app/src/composables/index.ts` | Modify | Barrel export for `useAddress2Toggle`. Added in Phase 6 (user decision, SR-5). |

#### Unit / Integration tests:
- `ShipToAddressDialog.spec.ts`: field order and required rules; CA/US region pick and ZIP shapes; other-country free postal; Address 2 toggle; own-address step; duplicate-address and duplicate-name messages from the window and from the server (S3-N3, S3-N6: "yard" against a saved "Yard", "Yard  2" against "Yard 2", an edit keeping its own name allowed, a held address refused when added against another held one, a held "Yard" allowed after the saved "Yard" is deleted in the same window, card mode with "Save to this customer's Ship To addresses" ticked refused for a used Name and the message cleared when it is unticked, a one-off and an `edit-one-off` with a used Name allowed, an `edit-one-off` matching a saved address refused); close guard; each mode's Save payload; country default from the customer, then the location, and in New Customer from the window's Country; Google session on Address 1 always and on Name only in Edit Address; phone masked for CA/US and not for another country; S3-E1 clearing and S3-E2 country inference (unit-tested only; no QA scenario, D23); no tax suggestion requested without Work orders edit.
- `OtherCustomerAddressSuggestions.spec.ts`: threshold, debounce, cap, keyboard, permission without tax, load failure.
- `CustomerDialog.spec.ts` (ADD-1): Bill To's Address 2 tests pass unchanged after the extraction; `useAddress2Toggle` unit spec (shown state, focus moves, filled always shows).
- `ShipToSelect.spec.ts`: row order, check mark, 320px class, "Add Address" hidden per S6-N4; typing filters by name, street and city, and Backspace clears the shown text.

#### Verification (Definition of Done gates):
- **Static (scoped)**; **Compile**.
- **Browser-walk:** exercised through Phase 7's surfaces (the window has no route of its own).

---

### Phase 7: Frontend — Customer card, customer windows, customer page, asset

**Implements:** S1-R1, S1-R2, S1-R3, S1-R4, S1-R5, S1-R6, S1-R7, S1-R8, S1-R9, S1-R10, S1-N1, S1-N2, S1-N3, S2-R1, S2-R2, S2-R3, S2-R4, S2-R5, S2-R6, S2-R7, S2-N1, S2-N2, S2-N3, S5-R1, S5-R2, S5-R3, S5-R4, S5-R5, S5-R6, S5-R7, S5-R8, S5-R9, S5-R10, S5-R11, S5-N1, S5-N2, S5-N3, S5-N4, S5-N5, S5-N6, S5-E1, S5-E2, S5-E4 and S5-E5 (v32: met by the field lock during a save and the Edit Address window that stays up until its save finishes, D40; Phase 10 adds their tests), S8-R6, S9-R4, S9-R5, S9-N4, S7-R1, S7-R1a, S7-R2, S7-R3, S7-R5, S7-R6, S7-R8, S7-N1, S7-N2, S7-N3, S7-N4, S10-R1, S10-R2, S10-R3, S10-R4, S10-N1, S10-N2, S10-N3, S1-R11 (held changes count as a change)
**Depends on:** Phases 2, 3, 6


**From Phase 6 (SR-7):** this phase adds the M2 step to `ShipToAddressDialog`'s Save, in front of `asyncSave`.
#### Frontend changes (`app/`):
| File | Action | Description |
|------|--------|-------------|
| `app/src/components/ts/shared/customer-info/CustomerCard.vue` | Modify | Ship To block under Bill To (S5-R1): editable `ShipToSelect` with `hidden` (alignment) and a hint line (S5-R2); read-only `static-field` when not allowed / history mode / differs-only (S5-N1, S5-N2, S5-N6); Invoiced → Bill To's tooltip + toast mechanism with M1 (S5-N3); save via `useAsyncAction`, Select disabled in flight, `fetchWorkOrder()` after, 409 → refetch (S5-E2); toast from `tax_change` with `showSuccessNotification` (S9-R4, S9-R5); `tax_change: null` shows nothing (S9-N4, D33). Permission = `canEditAuthorizer`'s union shape. "Add Address" opens the window in card mode with "Save to this customer's Ship To addresses" only for users with 'Customers → Create & Edit' on a customer that isn't Counter Sale (S5-N4, S5-N5; `is_system_default` from the view payload, D18); saved rows show their edit icon only with that permission (S5-N4). Each card action saves at once (S5-R9): adding with "Save to this customer's Ship To addresses" goes through the Phase 2 Ship To endpoint (`save_to_customer`), and editing or deleting a saved address calls Phase 1's change and delete endpoints directly — the card never holds address changes the way the customer and asset windows do. A refused pick shows the app's standard error toast with the server's text (e.g. "'Ship To address' was not found."), and only that Ship To address 404 re-reads the address book (user decision, Phase 7 review SR-14). |
| `app/src/components/ts/customers/CustomerDialog.vue` | Modify | "Ship To" field after "Bill Invoices To", before `CustomerSalesRepFields` — or directly before the sales-rep fields when Bill To's field is hidden (no AP/AR permission, New Customer). Help line in Edit only (S1-R2, S1-N3); held ops + default in the save payload (D9), kept as an append-only list, one op per user action in the order made, with edits and deletes of a still-held address sent as their own ops by `client_id` (D36); Counter Sale disabled "This customer" (S1-N2 until v28; **superseded by Phase 9**: v28 hides the field on Counter Sale; Bill To's `is_system_default` from the customer view, D18). Shown only with 'Customers → Create & Edit' (D27), since New Customer also opens from New Work Order and New Part Sale. Held Ship To changes count as a change for the close guard (S1-R11). A new held address isn't the default unless it's picked (S1-R10). |
| `app/src/components/ts/customers/CustomerLeftSection.vue` | Modify | "Ship To" line after Bill To's line (S2-R1), "Change" gated on `canEdit('customers')` (S2-R2, S2-N2), hidden on Counter Sale / no default (S2-N1, S2-N3). The address line **wraps inside the card and is never cut off** (S2-R1, v23), so it does not copy Bill To's payer line, which is a single `ellipsis` row with a `TruncatedTextTooltip`. "Change" still stays whole beside it, as Bill To's does (SV-12303). **Superseded (S2-R2, v27):** "Change" sits on its own line under the address, as Bill To's now does; built in the 2026-12-15 Bill To merge. |
| `app/src/components/ts/customers/ship-to/DefaultShipToDialog.vue` | Create | The "Ship To" window (S2-R2 to S2-R7): help line above, `ShipToSelect`, Save; held changes, sent as the same append-only list as the customer window (D36; a new address isn't selected until picked, S1-R10); `useCloseGuard`; invalidates `companyKeys.profile(id)`, no toast. |
| `app/src/components/ts/customers/Customer.vue` | Modify | Wire the window; invalidate on save. |
| `app/src/components/customers/ts/VehicleDialog.vue` | Modify | Ship To field + help line in the internal-category block shape (S7-R1, S7-R2); customer row label (S7-R3); "Add Address" / edit-held only with Customers edit (S7-R5, S7-R6, S7-N2); an edit of a held address folds into its held create and a delete drops it, so the save sends the held addresses as they stand, as creates only (D36); hidden per S7-N1. Close behavior unchanged. |
| `app/src/components/ts/customers/VehicleInvoices.vue` | Modify | "Ship To: [name]" after Drivetrain (S7-R8), with its own `data-test-id`. |
| `app/src/pages/tests/WorkOrdersDialogs.spec.ts` | Modify | Update "opens the work order dialog and hides it once the close is confirmed" to Phase 5's close rule (D25): an unchanged window closes at once; change a field first, then expect the prompt. Phase 5 broke it and its scoped run missed it (user decision, Phase 7). |
| `app/src/api/companies/CompaniesModel.ts`, `app/src/api/work-orders/WorkOrdersModel.ts`, `app/src/components/customers/ts/VehicleModel.ts`, `app/src/components/ts/customers/CustomerModel.ts` | Modify | Carry the new fields: the profile's `default_ship_to`, create/vehicle request Ship To fields, `VehicleInvoiceInfo`, the work order's `ship_to` and `is_system_default`. Added in Phase 7 (user decision, SR-9). |
| `app/src/components/ts/customers/ship-to/ShipToModel.ts` (Phase 6) | Modify | Shared held-change helpers (`HeldShipToAction`, `heldCreateAction`, `heldChangeAction`, `heldDeleteAction`, `applyHeldActions`) used by the customer, Default Ship To and asset windows; `updateOpenDocumentIds` on the save. Added in Phase 7 (user decision, SR-9). |
| `app/src/components/ts/customers/ship-to/ShipToSelect.vue` + `tests/ShipToSelect.spec.ts` (Phase 6) | Modify | Props `customerDetail` (S7-R3 row text) and `editableAddressIds` (S7-R6 edit icons on held rows only). Added in Phase 7 (user decision, SR-9). Fix SR-2 adds `selectedLabel`: the field names the document's own (frozen) Ship To while list rows show the live names. Fix SR-13 adds an exposed `resetInput()`, so a refused card pick puts the previous value back in the field (Story 5). |
| `app/src/components/ts/customers/tests/Customer.spec.ts`, `app/src/testing/handlers.ts` | Modify | One test for the Default Ship To window; a default empty `GET */customers/:id/ship-to-addresses` handler so other specs don't hit unhandled requests. Added in Phase 7 (user decision, SR-9). |
| `ShipToAddressDialog.vue` (Phase 6) | Modify | M2 step on Save in Edit Address (S10-R1 to S10-N3): list, "Invoiced documents never change.", M3 gray text, "Just The Saved Address" / "Update All" (hidden when nothing editable); in held mode the answer is carried in the held op (S1-R8). The M2 sentence is a computed in the dialog following PRD §8: kinds in the order work orders, estimates, part sales, only those present; "open" before the first kind; singular for 1; exactly one document reads "…uses [name]. Update it too?". |

#### Unit / Integration tests:
- `CustomerCard.spec.ts` (render through `withQueryClient()`, `provide` hub values): editable vs read-only vs hidden; Invoiced tooltip + toast; immediate save; 409 refetch; both toasts; the save-to-customer option and saved-row edit icons hidden without Customers edit and on Counter Sale.
- `CustomerDialog.spec.ts`: placement with and without Bill To's field; the save payload lists held ops one per action in the order made, with an edit and a delete of a still-held address sent as separate ops by `client_id` ("add North Yard, delete Yard, rename North Yard to Yard" sends three ops in that order) (D36); hidden without 'Customers → Create & Edit' (opened from New Work Order); held changes saved only on Save; a held change asks before closing; a new held address isn't the default; Cancel discards; Counter Sale.
- `CustomerLeftSection.spec.ts`, `DefaultShipToDialog.spec.ts` (the same held-op order as `CustomerDialog`, D36), `VehicleDialog.spec.ts` (an edited held address is sent once, as a create with its final fields; a deleted held address is not sent), `VehicleInvoices.spec.ts`, and the M2 step.

#### Verification (Definition of Done gates):
- **Static (scoped)**; **Compile**; **Smoke** (BE untouched here, run after merge of phases).
- **Browser-walk:** admin, then a user with Work orders edit but not Customers edit, then a part-sale-only user. Work order `/work-orders/<id>` Customer card: pick, add one-off, add saved, edit one-off; tax toasts; invoice it and confirm read-only + M1. Part sale card likewise. Customer page: Change. Edit Customer: add/edit/delete held, Cancel, Save. New/Edit Asset: pick, add held. Edit a used address → M2.
- **Phone-width browser-walk** (Stories 3, 4, 5, 6, 8 and 9 are mobile-optimized; Chrome device toolbar at 390×844, as a Work-orders editor): on a work order and a part sale, the Customer card shows the Ship To field, the picker opens and picks by tap, and the saved rows' edit icons are tappable. The Add Address and Edit Address window is one column, its footer buttons stack full width, and every control works without hover: Address 2 +/×, Country, State/Province, Taxes, Delete, and the other-customer suggestions under Name. A Ship To pick whose own tax becomes the document's tax shows the "Tax changed to …" toast (S9-R4); a pick that leaves the tax the same shows none (S9-N4, D33). On an invoiced document, a tap on the read-only field shows the M1 toast (S5-N3).

---

### Phase 8: Frontend — Work Order Log, Sales Tax report, Print Work Order

**Implements:** S11-R9, S12-R1, S12-R2, S12-R3, S12-R4, S12-N1, S12-N2
**Depends on:** Phases 2, 4, 5

#### Frontend changes (`app/`):
| File | Action | Description |
|------|--------|-------------|
| `app/src/components/work-orders/history/AuditLogDialog.vue`, `app/src/api/work-orders/WorkOrdersModel.ts` | Modify | Ship To detail block via `formatChange()` beside Customer/Taxes (S12-R1); tax change already renders (S12-R2). |
| `app/src/components/ts/reporting/sales-tax/SalesTaxInvoices.vue`, `app/src/api/reporting/ReportingModel.ts` | Modify | `shipTo` column after Customer, `sortable: true` (server sort, D15); a credit row (`isCreditOnlyRow`) stays in the list and shows the column empty, like its money columns, because the server sends it empty (S12-R4); `useTableQuery` already sends the sort in `pagination.sortBy` / `descending`, so nothing else changes on the request; type on `SalesTaxInvoice`. The export is unchanged apart from its new column (server-side). |
| `app/src/components/ts/work-orders/print/buildPrintModel.ts` | Modify | `{ label: 'Ship To', value: formatAddressOneLine(...) }` right after "Company" (S11-R9); `presentFields()` drops it when empty. v29 adds the same-address rule: Phase 9. |
| `app/src/components/ts/work-orders/print/WorkOrderPrintView.vue` | Modify | Header field layout: the label (`dt`) never shrinks or wraps, and the value (`dd`) wraps anywhere (`min-width: 0; overflow-wrap: anywhere`), so a long Ship To wraps beside its label and can't push the asset details aside (S11-R9). Applies to every printed header field; its spec `tests/WorkOrderPrintView.spec.ts` checks the computed styles. Added in Phase 8 review SR-1 (user decision). |
| `app/src/components/ts/reporting/sales-tax/tests/SalesTaxReport.spec.ts` | Modify | Cell positions shift by one for the new Ship To column. Added in Phase 8 review SR-2 (user decision). |
| `app/cypress/fixtures/sales_tax_report.json` | Modify | Shared Sales Tax fixture gains `"shipTo": ""` (the field is required on `SalesTaxInvoice`). Added in Phase 8 review SR-2 (user decision). |

#### Unit / Integration tests:
- `AuditLogDialog.spec.ts` (Ship To block, "This customer" side), `SalesTaxInvoices.spec.ts` (column order, sticky total `colspan`, Ship To sortable, credit row listed with its Ship To empty), `buildPrintModel.spec.ts`.

#### Verification (Definition of Done gates):
- **Static (scoped)**; **Compile**.
- **Browser-walk:** Work Order Log after a Ship To change with a tax move; Sales Tax report sorted by Ship To and exported; Print Work Order with and without a Ship To.

---

### Phase 9: PRD v27–v29 follow-up — customer tax settings under a Ship To, Counter Sale field, Print Work Order

**Implements:** S9-R8, S9-N2, S9-R3 (the charges-nothing rung), S1-N2 (field hidden), S11-R9 and S5-N6 (the printout's same-address rule), S5-N2 (history mode compares against the customer's address). Also carries bug fix B2 (S10-R7, a code defect found in QA's code reading, not a PRD change; see Section 0) and the history-mode address fix for S5-N2 found in the v29 audit.
**Depends on:** Phase 8 (the branch head, after the Bill To merges). No migration, no new endpoint, no payload change.

Already built, no change in this phase (checked 2026-12-18 against `f750492b2e`): S2-R2 v27 ("Change" on its own line, from Bill To's layout in the 2026-12-15 merge); S8-R5 v29 (`WorkOrder::copyShipToFrom()` copies the parent's `ship_to_tax_id`; a deleted tax resolves as none in `WorkOrderTaxCalculator::shipToTax()`, so the tax falls back with no toast, and a copy writes no log entry); S9-E1 v29 (D20 blocks a delete only for Open documents; the invoice keeps its frozen tax); S12-R3 v29 (Change Customer takes the tax under the row lock before it moves the customer and hands it to `WorkOrderShipToChanger::change()`, which writes one `recordTaxOverridden()` entry from that tax to the final one; with no Ship To change the changer returns early and writes nothing); the S11-R9 header wrapping (Phase 8 review SR-1).

#### Backend changes (`api/`):
| File | Action | Description |
|------|--------|-------------|
| `api/src/Tax/Domain/CustomerTaxSettings.php` | Create | Read-only value object for D37: `tax` (the customer's tax as `getTaxForCompany()` returns it, an unmanaged copy carrying the customer's three settings), `laborTurnedOff`, `partsTurnedOff`, `shopSuppliesTurnedOff` (each: on in the customer's own tax row, off on the customer's `tax_company` row; S9-R8), and `chargesNothing()`: the tax is named `Tax::EXEMPT_NAME`, or `getRateTotal()` is 0, or the customer has all three settings off (S9-N2). |
| `api/src/Tax/Domain/Service/TaxService.php` | Modify | New `getCustomerTaxSettings(Uuid $companyId): ?CustomerTaxSettings`. It reads the single `tax_company` row through `fetchCompanyTaxRows()` with the same guards as `getTaxForCompany()` (no row → `null`, so a customer with no tax of their own is never "charges nothing"; two rows, or a row pointing at a deleted tax, throw as today). The managed tax row gives the tax's own three settings; the row's flags (cast with `(bool)`, as today) give the customer's. `getTaxForCompany()`, `getActiveTax()` and their other callers don't change. |
| `api/src/VehicleService/WorkOrders/Domain/Service/WorkOrderTaxCalculator.php` | Modify | `shipToOrActiveTax()` (D4, D37): read `getCustomerTaxSettings()` once, only when the document has a `ship_to_tax_id`. If it charges nothing, return its `tax` (S9-N2). Else, when the Ship To tax resolves, return `$shipToTax->withTaxability(...)` with each of its own settings kept unless the customer turned that one off (S9-R8); `withTaxability()` returns an unmanaged copy, so the shared tax row is never changed (SV-8859). Else the customer's tax, then `getActiveTax()`, as today. The tail (`setRoundingMode()`, then `setRates()`, then `resetRateAmounts()`) is unchanged. |
| `api/src/VehicleService/WorkOrders/Infrastructure/Doctrine/WorkOrderRepository.php` | Modify | **B2 fix (S10-R7).** `clearShipToAddressPointer()` sets `wo.shipToAddressId = NULL` only: drop the `updatedAt` and `updatedBy` sets and their parameters, as the pricing-tier bulk updates in the same file do. Phase 2 added `AuditUserIdResolver` to this repository's constructor for this method only; remove that dependency and its import too, so PHPStan has no unused property. The pointer is in no payload a client syncs on (the Public API returns no Ship To, S15-R2), so the Public API's `updated_at` must not move on old Invoiced and Paid documents when a saved address is deleted. |

`WorkOrderShipToChanger` needs no change: `effectiveTaxOf()` prices through the calculator and `sameEffectiveTax()` already compares the three settings (review SR-7), so the toast (D33, S9-N4) and the log entry (S12-R2) follow the new rule. For a customer whose tax charges nothing, a Ship To pick leaves the tax the same, so no toast and no tax entry.

#### Frontend changes (`app/`):
| File | Action | Description |
|------|--------|-------------|
| `app/src/components/ts/customers/CustomerDialog.vue` | Modify | S1-N2 (v28): `isShipToFieldShown` becomes `canEdit('customers') && !isCounterSale`, so on Counter Sale the field and its help line don't render. Drop the field's `:disable="isCounterSale"`, its `:can-add-address="!isCounterSale"` and `:can-edit-addresses="!isCounterSale"`, and the now-redundant Counter Sale term in `savesShipTo`; declare `isCounterSale` above `isShipToFieldShown`, which now uses it. The save sends no Ship To keys for Counter Sale, as today. Bill Invoices To is hidden on Counter Sale the same way (Bill To S2-N3). |
| `app/src/components/ts/work-orders/print/buildPrintModel.ts` | Modify | S11-R9 (v29): `WorkOrderPrintModelInput` gains `customerAddress` (the customer's own address lines). `buildPrintHeader()` adds the "Ship To" row only when `ship_to` is set and `!sameAddress(ship_to, customerAddress)` (`sameAddress` from `@/utils/address`, the S5-N6 rule the Customer card's `shipToDiffers` uses, D8). With no customer address loaded (no object, or one with no address fields) the row prints, as it does now. The Bill To plays no part: this printout shows none. |
| `app/src/components/ts/work-orders/WorkOrder.vue` | Modify | Pass `customerAddress: company.value` (the same `company` computed the page provides to the Customer card) into `buildWorkOrderPrintModel()`. History mode (S5-N2, and S11-R9 when printing from history): `narrowCompany()` keeps only id, name and the credit fields, so `sameAddress()` never matches there and the card shows every Ship To as different. Keep `address_1`, `address_2`, `city`, `state_or_province` and `postal_code` in `narrowCompany()` when the history payload's company carries them (check the stored snapshot shape first). If it doesn't, treat a company with no address fields as "not loaded" in both places and say so in the phase report. A fix to how S5-N2 is built, found in the v29 audit. |

#### Key code changes:

```php
// api/src/VehicleService/WorkOrders/Domain/Service/WorkOrderTaxCalculator.php — replaces the Phase 2 body
private function shipToOrActiveTax(WorkOrder $workOrder, ?Workplace $workplace): Tax
{
    $shipToTaxId = $workOrder->getShipToTaxId();
    if (null !== $shipToTaxId) {
        $customer = $this->taxService->getCustomerTaxSettings($workOrder->getCompanyId());
        if (null !== $customer && $customer->chargesNothing()) {
            return $customer->tax;                                    // S9-N2
        }

        $shipToTax = $this->shipToTax($workOrder, $shipToTaxId);      // null once deleted (S8-N3, S8-R5)
        if (null !== $shipToTax) {
            return $shipToTax->withTaxability(                       // S9-R8; an unmanaged copy (SV-8859)
                $shipToTax->isEnabledLabor() && !($customer?->laborTurnedOff ?? false),
                $shipToTax->isEnabledParts() && !($customer?->partsTurnedOff ?? false),
                $shipToTax->isEnabledShopSupplies() && !($customer?->shopSuppliesTurnedOff ?? false),
            );
        }

        if (null !== $customer) {
            return $customer->tax;
        }
    }

    return $this->taxService->getActiveTax($workOrder->getCompanyId(), $workplace, $workOrder->getOrganizationIdentifier());
}
```

```ts
// app/src/components/ts/work-orders/print/buildPrintModel.ts — buildPrintHeader()
const shipToAddress = workOrder?.ship_to ?? null;
const shipTo =
  shipToAddress !== null &&
  !(input.customerAddress && sameAddress(shipToAddress, input.customerAddress))
    ? formatAddressOneLine(shipToAddress)
    : '';
```

#### Unit / Integration tests:
- `WorkOrderTaxCalculator` (unit): a customer with Tax Labor off whose own tax charges labor keeps labor untaxed under a Ship To tax that charges it (S9-R8, the PRD's example); the same setting off in both leaves the Ship To tax to decide (test it with one or two settings: all three off on the customer is S9-N2's charges-nothing case, which wins by the S9-R3 order); parts and shop supplies the same way; a customer with no tax of their own gets the Ship To tax as it is. Charges nothing (S9-N2): an Exempt-named tax, a 0% tax under another name, and all three settings off each keep the customer's tax under a Ship To with a tax; a customer with no tax row is not "charges nothing". The shared tax row is never changed (the returned tax is a copy). Existing rungs keep their tests (manual beats Ship To, deleted Ship To tax falls through).
- `TaxService::getCustomerTaxSettings()` (unit): no row → `null`; the turned-off bits for each combination of tax and customer settings; the existing throws. Extend `PartSaleListPricingPreloadParityTest` with one case, since the method reads through `fetchCompanyTaxRows()`, which `PreloadedTaxService` overrides.
- `ChangeWorkOrderShipToCommandHandler` (functional): a 0%-named customer and an all-settings-off customer get `tax_change: null` and no tax entry on a Ship To pick (S9-N2, S9-N4); a customer with Tax Labor off: picking a Ship To with a labor-taxing tax moves the totals by parts and shop supplies only.
- Deleting a saved address used by an Invoiced work order: the pointer is cleared and the work order's `updated_at` and `updated_by` are unchanged (B2).
- `CustomerDialog.spec.ts`: on Counter Sale, Edit Customer shows no Ship To field and no help line (S1-N2); another customer still shows it.
- `buildPrintModel.spec.ts`: a Ship To equal to the customer's address (different capitals, commas and ZIP spacing) prints no row; one that differs prints the row after Company; one equal only to the Bill To prints; no customer address given prints the row.

#### Verification (Definition of Done gates):
- **Static (scoped):** BE `cs-fix`, `phpstan`, the unit and functional files above; FE `eslint`, `vitest` on the two specs, `vue-tsc` alone (memory).
- **Smoke:** `bin/smoke-test.sh`. **Compile:** Vite, no errors.
- **Browser-walk (the user's):** Admin, Edit Customer on Counter Sale: no Ship To field. A customer with Tax Labor off and a labor line: pick a Ship To with a tax that charges labor, labor stays untaxed. A customer whose tax is 0% under another name: pick a Ship To with a tax, no toast and the tax stays. Print Work Order on a document whose Ship To equals the customer's address: no Ship To row; one that differs: the row prints. A work order's history view: a Ship To equal to the customer's address isn't shown on the card (S5-N2).

---

### Phase 10: PRD v32 follow-up — Create Invoice waits for a Ship To save

**Implements:** S5-E3; S11-R9's v32 sentence (Print Work Order waits for a Ship To save); S5-E4 and S5-E5 (already met by the locked field and the Edit Address window, D40; this phase adds the tests that keep them so).
**Depends on:** Phase 9 and the 2026-12-19 develop merge (`12870a6d57`), which brought SV-14445's Bill To wait into the branch. No migration, no endpoint, no backend change (D39).

Already built, no change in this phase (checked 2026-12-19 against `12870a6d57`): Print Work Order's `canPrint` gate (the pure `printGate.ts`, fed by `WorkOrder.vue`'s unfiltered `useIsMutating()` and `isFetchingWorkOrder`) holds it while any mutation or the work order fetch runs, so it is unavailable during any save, the Ship To pick and its re-read included, and prints from the re-read work order. The Customer card's Ship To field is `:disable="isShipToSaving"` (`CustomerCard.vue`, `submitShipToPick` covers the save and `refreshWorkOrderAfterSave`), so a second pick waits for the first. `ShipToAddressDialog.vue` keeps the Edit Address window open, and refuses to close, until the edit and the re-read finish. Part sales use `Invoice.vue`'s Create Invoice (keyed by the part sale id) and `PartSale.vue`'s `provideInvoiceRunLock()`, and have no discount window and no Print Work Order, so they need nothing beyond the `Invoice.vue` change.

The gap this phase closes: Create Invoice and the discount window's Continue ignore a Ship To save today, so a pick followed by a quick Create Invoice can invoice the old Ship To, and the pick then fails with M1.

#### Frontend changes (`app/`):
| File | Action | Description |
|------|--------|-------------|
| `app/src/api/work-orders/keys.ts` | Modify | Add `changeShipTo: (workOrderId: UUID) => [...workOrderKeys.all, 'change-ship-to', workOrderId] as const` beside `changeBillTo` (D39). |
| `app/src/api/companies/queries.ts` | Modify | `useChangeWorkOrderShipToMutation(workOrderId: MaybeRefOrGetter<UUID \| null \| undefined>)` sets `mutationKey: computed(() => workOrderKeys.changeShipTo(toValue(workOrderId) ?? ''))`, as `useChangeBillToMutation` does; import `workOrderKeys` from `../work-orders/keys`. |
| `app/src/components/ts/shared/customer-info/CustomerCard.vue` | Modify | Pass `() => liveWorkOrder.value?.id` to `useChangeWorkOrderShipToMutation`. The Ship To field becomes `:disable="isShipToSaving \|\| isInvoiceRunHeld"`, as Bill To's (D40). |
| `app/src/components/ts/billing/Invoice.vue` | Modify | The busy flag (`billToSavesInFlight`, line ~779) also counts `changeShipTo(routeId)`; both backstops (`initCreateInvoiceImpl`, `onCreateInvoiceRequested`) also return while a Ship To save is pending; `prepareDiscountedInvoice()` waits for the newest Ship To save after the Bill To one, with the Ship To messages (D40). Bill To's messages stay word for word. |
| `app/src/components/ts/work-orders/WorkOrder.vue` | Modify | `runCreateInvoice`'s guard (line ~2782) and the `isCreatingInvoice` busy flag (line ~3476) also check `changeShipTo(workOrderRouteId)`. No print change. |

#### Key code changes:

```ts
// app/src/components/ts/billing/Invoice.vue — one list of the saves Create Invoice waits out
const INVOICE_INPUT_SAVES = [
  { label: 'Bill To', key: workOrderKeys.changeBillTo },
  { label: 'Ship To', key: workOrderKeys.changeShipTo },
] as const;
const isInvoiceInputSaving = () =>
  INVOICE_INPUT_SAVES.some(({ key }) => queryClient.isMutating({ mutationKey: key(routeId.value) }) > 0);

// prepareDiscountedInvoice(): remember each key's last settled save when the window opens;
// on Continue, for each key in order: if a newer save is pending and not paused, wait on the
// mutation cache until it settles; then, if still pending (paused offline), show
// `Invoice not created. The ${label} change is waiting for a connection.`; if it failed, show
// `Invoice not created. The ${label} change could not be saved.`; otherwise continue to the
// unchanged online check, fetchWorkOrder and doCreateInvoice(). isInvoiceOperationCurrent(generation)
// still drops late results.
```

#### Unit / Integration tests:
- `Invoice.spec.ts`: a `stub_save_ship_to` beside the existing Bill To harness, using the real `useChangeWorkOrderShipToMutation` against `*/work-orders/:workOrder/ship-to`. Create Invoice is held until the Ship To save settles (work order and part sale); a Ship To save on another document doesn't hold it; Continue waits for a pending Ship To save and creates exactly once; a failed save shows the "could not be saved" message and creates nothing; a save paused offline shows the "waiting for a connection" message; Bill To and Ship To saves both pending: waits for both. SV-14445's Bill To cases still pass unchanged.
- `WorkOrder.spec.ts`: the header button and the lines bulk bar are held until the Ship To save settles; another document's save doesn't hold them; with the real `CustomerCard`, the Ship To field is disabled while a Create Invoice run holds the page; Print Work Order is unavailable while a Ship To save is in flight, then prints the new Ship To in `work_order_print_header` (S11-R9).
- `CustomerCard.spec.ts` ("Ship To (SV-13430, Story 5)"): the field stays disabled from a pick until the save and the re-read finish, a second pick after that saves, each tax move toasts and the field reads the second (S5-E4); the Edit Address window stays over the page until the edit and the re-read finish, and picking the edited address then sends `saved`, toasts the server's new tax and reads the edited name (S5-E5).
- `shipToQueries.spec.ts`: the Ship To save is keyed by its work order (`isMutating` is 1 under `changeShipTo('wo-1')`, 0 under `changeShipTo('wo-2')`).

#### Verification (Definition of Done gates):
- **Static (scoped):** FE `eslint` on the five files, `vitest` on the four specs with `--maxWorkers=2`, one at a time; `vue-tsc` only with the user's OK (10 GB heap), else CI.
- **Compile:** Vite, no errors. **Smoke:** not needed (no backend change).
- **Browser-walk (the user's):** Admin, a work order with lines: pick a saved Ship To with a different tax and try Create Invoice at once — the button is busy and takes no click until the pick saved; press it then, and the invoice shows the new Ship To and tax. Same on a part sale. With a discount larger than the subtotal: pick, press Create Invoice, Continue — the invoice is created once, with the new Ship To. Print Work Order right after a pick: unavailable until the save finishes; press it then, and it prints the new Ship To. A second pick right after the first: the field stays locked until the first saved (S5-E4). Edit Address on the card, then pick the edited address: the window stays up until the edit saved; the pick takes the edited address and its tax, and a reload shows the same (S5-E5).

---

### Phase 11: PRD v34–v36 follow-up — tax delete, history mode, the Update All list and its limit

**Implements:** S9-E1 (v35: a tax can be deleted straight away once no Open document uses it), S5-N2 (v35 sentence), S10-R9, S10-N5 (v36, counted per D41), and S4-R3's hint where nothing was pre-selected (D46). Adds the test that pins S8-R5's v34 sentence.
**Depends on:** Phase 10 and the 2026-12-23 develop merge (`8e20e02b22`, which includes Nikola Milosevic's four refactor commits). Nikola Milosevic confirmed on 2026-12-23 that he has no more refactors for now; still fetch first, since this phase touches `CustomerCard.vue` and `ShipToAddressDialog.vue`. No migration, no new endpoint, no Public API change.

Already met, no change (checked 2026-12-23 against `8e20e02b22`):
- **S1-R7, S1-R11 (v34/v35):** New Customer, Edit Customer and New Work Order have no Cancel button (Delete and Save only); the X and Escape go through `useCloseGuard`, which counts held Ship To changes. No screen opens Edit Work Order: edit mode needs an object payload without `scheduledStart`, and every opener passes a customer id, `true` or a schedule payload. The branch's `WorkOrderDialog.vue` changes don't depend on the mode, and New Work Order needs them. The spec case "closes an unchanged Edit Work Order at once" stays: it covers the shared guard.
- **S4-R2 (v35):** `ShipToAddressDialog.vue` passes `:preselects="!isEdit"` and `ShipToTaxSelect.vue` returns early without it, so Edit Address never overwrites a saved "Default Tax Settings". The hint it shows is S4-R3's (D46 closes the gap in when it shows).
- **S5-E3 (v35 messages):** `INVOICE_INPUT_LABELS['ship-to'] = 'Ship To'` in `Invoice.vue`, so the two messages read exactly as S5-E3 and PRD §8 (D40).
- **S5-E4, S5-E5, S11-R9 (v34 wording):** built in Phase 10. The field is `:disable="isShipToSaving || isInvoiceRunHeld"`; Edit Address waits for the save before it closes; Print Work Order is gated by `printGate.ts`.
- **S8-R5 (v34 sentence):** `InvoiceReversalService` writes only the status, so the Ship To copy and `ship_to_tax_id` stay. `WorkOrderTaxCalculator` gets no tax from `TaxService::findInOrganization()` for a deleted one and falls back as in S9-R3. The tax toast exists only on `POST work-orders/{id}/ship-to`, and no reversal subscriber writes a Ship To or tax log entry.
- **S15-R2 (v34 sentence):** `PATCH /api/v1/work-orders/{id}` with `company_id` → `UpdateWorkOrderCommandHandler::changeCompany()` → `WorkOrderCustomerChanger::change()`, the app's Change Customer path, which resets the Ship To (S8-R4) and logs it.
- **S11-N2 (v34 sentence):** `InvoiceShipToView::printsOnCredit()` compares only with the Credit To customer; `CreditMemoPdfDataProvider` and `PartSaleCreditPdfDataProvider` pass the same customer they print as Credit To.
- **S9-N2 (v34 wording):** `CustomerTaxSettings::chargesNothing()` is an Exempt tax, a 0% total rate, or Tax Labor, Tax Parts and Tax Shop Supplies all off, which is what "charges nothing on labor, parts and shop supplies" says; fees and discounts are unchanged (Q8).

#### Backend changes (`api/`):
| File | Action | Description |
|------|--------|-------------|
| `api/src/VehicleService/WorkOrders/Application/Service/WorkOrder/ShipToTaxDeletabilityRefresher.php` | Modify | Add `refreshForShipToTaxOf(?Uuid $shipToTaxId, Uuid $organizationId)` holding today's body (null → return; begin → `flush()` → `RefreshTaxDeletableFlagsCommand($organizationId)` → commit; rollBack and rethrow on failure). `refreshFor(WorkOrder)` delegates to it (S9-E1, D42). |
| `api/src/VehicleService/WorkOrders/Application/Delete/DeleteCommandHandler.php` | Modify | Inject the refresher. Before `begin()`, keep `$workOrder->getShipToTaxId()` and `$workOrder->getOrganizationIdentifier()`; inside the transaction run `delete()` → `dispatch($deleted)` → `refreshForShipToTaxOf(...)` → `commit()` (S9-E1, D42). |
| `api/src/Shared/UI/HTTP/HeldShipToAddressChangesPayloadParser.php` | Modify | Make `MAX_OPEN_DOCUMENT_IDS` public; add `UPDATE_ALL_LIMIT = 'Update All can change up to 500 documents at once. Choose Just The Saved Address.'`. In `openDocumentIds()` a value that is not a list still throws `INVALID`; more than `MAX_OPEN_DOCUMENT_IDS` ids throws `new DomainError(self::UPDATE_ALL_LIMIT)` (S10-N5, D43). |
| `api/src/Customer/Customers/UI/HTTP/ShipToAddress/DTO/ChangeShipToAddressRequestDto.php` | Modify | `#[Assert\Count(max: HeldShipToAddressChangesPayloadParser::MAX_OPEN_DOCUMENT_IDS, maxMessage: HeldShipToAddressChangesPayloadParser::UPDATE_ALL_LIMIT)]` on `updateOpenDocumentIds` (S10-N5, D43). |
| `api/src/VehicleService/WorkOrders/Application/Handler/ShipToTaxSuggestion/ViewShipToTaxSuggestionQueryHandler.php` | Modify | Return the hint whenever `latestTaxElsewhereInPostal()` finds a tax, also when it is the same-street match's, and add its `tax_id`; update the return-type docblock (S4-R3, D46). |

#### Frontend changes (`app/`):
| File | Action | Description |
|------|--------|-------------|
| `app/src/api/companies/ShipToModel.ts` | Modify | Export `UPDATE_ALL_MAX_DOCUMENTS = 500` and `UPDATE_ALL_LIMIT_MESSAGE` (the server's limit and S10-N5's text, D43). `ShipToTaxSuggestion.hint` gains `tax_id: UUID` (D46). |
| `app/src/components/ts/customers/ship-to/ShipToAddressDialog.vue` | Modify | M2 step: `orderedOpenDocuments` (can't-edit first, the server's order kept in each group), `OPEN_DOCUMENTS_SHOWN_FIRST = 10`, `showsAllOpenDocuments` reset in `open()` and on each entry to the step, and the "Show all" link after the list (S10-R9, D44). `saveAndUpdateAll` refuses more than `UPDATE_ALL_MAX_DOCUMENTS` editable ids with `UPDATE_ALL_LIMIT_MESSAGE` before it saves or holds anything; on the M2 step the alert (`text_ship_to_address_error`) renders in the sticky action bar above the two buttons, and the alert under the form shows only on the other steps (S10-N5, D43). The M2 question and the ids sent still count every document. |
| `app/src/components/ts/customers/ship-to/ShipToTaxSelect.vue` | Modify | `hintText` hides the hint only when `hint.tax_id === autoPickedTaxId.value`, the tax this field pre-selected (S4-R3, D46). |
| `app/src/components/ts/shared/customer-info/CustomerCard.vue` | Modify | History mode: when the injected `company` has none of the five address fields, `shipToDiffers` compares with the customer as now, read with `useCompanyQuery` for `liveWorkOrder.company_id` (enabled only then). The field stays hidden while that read loads and shows read-only if it fails (S5-N2, D45). |

#### Key code changes:

```php
// api/src/VehicleService/WorkOrders/Application/Delete/DeleteCommandHandler.php — S9-E1 (D42)
$this->validator->validate($workOrder);
$invoice = $this->validator->findInvoice($workOrder);
$shipToTaxId = $workOrder->getShipToTaxId();
$organizationId = $workOrder->getOrganizationIdentifier();

$this->transaction->begin();

try {
    $deleted = $this->deletionService->delete($workOrder, $invoice);
    $this->eventDispatcher->dispatch($deleted);
    // After every WorkOrderDeletedEvent subscriber, before the commit: the refresher's flush runs
    // the DELETE, so the recompute reads the state without this document (S9-E1).
    $this->shipToTaxDeletabilityRefresher->refreshForShipToTaxOf($shipToTaxId, $organizationId);
    $this->transaction->commit();
} catch (\Throwable $e) {
    $this->transaction->rollBack();

    throw $e;
}
```

```ts
// app/src/components/ts/customers/ship-to/ShipToAddressDialog.vue — S10-N5 (D41, D43)
const saveAndUpdateAll = async () => {
  if (editableOpenDocumentIds.value.length > UPDATE_ALL_MAX_DOCUMENTS) {
    serverError.value = UPDATE_ALL_LIMIT_MESSAGE;
    return;
  }
  await answerOpenDocuments(editableOpenDocumentIds.value);
};

// app/src/components/ts/customers/ship-to/ShipToTaxSelect.vue — S4-R3 (D46)
const hintText = computed(() => {
  const hint = canEditTax.value ? suggestionQuery.data.value?.hint : null;
  if (!hint || hint.tax_id === autoPickedTaxId.value) return null;

  return `Used before in ${hint.postal_code}: ${formatShipToTax(hint.tax_name, hint.tax_rate)}`;
});

// app/src/components/ts/shared/customer-info/CustomerCard.vue — S5-N2 (D45)
const isHistoryCompanyWithoutAddress = computed(() => {
  const c = company.value;
  return filled([c?.address_1, c?.address_2, c?.city, c?.state_or_province, c?.postal_code]).length === 0;
});
const currentCustomerQuery = useCompanyQuery(() => liveWorkOrder.value?.company_id ?? '', {
  enabled: () => !!props.isHistoryMode && documentShipTo.value !== null && isHistoryCompanyWithoutAddress.value,
});
```

`DeleteCommandHandler` gains `private readonly ShipToTaxDeletabilityRefresher $shipToTaxDeletabilityRefresher` in its constructor.

#### Unit / Integration tests:
- **API:**
  - `api/tests/Unit/VehicleService/WorkOrders/Application/Delete/DeleteCommandHandlerTest.php`: begin → delete → dispatch → `refreshForShipToTaxOf(taxId, orgId)` → commit; `null` for a document without a Ship To tax; a failing refresh rolls back and rethrows.
  - `api/tests/Unit/VehicleService/WorkOrders/Application/Service/WorkOrder/ShipToTaxDeletabilityRefresherTest.php`: `refreshForShipToTaxOf` flushes, then dispatches `RefreshTaxDeletableFlagsCommand` for the given organization; `null` does nothing.
  - New `api/tests/Functional/VehicleService/WorkOrders/Delete/DeleteWorkOrderShipToTaxDeletabilityTest.php` (pattern: `DeleteWorkOrderTenantScopeTest`): deleting the only Open document that holds the Ship To tax sets `tax.is_deletable` to 1 at once; with another Open document still holding it, it stays 0; another organization's deliberately stale flag is left alone.
  - `api/tests/Functional/VehicleService/WorkOrders/ShipTo/ShipToTaxDeletabilityLifecycleTest.php`: S8-R5's v34 sentence — delete the Ship To tax while the document is Invoiced, reverse the invoice: the document is Open, keeps its Ship To copy, its tax falls back as in S9-R3, and the Work Order Log gains no Ship To or tax entry.
  - `api/tests/Unit/Shared/UI/HTTP/HeldShipToAddressChangesPayloadParserTest.php`: 501 ids → exactly `UPDATE_ALL_LIMIT`; 500 accepted; a value that is not a list still `INVALID`; the text contains `(string) MAX_OPEN_DOCUMENT_IDS`.
  - `api/tests/Functional/Customer/Customers/ShipToAddress/ShipToAddressEndpointsTest.php`: `/change` with 501 ids → 400 with `{"errors":[{"error": <text>}]}` (D43); the saved address is unchanged.
  - `api/tests/Functional/Customer/Customers/ShipToAddress/ShipToAddressBookWindowsTest.php`: a held `change` op with 501 ids → 400 with `{"errors":[{"error": <text>}]}`; nothing is saved.
  - `api/tests/Unit/VehicleService/WorkOrders/Application/Handler/ShipToTaxSuggestion/ViewShipToTaxSuggestionQueryHandlerTest.php`: a hint whose tax equals the same-street match's comes back with its `tax_id`; no hint without a tax elsewhere in the ZIP/Postal.
- **App:**
  - `app/src/components/ts/customers/ship-to/tests/ShipToAddressDialog.spec.ts` (M2 describe): can't-edit rows first; 10 documents show no link, 11 show 10 and "Show all"; "Show all" lists every row without submitting; it resets after a refused save; 501 editable + Update All shows the exact text, saves nothing and keeps the question and both buttons; Just The Saved Address then saves with no ids and clears the message; 500 editable and 100 not editable saves the 500 (D41); held mode with 501 editable holds nothing; a 400 server refusal with the text shows it.
  - `app/src/components/ts/customers/ship-to/tests/ShipToTaxSelect.spec.ts`: a hint naming the pre-selected tax is hidden; the same hint without a pre-select (Edit Address, or the user picked first) shows.
  - `app/src/components/ts/shared/customer-info/tests/CustomerCard.spec.ts` ("Ship To (SV-13430, Story 5)" → "what shows"): a history version without the customer's address — the current customer matches the Ship To → hidden; differs → read-only; the read fails → read-only; a version with its own address makes no customer read. The existing history `it.each` serves `*/customers/view/:id`.

#### Verification (Definition of Done gates):
- **Static (scoped):** BE `cs-fix` + `phpstan` on the five files, `pest` on the unit and functional tests above (unit and functional runs not at the same time); FE `eslint` on the four files, `vitest` on the three specs one at a time with `--maxWorkers=2`; `vue-tsc` only with the user's OK, else CI.
- **Migration:** none. **Smoke:** `bin/smoke-test.sh` (backend changed). **Compile:** Vite, no errors.
- **Browser-walk (the user's):**
  1. Settings → Taxes: a tax used only by one Open work order's Ship To has Delete disabled; delete that work order; reopen the tax: Delete is enabled at once.
  2. A saved address used by more than 10 Open documents, some at a location the user can't access: Edit Address and save → the list shows the can't-edit documents first, 10 rows and a blue "Show all"; clicking it lists every row; the list scrolls and the buttons stay in view.
  3. A work order history version from before the customer had an address (create a work order for a customer without an address, pick a Ship To, then add the customer's address): in the version, a Ship To equal to today's address is hidden; one that differs shows read-only.
  4. Edit Address of a saved address with "Default Tax Settings" in a ZIP/Postal where another street's document used a tax: the "Used before in …" hint shows and nothing is selected.
  5. More than 500 documents is covered by the tests above; there is no seed for it.

---

## 7. Testing Strategy

### Unit tests (`api/` and `app/`)
- **Backend:** handler tests are the unit of behavior (no standalone command/controller tests). Priority: D4 tax precedence, the Ship To changer, defaulter on every creation path, held-ops service, M2 "Update All", merge paths, invoice freeze, QuickBooks entity maps, Sales Tax report column/sort.
- **Frontend:** Vitest + Testing Library + MSW per component listed in Phases 5–10; pure helpers in `utils/tests/`.
- **Edge cases to watch:** deleted tax on a saved address or default; a saved address deleted while a document shows it; invoicing between page load and pick; Counter Sale everywhere; an asset linked to two customers; "This customer" documents byte-identical on every printed template.

### Integration tests
- Functional tests per new/changed endpoint (scoped runs, not the full suite), incl. tenant isolation and the permission matrix.
- QuickBooks: entity-map tests plus a QA run with Automated Sales Tax on.
- AccountingHub: the schema-validation regression test (payload unchanged).

### Manual testing checklist
1. A shop that never sets a Ship To: work order, estimate, part sale, invoice, credit, batch invoice, QuickBooks invoice and Sales Tax report match develop.
2. Pick a saved Ship To with a tax: tax and toast change; manual tax change survives a later Ship To change; a customer whose own tax charges nothing (Exempt, 0% under another name, or all three settings off) keeps their own tax, and with all three settings off a taxable fee is still taxed at it (S9-N2, v33); a customer with Tax Labor off keeps labor untaxed under a Ship To tax (S9-R8).
3. Customer default and asset Ship To fill a new work order, estimate (from appointment, Maintenance, Inspection) and part sale.
4. Change Customer resets; contact-only change keeps it; Invoiced keeps it.
5. Edit a saved address used by Open documents → M2 → Update All / Just The Saved Address; delete → documents keep copies, assets reset, default cleared.
6. Printed modern and legacy invoice/estimate, part sale invoice, batch invoice, credit memo, part sale credit with 2, 3 and 4 blocks. Print Work Order: no Ship To row when it equals the customer's own address (S11-R9).
7. Sales Tax report column, sort and export; customer portal invoice data includes `shipTo`.
8. Counter Sale: Edit Customer shows no Ship To field (S1-N2). Deleting a saved address leaves `updated_at` of the documents that used it unchanged (B2).
9. Pick a Ship To and try Create Invoice at once, on a work order and a part sale: the button is busy until the pick saved, and pressed then the invoice takes the new Ship To and its tax; with a discount above the subtotal, Continue creates it once; Print Work Order right after a pick prints the new Ship To (S5-E3, S11-R9). Pick a Ship To and try a second pick at once: the field stays locked until the first saved; then the second pick saves, each tax move toasts and the field reads the second (S5-E4). Edit a saved address on the Customer card: the window stays up until the edit saved; picking it then takes the edited address and its tax (S5-E5).

## 8. Rollback Plan

- **The previous release keeps working, given one change to it.** Every change is a new table, new nullable columns or new indexes, and the previous release reads only one of them. Rules: `api/.claude/reference/database.md` → Rollback-safe schema changes.
  - **The Customers list reads `company.default_ship_to_address_id`.** `ListingQueryHandler` selects `c.*` and drops the BINARY(16) columns by name before `json_encode`. The previous release (Bill To's) must drop the new column too, or its Customers list fails for any organization where a customer has a default Ship To. The Phase 0 prep PR (D32, PR #4870, merged to develop 2026-12-08) drops it in the list's `unset(...)` ahead of Ship To; `unset` of a key that doesn't exist yet does nothing. Don't release Ship To until a release that includes the prep PR is live.
  - `company_ship_to_address.company_id` is `ON DELETE CASCADE`, so the previous release can still delete a customer that has saved addresses.
  - `company.default_ship_to_address_id` and `vehicle_company.ship_to_address_id` are `ON DELETE SET NULL`. `work_order.ship_to_address_id` has no foreign key; a pointer left behind reads as a one-off address (D28).
  - `work_order.ship_to_tax_id` and `company_ship_to_address.tax_id` have no foreign key (D28), so the previous release can still delete a tax they hold; a tax id that no longer resolves reads as no tax.
- **Behavior during a rollback window** (the old release running on data the new one wrote). Listed so support can recognise them; all are acceptable for a short window:
  - A document's Ship To tax is ignored by the old tax calculator, so an Open document with a Ship To tax shows the customer's tax until roll-forward.
  - Documents created, split or reopened on the old release have no Ship To.
  - A VIN split or merge on the old release drops the asset's Ship To pointer on the link it creates.
  - An invoice created on the old release has no Ship To copy, so it prints none and syncs none.
  - A Change Customer done on the old release keeps the previous customer's Ship To copy and pointer. After roll-forward, every reader treats a pointer to another customer's address as a one-off, so it never shows as one of the new customer's saved addresses.
- **Phase 11** has no migration and changes no stored, cached or queued shape. The tax suggestion's `hint.tax_id` is additive: the previous app ignores it, and an older app that gets a hint for the tax it pre-selected only repeats a tax the field already shows. The new error texts need no client change.
- **No removals or renames**, so no follow-up drop tickets.
- **Release:** the release after Bill To; the release line is set at branch cut.

## 9. Performance & Security Considerations

### Performance
- **Hot read paths.**
  - *S4-R2 / S4-R3 tax suggestion* (Phase 2): the only new query over `work_order`'s full history. Shape: `WHERE organization_id = ? AND ship_to_postal_normalized = ? AND ship_to_tax_id IS NOT NULL`, joined to `tax` so only a tax that still exists counts, then compare `ship_to_match_key` and order by `updated_at DESC LIMIT 1`; a second `LIMIT 1` for the ZIP-only hint. `AuditStampListener` moves `work_order.updated_at` whenever a column on the row is written, and the Ship To columns are on the row, so a Ship To change counts as an update. Index `(organization_id, ship_to_postal_normalized)`. Live, not derived; writer (D16).
  - *D20 Ship To tax in use* (Phase 2): `TaxService::isDeletable()` asks whether an Open document's `ship_to_tax_id` holds the tax, and `updateIsDeletableForAllTaxes()` runs it for each tax after every Ship To tax change. Index `wo__organization_id_ship_to_tax_id_idx` `(organization_id, ship_to_tax_id)` (user decision 2026-12-09: a third index, instead of walking the organization's work orders once per tax). `ship_to_tax_id` is NULL on almost every row, so the index stays small. Writer.
  - *D20 refresh points* (Phase 2, user decisions 2026-12-09): the stored flag is recomputed after a Ship To tax change, at creation, on invoice created/reversed and on paid reopen (SR-16). On document deletion too, since PRD v35's S9-E1 (Phase 11, D42; Phase 2 had left it out as SR-5): `DeleteCommandHandler` refreshes after the `WorkOrderDeletedEvent` subscribers and before the commit, and the refresher's `flush()` runs the DELETE first, so the recompute no longer counts the document. A hand-picked tax's flag keeps the old gap on deletion (ADD-2 not taken); a stale flag only ever blocks a delete, because `TaxService::isDeletable()` re-checks live.
  - *M2 open documents* (Phase 3): `WHERE ship_to_address_id = ? AND status NOT IN ('invoiced','paid')`, organization-scoped; index `wo__ship_to_address_id_idx`. Usually dozens of rows; the endpoint returns every row (no paging), S10-R9 shows the first 10 until "Show all", and S10-N5 caps what one Update All changes at 500. Writer.
  - *Other-customer suggestions* (Phase 1): the word-start match runs in SQL as eight `LIKE` patterns (S6-R6), organization-scoped and read in name order on `c__organization_id_name_idx` in keyset batches of 50, with one batched address query per batch. S6-N1 and S6-N2 run in PHP before counting to 5 (S6-N2 needs the region catalog), so every row read is a real match and the loop ends at 5 survivors or when the matches run out. The cheap S6-N1 / S6-N2 filters run in the SQL itself (this customer, the walk-in Counter Sale customer, a main address with no street or no ZIP/Postal), so a batch holds only usable addresses and 5 results almost always come from the first batch; the region check stays in PHP. A safety cap of 20 batches (1,000 customers) bounds the loop (Phase 1 review SR-5, user decision 2026-12-09). Debounced, 3 characters minimum. Reader.
  - *Picker list* (Phase 1): one customer's book (≤ tens), indexed `(company_id)`. Writer.
  - *Part-sale list pricing*: `ship_to_tax_id` joins the existing per-page preload — no N+1 (Phase 2).
- **Reader or writer** (D16): reader — Sales Tax report (already `#[ReadReplica]`), other-customer suggestions (picker/search; lag max ~183 ms sits inside the 2 s read-your-writes pin, and a stale hit is refused by S3-N3). Writer — picker list, M2, tax suggestion, customer page profile, work-order view, portal invoice list (all refetch-after-mutation or feed an immediate write). FE: the customer-page save invalidates `companyKeys.profile(id)`; the reads stay on the writer, so no `setQueryData` change is needed.
- **Derived data.** `ship_to_match_key` and `ship_to_postal_normalized` (and `company_ship_to_address.match_key`) are written only by `WorkOrderShipTo` / `ShipToAddress` construction; every write path goes through those constructors (card change, defaulter, Change Customer, split/reopen, "Update All", address create/change). No backfill.
- **Known risks.** `work_order` already carries ~30 indexes — add only the two above, online. "Update All" is a bounded batch by id list inside one transaction, never a load-modify-save loop over a query. Suggestions are debounced (250 ms) and need 3 characters. Phase 7's card refetches the work order once per save.

- **Phase 11 delete refresh (D42).** Only when the deleted document had a Ship To tax: `updateIsDeletableForAllTaxes` loads the organization's taxes and runs five single-row checks per tax (the Ship To check on `wo__organization_id_ship_to_tax_id_idx`), writing only changed rows, the same cost as the existing refresh triggers. "Show all" (S10-R9) is client-side; the M2 list endpoint is unchanged (all rows, writer, no paging), and S10-N5 bounds what one save changes.
### Security
- Tenant scoping: every new read and write is organization-scoped; customer- and address-level ids are resolved within the organization (404 otherwise). The M2 list is organization-scoped (S10 prerequisite) while "Update All" writes only documents the user may edit and reach (S10-N1).
- Authorization per action (PRD Key Decisions → Permissions; atoms vs bundles, D30): saved addresses — `ROLE_CUSTOMER_CREATE_AND_EDIT`; any Ship To tax — `is_granted(EDIT_WORK_ORDER)`, exactly 'Work orders → Create & Edit' (server refusal text from S4); a document's Ship To — Change Customer's gate (`EDIT_WORK_ORDER` or type-aware `EDIT_PART_SALE`); asset pick — what editing the asset needs; "Add Address" on the asset — Customers edit (S7-N2).
- Locks enforced on the server: Invoiced (M1, row-lock re-check), Counter Sale, asset pointer must be the customer's own address.
- No new Public API or portal write surface (S15-R2, S15-N1).
- Phase 11 adds no read or write path. The delete refresh runs for the deleted document's own organization; the suggestion's `tax_id` names a tax of the user's organization that the hint already names.

## 10. Requirement Traceability

Every one of the 190 PRD requirement IDs appears below at least once. Layer: API = `api/`, App = `app/`.

| Req ID | Story (Jira) | Phase(s) | Layer | Status |
|---|---|---|---|---|
| S1-R1 | Story 1 (SV-13627) | Phase 7 | App | Planned |
| S1-R2 | Story 1 (SV-13627) | Phase 7 | App | Planned |
| S1-R3 | Story 1 (SV-13627) | Phase 7 | App | Planned |
| S1-R4 | Story 1 (SV-13627) | Phase 3, Phase 7 | API + App | Planned |
| S1-R5 | Story 1 (SV-13627) | Phase 2, Phase 3, Phase 7 | API + App | Planned |
| S1-R6 | Story 1 (SV-13627) | Phase 3, Phase 7 | API + App | Planned |
| S1-R7 | Story 1 (SV-13627) | Phase 3, Phase 7 | API + App | Planned (v34: no Cancel named; met as built, checked in Phase 11) |
| S1-R8 | Story 1 (SV-13627) | Phase 3, Phase 7 | API + App | Planned |
| S1-R9 | Story 1 (SV-13627) | Phase 3, Phase 7 | API + App | Planned |
| S1-R10 | Story 1 (SV-13627) | Phase 3, Phase 7 | API + App | Planned |
| S1-R11 | Story 1 (SV-13627) | Phase 5, Phase 7 | App | Planned (v34/v35: no Cancel, Edit Work Order dropped; met as built, checked in Phase 11) |
| S1-N1 | Story 1 (SV-13627) | Phase 7 | App | Planned |
| S1-N2 | Story 1 (SV-13627) | Phase 1, Phase 3, Phase 7, Phase 9 | API + App | Planned (v28 change in Phase 9) |
| S1-N3 | Story 1 (SV-13627) | Phase 7 | App | Planned |
| S2-R1 | Story 2 (SV-13628) | Phase 3, Phase 7 | API + App | Planned |
| S2-R2 | Story 2 (SV-13628) | Phase 7 | App | Planned |
| S2-R3 | Story 2 (SV-13628) | Phase 7 | App | Planned |
| S2-R4 | Story 2 (SV-13628) | Phase 7 | App | Planned |
| S2-R5 | Story 2 (SV-13628) | Phase 3, Phase 7 | API + App | Planned |
| S2-R6 | Story 2 (SV-13628) | Phase 3, Phase 7 | API + App | Planned |
| S2-R7 | Story 2 (SV-13628) | Phase 7 | App | Planned |
| S2-N1 | Story 2 (SV-13628) | Phase 7 | App | Planned |
| S2-N2 | Story 2 (SV-13628) | Phase 7 | App | Planned |
| S2-N3 | Story 2 (SV-13628) | Phase 7 | App | Planned |
| S3-R1 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-R2 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-R3 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-R4 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-R5 | Story 3 (SV-13629) | Phase 5 | App | Planned |
| S3-R6 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-R7 | Story 3 (SV-13629) | Phase 1, Phase 6 | API + App | Planned |
| S3-R8 | Story 3 (SV-13629) | Phase 1, Phase 6 | API + App | Planned |
| S3-R9 | Story 3 (SV-13629) | Phase 1, Phase 6 | API + App | Planned |
| S3-R10 | Story 3 (SV-13629) | Phase 5 | App | Planned |
| S3-R11 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-R12 | Story 3 (SV-13629) | Phase 5 | App | Planned |
| S3-R13 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-R14 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-R15 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-R16 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-R17 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-R18 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-R19 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-N1 | Story 3 (SV-13629) | Phase 1, Phase 6 | API + App | Planned |
| S3-N2 | Story 3 (SV-13629) | Phase 1, Phase 6 | API + App | Planned |
| S3-N3 | Story 3 (SV-13629) | Phase 1, Phase 6 | API + App | Planned |
| S3-N4 | Story 3 (SV-13629) | Phase 1, Phase 6 | API + App | Planned |
| S3-N5 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S3-N6 | Story 3 (SV-13629) | Phase 1, Phase 2, Phase 3, Phase 6 | API + App | Planned |
| S3-E1 | Story 3 (SV-13629) | Phase 1, Phase 6 | API + App | Planned |
| S3-E2 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S4-R1 | Story 4 (SV-13630) | Phase 6 | App | Planned |
| S4-R2 | Story 4 (SV-13630) | Phase 2, Phase 6, Phase 11 | API + App | Planned (v35 "in Add Address" met as built: `:preselects="!isEdit"`; its "only the hint shows" is S4-R3's hint, shown in Edit Address from Phase 11, D46) |
| S4-R3 | Story 4 (SV-13630) | Phase 2, Phase 6, Phase 11 | API + App | Planned (Phase 11: the hint hides only when this field pre-selected its tax, D46) |
| S4-N1 | Story 4 (SV-13630) | Phase 1, Phase 2, Phase 6 | API + App | Planned |
| S4-N2 | Story 4 (SV-13630) | Phase 1, Phase 6 | API + App | Planned |
| S5-R1 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-R2 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-R3 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
| S5-R4 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-R5 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
| S5-R6 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-R7 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
| S5-R8 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-R9 | Story 5 (SV-13631) | Phase 1, Phase 2, Phase 7 | API + App | Planned |
| S5-R10 | Story 5 (SV-13631) | Phase 2, Phase 6, Phase 7 | API + App | Planned |
| S5-R11 | Story 5 (SV-13631) | Phase 6, Phase 7 | App | Planned |
| S5-N1 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-N2 | Story 5 (SV-13631) | Phase 7, Phase 9, Phase 11 | App | Planned (history-mode address fix in Phase 9; v35 comparison with the current customer in Phase 11, D45) |
| S5-N3 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
| S5-N4 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-N5 | Story 5 (SV-13631) | Phase 1, Phase 7 | API + App | Planned |
| S5-N6 | Story 5 (SV-13631) | Phase 1, Phase 5, Phase 7, Phase 9 | API + App | Planned (v29 printout use in Phase 9) |
| S5-E1 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
| S5-E2 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
| S5-E3 | Story 5 (SV-13631) | Phase 10 | App | Planned as Bill To's rule (D40): Create Invoice busy during a save, pressed again after; Continue waits |
| S5-E4 | Story 5 (SV-13631) | Phase 7, Phase 10 | App | Met by Phase 7's locked field (D40); Phase 10 adds the test |
| S5-E5 | Story 5 (SV-13631) | Phase 7, Phase 10 | App | Met by the Edit Address window (D40); Phase 10 adds the test |
| S6-R1 | Story 6 (SV-13632) | Phase 6 | App | Planned |
| S6-R2 | Story 6 (SV-13632) | Phase 6 | App | Planned |
| S6-R3 | Story 6 (SV-13632) | Phase 6 | App | Planned |
| S6-R4 | Story 6 (SV-13632) | Phase 1, Phase 6 | API + App | Planned |
| S6-R5 | Story 6 (SV-13632) | Phase 1, Phase 6 | API + App | Planned |
| S6-R6 | Story 6 (SV-13632) | Phase 1, Phase 6 | API + App | Planned |
| S6-R7 | Story 6 (SV-13632) | Phase 1, Phase 6 | API + App | Planned |
| S6-R8 | Story 6 (SV-13632) | Phase 1, Phase 6 | API + App | Planned |
| S6-R9 | Story 6 (SV-13632) | Phase 1, Phase 6 | API + App | Planned |
| S6-R10 | Story 6 (SV-13632) | Phase 6 | App | Planned |
| S6-R11 | Story 6 (SV-13632) | Phase 1, Phase 6 | API + App | Planned |
| S6-R12 | Story 6 (SV-13632) | Phase 6 | App | Planned |
| S6-R13 | Story 6 (SV-13632) | Phase 6 | App | Planned |
| S6-R14 | Story 6 (SV-13632) | Phase 6 | App | Planned |
| S6-N1 | Story 6 (SV-13632) | Phase 1, Phase 6 | API + App | Planned |
| S6-N2 | Story 6 (SV-13632) | Phase 1, Phase 6 | API + App | Planned |
| S6-N3 | Story 6 (SV-13632) | Phase 1, Phase 6 | API + App | Planned |
| S6-N4 | Story 6 (SV-13632) | Phase 6 | App | Planned |
| S6-N5 | Story 6 (SV-13632) | Phase 1 | API | Planned |
| S7-R1 | Story 7 (SV-13633) | Phase 7 | App | Planned |
| S7-R1a | Story 7 (SV-13633) | Phase 3, Phase 7 | API + App | Planned |
| S7-R2 | Story 7 (SV-13633) | Phase 7 | App | Planned |
| S7-R3 | Story 7 (SV-13633) | Phase 7 | App | Planned |
| S7-R4 | Story 7 (SV-13633) | Phase 3 | API | Planned |
| S7-R5 | Story 7 (SV-13633) | Phase 3, Phase 7 | API + App | Planned |
| S7-R6 | Story 7 (SV-13633) | Phase 7 | App | Planned |
| S7-R7 | Story 7 (SV-13633) | Phase 3 | API | Planned |
| S7-R8 | Story 7 (SV-13633) | Phase 3, Phase 7 | API + App | Planned |
| S7-R9 | Story 7 (SV-13633) | Phase 1, Phase 3 | API | Planned |
| S7-R10 | Story 7 (SV-13633) | Phase 3 | API | Planned |
| S7-N1 | Story 7 (SV-13633) | Phase 7 | App | Planned |
| S7-N2 | Story 7 (SV-13633) | Phase 3, Phase 7 | API + App | Planned |
| S7-N3 | Story 7 (SV-13633) | Phase 3, Phase 7 | API + App | Planned |
| S7-N4 | Story 7 (SV-13633) | Phase 3, Phase 7 | API + App | Planned |
| S8-R1 | Story 8 (SV-13634) | Phase 2 | API | Planned |
| S8-R2 | Story 8 (SV-13634) | Phase 2 | API | Planned |
| S8-R3 | Story 8 (SV-13634) | Phase 2 | API | Planned |
| S8-R4 | Story 8 (SV-13634) | Phase 2 | API | Planned |
| S8-R5 | Story 8 (SV-13634) | Phase 2, Phase 11 | API | Planned (v34 reversal sentence met as built; Phase 11 adds the test) |
| S8-R6 | Story 8 (SV-13634) | Phase 7 | App | Planned |
| S8-R7 | Story 8 (SV-13634) | Phase 2 | API | Planned |
| S8-R8 | Story 8 (SV-13634) | Phase 2 | API | Planned |
| S8-R9 | Story 8 (SV-13634) | Phase 2 | API | Planned |
| S8-R10 | Story 8 (SV-13634) | Phase 2 | API | Planned |
| S8-N1 | Story 8 (SV-13634) | Phase 2 | API | Planned |
| S8-N2 | Story 8 (SV-13634) | Phase 2 | API | Planned |
| S8-N3 | Story 8 (SV-13634) | Phase 2 | API | Planned |
| S9-R1 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S9-R2 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S9-R3 | Story 9 (SV-13635) | Phase 2, Phase 9 | API | Planned (v29 rung in Phase 9) |
| S9-R4 | Story 9 (SV-13635) | Phase 2, Phase 7 | API + App | Planned |
| S9-R5 | Story 9 (SV-13635) | Phase 2, Phase 7 | API + App | Planned |
| S9-R6 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S9-R7 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S9-R8 | Story 9 (SV-13635) | Phase 9 | API | Planned (added in v29) |
| S9-N1 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S9-N2 | Story 9 (SV-13635) | Phase 2, Phase 9 | API | Planned (v29 rule in Phase 9; v33 fee wording already met: the customer's tax is kept (`WorkOrderTaxCalculatorShipToTest`, all settings off) and a taxable fee is taxed at every rate whatever the three settings (`TaxServiceTest`, adjustment with all three off); v34 "on labor, parts and shop supplies" met by `CustomerTaxSettings::chargesNothing()`, checked in Phase 11) |
| S9-N3 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S9-N4 | Story 9 (SV-13635) | Phase 2, Phase 7 | API + App | Planned |
| S9-N5 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S9-E1 | Story 9 (SV-13635) | Phase 2, Phase 11 | API | Planned (v35: deleting a document refreshes the tax flags in Phase 11, D42) |
| S10-R1 | Story 10 (SV-13636) | Phase 3, Phase 7 | API + App | Planned |
| S10-R2 | Story 10 (SV-13636) | Phase 7 | App | Planned |
| S10-R3 | Story 10 (SV-13636) | Phase 3, Phase 7 | API + App | Planned |
| S10-R4 | Story 10 (SV-13636) | Phase 3, Phase 7 | API + App | Planned |
| S10-R5 | Story 10 (SV-13636) | Phase 3 | API | Planned |
| S10-R6 | Story 10 (SV-13636) | Phase 3 | API | Planned |
| S10-R7 | Story 10 (SV-13636) | Phase 2, Phase 3, Phase 9 | API | Planned (bug fix B2 in Phase 9) |
| S10-R8 | Story 10 (SV-13636) | Phase 1, Phase 3 | API | Planned |
| S10-R9 | Story 10 (SV-13636) | Phase 11 | App | Planned (D44) |
| S10-N1 | Story 10 (SV-13636) | Phase 3, Phase 7 | API + App | Planned |
| S10-N2 | Story 10 (SV-13636) | Phase 3, Phase 7 | API + App | Planned |
| S10-N3 | Story 10 (SV-13636) | Phase 3, Phase 7 | API + App | Planned |
| S10-N4 | Story 10 (SV-13636) | Phase 1 | API | Planned |
| S10-N5 | Story 10 (SV-13636) | Phase 3, Phase 11 | API + App | Planned (the 500 cap built in Phase 3; the exact message and the app's check in Phase 11, D41, D43) |
| S11-R1 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R2 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R3 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R4 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R5 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R6 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R7 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R8 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R9 | Story 11 (SV-13637) | Phase 2, Phase 8, Phase 9, Phase 10 | API + App | Planned (v29 same-address rule in Phase 9; v32 wait-for-save as Bill To's rule (D40): Print Work Order unavailable during a save, pressed again after; gate already built, test in Phase 10) |
| S11-R10 | Story 11 (SV-13637) | Phase 2, Phase 4 | API | Planned |
| S11-N1 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-N2 | Story 11 (SV-13637) | Phase 4 | API | Planned (v34 credit sentence met by `InvoiceShipToView::printsOnCredit()`, checked in Phase 11) |
| S11-N3 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-N4 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S12-R1 | Story 12 (SV-13638) | Phase 2, Phase 8 | API + App | Planned |
| S12-R2 | Story 12 (SV-13638) | Phase 2, Phase 8 | API + App | Planned |
| S12-R3 | Story 12 (SV-13638) | Phase 2, Phase 8 | API + App | Planned |
| S12-R4 | Story 12 (SV-13638) | Phase 4, Phase 8 | API + App | Planned |
| S12-N1 | Story 12 (SV-13638) | Phase 2, Phase 8 | API + App | Planned |
| S12-N2 | Story 12 (SV-13638) | Phase 4, Phase 8 | API + App | Planned |
| S13-R1 | Story 13 (SV-13639) | Phase 4 | API | Planned |
| S13-R2 | Story 13 (SV-13639) | Phase 4 | API | Planned |
| S13-R3 | Story 13 (SV-13639) | Phase 4 | API | Planned |
| S13-R4 | Story 13 (SV-13639) | Phase 4 | API | Planned |
| S13-R5 | Story 13 (SV-13639) | Phase 4 | API | Planned |
| S13-N1 | Story 13 (SV-13639) | Phase 4 | API | Planned |
| S13-N2 | Story 13 (SV-13639) | Phase 4 | API | Planned |
| S13-N3 | Story 13 (SV-13639) | Phase 4 | API | Planned |
| S14-R1 | Story 14 (SV-13640) | Phase 4 | API | Planned |
| S14-R2 | Story 14 (SV-13640) | Phase 4 | API | Planned |
| S14-R3 | Story 14 (SV-13640) | Phase 4 | API | Planned |
| S14-N1 | Story 14 (SV-13640) | Phase 4 | API | Planned |
| S14-N2 | Story 14 (SV-13640) | Phase 4 | API | Planned |
| S15-R1 | Story 15 (SV-13641) | Phase 4 | API | Planned |
| S15-R2 | Story 15 (SV-13641) | Phase 4 | API | Planned (v34 customer-change sentence met by `WorkOrderCustomerChanger`, checked in Phase 11) |
| S15-R3 | Story 15 (SV-13641) | Phase 3, Phase 4 | API | Planned |
| S15-N1 | Story 15 (SV-13641) | Phase 4 | API | Planned |
| ADD-1 (addition) | — (not in the PRD) | Phase 6 | App | Planned |

## 11. Verification Tickets

All Tasks under epic SV-13430, Product Area "Work Orders". Each lists the requirement IDs its phase covers and a checklist.

| Ticket | Phase | What it verifies | Linked stories (Relates) | Assignee |
|---|---|---|---|---|
| [SV-13940](https://shopview.atlassian.net/browse/SV-13940) | Phase 0 | Customers list prep, released before Ship To (D32); its branch and PR are off develop | SV-13628 | Dipesh Changawala |
| [SV-13851](https://shopview.atlassian.net/browse/SV-13851) | Phase 1 | Address book, region list and address matching | SV-13627, SV-13629, SV-13630, SV-13631, SV-13632, SV-13633, SV-13636 | Dipesh Changawala |
| [SV-13852](https://shopview.atlassian.net/browse/SV-13852) | Phase 2 | The document's Ship To, its tax, the starting Ship To and the Work Order Log | SV-13627, SV-13630, SV-13631, SV-13634, SV-13635, SV-13636, SV-13637, SV-13638 | Dipesh Changawala |
| [SV-13853](https://shopview.atlassian.net/browse/SV-13853) | Phase 3 | Customer and asset saves, and editing addresses that documents use | SV-13627, SV-13628, SV-13633, SV-13636, SV-13641 | Dipesh Changawala |
| [SV-13854](https://shopview.atlassian.net/browse/SV-13854) | Phase 4 | Invoice copy, printed documents, QuickBooks, Sales Tax report and customer portal | SV-13637, SV-13638, SV-13639, SV-13640, SV-13641 | Dipesh Changawala |
| [SV-13855](https://shopview.atlassian.net/browse/SV-13855) | Phase 5 | Country picker, close prompt and address helpers | SV-13627, SV-13629, SV-13631 | Dipesh Changawala |
| [SV-13856](https://shopview.atlassian.net/browse/SV-13856) | Phase 6 | Add/Edit Address window, Ship To picker and other-customer suggestions | SV-13629, SV-13630, SV-13631, SV-13632 | Dipesh Changawala |
| [SV-13857](https://shopview.atlassian.net/browse/SV-13857) | Phase 7 | Customer card, customer windows, customer page and asset | SV-13627, SV-13628, SV-13630, SV-13631, SV-13633, SV-13634, SV-13635, SV-13636 | Dipesh Changawala |
| [SV-13858](https://shopview.atlassian.net/browse/SV-13858) | Phase 8 | Work Order Log, Sales Tax report and Print Work Order | SV-13637, SV-13638 | Dipesh Changawala |

Phase 9 has no ticket of its own: its checks went onto the ticket of the phase whose area it changes (S9-R8, S9-N2 and B2 → SV-13852; S1-N2 and the S5-N2 history-view fix → SV-13857; S11-R9 → SV-13858). Descriptions updated for PRD v29 on 2026-12-18 with the user's approval; the checklists kept their items. When the Phase 1–8 tickets are marked Done, the feature is ready for QA. SV-13940 ships first, in an earlier release. Updated for PRD v33 on 2026-12-21 with the user's approval (plan revision 10): SV-13852's tax check now says a customer whose own tax charges nothing keeps their own tax, and with all three settings off a taxable fee is still taxed at it (customer tax 5%, Ship To tax 0%, $100 taxable fee: $5.00 tax).

Phase 10 has no ticket of its own either: its checks went onto the tickets of the areas it changes (S5-E3, S5-E4, S5-E5, the Create Invoice and Continue waits and the field lock during a Create Invoice run → SV-13857; S11-R9's Print Work Order during a Ship To save → SV-13858). Descriptions updated for PRD v32 on 2026-12-19 with the user's approval; the existing checklist items were kept, and the new ones are marked "(PRD v32)".

Phase 11 has no ticket of its own either: its checks went onto the two open tickets, marked "(PRD v34)" to "(PRD v36)". SV-13852 (through the API) got S9-E1, S8-R5's reversal, S10-N5's server refusals and S4-R3's server hint. SV-13857 (screens) got S5-N2, S10-R9, S10-N5 in Edit Address and S4-R3's hint in Edit Address, its "Cancel discards" item reworded for v34 (the X or Escape discards), and a Relates link to SV-13630 (Story 4). Descriptions updated on 2026-12-23 with the user's approval (plan revision 11); the existing items were kept. The other verification tickets are Done.

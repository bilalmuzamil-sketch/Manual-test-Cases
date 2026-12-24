# Fast, Flexible Purchase Orders and Receiving — Technical Implementation Plan

<!-- tech-plan-readiness:start -->
> ⛔ **NOT READY FOR IMPLEMENTATION.** The /tech-plan readiness check on 2026-12-24 found 1 open item(s) (You 1). Don't implement from this file; finish it with `/tech-plan` first.
> - [You] B3 Product (reply 1100808287) asked for a ticket covering the Open API hold status (S19-R9) and the PO…
<!-- tech-plan-readiness:end -->

**Date** 2026-12-22  
**PRD** [Fast, Flexible Purchase Orders and Receiving · Draft v1.3](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving) (Confluence page version 146)  
**Jira epic** [SV-13714](https://shopview.atlassian.net/browse/SV-13714) · 19 existing stories  
**Design** [Main v2.99z31](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · verified 2026-12-23 against the live canvas build `1797958526-0056` · 194 boards across 20 flows; the 15 boards the phases cite were opened and matched. The board lists under each story in §1 are the PRD's own, carried over as written  
**Tech stack** Symfony 7.4, PHP 8.5, Doctrine and MySQL · Vue 3, Quasar and TypeScript · Laravel Accounting Hub · QuickBooks  
**Estimated complexity** High. Receipt identity, inventory, customer billing, settlement and external posting must agree during concurrent edits and upgrades.

[Requirements](#requirements) · [Architecture](#architecture) · [Decisions](#decisions) · [Schema](#schema) · [Interfaces](#interfaces) · [Phases](#phases) · [Testing](#testing) · [Rollback](#rollback) · [Performance and security](#performance) · [Traceability](#trace) · [Tickets](#tickets)

## 0. Execution State

- **Status** Planning draft. No implementation started.
- **Current phase** —
- **Last completed implementation phase** —
- **Branch** — Pick the ticket and release line before branching. Coordinate the separate Hub PR and both releases under D7.
- **Phase commits** — Record one SHA per phase and repository when executed.
- **Open questions / blockers** Product answered Q1–Q9 in the [December 22 reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100185612). Engineering decisions and production evidence are recorded in §§1, 3 and 9. B1 is closed: the design canvas was read on 2026-12-23 and the 15 boards the phases cite resolve to live boards on the same subject. The PRD records Product approval. The independent audit ran on 2026-12-23 against page version 146: 510 requirements, 499 fully covered, one conflict (S1-R21) and ten partial items, plus seven internal findings (one high: §4 would have narrowed `inventory_delivery.invoice_number`). All were fixed in revision 6, and a follow-up check of those fixes found four more mismatches with the code, also fixed (D18). Two PRD statements disagreed with today's code and went to Product as Q13 and Q14 ([PRD comment 1100414981](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100414981)). Product answered both in [the reply on that thread](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100578819): a Fixed Line Total line keeps its part price and its line total at receipt, and the Processing Fee's percentage base includes Freight. Verification tickets SV-14759 to SV-14770 are created (§11). A second plan-versus-PRD audit on 2026-12-23 (revision 8) found all 510 requirements present and nothing out of scope, fixed the plan's own gaps and raised four new Product questions, Q15–Q18, listed below. Product said yes to all four on 2026-12-23 ([reply 1100808284](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100808284)), and revision 9 folds them in. The audit of revision 9 found that the same dialog's count line also contradicts Q15; that went to Product as Q19. On 2026-12-23 Dusan Bulovan left two inline comments on S19-R9 (FR-487): [defer the hold status](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1102151681) until Story 13 adds holds, which matches Phase 12 coming after Phase 6, and [leave deletion reporting out of vendor invoice incremental sync](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1102118914). The second went to Product as Q20. Product answered Q19 and Q20 on 2026-12-23 ([reply 1100808287](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100808287)), and revision 10 folds them in: the “off” count line counts only the parts that move, and updates don't report deleted or cancelled vendor invoices in this release. In the same reply Product asked for a ticket covering the hold status (S19-R9) and the PO line's placed state (S19-R2), which SV-14670's December 23 scope update defers but this release still needs (B3).

| Item | Owner or next action | Affected scope |
|---|---|---|
| Q13 · Fixed Line Total on receipt | ✅ Answered by Product in [comment 1100578819](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100578819): option (a), today's behavior. Folded into FR-256, FR-279 and Phase 7. | S9-R20 and S9-E2 in Phase 7. |
| Q14 · Freight in the Processing Fee base | ✅ Answered in the same reply: the Processing Fee's base includes Freight. Folded into FR-305 and Phase 8. | S11-R23 in Phase 8. |
| Q15 · Require Ordering Parts confirmation text | ✅ Answered 2026-12-23: use the suggested “off” text; “on” keeps today's text. | Phase 3 setting confirmation. |
| Q16 · Message for a discount below $0.00 | ✅ Answered 2026-12-23: use the suggested message under the discount; nothing saves. | §5 receipt validation, Phase 8. |
| Q17 · More than ordered on the bulk receive page | ✅ Answered 2026-12-23: yes, the bulk receive page warns and asks as Receive Parts does. | §5 legacy receive row, Phase 5. |
| Q18 · Part sales on a later switch-off | ✅ Answered 2026-12-23: yes, part-sale parts move as service parts do. | Phase 3 ordering transition. |
| Q19 · Require Ordering Parts count line | ✅ Answered 2026-12-23 ([reply 1100808287](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100808287)): when switching off, count only the parts that move and drop “No record is changed by this switch.”; switching on keeps today's line. | Phase 3 setting confirmation. |
| Q20 · Deleted vendor invoices in incremental sync | ✅ Answered 2026-12-23 ([reply 1100808287](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100808287)): option (b). Deleted and cancelled vendor invoices drop out of list and detail, updates don't report them, and the API docs say so. | Phase 12 public API. |
| B3 · Ticket for hold status and placed state | Engineering. Product asked in [reply 1100808287](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100808287) for a ticket covering the hold status (S19-R9) and the PO line's placed state, including placing a Draft line on receive (S19-R2), which SV-14670's December 23 scope update defers; both are still needed for this release. | Phase 12 public API, after Phases 3 and 6. |
| B1 · Main v2.99z31 | ✅ Closed 2026-12-23. Canvas read; the 15 boards the phases cite all resolve and the Quick Receive focus order matches boards 20.2 and 20.16. | All visual work in S1–18. Use the master prototype for behavior and the boards for examples. |

**Release sequence approved (Q10)** · Ship compatibility changes first. Activate the feature for every client in the following release. See D7 and §8.

**Invoice architecture approved (Q11)** · Keep one `Delivery` per vendor invoice and attach physical receipts as children. See D8 and §4.

**Production samples received (Q12)** · See §9 for results and §4 for the two ways to link historical receipt events to part requests.

### PRD baseline

| | |
|---|---|
| **PRD version this plan is built on** | Draft v1.3 — Confluence page version **146** (published 2026-12-20), read in full 2026-12-22 |
| **Exact baseline text** | [page version 146](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=943128585&pageVersion=146) |
| **Last audited against** | page version 146 (2026-12-24) — four independent auditors on 2026-12-23 (coverage of Stories 1–7, 8–13 and 14–19 plus §8 copy, and internal consistency with code spot-checks), then fresh checks of revisions 8–9 (2026-12-23) and 9–10 (2026-12-24) against Product's answers |
| **Design baseline** | [Main v2.99z31](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · live canvas build `1797958526-0056`, verified 2026-12-23. The PRD names v2.99z31; the canvas has been rebuilt since the plan's first draft and the cited boards are unchanged in subject. |

If the PRD changes, compare the entire baseline and current page in Confluence history. Reconcile every change with §§1, 3, 6, 10 and the appendices, repeat the independent audit, record the revision and advance the baseline. A change-log entry or comment alone cannot establish the diff.

### Plan revision history

| Rev | Date | PRD (page version) | Audited | What changed in the plan |
|---|---|---|---|---|
| 1 | 2026-12-22 | Draft v1.3 (146) | pending | First draft. Includes Quick Receive without visible cost and the v1.3 keyboard sequence. |
| 2 | 2026-12-22 | Draft v1.3 (146) | pending | Engineering chose the two-release sequence for Q10. Product scope is unchanged. |
| 3 | 2026-12-22 | Draft v1.3 (146) | pending | Engineering selected Delivery with child receipts for Q11. Moved receipt mappings into the phase that first writes them. |
| 4 | 2026-12-22 | Draft v1.3 (146) | pending | Recorded the production samples and accounted for both historical receipt event formats in the assignee backfill. |
| 5 | 2026-12-22 | Draft v1.3 (146) | pending | Incorporated Product reply 1100185612 across the requirement register, contracts, phases, checks and traceability. No PRD page edits or scope additions. |
| 6 | 2026-12-23 | Draft v1.3 (146) | ✅ page 146 | Design verified against the live canvas (B1 closed). Audit fixes: Requested bar Save is all-or-none (S1-R21, D14); bin choice on Receive Parts (S6-R4); over-receipt warning and confirmation (S6-R9, S7-R10); receipt repricing keeps today's fixed-line rules and skips Internal, No Charge and no-charge lines (S9-R20, S9-R21); card processing fee includes freight (S11-R23); Mark Reviewed (S11-R17); job quantity kept on a lowered line (S13-R61); held linked credit hidden from Credits (S13-R56); part-number edit rights and PO-detail part swap (S14-R1). §4 no longer changes `invoice_number`; the 21-character validators are named (D17). Schema ownership for every new table (D15). The activity journal moves to Phase 3 (D16). Q12 evidence corrected. Follow-up check: S9-R21 reuses the existing sell-price suppression; the over-receipt check compares a split supplier line with its matched orders' combined remainder (S7-R10); Mark Reviewed targets its own freight review (S11-R17); ReceiptCost is embedded in DeliveryItem; DBAL-only tables get repositories; the part swap uses the existing change-item endpoint; excess confirmation scope (D18). Q13 and Q14 raised. No scope additions. |
| 7 | 2026-12-23 | Draft v1.3 (146) | ✅ page 146 | Product answered Q13 and Q14 ([comment 1100578819](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100578819)). A Fixed Line Total line keeps both its part price and its line total at receipt and stays unpriced when it has no price (FR-256, FR-279). Phase 7 therefore moves the fixed-line-total branch of `ReceiptRepricingPolicy` ahead of the first-cost branch and drops its pricing-record condition: a first cost on an unpriced fixed-total line and a before-tiers line with a typed cost both keep the price instead of repricing. The Processing Fee's percentage base includes Freight, while every other percentage fee and shop supplies still excludes it (FR-305, Phase 8). The SV-14765 and SV-14766 checklists were updated to match. No deferred rules and no open questions remain. No scope change. |
| 8 | 2026-12-23 | Draft v1.3 (146) | ✅ page 146 | Second plan-versus-PRD audit: all 510 requirements present, no unmarked additions. Fixed: P1's client-visible rights changes move from Release A to Release B so A changes nothing clients see (§8, D7); the bulk receive page no longer reaches the new receipt command's excess refusal without a prompt (Phase 5); breadcrumbs planned for every S15-R27 page and removed from list pages (Phase 12); receipt origin values and posted_at recorded for the PRD's success measures (§4, Phase 5); the Customer Portal endpoints added to Phase 8 (S11-R21); separate receive and add-line rights in `PurchasingAccess` (S16-R20, S2-R29); “apply” the matrix price (Q8); starting a return from Returns works as today (S7-R8); Q13/Q14 added to the phase table; the design note now says which boards were opened. New Product questions Q15–Q18 (setting confirmation text, below-$0.00 discount message, bulk-page excess warning, part sales on a later switch-off) are open on the PRD. |
| 9 | 2026-12-23 | Draft v1.3 (146) | ✅ page 146 | Folded in Product's answers to Q15–Q18 ([reply 1100808284](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100808284)): the Require Ordering Parts “off” confirmation text (Phase 3, Q15); the below-$0.00 discount message (§5, Q16); the bulk receive page moves to the new receipt command and warns and asks before an excess (§5, Phase 5, Q17); part-sale parts move on a later switch-off too (Phase 3, Q18). Added the two messages to the message table and Q15–Q18 to the clarification checks. Audit of revisions 8–9 fixed: Customer Portal freight goes through the rendered invoice and estimate HTML, not the portal's JSON resources (Phase 8); the bulk page still loads through `receive-view` (§5); `origin` and `entryPoint` in `ReceiptInput`, `posted_at` writers in Phases 6, 10 and 11, and D19; the Q16 refusal in Phase 8 and the correction endpoint; Phase 5 tests and gate for Q17; traceability tags for Q15–Q18. Raised Q19: the dialog's count line also contradicts Q15. |
| 10 | 2026-12-24 | Draft v1.3 (146) | ✅ page 146 | Folded in Product's answers to Q19 and Q20 ([reply 1100808287](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100808287)): the Require Ordering Parts “off” count line counts only the parts that move and drops its second sentence (Phase 3, message table); updates don't report deleted or cancelled vendor invoices, and the sync guide and changelog say so (FR-487, §4, §5, Phase 12, §9). Recorded SV-14670's December 23 scope update and Product's request for a ticket covering the hold status and placed state (B3). A fresh check of revisions 9–10 against page 146 and Product's answers found no conflicts or unmarked additions; fixed what it found: §4 no longer keeps deleted IDs for updates, Phase 12 drops public-feed tombstones and adds `VendorInvoiceDocs.php` and `llm-context.md` for the Q20 docs note, Phase 9 carries the Q16 refusal in Edit Vendor Invoice, B3's scope names placing a Draft line, and the portal JSON and today's count line are described accurately. |

> 🛑 **About to implement this plan? Run it as `/loop /implement 2026-12-22-fast-flexible-purchase-orders-and-receiving.md`.** This plan is meant to be executed by the `/implement` orchestrator inside a `/loop` — that combination is what adds the code-review loop, the Phase 5 runtime gates (migration / compile / smoke / browser-walk), and phase-by-phase hands-off execution. Free-hand implementation skips all of it.
>
> - **Check the readiness stamp under the title first.** If it says ⛔ NOT READY, stop and tell the user: the plan isn't finished, and building it means building on open questions. Implement only a ✅ READY plan, unless the user in this session explicitly tells you to go ahead anyway.
> - **Build only what the plan lists.** Its scope is the PRD plus the signed-off additions in Section 1. Anything else you think should change is a question for the user, not an edit.
> - **However you were handed this** — "implement it", "here's the path, do it", or a single phase — do **not** start editing code directly. Route through `/loop /implement 2026-12-22-fast-flexible-purchase-orders-and-receiving.md` (or `/loop /implement Phase N from 2026-12-22-fast-flexible-purchase-orders-and-receiving.md` for one phase). That *is* "doing the implementation" — just with the gates. Announce that you're routing through `/loop /implement` and proceed; no need to ask.
> - **If you are ALREADY running under `/loop /implement`**, ignore the routing part of this note and continue — you're in the right place. But the `/loop` session is **orchestrator-only**: every code edit, including a one-line review or runtime-gate fix, goes through `be-implementer` / `fe-implementer` (or the matching test-writer). You dispatch, run the runtime gates, and keep this Execution State current, but you never edit code yourself.
> - **If you are a sub-agent** (`be-implementer`, `fe-implementer`, …) without orchestration tools, do **not** invoke `/loop` or `/implement` — that's the orchestrator's job. Execute only the scope you were handed and report back.
> - **Precedence:** only a *live, explicit* user instruction to the contrary wins — if the user in this session says to implement directly or skip the loop, honor that. Being handed just the plan path is **not** such an instruction; absent one, default to `/loop /implement` without asking.

> 🎨 **Design access.** Design files are never copied into the repo or shipped with this plan; open them from the link. Use the **DesignSync** tool (load it with `ToolSearch` `select:DesignSync`), with `get_project` / `list_files` / `get_file` and the project id from a `claude.ai/design/p/<projectId>` link. `get_file` is capped at 256 KiB, so check `.truncated`. A `claude.ai/artifact/<id>` canvas opens with the **Artifact** tool (`action: "read"`), and a `figma.com` link with the Figma MCP. WebFetch and curl return 403. Project sub-agents (`be-*`, `fe-*`) don't have these tools, so the orchestrator opens the link and passes what a phase needs (the boards it cites) into the agent's prompt.

> ⚡🔒 **Performance and security are top priorities for every phase.** Before writing code, read §9. Every new read path must be paginated or bounded, tenant-scoped, and backed by an index, with no N+1 or per-row fan-out. Every new endpoint must enforce authorization. Where §9 says data is derived or backfilled, keep it up to date on the write paths it lists. When a phase is dispatched, the orchestrator includes the §9 items that phase touches in the implementer's prompt.

---

<a id="requirements"></a>

## 1. Requirements (extracted from PRD)

The goal is to buy the right parts from Tasks or a job, record what physically arrived once, and keep one payable per supplier document at a location. Preparation, commitment, receipt, customer invoicing and financial posting have separate lifecycles. See PRD §§1–6 for business context, vocabulary and launch constraints.

The 510 numbered rules, examples and failure cases below retain the source text and source order. FR identifies 494 functional items. The 16 NFRs come from the PRD and cover constraints such as access, idempotency, legacy preservation and pagination. An N in the source ID denotes a negative case. §10 maps each item to file groups. No additional intake directives were supplied.

| Story | Jira | Items | Implementation phases |
|---|---|---:|---|
| [S1 · Gather and follow parts needs](#story-1) | [SV-13715](https://shopview.atlassian.net/browse/SV-13715) | 57 | 1, 3, 4, 5, 7, 12 |
| [S2 · Order work-order parts and inventory](#story-2) | [SV-13716](https://shopview.atlassian.net/browse/SV-13716) | 33 | 1, 3, 4 |
| [S3 · Obtain and share the PO reference](#story-3) | [SV-6941](https://shopview.atlassian.net/browse/SV-6941) | 33 | 1, 3, 4, 5 |
| [S4 · Hold estimates and confirm actual placement](#story-4) | [SV-13717](https://shopview.atlassian.net/browse/SV-13717) | 22 | 1, 3, 4, 5, 12 |
| [S5 · Correct preparation and resolve actual commitments](#story-5) | [SV-13718](https://shopview.atlassian.net/browse/SV-13718) | 34 | 1, 3, 4, 5, 12 |
| [S6 · Receive actual quantities in one flow](#story-6) | [SV-13719](https://shopview.atlassian.net/browse/SV-13719) | 50 | 1, 3, 4, 5, 6, 7, 8 |
| [S7 · Track delivery problems and corrections](#story-7) | [SV-13720](https://shopview.atlassian.net/browse/SV-13720) | 16 | 1, 5, 6, 9 |
| [S8 · Receive when a packing slip comes before the vendor invoice](#story-8) | [SV-13721](https://shopview.atlassian.net/browse/SV-13721) | 15 | 1, 3, 4, 5, 7, 12 |
| [S9 · Price parts at receipt and complete missing costs](#story-9) | [SV-13722](https://shopview.atlassian.net/browse/SV-13722) | 28 | 1, 3, 5–9, 12 |
| [S10 · Enter vendor and carrier freight on Receive](#story-10) | [SV-13723](https://shopview.atlassian.net/browse/SV-13723) | 18 | 1, 5, 6, 8, 10, 11 |
| [S11 · Show work-order freight and vendor extras](#story-11) | [SV-13724](https://shopview.atlassian.net/browse/SV-13724) | 20 | 1, 6, 8, 9, 10, 11 |
| [S12 · Open Receive Parts from Waiting On Parts](#story-12) | [SV-13725](https://shopview.atlassian.net/browse/SV-13725) | 2 | 5 |
| [S13 · Keep one vendor invoice across POs](#story-13) | [SV-13726](https://shopview.atlassian.net/browse/SV-13726) | 65 | 1, 3, 5, 6, 7, 8, 9, 10, 11, 12 |
| [S14 · Keep confirmed alternate part numbers searchable](#story-14) | [SV-13727](https://shopview.atlassian.net/browse/SV-13727) | 19 | 1–5 |
| [S15 · Find POs and trace purchasing history](#story-15) | [SV-13728](https://shopview.atlassian.net/browse/SV-13728) | 35 | 1, 3, 4, 5, 10, 11, 12 |
| [S16 · Preserve page permissions and financial visibility](#story-16) | [SV-13729](https://shopview.atlassian.net/browse/SV-13729) | 18 | 1, 2, 3, 4, 5, 12 |
| [S17 · Keep QuickBooks bills complete and recoverable](#story-17) | [SV-13730](https://shopview.atlassian.net/browse/SV-13730) | 12 | 1, 6, 9, 11 |
| [S18 · Keep Accounting Hub bills and credits aligned](#story-18) | [SV-13731](https://shopview.atlassian.net/browse/SV-13731) | 17 | 1, 6, 10, 11 |
| [S19 · Expose truthful vendor invoice line destinations](#story-19) | [SV-13732](https://shopview.atlassian.net/browse/SV-13732) | 16 | 3, 5, 6, 9, 12 |

### Clarifications & PRD comment outcomes

[Product’s reply on December 22](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100185612) resolves the [nine engineering questions](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1099563029). The page remains at version 146. Apply the answers below where they refine the original wording. In particular, Q3 replaces the different-destination rule in S2-R29 and Q6 qualifies S17-R4. The original text is preserved in the register for comparison. The links on affected requirements identify the controlling clarification.

[Product’s review](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1096515587) covered page 144. [Review decisions](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=966524935) record the earlier dispositions. The review and the subsequent changes to Quick Receive are inputs to this draft. The independent engineering audit ran on 2026-12-23 against page 146 (revision 6).

| Question | Asked via | Answer |
|---|---|---|
| A1 · S8-R2 and S8-R4 | PRD review 1096515587 | Line completion already allows unreceived parts. Only the work order, review and invoicing wait. |
| A2 · S19-R2 | PRD review 1096515587 | Open API purchase-order create, list, view and receive exist on develop. |
| A3 · SV-13874 | PRD review 1096515587 | Story 14 covers the decimal-point duplicate issue. |
| <a id="answer-Q1"></a>**Q1** · Later freight split | [Product reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100185612) | Keep the original shares. Split only a new charge over that receipt’s eligible lines. Without new freight there is no new share. Charge only editable jobs when the customer option is selected. |
| <a id="answer-Q2"></a>**Q2** · Quick Receive rights and numbering | [Product reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100185612) | Quick Receive requires Vendor and order management › Create & Edit. Adding a job part also requires Work orders › Order parts or, for a part sale, Part sales › Create & Edit. Limit destinations and apply New PO numbering. Existing PO receipt rights stay under S16-R20. |
| <a id="answer-Q3"></a>**Q3** · Mixed New PO destinations | [Product reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100185612) | Route stock to one inventory PO and each job to its own PO. Show every number. This supersedes the different-job routing in S2-R29. A mixed draft keeps the reserved number for stock. Retain the placed phone-order exception. |
| <a id="answer-Q4"></a>**Q4** · Continuing after final receipt or payment | [Product reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100185612) | Add to Vendor Invoice may bring a different PO to an unpaid, open original even if earlier POs are fulfilled. Continue Receiving starts only from outstanding linked POs. For an existing line on a paid or closed original, use a quantity correction and a linked additional invoice. A new supplier document uses its own number. A different part on the paid original has no new route or invented suffix. |
| <a id="answer-Q5"></a>**Q5** · Duplicate scope across books | [Product reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100185612) | Within one organization compare the same Hub workspace or QuickBooks company. With no connection compare locations in that organization. Separate documents require rights at every affected location. A share confirmation needs only local rights. |
| <a id="answer-Q6"></a>**Q6** · QuickBooks preflight and delete retry | [Product reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100185612) | Check QuickBooks payment and closing date before appending to an exported bill. If a delete later fails remotely, retain a retryable delete in QB Unexported and leave stock reversed. This exception qualifies S17-R4. |
| <a id="answer-Q7"></a>**Q7** · Tasks navigation and partial saves | [Product reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100185612) | Drafts pages hold 50 POs. Keep selections across pages of the same tab and clear them on tab change. Save valid rows and retain failed edits on Tasks. End the one-working-week New pill at one shared instant. |
| <a id="answer-Q8"></a>**Q8** · Zero cost and negative totals | [Product reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100185612) | At zero prior cost retain a positive selling price. Use matrix pricing for a blank or zero price, subject to S9-R20, the missing-cost Quick Receive exception and applicable tier pricing. Show provisional totals only with See Financial Data. Allow zero after discounts, reject a negative invoice and direct staff to Create Credit on the saved invoice. |
| <a id="answer-Q9"></a>**Q9** · Older service parts when ordering is off | [Product reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100185612) | At release and on later switches off, eligible existing approved but unplaced service vendor parts go to Receive. Keep quantities, start the clock that day and record no manual placement. Part-sale parts go at release under S15-R32 and on later switch-offs too ([Q18](#answer-Q18)). |
| Q10 | Engineering · 2026-12-22 | Approved option A. Compatibility first, followed by one simultaneous customer launch. See D7 and §8. |
| Q11 | Engineering · 2026-12-22 | Approved option A. Delivery owns the invoice balance and receipt history. See D8 in §3 and the mapping in §4. |
| <a id="answer-Q13"></a>**Q13** · Fixed Line Total on receipt | [PRD comment](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100414981), [answered](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100578819) | Option (a), today's behavior, following Tiered Pricing: on a Fixed Line Total line the part's price and the line total both stay the same at receipt and only the cost changes, and a part with no price yet stays unpriced. S9-R20 and S9-E2 are to be read that way. |
| <a id="answer-Q14"></a>**Q14** · Freight in the Processing Fee base | [PRD comment](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100414981), [answered](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100578819) | Yes: the Processing Fee's percentage base includes Freight. Every other percentage fee and shop supplies still leaves Freight out, as in S11-R23's $10.00 example. |
| <a id="answer-Q15"></a>**Q15** · Require Ordering Parts confirmation text | [Product reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100808284) | Switching Require Ordering Parts off shows “Approved work-order parts and authorized part-sale parts that haven't been ordered move to the Receive tab, keeping their quantities. Their Overdue clock starts today.” It keeps “and authorized part-sale parts” because Q18 is yes. Switching on keeps today's text. |
| <a id="answer-Q16"></a>**Q16** · Message for a discount below $0.00 | [Product reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100808284) | Show “A discount can't take the vendor invoice below $0.00. Record the rest with Create Credit once the vendor invoice is saved.” under the discount. Nothing saves. |
| <a id="answer-Q17"></a>**Q17** · More than ordered on the bulk receive page | [Product reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100808284) | The bulk receive page shows “More than ordered” and asks “Receive more than is on the order?”, the same as Receive Parts. |
| <a id="answer-Q18"></a>**Q18** · Part sales on a later switch-off | [Product reply](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100808284) | On a later switch-off, authorized part-sale parts that haven't been ordered move to Receive like service parts (Q9): they keep their quantities and their Overdue clock starts that day. |
| <a id="answer-Q19"></a>**Q19** · Require Ordering Parts count line | [PRD comment 1100972080](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100972080) | Yes ([reply 1100808287](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100808287)): when switching off, [N] counts only the parts that will move (approved work-order parts and authorized part-sale parts not yet ordered), and the line reads “[N] parts at this location are affected by this requirement today.” without “No record is changed by this switch.” Switching on keeps today's line. |
| <a id="answer-Q20"></a>**Q20** · Deleted vendor invoices in incremental sync | [PRD comment 1100284049](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100284049) | Option (b) ([reply 1100808287](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1100808287)): leave deletion reporting out for this release, as [Dusan Bulovan's inline comment](https://shopview.atlassian.net/wiki/spaces/~71202037a926656e4f4143a1860de104b9ca68/pages/943128585/Fast+Flexible+Purchase+Orders+and+Receiving?focusedCommentId=1102118914) proposes. Deleted and cancelled vendor invoices still drop out of list and detail. The API docs say updates don't report deletions, so integrations recheck the full list. |
| Q12 | Production aggregates supplied by engineering · 2026-12-22 | One repeated invoice group and four multi-PO jobs. Only 16 of 282 receipt events contained both fields tested. See D11 and §9 for interpretation, queries and results. |

<details>
<summary>Original questions and proposals · answered on December 22</summary>

**PRD-27 engineering review · Draft v1.3**

Could you confirm the following cases? The proposals below keep the existing defaults wherever possible.

1. **Freight on a later receipt (S10-R6, S13-R4, S11-R20).** An invoice already has two lines with $10 freight split $5 each. Staff add a third line and $6 freight. We suggest keeping both $5 shares, splitting only the new $6 across the new receipt’s eligible lines, and charging that share to an editable job only if ticked. A continuation with no new freight gets no share. Does that match the intended rule?
2. **Quick Receive on jobs (S6-R42, R45–R47, S4-R9, S16-R4).** Can someone with Vendor and order management › Create & Edit alone add parts to a job? We suggest requiring the job’s ordering permission too, offering only permitted destinations, and applying alternate numbering when enabled, as for New PO.
3. **One New PO form, several destinations (S2-R11, R29, S3-R14, R17).** If staff choose stock and two jobs, we suggest one inventory PO plus each job’s own PO, showing all resulting numbers. On Add Part, route a different destination to its own PO too. Keep the placed phone-order exception. For a mixed draft, keep the reserved number for stock and move job lines to their own POs when destinations are confirmed. OK?
4. **Continue Receiving (S6-E8, S13-R4, R72, N3, N5).** If the original PO is fully received and the next part is on a different PO, we suggest allowing Add to Vendor Invoice on that new receipt while the original invoice is unpaid and open. Keep Continue Receiving on the saved invoice limited to outstanding linked POs. If the original is paid or closed before the remaining goods arrive, what should staff do? We suggest the linked additional invoice route for the extra amount, recording the stock once.
5. **Cross-location duplicate warning (S13-R18, R41–R42).** Does “same company books” mean the same Accounting Hub workspace or QuickBooks company within one organization? For shops without a connection, we suggest comparing locations in the same organization. With three matching locations, require access to all affected locations for Confirm Separate Documents, but only the current one for Confirm Location Share.
6. **QuickBooks checks (S13-R4, R64, S17-R4).** Adding a receipt can raise an exported bill’s total. We suggest running the same payment and closing-date check before committing that addition. If QuickBooks accepts the check but then refuses a delete after the local save, where should staff retry it once the invoice is gone? We suggest retaining a retryable delete in QB Unexported without restoring stock.
7. **Tasks and Drafts (S1-R9, R41, R52, S2-R25, S3-R15).** We suggest 50 POs per Drafts page, the New pill for five weekdays in the location’s time zone, and keeping eligible selections across pages. If Save Changes fails on one row, stay on Tasks with the failed edits intact and mark successful rows saved. OK?
8. **Missing cost and discounts (S9-R1, R24, S13-R6, R70).** For a previously confirmed $0 cost changing to a positive cost at receipt, the margin formula divides by zero. We suggest using the first-cost rule. When cost is missing, show a provisional total based on known amounts with the existing Cost missing hint. Should a discount that takes a known invoice total below $0 be refused and directed to Create Credit?
9. **Existing service jobs (S1-R15, S15-R32).** Today switching Require Ordering Parts off leaves older authorized parts waiting for a manual Order. The new view hides Auth To Order, and the release rule names only part sales. Should unplaced authorized service parts also go to Receive on release and on later switches off? We suggest yes, keeping their quantities and starting their overdue clock on that date without recording a manual order.

</details>

<details>
<summary>Product’s exact answers · reply 1100185612</summary>

**1. Later freight:** Yes, as you suggest. Earlier shares stay as they are, only the new freight is split across the new receipt's eligible lines, and an editable job is charged only if the box is ticked. No new freight means no share. The S10-R6 line about later lines carrying no share refers to the earlier freight.

**2. Quick Receive on jobs:** Yes. Adding a part to a job this way needs that job's ordering permission as well as Vendor and order management › Create & Edit (for a part sale, Part sales › Create & Edit). Only show destinations the user is permitted to use. Alternate numbering applies as on New PO. Receiving a part already on a job's PO doesn't change (S16-R20).

**3. Several destinations:** Yes to all of it: one inventory PO plus each job's own PO, with all the numbers shown. On Add Part, a part for a different job goes on that job's own PO, using the existing one if there is one. This replaces that part of S2-R29. Keep the placed phone-order exception, and handle mixed drafts as you describe.

**4. Continue Receiving:** Yes to Add to Vendor Invoice from a different PO while the original is unpaid and in an open period, and yes to limiting Continue Receiving to outstanding linked POs. If the original is already paid or closed:

- **More of a part already on it:** use the existing correction route in S13-R16. Staff raise Qty Received with Edit Vendor Invoice, stock moves once, and the difference goes on the linked additional invoice (-A1). S13-R16 also says an additional invoice doesn't create another receipt, so please confirm the Qty Received correction covers this and takes the quantity off what's left to receive on the PO.
- **A part that comes with its own vendor invoice:** receive it under that invoice's number.
- **A different part printed on the paid invoice:** rare, so a known limit for this release. Please don't build a new route for it, and we don't want staff adding -1 or -2 to get around it.

**5. Cross-location duplicates:** Yes to your definition of same company books, and to comparing locations in the same organization when there's no connection. Confirm Separate Documents needs access to all affected locations. Confirm Location Share needs only the current one.

**6. QuickBooks checks:** Yes to both. Run the payment and closing-date check before adding to an exported bill. If QuickBooks refuses a delete after the check passed, keep a retryable delete in QB Unexported without restoring stock. This is an exception to S17-R4.

**7. Tasks and Drafts:** Yes to 50 POs per Drafts page, keeping ticks across pages of the same tab, and staying on Tasks with the failed edits when a row doesn't save. Ticks still clear when switching tabs (S2-R13). One change: end the New pill at one fixed time for everyone, as today's pills do, not by location time zone.

**8. Missing cost and discounts:** Yes to the first-cost rule when the old cost is $0, but a line that already has a selling price keeps it. Only a blank or $0 price takes the pricing matrix price. The exceptions are Quick Receive lines saved without a cost (S9-R24) and Tiered Pricing once it's released. Yes to the provisional total, shown only to staff with See Financial Data. A vendor discount can take the invoice down to $0 but not below. Below $0, refuse it and point staff to Create Credit, which they open from the saved invoice.

**9. Require Ordering Parts off:** Yes, on release and on later switches off. Keep the quantities, start the overdue clock that day, and don't record a manual order.

</details>

### Additions (not in the PRD)

None.

### Requirement register

<a id="story-1"></a>

<details>
<summary>S1 · Gather and follow parts needs</summary>

As a parts person, I want to see purchasing needs and delivery follow-up together so I can gather an order without opening every job.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Tasks; boards 1.1–1.6 (1.1 the bar, 1.4 Overdue flag and Undo Placement from the bar), 1.9 and 1.10 Requested sell price; 1.16 to 1.24 Add Part, 1.11 Tasks as it opens, 1.12 and 1.13 Inventory tab, 1.27–1.30 + Add Part on a No Parts Yet PO, 1.31 a moved line highlighted, 1.32 and 1.37 PO Created, 1.33 and 1.34 Receive tab edits and one vendor at a time, 1.35 and 1.36 unsaved edits, 1.38 and 1.39 the Assignee filter, 9.2 PO detail.

**Jira** [SV-13715](https://shopview.atlassian.net/browse/SV-13715)

**Form factor** Desktop-first Tasks workspace.

Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
- The active location is selected. Existing entry-point and financial-visibility rules apply as in Story 16. Master-page entry follows S16-R11; part-reference and history access follow S16-R12/R13.

- **FR-001 (SV-13715)** · S1-R1 — The Tasks workspace brings together work-order, part-sale and inventory purchasing needs for the active location. The Parts navigation keeps the parts catalog label “Part Library”, as today. Tasks sits under Supply Chain in the Parts left navigation. Tasks groups parts by work order when it opens. Staff switch to grouping by vendor with Group By (S1-R45).
- **FR-002 (SV-13715)** · S1-R45 — Group By sets the grouping. It is a filter chip in the Tasks toolbar (S1-R36), like the filters on today’s Work Orders list. It reads “Group By: Work Order” or “Group By: Vendor” and opens a menu with Work Order and Vendor, in that order. It shows on the Requested, Auth To Order and Receive tabs; the Inventory tab always groups by vendor (S1-R18). Tasks opens on Work Order; staff choose Vendor to see one vendor’s parts together. Picking a choice closes the menu. The choice stays while staff switch tabs. With Vendor chosen, the chip shows an X on hover, which returns it to Work Order.
- **FR-003 (SV-13715)** · S1-R46 — On every Tasks tab the Description column sits right after Part Number.
- **FR-004 (SV-13715)** · S1-R47 — Every Tasks tab has a PO column right after Vendor. It shows the part’s PO number once it has one, and a dash before that.
- **FR-005 (SV-13715)** · S1-R41 · [Q7](#answer-Q7) — A blue New pill shows next to Tasks in the Parts left navigation for one working week from release day. It shows nowhere else on Tasks.
- **FR-006 (SV-13715)** · S1-R42 — The Tasks page has a ⋮ menu with Audit Log at the right end of the toolbar, after Add Part (S1-R36). It opens the Purchase Orders Audit Log (S15-R23), listing actions taken on Tasks, including changes to POs.
- **FR-007 (SV-13715)** · S1-R2 — Show four tabs in the Tasks workspace, in this order: Requested, Auth To Order, Inventory and Receive. Tasks opens on Requested. With Require Ordering Parts off, the Auth To Order tab is hidden (S1-R15), leaving Requested, Inventory and Receive. An order recorded from the workspace or work order moves the affected parts to the Receive tab in both places.
- **FR-008 (SV-13715)** · S1-R29 · [Q9](#answer-Q9) — Each part shows on one tab, from its status today:
    - Inventory: an Under-supplied tracked inventory part (S2-R20).
    - Requested: a vendor part on a work-order line still awaiting approval that is Requested: it lacks a description, a quantity or a sell price (S1-R17).
    - Auth To Order: a part on an approved work-order line or an authorized part sale, with or without a cost (S1-R20). With Require Ordering Parts off, these parts are on the Receive tab instead (S1-R15).
    - Receive: ordered (Awaiting), until it is received. A part whose PO line is placed stays here until it is received or its placement is undone or cancelled, even if its line is no longer approved. On the work order it shows Awaiting with Receive while its PO line is placed.
    - A Quoted part on a line still awaiting approval is not on Tasks until the line is approved.
    - An In Stock part is not on Tasks. Staff pick it from the work order. The Requested and Auth To Order tabs list parts on estimates and on work orders and part sales that aren’t invoiced or paid, and a part that comes off its PO after its work order or part sale is invoiced, paid or closed (S5-R24). The Receive tab lists every ordered part until it is received, undone or cancelled, whatever the work order’s status. Estimate rows show the estimate’s number as work-order rows do, with no extra marker.
- **FR-009 (SV-13715)** · S1-R3 — Every part line identifies its work order, part sale or Inventory destination. Show Vendor Missing where there is no vendor. A separately reserved empty PO remains visible by its assigned reference. On a row, the work-order or part-sale number links to that record for staff who can open it (S16-R11); for others it is plain text.
- **FR-010 (SV-13715)** · S1-R4 — Staff find purchasing needs with Search, which matches part number, description, vendor, PO number, work-order or part-sale number and customer, without losing deliberate selection. Inventory needs are on the Inventory tab (S2-R20).
- **FR-011 (SV-13715)** · S1-R5 — A PO flagged Parts Missing (S4-R13) is listed in Drafts on Tasks (S3-R15, S4-R16). After authorized staff use Receive Later, Tasks shows the part on the Receive tab with the Awaiting Vendor Invoice label until receiving is complete.
- **FR-012 (SV-13715)** · S1-R6 — The Receive tab shows the remaining quantities and original POs. A partly received part shows how many are still to come in the Status column, for example “1 remaining”, with the tooltip “1 of 2 received” (S1-R39). ShopView doesn’t record an ETA for parts.
- **FR-013 (SV-13715)** · S1-R49 — On the Receive tab, a placed PO with no lines shows as its own group, open, labelled with its PO number and “No Parts Yet”. A + Add Part link under it opens the add-part row (S1-R48) for that PO and its vendor, with Destination empty, so staff choose one (S3-R23).
- **FR-014 (SV-13715)** · S1-R7 · [Q9](#answer-Q9) — A part still waiting to be received more than 10 calendar days after its clock starts, counted in the location’s time zone, is flagged with an Overdue pill on its Tasks row and PO detail line. It flags again every further 10 days. The pill reads “Overdue 10 days” when first flagged, then “Overdue 20 days”, and so on. For a PO open on release day, the clock starts on release day (S15-R10). With Require Ordering Parts on, start the clock when staff record the actual vendor order; approval, automatic PO creation and vendor selection alone do not start it. With the setting off, approval, or a part sale’s authorization, starts the clock (S4-R1). For example, a hose approved Nov 1 is flagged Nov 12 if it hasn’t arrived. A partial receipt keeps the original order date. Flag only the quantity still due and clear its flag on arrival or vendor-confirmed cancellation.
- **NFR-001 (SV-13715)** · S1-R9 · NFR from PRD · [Q7](#answer-Q7) — Show 50 rows per page with search and navigation to further results. In Tasks, each work-order group or vendor group counts as one row in its respective view. The Vendor Missing group counts as one row in the vendor view. Expanding a group shows all its parts that match the selected tab and active filters on that same page.
- **FR-015 (SV-13715)** · S1-R10 — Staff sort a tab by clicking a column header; a second click reverses the order. There is no Sort dropdown; grouping uses Group By (S1-R45). Tasks opens sorted oldest first. Oldest goes by when a part entered its current task status. Apply active filters first. Keep the sort while staff switch between Requested, Auth To Order and Receive. The Inventory tab keeps its own sort and opens sorted by Total Qty, lowest first (S2-R27).
- **FR-016 (SV-13715)** · S1-R24 — Sorting by a column sorts groups by their first value in it, and parts inside a group the same way. Ties break by work order number, then part number. For parts already in a status at release, use the time the part was last updated. The Inventory group always stays first, whatever the sort.
- **FR-017 (SV-13715)** · S1-R12 — For each Parts working list, distinguish initial loading, a genuinely empty result and a refresh failure. A failed refresh retains the last known permitted data under the S1-R8 message, with Try Again, rather than replacing it with an empty or completed result. Preserve the current location, filters, deliberate selection and list position while staff correct or retry; new data must still respect current record/action/financial access.
- **FR-018 (SV-13715)** · S1-R15 · [Q9](#answer-Q9), [Q15](#answer-Q15), [Q18](#answer-Q18), [Q19](#answer-Q19) — Follow the client’s existing Require Ordering Parts setting. When a vendor-sourced part awaits a manual Order action, show it on the Auth To Order tab. With Require Ordering Parts off, work-order and part-sale parts skip Order. A part goes to the Receive tab once its line is approved or its part sale is authorized, in both Tasks and the work order, even when no vendor has been selected. A part that would otherwise go to the Auth To Order tab (S5-R6, S5-R14, S5-R16, S5-R24, S5-R25) goes to the Receive tab instead. Keep the Vendor Missing indicator for those parts. Staff can select the missing vendor in Receive under S6-R2. With Require Ordering Parts off, Tasks hides the Auth To Order tab.
- **FR-019 (SV-13715)** · S1-R50 — Follow the client’s existing Require Picking Inventory Parts setting, as today. With it off, inventory parts on an approved line need no Pick step.
- **FR-020 (SV-13715)** · S1-R16 — Group by work order is the default view (S1-R45). In Group by vendor, parts without an assigned vendor show in a Vendor Missing group. Each row still shows its work order, part sale or Inventory destination. In either grouping view, display only the parts that match the selected tab and active filters. Applying a filter keeps the grouping staff selected.
- **FR-021 (SV-13715)** · S1-R17 — On the Requested tab, automatically show vendor parts on work-order lines awaiting customer approval when their existing part status is Requested. Only parts on lines still awaiting approval show on the Requested tab. Staff do not need to send the part to the queue separately. When the work-order part becomes Quoted, remove it from the Requested tab. It is not on Tasks while its line still awaits approval. Use the existing work-order status in both views. A part is Quoted once it has a description, a quantity and a sell price. A $0.00 sell price counts. Part number, vendor and cost aren’t needed. Until then the part is Requested. Part statuses follow the [Work Order Status Flow](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1082753046/Work+Order+Status+Flow) page, the rules [SV-14242](https://shopview.atlassian.net/browse/SV-14242) ships on today’s screens this year.
- **FR-022 (SV-13715)** · S1-R18 — Every group on every tab starts collapsed when staff open Tasks from the menu and when they switch tabs, except a No Parts Yet group (S1-R49). A work-order group shows its work order number, vehicle and the count of part lines matching the tab and filters. Each part sale is its own group (number and customer). On the Inventory tab, parts are grouped by vendor. Coming back to Tasks from another page or with the browser’s Back button keeps it as staff left it: the tab, search, filter, Group By, ticks, open groups and scroll position. Opening Tasks from the menu always starts groups collapsed. A work-order group’s number is a link that opens the work order, as in today’s app. The group’s arrow expands or collapses its parts. It uses the same up and down arrows, size and click area as work order lines today. When staff scroll through an open group, its group row stays pinned under the table header until the next group row reaches it, as an expanded row does in reports today. Each group counts as one row under S1-R9.
- **FR-023 (SV-13715)** · S1-R40 — Every tab has one arrow button next to the select-all checkbox. Its tooltip reads Expand All, or Collapse All when every group on the page is open. It opens or closes every group on the current page.
- **FR-024 (SV-13715)** · S1-R19 — Tasks shows the PO line’s cost to five decimals when one exists; otherwise the work-order part’s cost to two decimals. Apply S16-R5. Tasks and the work order show the same part record. A part number, description, quantity, vendor, cost or sell price edited on a Requested tab row is written to the work-order part when staff choose the row’s Save (S1-R21), and an edit saved on the work order shows on Tasks at once. Costs keep two decimals.
- **FR-025 (SV-13715)** · S1-R20 — A part on an approved work-order line shows on the Auth To Order tab, or on the Receive tab under S1-R15, even if it has no cost yet. Its row then shows “No cost yet” in the cost cell.
- **FR-026 (SV-13715)** · S1-R21 — On the Requested tab, staff can edit a part’s cost, quantity, part number, description and vendor in place on its row, with no dialog. Clicking a field selects its text so staff can type over it. Each editable row on the Requested, Auth To Order and Receive tabs has a Save button. Edits are held on the row until staff choose Save, which writes them to the work-order part and records them in the Audit Log (S15-R18). Save is disabled while the row lacks a description or a quantity, or on the Requested tab a sell price, with the tooltip “Still needed: \[fields\].”, and while nothing on the row has changed, with the tooltip “No changes to save.” If the save fails, show “Couldn’t save.” with a Try Again button and keep the typed values on the row. On the Requested tab, the bar’s Save (S2-R16) saves every ticked row at once, as each row’s Save does, all or none: if any row can’t be saved, none is saved and “Couldn’t save.” shows with a Try Again button. It is disabled unless every ticked row has its required fields and at least one has changes, with the tooltip “Still needed on \[N\] parts: \[fields\].”, or “No changes to save.” when no ticked row has changed. On the Requested tab, the quantity edit changes the work-order line quantity, as editing the line on the work order does today. Existing part-edit permissions apply, and cost needs See Financial Data (S16-R5).
- **FR-027 (SV-13715)** · S1-R51 · [Q7](#answer-Q7) — A row with unsaved edits shows an amber “Unsaved” beside its Save button until it is saved.
- **FR-028 (SV-13715)** · S1-R52 · [Q7](#answer-Q7) — Leaving Tasks, switching tabs or choosing Receive while any row is unsaved asks once: “You have unsaved changes on \[N\] lines.”, with Keep Editing and Save Changes. Save Changes saves every unsaved row, as each row’s Save does, then continues. If an unsaved row lacks a required field, the prompt stays open and says “\[N\] lines need finishing before they can be saved. Finish them or keep editing.” Keep Editing stays on the page.
- **FR-029 (SV-13715)** · S1-R53 · [Q7](#answer-Q7) — Unsaved edits are never kept. Coming back to Tasks shows the saved values, as on the work order.
- **FR-030 (SV-13715)** · S1-R30 — The Requested tab shows these columns, in order: Work Order, Part Number, Description, Qty, Vendor, PO, Cost, Sell Price and Margin. Staff edit Sell Price in the row. Margin is read-only and stays blank until the part has both a cost and a sell price. It is worked out as on the work order today.
- **FR-031 (SV-13715)** · S1-R31 — Typing a cost on a Requested tab row fills in the sell price from the pricing matrix, as on the work order today (S9-R2). Staff can change it. A sell price saved from the row is the part’s sell price on the work-order line, as if typed there. A part on the Requested tab becomes Quoted only when staff choose Save on a row with a description, a quantity and a sell price; it then leaves the Requested tab (S1-R17).
- **FR-032 (SV-13715)** · S1-R35 — Editing Cost and Sell Price on the Requested tab needs Work order lines › Create & Edit and See Financial Data (S16-R5).
- **FR-033 (SV-13715)** · S1-R25 — The same in-place edits and row Save (S1-R21) are available on the Auth To Order tab; the quantity edit there follows S2-R18. Order is disabled for a ticked part with Vendor Missing, with the tooltip “Choose a vendor for every ticked part first.” While a ticked part shows Vendor Missing, the same sentence also shows above the table.
- **FR-034 (SV-13715)** · S1-R43 — On the Receive tab, staff edit a part’s part number, description, vendor, cost and sell price in place on its row and save them with the row’s Save, as in S1-R21. The part number follows the locks in S14-R1. Cost and Sell Price follow S1-R35. The saved change goes to the PO line and the work-order or part-sale line. A vendor change moves only that line. A Vendor Missing part has an Assign Vendor list on its row, which lets staff choose the vendor as in Receive (S6-R2).
- **FR-035 (SV-13715)** · S1-R54 — The Receive tab has a PO Created column after PO, showing the PO’s creation date. Clicking its header sorts newest first; a second click sorts oldest first.
- **FR-036 (SV-13715)** · S1-R55 — On the Receive tab, Vendor, Cost and Sell Price show as plain values. Hovering shows a box around the value, and clicking it lets staff type.
- **FR-037 (SV-13715)** · S1-R44 — On every tab, each work-order and part-sale group on Tasks ends with a + Add Part link under its lines, as on the work order today. It works exactly as + Add Part on a work order today. The new part line goes on that work order or part sale and shows on the tab its status gives it (S1-R29). Choosing it expands the group. Vendor groups have the link only on the Inventory tab (S1-R48).
- **FR-038 (SV-13715)** · S1-R48 — Tasks also has a page-level Add Part, the blue main button in the toolbar on every tab (S1-R36), with a Destination list: Inventory, or a work order or part sale. It opens the same add-part row as + Add Part on a work order today (S1-R44), with Destination first and Vendor added. Destination is a search field, focused when the row opens, with Inventory pinned at the top, then the work orders and part sales matching what staff type. Typing in Part number lists matching Part Library parts, as on the work order today, and staff can still type a new part number. When the chosen work order has more than one line, the dialog “Which line is this part for?” says “\[work order\] has \[N\] lines. Choose the line this part goes on.” and lists its lines with their descriptions. Staff choose a line, then Add Part; Cancel adds nothing. Each vendor group on the Inventory tab ends with a + Add Part link under its lines, as in S1-R44, which opens the same row with Destination Inventory and that vendor. With Inventory, the part is a stock order, not a part on a job. It needs a part number not already used at this location, and the quantity entered is its order quantity. It goes on the Inventory tab, not Requested, even when it isn’t Under-supplied. With no vendor it shows under Vendor Missing with Assign Vendor (S2-R20). Staff order it with Order (S2-R21). It stays on the Inventory tab until it is ordered or removed with the row’s Remove. Adding or removing it needs Vendor and order management › Create & Edit, and both are recorded in the Tasks Audit Log (S1-R42).
- **FR-039 (SV-13715)** · S1-R32 — On the Receive tab, the bar offers Undo Placement for the ticked parts (S5-R16). Staff can’t move a part to another tab by hand. A part’s tab follows its approval and order status (S1-R29).
- **FR-040 (SV-13715)** · S1-R28 — On the Auth To Order tab, a saved cost edit changes the PO line’s cost when one exists, otherwise the work-order part’s cost. It never changes the selling price.
- **FR-041 (SV-13715)** · S1-R22 — Each part records an assignee: the staff member who last acted on the part, from their login. Acting means adding the part, editing and saving it, ordering, receiving or cancelling it, or undoing its placement, on Tasks, the work order or PO detail. A technician’s request doesn’t count. A part nobody has acted on has no assignee. Staff can’t set or change the assignee by hand, and no Tasks tab shows it as a column. At release, each open part takes the last person who quoted, ordered or received it in today’s log, otherwise no assignee. Each action is recorded with who and when in the work order’s Audit Log (S15-R18) and the Purchase Orders Audit Log (S15-R23). The assignee sends no notification and doesn’t change what other staff can see or do.
- **FR-042 (SV-13715)** · S1-R33 — The Assignee filter is a filter chip in the Tasks toolbar, right of Group By, like the Technician filter on today’s Work Orders list. Its menu lists Unassigned, then each staff member at the location whose role has Vendor and order management › Create & Edit. Staff tick one or more, and the menu stays open while they tick. Unassigned shows the parts with no assignee. With none ticked, Tasks shows every part. The filter applies on every tab and stays while staff switch tabs.
- **FR-043 (SV-13715)** · S1-R57 — Once staff tick a name, the Assignee chip reads “Assignee: \[first choice\]”, adding “, +\[N\]” for more. Hovering it shows an X in place of its arrow, which clears the filter. Clicking the chip reopens its menu.
- **FR-044 (SV-13715)** · S1-R36 — The Tasks title sits at the top of the page, with the four tabs directly under it. Below the tabs, a toolbar above the table has Search at the left. At the right it has, in this order: Group By (S1-R45), Assignee (S1-R33), Drafts (S3-R15), Quick Receive (S6-R42), Add Part (S1-R48) and the ⋮ menu (S1-R42). The Tasks ⋮ menu holds Audit Log only. Every confirmation after an action on Tasks shows as a toast at the bottom right, for example after Order (S2-R14) and Save & Close in the New PO modal (S3-R14, S3-R20).
- **NFR-002 (SV-13715)** · S1-R37 · NFR from PRD — Expanding or collapsing a group doesn’t move or resize any column. A line separates each group from the next, and an open group has a light background. Column headers may wrap to two lines to fit the page and show in full; Work Order and Part Number stay on one line. Sell Price amounts are centred in their column. A long read-only description wraps onto more lines on every tab, Inventory included. Other cell text longer than its column is cut off with “…”, and hovering shows the full text.
- **FR-045 (SV-13715)** · S1-R56 — When a part moves to another group or tab on Tasks, for example after a vendor change or a save, Tasks opens the group it lands in, scrolls to it and highlights the row in amber, fading out over about two seconds. Saving a new PO or a draft highlights its row the same way.
- **NFR-003 (SV-13715)** · S1-R38 · NFR from PRD — Every Tasks table fits the page width and shows all its columns, with no sideways scrolling. The table scrolls inside its own area, so the title, tabs, toolbar and bar stay in view.
- **FR-046 (SV-13715)** · S1-R39 — Only the Receive tab has a Status column. It shows the Overdue pill (S1-R7) and, on a partly received part, “\[N\] remaining” on one line with Cancel centred under it (S1-R6, S5-R5). Every other Tasks cell also stays on one line, except a long read-only description (S1-R37).
- **NFR-004 (SV-13715)** · S1-N1 · NFR from PRD — A location switch must not expose another location’s orders or carry its selected parts into a new order.
- **FR-047 (SV-13715)** · S1-N2 — A search with no match shows “No parts match your search.” with Clear Search. An empty worklist is not shown as a loading failure.
- **FR-048 (SV-13715)** · S1-E1 — After authorized staff use Receive Later on a work-order part, Tasks shows it on the Receive tab with its PO reference and the Awaiting Vendor Invoice label. When staff finish receiving it against the vendor invoice, clear the label.
- **FR-049 (SV-13715)** · S1-E2 — If 51 groups match in either Tasks grouping, the first page shows 50 groups and the next page shows the remaining group. In Group by vendor, Vendor Missing counts as one group when present. Expanding any group keeps all its matching parts on the group’s page. Staff can search matching records beyond the currently visible page. Paging or searching POs open on release day doesn’t itself raise Overdue pills (S15-R10).
- **FR-050 (SV-13715)** · S1-E3 — On work order S2-1042, the radiator is Quoted on a line still awaiting approval, and an approved hose on the same job has no cost yet. The radiator is not on Tasks. Auth To Order shows the hose, and staff enter its cost there (S1-R28).
- **FR-051 (SV-13715)** · S1-E4 — An advisor saves an unpriced vendor rotor on a work-order line awaiting approval. Tasks lists the rotor on the Requested tab. The rotor has a part number and vendor. Staff enter a $120.00 cost, the sell price fills in from the pricing matrix, and staff choose Save. The work order shows the price, and the rotor is Quoted and leaves Tasks. When the customer approves the line, the rotor shows on the Auth To Order tab.
- **FR-052 (SV-13715)** · S1-E5 — Work order S2-1057 has 60 part lines, of which 12 match Auth To Order. In that tab, show one collapsed row with the work order number, its vehicle and a count of 12 parts. Expand it to show all 12 matching lines on the current page, even if its collapsed row is the 50th on that page.
- **FR-053 (SV-13715)** · S1-R8 — “Parts could not be loaded.” shows with a Try Again button. Keep the active location and filters; Try Again reloads the parts. Leave existing visible data identified as not refreshed.

</details>

<a id="story-2"></a>

<details>
<summary>S2 · Order work-order parts and inventory</summary>

As a parts person, I want to act on the parts already associated with a work order or prepare an inventory order so I can record the order without recreating the job’s PO.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Tasks (Order, Inventory tab) and PO detail; boards 1.1–1.4, 1.12, 1.13, 9.2 PO detail (Add Part), 17.9 Order on Draft lines.

**Jira** [SV-13716](https://shopview.atlassian.net/browse/SV-13716)

**Form factor** Mobile-optimized for existing work-order entry points; the new purchasing workspace is desktop-first.

Phone: same as desktop for Add to PO on the work order; Tasks later, as Story 1.
- The user has the applicable existing ordering permission and can access the active location and source records. Keep the existing work-order PO and line attribution.

- **FR-054 (SV-13716)** · S2-R1 — Use the existing work-order PO for that job’s requested parts. Staff can select and order the applicable lines directly from the job or the grouped Tasks workspace.
- **FR-055 (SV-13716)** · S2-R2 — On Tasks, only the parts staff tick are ordered. Other available parts stay unticked. On the work order, each part has its own Order button (S4-R15).
- **FR-056 (SV-13716)** · S2-R3 — A work-order part already associated with its PO does not need Add Part before ordering. Recording the order updates both the work order and Tasks workspace.
- **FR-057 (SV-13716)** · S2-R4 — Staff add parts to an inventory PO with PO detail’s Add Part, as today, or from the PO’s row ⋮ on the Purchase Orders list: on any inventory PO that isn’t fully received, with today’s cost rule. Unlike today, the new line is Draft, even on a placed PO, until staff order it on PO detail, because staff may not have ordered it from the vendor yet. On PO detail, Order shows beside the vendor order’s name when it has Draft lines, to staff with Vendor and order management › Create & Edit; each such line shows Draft as its status. Order places only those lines and records Ordered (S15-R12); a failure shows S4-R10’s message. Until then they count in On draft PO (S2-R9) and show unticked on Receive; receiving one places it (S4-R9).
- **FR-058 (SV-13716)** · S2-R29 · [Q3](#answer-Q3) — PO detail’s Add Part is also on work-order and part-sale POs that aren’t fully received. Destination starts as Inventory (S3-R23); staff choose the PO’s work order or part sale, or another, and the new line goes on the PO and on the job chosen. On a PO flagged Parts Missing (S4-R13), the new line belongs to the order already given to the vendor, so it shows as Ordered with no separate Order step, and the order’s confirmation time doesn’t change (S4-R14). Saving Add Part keeps the flag, so staff can enter the phoned-in parts in more than one save. Order Details Complete clears it (S4-R14); a part added after that is a later purchase (S4-R5). On any other work-order or part-sale PO, the new line is Draft until staff order it, as in S2-R4. It needs Vendor and order management › Create & Edit and the destination’s ordering permission (S16-R4). On an invoiced or paid work order or part sale it is disabled, with the tooltip “Parts can’t be added to an invoiced or paid work order or part sale.”
- **FR-059 (SV-13716)** · S2-R9 — On the Inventory tab, each part’s order quantity defaults to the configured Max, or Min if Max is unset or below Min, less Total Qty, On order (unreceived placed inventory quantity) and On draft PO, and staff can edit it in the row. Floor the suggestion at zero. Count a negative Total Qty as zero for the suggestion. For example, with Max 10, Total Qty −2, On order 3 and On draft PO 1, the suggestion is 10 − 0 − 3 − 1 = 6. Suggest quantities only for active parts tracked at the active location. Keep an untracked part’s saved Min, Max and bin details under Part Lifecycle without using them to suggest an order.
- **FR-060 (SV-13716)** · S2-R11 · [Q3](#answer-Q3) — Keep job parts on their work-order PO and inventory parts on a separate inventory PO, including when staff order both from the same vendor in one call.
- **FR-061 (SV-13716)** · S2-R13 · [Q7](#answer-Q7) — In Tasks, staff tick permitted lines on the current tab across vendors at the active location, in either work-order or vendor grouping. Ticks clear when staff switch tabs. Keep ordering and receiving actions separate by vendor. Carry forward known vendors. On the Inventory tab, staff edit a part’s order quantity in place on its row. Inventory tab rows have no Save: their edits change this order only (S2-R27). On the Receive tab, a part’s quantity is read-only; staff edit its part number, description, vendor, cost and sell price in place and save them with the row’s Save (S1-R43). Staff enter what arrived in Receive Parts. Receive opens Receive Parts directly (S6-R1).
- **FR-062 (SV-13716)** · S2-R18 — On the Auth To Order tab, the quantity edit changes only the quantity ordered on the PO line. The work-order or part-sale line keeps its approved quantity. If staff order fewer, the rest stays on the Auth To Order tab. Staff can’t order more than the line still needs; to buy extra for stock, they add it to the vendor’s inventory PO with Add Part (S2-R4).
- **FR-063 (SV-13716)** · S2-R14 — When staff choose Order, record the order for the ticked parts straight away, with no review screen. Record one order per vendor. After the save, a message names what was ordered and the PO, for example “Ordered 4 parts on PO S2-1042 (Napa).”, with Open PO S2-1042 for each PO. Route each part to the PO for its work order or part sale, reusing its existing PO when applicable. Keep one PO per work order. Inventory parts follow S2-R23. Apply existing permissions to each line.
- **FR-064 (SV-13716)** · S2-R23 — For ticked inventory parts, Order creates and places a new inventory PO for each vendor, with only the ticked parts. It leaves that vendor’s Draft inventory POs unchanged. For example, with a Napa draft holding 4 filters, ticking 6 hoses and choosing Order places a new Napa PO for the 6 hoses, and the draft still holds the 4 filters. Each line takes the part’s cost as today’s inventory PO does, or the cost staff set on the row for this order (S2-R28). A part with no cost or a $0.00 cost goes on the PO at $0.00, as today’s Add Order Item stores for staff without See Financial Data; staff enter the cost on Receive (S9-R32).
- **NFR-005 (SV-13716)** · S2-R15 · NFR from PRD — When staff choose Order in Tasks, check whether any ticked part has already been ordered since the list loaded. If so, pause the whole action before recording any order or changing any PO. Highlight each already ordered part with “\[Part\] was ordered by \[name\] at \[time\]. Untick it to continue.” Keep the other parts ticked so staff can order them again.
- **FR-065 (SV-13716)** · S2-R16 — In Tasks, the bar appears once a part is ticked. It stays in place while the table scrolls (S2-R30), so staff can keep ticking parts. On Inventory it offers Order. On the Requested tab it offers Save (S1-R21). On the Auth To Order tab it offers Order. On the Receive tab it offers Receive and Undo Placement (S1-R32). Select all is in the table header (S2-R19). Each Inventory and Auth To Order row has an Order button, and each Receive tab row has a Receive button. Order saves all vendors’ orders or none. If any line fails a check, nothing is ordered and that check’s message shows (S1-R25, S2-R15). If the save fails, nothing is ordered and S2-R10 shows.
- **FR-066 (SV-13716)** · S2-R30 — The bar takes the place of the Tasks toolbar while parts are ticked, full width above the table and in the same place on every tab. No empty space is kept for it. Staff can’t move it, and it covers no row. Its close button (X) clears every tick, which hides the bar.
- **FR-067 (SV-13716)** · S2-R31 — While two or more parts are ticked, each row’s Order and Receive buttons stay in place but are disabled, with the tooltip “Use the bar above for the ticked parts.”, so staff act on the ticked parts from the bar. A row’s Save stays available, because it saves only that row’s edits (S1-R21). With one part or none ticked, the row buttons work as usual.
- **FR-068 (SV-13716)** · S2-R32 — The PO detail parts table shows these columns, in order: Part Number, Description, Destination, Ordered, Received, Cancelled, Outstanding and State, then the line’s actions. Items Per Package shows after Destination only when a line has a package size. Ordered keeps the quantity originally ordered after Cancel (S5-E2). PO detail shows no cost per line; cost shows on Receive, the vendor invoice and the work order.
- **FR-069 (SV-13716)** · S2-R19 — The Tasks table has checkboxes at three levels: select all in its header, in its own cell left of the first column, one on each group row and one on each part. Each level is indented one step from the level above. Select all acts on every part staff can tick in the open groups that matches the current tab, search and filter. It leaves the parts in collapsed groups as they are. A group’s checkbox acts on those parts in its group. Neither opens or closes a group. Select all and each group checkbox are ticked when all their parts are ticked, show a minus when only some are, and are empty when none are. Clicking one that is ticked or shows a minus clears all its parts; clicking one that is empty ticks them all. A part hidden by the search or filter is never ticked this way. Select all’s tooltip reads “Select all”, or “Deselect all” when all are ticked. It is disabled only when no part on the tab can be ticked.
- **FR-070 (SV-13716)** · S2-R25 · [Q7](#answer-Q7) — The bar’s count and actions cover the ticked parts that match the current tab, search and filter. A ticked part stays ticked and counted while its group is collapsed, whether ticked on its row, with its group’s checkbox or with select all; the count then says so, for example “12 parts selected, 8 in collapsed groups”. A ticked part hidden by the search or filter stays ticked and is left out until it shows again.
- **FR-071 (SV-13716)** · S2-R20 — The Inventory tab lists tracked inventory parts at the active location whose Total Qty (a negative count as zero), On order and On draft PO quantities together are at or below Min, which makes it Under-supplied. A part exactly at Min is listed when its Max is above Min. A part with Min blank or 0 isn’t listed. A part whose suggested quantity is 0 isn’t listed. A part with no vendor shows under Vendor Missing with Assign Vendor on its row, which sets the vendor for this order only (S2-R28). Order stays disabled until a vendor is chosen, with the tooltip “Choose a vendor for every ticked part first.” The part’s own vendor is set in today’s Edit Inventory Part dialog (Part Library and Inventory › Create & Edit). For example, with Min 4, Max 10, Total Qty −2, On order 3 and On draft PO 1, the part is listed (0 + 3 + 1 = 4). Its order quantity defaults as in S2-R9. On order and On draft PO count toward this rule but aren’t columns on the Inventory tab.
- **FR-072 (SV-13716)** · S2-R27 — The Inventory tab shows these columns, in order: Part Number, Description, Vendor, PO, Bin Location, Total Qty, Min, Max, Cost and Order Qty. Bin Location is the part’s default bin at the active location. Above the table it says “Vendor and Cost here change this order only. The Inventory part is not edited.” It has no work-order sorts. Clicking the Total Qty header first sorts lowest first.
- **FR-073 (SV-13716)** · S2-R21 — On the Inventory tab, Order places a new inventory PO per vendor for the ticked parts straight away (S2-R23). Tasks has no Create Draft PO; staff make drafts with New PO and add parts with Add Part (S3-R14, S2-R4). Ordered parts move to the Receive tab. Receiving them raises Total Qty. Units not yet received stay on the Receive tab (S6-R9).
- **FR-074 (SV-13716)** · S2-R28 — On the Inventory tab, staff can change a part’s vendor or cost on its row for this order only. The change goes on the inventory PO line and doesn’t edit the Inventory part; the next suggestion uses the part’s own vendor and cost again. Changing the cost needs See Financial Data, as other cost edits do (S16-R5).
- **FR-075 (SV-13716)** · S2-R22 — Inventory reorders show only on the Inventory tab, never on the Requested or Auth To Order tab.
- **FR-076 (SV-13716)** · S2-R24 — On the Inventory tab, Order needs Vendor and order management › Create & Edit at the active location, the right that creates inventory POs today (S6-R15). Staff without it can’t tick Inventory parts. Their disabled checkbox and Order show the tooltip “Ordering needs Vendor and order management › Create & Edit.”
- **FR-077 (SV-13716)** · S2-N1 — Placed or received parts can’t be bought again by adding them to another PO. Recording previously unentered details of the same actual order under S4-R14 is a separate permitted completion action; it is not adding a later purchase or buying an existing need again.
- **FR-078 (SV-13716)** · S2-N2 — Keep a vendorless part visible in its applicable task state. For manually recording an actual vendor order in Tasks, staff identify the vendor. An empty separately reserved PO can remain unplaced without a vendor. The existing automatic work-order transition with Require Ordering Parts off follows S4-R1, with missing vendor selection in Receive under S6-R2.
- **FR-079 (SV-13716)** · S2-N3 — Reviewing or confirming a draft does not place the order.
- **FR-080 (SV-13716)** · S2-N4 — If a ticked part’s order quantity is blank or 0, Order on the Inventory tab orders nothing and shows “Enter an order quantity for \[part\].”
- **FR-081 (SV-13716)** · S2-E1 — A job with 60 part lines remains grouped by work order. Staff can order its 10 Auth To Order lines while its 5 Requested lines and 3 Vendor Missing lines keep their own states.
- **FR-082 (SV-13716)** · S2-E3 — On the Inventory tab, staff tick Napa’s Under-supplied filters and hoses, adjust the quantities in the row and choose Order: one inventory PO for Napa. Kenworth’s parts stay listed for a separate order.
- **FR-083 (SV-13716)** · S2-E4 — To meet Napa’s free-shipping threshold, staff tick a radiator for work order S2-1057 and brake pads for part sale P2-1062 on the Auth To Order tab and choose Order. Then they tick six filters on the Inventory tab and choose Order. Each part goes to its work-order PO, part-sale PO or a new Napa inventory PO. If Napa sends one invoice for all three POs, receive the covered parts on one vendor invoice under S13-R1, with each original PO traceable.
- **FR-084 (SV-13716)** · S2-E5 — While one employee has a radiator, brake pads and filters ticked, another employee orders the radiator. When the first employee chooses Order, the action pauses and highlights the radiator as already ordered. The brake pads and filters stay ticked to order again. The radiator is ordered only once.
- **FR-085 (SV-13716)** · S2-R10 — “The purchase order could not be saved. Your entries are kept.” shows as a toast with a Try Again button. Keep selection, quantities and entered costs so staff can correct or retry without creating another order. Show a validation error beside the action that needs attention. Clear that error when staff correct it or leave that form. When the underlying order changes, offer Refresh to load the latest details and keep staff’s entries. Staff review and save separately.

</details>

<a id="story-3"></a>

<details>
<summary>S3 · Obtain and share the PO reference</summary>

As an employee ordering parts, I want to obtain a supplier-order reference before entering every part so I can give the vendor the correct number during a phone order.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Purchase Orders › New PO and Settings › Work Orders (Parts section); boards 2.1–2.4, 2.5–2.10 Destination on New PO lines, 3.9 one PO, two vendor orders, 9.10 Add Part on an empty placed PO, 19.1–19.12 the four Parts settings.

**Jira** [SV-6941](https://shopview.atlassian.net/browse/SV-6941)

**Form factor** Mobile-optimized for existing work-order entry points; new purchasing screens remain desktop-first.

Phone: later for Tasks and receiving; existing work-order screens apply these rules on every screen size.
- The user can create a PO through the current entry point.

- **FR-086 (SV-6941)** · S3-R1 — Assign the reference immediately when staff reserve a separate PO at the active location. Let them reserve the reference before entering all details and complete those details afterward.
- **FR-087 (SV-6941)** · S3-R2 · [Q2](#answer-Q2) — Use one PO per work order, including when the job buys from multiple vendors, except as S3-R17 and S15-R22 allow. By default its PO number is the work-order number, in today’s format: the type letter, the location’s shop number, a dash and the sequence. For example, work order S2-1057 has PO S2-1057, part sale P2-1062 has PO P2-1062, and an inventory PO is numbered like I2-2001. If the client enables alternate numbering, assign that work-order PO one separate generated number and retain its link to the work order. Keep existing assigned references intact.
- **FR-088 (SV-6941)** · S3-R3 — Where a next-number preview is available for separately numbered POs, refresh it each time the new PO action opens. Staff can reserve a number through the new PO action.
- **FR-089 (SV-6941)** · S3-R4 — Staff quote the number assigned to their created draft, rather than a number seen only in the preview.
- **FR-090 (SV-6941)** · S3-R5 — Discarded or abandoned reserved numbers are never reused. A separately generated or reserved PO number is never reused, even after its PO is deleted. With default numbering, a work order’s or part sale’s PO carries the job’s number (S3-R2), so if that PO is deleted and the job orders again, the new PO takes the same number, as today. For example, after PO S2-1057 is deleted, the next purchase for work order S2-1057 goes on a new PO S2-1057.
- **FR-091 (SV-6941)** · S3-R6 — Staff may email, print or download the vendor copy when needed; a phone or website order does not require sending that document.
- **FR-092 (SV-6941)** · S3-R7 — An optional vendor copy shows the assigned PO number and only that vendor order’s lines. Draft lines show on it. Exclude every other vendor’s lines. Job, part-sale or inventory references identify the parts without sharing customer names. Download, Send Email and Print keep today’s permissions: Part Library and Inventory › View to download or print, and › Create & Edit to email. The copy shows each line’s cost and the order total, as today, because it is for the vendor. This is the one exception to S16-R5.
- **FR-093 (SV-6941)** · S3-R10 — An optional emailed, printed or downloaded vendor copy identifies the selected vendor order’s recorded Draft or Ordered state when generated, alongside its assigned PO reference and permitted line destinations. Sending or generating the copy is not proof of actual ordering and never itself changes placement state; do not label an unplaced draft as a confirmed order.
- **FR-094 (SV-6941)** · S3-R11 — When staff record another purchase on an open work order, ShopView automatically shows its assigned PO number and records the new vendor order separately under that same PO. The employee does not need to re-enter the number. This applies under both numbering settings, including purchases from another vendor and purchases made after all earlier parts were received. Each vendor’s invoice for those orders is its own vendor invoice (S13-R14).
- **FR-095 (SV-6941)** · S3-R12 · [Q2](#answer-Q2) — Staff who can open Settings › Work Orders today, which needs Settings › App Settings, manage the Alternate purchase order numbering switch there, below today’s three Parts switches. Use the client’s numbering setting in effect when a work-order PO number is first assigned, including on a work order that was already open. Changing the setting never renumbers an existing assigned PO. A generated alternate number uses the letter A, the location’s number as today’s PO numbers show it, and its own counter per location, for example A2-3001, so it never equals a work-order number.
- **FR-096 (SV-6941)** · S3-R13 — New PO opens today’s New Purchase Order modal. Each part line adds a Destination box, below Description and next to Quantity (S3-R21).
- **FR-097 (SV-6941)** · S3-R14 · [Q3](#answer-Q3) — With a vendor and at least one part, each with a destination, Save & Close saves a placed PO, as today. With no vendor, no parts or a part with no destination, Save & Close opens the confirm “Save now and add the details later?” (§8). Cancel returns to the modal with the entries kept. Save as Draft saves a Draft PO with its number, even with no vendor or lines.
- **FR-098 (SV-6941)** · S3-R15 · [Q7](#answer-Q7) — A Draft PO with no vendor, no lines or a line with no destination is a draft on Tasks until all are added. A placed PO flagged Parts Missing (S4-R13) is a draft too, until Order Details Complete (S4-R14), and so is a PO whose vendor invoice is held for a missing Freight account: Freight account needed in Accounting Hub (S18-R5, S13-R23), or Freight Account Needed in QB Unexported for QuickBooks clients (S18-R12). While any PO is a draft, the Tasks toolbar shows a secondary Drafts button with their count, for example “Drafts (6)” (S1-R36). With none, the button is hidden. It opens the Drafts modal with a table of those POs, newest first. Each row shows the PO number, what is missing (Vendor Missing, Parts Missing, Destination Missing, Freight Hold, or more than one), the vendor, Created By and the Created On date. The Purchase Orders page has no Drafts button. Each row has Open PO. The modal has Close. Staff add the vendor and lines from the modal (S3-R20, S4-R16), or with Add Part on PO detail (S2-R4), then receive them (S6-R15). A Draft PO saved with no lines isn’t discarded automatically.
- **FR-099 (SV-6941)** · S3-R20 — Open PO on a Draft PO in the Drafts modal (S3-R15) closes that modal and opens the PO over Tasks in today’s New Purchase Order modal (S3-R13). The modal is filled with the PO’s number, vendor and lines. Staff add what is missing and save there under S3-R14’s rules, without leaving Tasks. Closing the modal returns to Tasks as staff left it. On a row whose only missing item is Freight Hold, Open PO closes the Drafts modal and opens PO detail.
- **FR-100 (SV-6941)** · S3-R21 — Destination on a New PO part line is the same search as Add Part on Tasks (S1-R48): Inventory at the top, then the work orders and part sales that match what staff type.
- **FR-101 (SV-6941)** · S3-R22 — A line’s destination ties it to that work order or part sale. The line shows on that record and on its Tasks row, and Receive puts it there.
- **FR-102 (SV-6941)** · S3-R23 · [Q3](#answer-Q3) — On New PO and on Add Part on PO detail, a line’s Destination starts as Inventory, and staff can choose an open work order or part sale (S13-R9) instead. Elsewhere a line has no destination until staff choose one. A line with no destination is a missing detail under S3-R14 and S3-R15.
- **FR-103 (SV-6941)** · S3-R24 — On a Draft PO’s detail, each line’s Destination can be changed with the same search, so staff can complete the PO later.
- **FR-104 (SV-6941)** · S3-R25 — A PO with no lines, Draft or placed, always needs attention as Parts Missing until it has a line. Order Details Complete (S4-R14) is offered only once the PO has at least one line.
- **FR-105 (SV-6941)** · S3-R26 · [Q3](#answer-Q3) — Add Part on PO detail asks for a Destination, which starts as Inventory (S3-R23).
- **FR-106 (SV-6941)** · S3-R27 — When a chosen work order has more than one line, saving the part opens “Which line is this part for?” (S1-R48), and the part goes on the line staff choose. A work order with one line uses that line.
- **FR-107 (SV-6941)** · S3-R16 — The vendor copy of each vendor order under a work-order PO lists only that vendor’s parts (S3-R10).
- **FR-108 (SV-6941)** · S3-R17 · [Q3](#answer-Q3) — When staff put a work-order or part-sale part on a reserved PO that is still Draft, the reserved PO becomes that destination’s PO only if the destination has no PO. It then takes the destination’s PO number under S3-R2. Otherwise the part goes on the destination’s existing PO. Either way the reserved number is released and never reused (S3-R5). For example, with default numbering, PO I2-1050 is reserved for a radiator for work order S2-1057, which has no PO yet: the PO becomes PO S2-1057. If S2-1057 already has PO S2-1057, the radiator goes on it. In both cases I2-1050 is never used again. If a job’s PO is later deleted, the job’s next PO is numbered under S3-R5. A reserved PO already marked Placed after a phone order (S4-R13) keeps its number: the part goes on it, and the job lists it among its POs, as for a work order with several POs (S15-R22).
- **FR-109 (SV-6941)** · S3-R18 — A part sale has one PO, as a work order does. A later purchase for a part sale goes on its existing PO as a separate vendor order (S3-R11), including a reorder after the sale is invoiced or paid (S5-R24).
- **FR-110 (SV-6941)** · S3-R19 — ShopView never generates a PO number that a work order or another PO already uses. If the next generated number is taken, it uses the next free number.
- **FR-111 (SV-6941)** · S3-N1 — Emailing, printing or downloading does not mark the order placed.
- **NFR-006 (SV-6941)** · S3-N2 · NFR from PRD — An existing PO is not renumbered to fit the new sequence.
- **FR-112 (SV-6941)** · S3-E1 — If another employee takes the previewed number first, the created draft receives the next available number and shows its actual assigned reference.
- **FR-113 (SV-6941)** · S3-E2 — Staff reserve PO I2-1050 before choosing where to buy a radiator. It stays Draft with Vendor Missing while they obtain prices. When they choose Northline, they assign Northline to that draft and keep PO I2-1050. They then explicitly confirm the order they placed with Northline.
- **FR-114 (SV-6941)** · S3-E3 — Work order S2-1057 orders a radiator from Napa and brake pads from Northline. Both vendors get PO S2-1057: one work-order PO, two vendor orders, two vendor invoices. Napa’s copy lists only the radiator, and Northline’s lists only the brake pads. With alternate PO numbering on, both orders carry the work order’s one generated PO number instead.
- **FR-115 (SV-6941)** · S3-E4 — PO I2-1050 was reserved and marked Placed after a phone order to Napa. Staff enter work order S2-1057’s radiator on it. The PO stays I2-1050, global search and Receive find it by I2-1050, and S2-1057 lists it among its POs.
- **FR-116 (SV-6941)** · S3-R8 — “The PO number could not be reserved.” shows with a Try Again button. Do not show the preview as an assigned reference or create two POs when staff retry.
- **FR-117 (SV-6941)** · S3-R9 — “The PO could not be emailed.” shows with a Try Again button. Keep the PO and its placement state; record only the actual send outcome, not a fabricated successful email.

</details>

<a id="story-4"></a>

<details>
<summary>S4 · Hold estimates and confirm actual placement</summary>

As an employee ordering parts, I want to separate preparation from a confirmed vendor order so I can avoid placing a quote or unauthorized work by accident.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Purchase Orders › New PO and PO detail; boards 2.1 New PO, 2.2 Save & Close with no vendor or no parts: confirm Save as Draft, 2.3 saved as a Draft, details added later, 9.2 PO detail (Order and the Parts Missing flag), 9.8 a Parts Missing PO opened over Tasks.

**Jira** [SV-13717](https://shopview.atlassian.net/browse/SV-13717)

**Form factor** Mobile-optimized for existing work-order placement actions; the receiving part of a combined action remains desktop-first.

Phone: later for Tasks and receiving; existing work-order screens apply these rules on every screen size.
- The PO is available under the current entry point. Placement follows Story 16’s permission.

- **FR-118 (SV-13717)** · S4-R1 · [Q9](#answer-Q9) — When Require Ordering Parts is on, staff use the separate Order action for eligible work-order and part-sale parts. When it is off, approval, or a part sale’s authorization, moves eligible vendor-sourced parts to the Receive tab and creates or reuses the job’s PO even if the vendor is blank (S1-R15). Tasks reflects the same state. The status change records the part in ShopView; staff arrange the order with the supplier. If the vendor is still blank at receiving, apply S6-R2. With the setting off, approval, or a part sale’s authorization, starts visibility and the delivery clock (S1-R7). Deletion safeguards and Undo follow Story 5.
- **FR-119 (SV-13717)** · S4-R2 — Approval of an estimate line makes its eligible vendor parts ready for the Order action where manual ordering is required. If the work order advances eligible parts automatically under the client’s setting, show that same receiving state in both entry points.
- **FR-120 (SV-13717)** · S4-R3 — Where part lines are already prepared, separate the parts actually being ordered from unapproved or declined parts not being ordered. On the work order, only Auth To Order parts can be ordered (S4-R15). Nothing starts ticked in Tasks (S2-R2). Later recording of an original phone order must identify only what was actually purchased on that order; other estimate needs remain held rather than being silently added to the commitment.
- **FR-121 (SV-13717)** · S4-R15 — On the work order, each Auth To Order part has a blue Order button in its row, as today. It orders only that part. A part with no vendor can be ordered, as today, and staff choose its vendor in Receive (S6-R2).
- **FR-122 (SV-13717)** · S4-R19 — Completing a work-order line doesn’t take Order away from its Auth To Order parts. They keep their Order button on the work order and stay on the Tasks Auth To Order tab until they are ordered. Today Order disappears once the line is completed.
- **FR-123 (SV-13717)** · S4-R4 — A held part that is approved later becomes ready to order. Earlier order history stays intact when staff record the later purchase.
- **FR-124 (SV-13717)** · S4-R5 — Record a later actual purchase on an open work order as a separate order under its existing PO reference, under either numbering setting and even if the prior purchase was fully received. Record the vendor and the lines committed on each order so purchases from different vendors stay separate on the same PO. A price check or delivery follow-up does not create an order. Keep a backorder on the original purchase.
- **FR-125 (SV-13717)** · S4-R6 — Staff can use the existing Order action from the job or Tasks workspace. The action advances the lines actually ordered straight to the Receive tab.
- **FR-126 (SV-13717)** · S4-R9 · [Q2](#answer-Q2) — If goods and the vendor invoice arrive before placement was recorded, staff with the destination’s ordering permission (S16-R4) and the line’s receiving permission (S16-R20) can confirm the order and receive the actual quantities together.
- **FR-127 (SV-13717)** · S4-R13 · [Q3](#answer-Q3) — Once a real phone order has been given to the selected vendor, staff with the existing placement permission record it with Order on PO detail, before entering its original part lines. On a Draft PO, PO detail shows Vendor, Phoned in at and Order. Retain the PO number, the vendor for that order and its placement history, and show the Parts Missing flag on the PO and on the Tasks workspace while those details are incomplete. Zero entered lines does not make this an unused draft, a completed delivery or proof that every required part arrived; do not automatically receive anything or create a vendor invoice from the confirmation.
- **FR-128 (SV-13717)** · S4-R14 — Authorized staff can subsequently enter the missing parts and quantities belonging to that same original confirmed order on its existing PO with Add Part on PO detail (S2-R29) or in the modal on Tasks (S4-R16), subject to the existing part, location, cost and financial permissions. Retain the actual order confirmation separately from the employee/time of later data entry; do not backdate Added to PO, duplicate an existing purchasing need/receipt or bypass paid or partially paid document locks. Keep the Parts Missing flag through partial entry and clear it only when staff complete and save that original order’s details with Order Details Complete, in that modal or on PO detail; merely opening the PO does not clear it. Record a later purchase for an open work order separately on its existing PO under S4-R5. A later purchase on a standalone inventory PO is added with Add Part (S2-R4). This completion action does not make the placed PO eligible for general draft consolidation or silently receive/vendor invoice its lines.
- **FR-129 (SV-13717)** · S4-R16 — Open PO on a PO flagged Parts Missing in the Tasks Drafts modal (S3-R15) closes that modal and opens the PO over Tasks in the Add Part modal (S2-R29), without leaving Tasks. Closing the modal returns to Tasks as staff left it, as in S3-R20.
- **FR-130 (SV-13717)** · S4-R17 — The modal shows the vendor, Ordered and Parts Missing, and when the order was phoned in and recorded, and by whom, for example “Phoned in at 09:00, recorded 12:14 by Dana Wells”. Open PO, for example Open PO I2-1050, goes to PO detail; it shows only when the modal is opened from Tasks. Order Details Complete sits before Save & Close and works as on PO detail (S4-R14).
- **FR-131 (SV-13717)** · S4-R18 — While parts added in the modal are unsaved, Order Details Complete is disabled with the tooltip “Save the parts you added first, or remove them.” It never saves them silently.
- **FR-132 (SV-13717)** · S4-N1 — Emailing, printing, downloading or opening a PO leaves placement unchanged. Estimate approval follows the existing Require Ordering Parts setting in S4-R1.
- **FR-133 (SV-13717)** · S4-N2 — Confirming one vendor order does not place any other order or draft, including orders that share the same work-order PO.
- **FR-134 (SV-13717)** · S4-N3 — Without a selected vendor, staff can retain the reserved draft but cannot confirm placement. Keep its number, entries and Draft state and prompt staff to choose a vendor; do not silently create a supplier, choose one or discard the reservation.
- **FR-135 (SV-13717)** · S4-N4 — An empty draft, price inquiry or quote does not qualify as an actual order. Late original-order entry cannot be used to append a genuinely later purchase, silently move another placed/received purchase, change vendor identity, fabricate an earlier history event or erase an unresolved actual commitment.
- **FR-136 (SV-13717)** · S4-E1 — A phone order can be recorded afterwards; staff confirm its actual placement rather than pretending the PO document was sent. Staff enter the time the order was phoned in; history shows both that time and when it was recorded.
- **FR-137 (SV-13717)** · S4-E4 — Staff reserve PO I2-1050, select Northline and record the real phone order at 09:00. The Parts Missing flag stays visible until the original lines are entered. No receipt or vendor invoice is created by entering the order. A later 15:00 purchase has its own ordering history and is distinguishable from adding missing details for the 09:00 order.
- **FR-138 (SV-13717)** · S4-R10 — “Placement could not be confirmed. Check the PO and try again.” Retain the last confirmed state; do not show Ordered until the action succeeds.
- **FR-139 (SV-13717)** · S4-R12 — “Choose a vendor before ordering this PO.” It shows beside Order on PO detail, and Order stays disabled until a vendor is chosen. The reserved number, entries and Draft state are kept. This validation does not prevent saving the vendorless draft.

</details>

<a id="story-5"></a>

<details>
<summary>S5 · Correct preparation and resolve actual commitments</summary>

As a parts person, I want to correct mistakes without erasing real purchases so I can keep the job need and supplier history truthful.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › PO detail (Undo Placement, Discard Draft, Cancel and Delete PO dialogs) and Main › Work Orders (Delete Work Order); boards 8.1–8.3, 1.4 Undo Placement from Tasks, 8.4 Delete Work Order, as today, 8.8 Delete PO dialog, 17.11 PO detail ⋮ with Delete PO, 8.9 Delete a part or line on a placed vendor order.

**Jira** [SV-13718](https://shopview.atlassian.net/browse/SV-13718)

**Form factor** Mobile-optimized for existing work-order actions; purchasing administration remains desktop-first.

Phone: later for Tasks and receiving; existing work-order screens apply these rules on every screen size, including S5-R20’s warning.
- The current entry-point permission applies. Discarding a draft and deleting a PO use the right that removes a PO line today, Vendor and order management › Delete, as today. Cancel needs only the right to receive the line (S5-R5). On a work-order PO, removing an unplaced part uses the work-order ordering permission (S16-R4).

- **FR-140 (SV-13718)** · S5-R1 — Staff who can mark a vendor order placed can undo a mistaken placement of that vendor order from the same screen, before any of its units are received, after confirming that no actual order was given to the vendor. On PO detail, Undo Placement isn’t offered for a part that reached the Receive tab by approval alone; on the Tasks Receive bar it is disabled with S5-N6’s tooltip. A discarded draft, an undone placement or a cancelled quantity can’t be restored; each asks for confirmation first, as today.
- **FR-141 (SV-13718)** · S5-R2 — Undo Placement requires a reason and records the actor, time and previous/new state. It does not cancel an actual supplier order.
- **FR-142 (SV-13718)** · S5-R3 — Removing an unplaced part from a draft leaves its work-order need intact and visible in the applicable task view.
- **FR-143 (SV-13718)** · S5-R4 — Staff discard a whole Draft PO with Discard Draft. Its dialog has the checkbox “I confirm nothing was actually ordered or received”, and Discard Draft stays disabled until it is ticked. Its work-order needs remain and its number/history are retained.
- **FR-144 (SV-13718)** · S5-R5 — Staff who can receive a PO line can cancel its quantity still to be received with Cancel, on Receive Parts (S6-R40) or on PO detail. A plain confirmation titled “Cancel the \[N\] \[part\] not yet received?” says “The unreceived \[N\] of \[part\] will be cancelled on the order. What was received stays. It is recorded in the PO history.”, with Keep on Order and Cancel, as deleting a part from a placed order does (S5-R20). The cancellation is recorded in the PO’s History with who and when. Received units are never cancelled. Neither Receive Parts nor the bulk receive page asks for today’s Delivery status after a short receipt; the rest stays on the PO until it arrives or is cancelled with Cancel. Cancel is also in the Status column of a partly received part on the Tasks Receive tab (S1-R39). On a work-order or part-sale line, the confirmation carries the tick box in S5-R6. A job part with units received and the rest cancelled shows the status Received and Cancelled.
- **FR-145 (SV-13718)** · S5-R6 — On a work-order or part-sale line, the Cancel confirmation (S5-R5) carries one tick box, “The job still needs these \[N\]” (“The job still needs this 1” when \[N\] is 1), ticked by default. Ticked: the job part keeps its quantity and the cancelled quantity goes to the Auth To Order tab. Unticked: the job part’s quantity drops to the quantity received, its price follows at its unit price, and nothing goes to Auth To Order. With nothing received, unticking removes the part from the job, as S5-R20 does, and the PO’s History keeps the ordered, received and cancelled quantities (S5-R11). An inventory PO line shows no tick box. On an invoiced, paid or closed job the part’s quantity can’t change, as today, so the tick box shows ticked and can’t be cleared. Received units and the original purchasing history stay.
- **FR-146 (SV-13718)** · S5-R23 — Deleting a partly received PO line offers Cancel instead of Delete (S5-R5): the received units and their vendor invoice stay, and only the quantity not received is cancelled.
- **FR-147 (SV-13718)** · S5-R25 — On PO detail, a placed line with nothing received has Remove Item, for staff with Vendor and order management › Delete. It asks “Remove this item from the PO?” with Remove Item and Keep. A work-order or part-sale part goes to the tab S1-R29 gives it (Auth To Order for an approved line, and under S5-R24 once the job is Complete, invoiced, paid or closed, or the Receive tab with Require Ordering Parts off, S1-R15) and isn’t placed again by itself, as in S5-R16. An inventory line leaves the PO. The removal is recorded in the PO’s History.
- **FR-148 (SV-13718)** · S5-R24 — On a Complete, invoiced, paid or closed job, where Order is otherwise refused, as today, the quantity Cancel sends to the Auth To Order tab (S5-R6) can be ordered: Order places it. A work-order or part-sale part that comes off its PO after its job is Complete, invoiced, paid or closed, by Delete PO (S5-R14), Remove Item (S5-R25) or Undo Placement (S5-R16), also goes to the Auth To Order tab, and Order places it. On a Complete work order that isn’t invoiced, receiving it works as on that work order today, and until it arrives Create Invoice follows Require Receiving Parts Before Completion, as in S13-R65. A part sale follows S8-R17. On an invoiced, paid or closed job, receiving it follows S13-R59: the part’s cost takes the received cost, and its sell price and the issued invoice don’t change.
- **FR-149 (SV-13718)** · S5-R7 — Deleting a work order works as today: the work order and its PO are deleted, whether or not its parts are on order.
- **FR-150 (SV-13718)** · S5-R20 — Deleting a part, or the job line it is on, from a work order or part sale while the part is on a placed vendor order and not yet received shows a warning first (§8). Staff can then delete it. Its PO line is removed, and the PO too if nothing else is left on it, as today.
- **FR-151 (SV-13718)** · S5-R21 — S5-R20 is an exception to S5-N3. As today, it needs only the right to edit the work order or part sale.
- **FR-152 (SV-13718)** · S5-R22 — A removal under S5-R20 is recorded in the PO’s history and in the job’s Audit Log (S15-R18), with the PO number and vendor.
- **FR-153 (SV-13718)** · S5-R11 — Retain the original ordered quantity, physically received quantity and cancelled quantity separately in the PO’s History, with who cancelled it and when. Received units and their stock/financial history stay unchanged; use the existing Returns flow if those units are sent back. Cancellation does not rewrite the original vendor invoice or automatically create/apply a credit.
- **FR-154 (SV-13718)** · S5-R12 — Remove only cancelled outstanding quantities from delivery waiting. A vendor order leaves delivery-waiting follow-up when every unit it ordered has physically arrived or has been explicitly cancelled; the PO then shows Fulfilled, as today’s PO status does once every line is received. A PO leaves follow-up when all its vendor orders have. Separate invoice, cost and still-needed ordering follow-up remains visible until resolved. This is delivery progress, not financial settlement or a claim that every job has its usable parts. A placed reservation with original order details still missing does not leave follow-up or become complete merely because no part lines have yet been entered; retain its Parts Missing flag until the original details are completed.
- **FR-155 (SV-13718)** · S5-R13 — Staff with Vendor and order management › Delete can delete a whole PO from PO detail ⋮ › Delete PO. A plain confirmation says how many unreceived lines will be removed and that received lines and their vendor invoices stay (§8), with Cancel and Delete PO, as Cancel does (S5-R5). The deletion is recorded in the PO’s History with who and when. Delete PO is new. It is added to PO detail’s existing ⋮, after Expand All Rows and Collapse All Rows, for staff with Vendor and order management › Delete, and isn’t shown on a fully received PO.
- **FR-156 (SV-13718)** · S5-R14 — Delete PO is allowed when the PO has receipts. Received lines and their vendor invoices stay. Only the unreceived lines are removed: work-order and part-sale lines go to the tab S1-R29 gives them (Auth To Order for an approved line, and under S5-R24 once the job is Complete, invoiced, paid or closed, or the Receive tab with Require Ordering Parts off, S1-R15) and aren’t placed again by themselves, as today. Inventory lines leave the PO. A PO with no receipts is removed. For example, deleting PO S2-1057 with a received radiator and two unreceived filters on the placed Napa order keeps the radiator and its Napa vendor invoice and returns the two filters to the Auth To Order tab. A PO that was open on release day follows S15-R31 instead.
- **FR-157 (SV-13718)** · S5-R15 — Deleting a PO is recorded in the PO’s history, in the Purchase Orders list’s Audit Log (S15-R24) and in each affected work order’s or part sale’s Audit Log, with who, when and the lines removed, as other deletes are recorded today.
- **FR-158 (SV-13718)** · S5-R16 — Undo Placement in the Receive bar (S1-R32) opens the Undo Placement dialog for the ticked parts only. It lists them by PO and vendor order and requires a reason (S5-R2). Staff confirm “No order was given to the vendor for these parts.” Confirming returns those lines to Draft on their PO, and work-order and part-sale parts go to the tab S1-R29 gives them. A part on a line that isn’t approved becomes Quoted and leaves Tasks if it has a description, a quantity and a sell price. Otherwise it becomes Requested and shows on the Requested tab (S1-R17). Its line stays on the PO as Draft. With Require Ordering Parts off, an undone part on an approved line or an authorized part sale goes to the Receive tab (S1-R15). The vendor order’s other lines stay placed. Each undo is recorded as Undo Placement is, naming the parts (S5-R2, S15-R18).
- **FR-159 (SV-13718)** · S5-R17 — After a partial undo, the vendor order stays Placed while any of its lines is placed. When its last placed line is undone, the vendor order goes back to Draft.
- **FR-160 (SV-13718)** · S5-R18 — An undone inventory part stays Draft on its inventory PO. It shows on the Inventory tab again only if S2-R20 lists it, with its quantity counted in On draft PO.
- **FR-161 (SV-13718)** · S5-R19 — Undo Placement on Tasks needs the undo permission for each ticked part’s destination (S16-R4, S2-R24). It is disabled unless staff can undo every ticked part.
- **FR-162 (SV-13718)** · S5-N1 — Undo Placement is unavailable once any unit on that vendor order has been received. Other vendor orders on the same PO keep their own Undo Placement. Before that, S5-R1’s confirmation that no order was given is the control.
- **FR-163 (SV-13718)** · S5-N2 — A placed or received PO cannot be discarded as an unused draft.
- **FR-164 (SV-13718)** · S5-N3 — Without Vendor and order management › Delete, staff cannot remove, discard or delete a PO through these actions, except removing an unplaced part from its work-order PO (S16-R2, S16-R4) and deleting a part from the job under S5-R20. Cancel needs only the right to receive the line (S5-R5). Existing job deletion locks remain.
- **FR-165 (SV-13718)** · S5-N4 — Cancellation cannot exceed the still-unreceived balance or be applied to received units. It must not reduce recorded receipts or usable stock, rewrite a vendor invoice, create an automatic vendor credit, or delete a still-required job need.
- **FR-166 (SV-13718)** · S5-N5 — Undo Placement on Tasks is blocked when any unit on a ticked part’s vendor order has been received (S5-N1). Undo Placement is disabled, with S5-N5’s message as its tooltip. Nothing changes.
- **FR-167 (SV-13718)** · S5-N6 — A part that reached the Receive tab by approval alone (S1-R15) can’t be undone from Tasks (S5-R1).
- **FR-168 (SV-13718)** · S5-N7 — If the customer was already credited for a part, receiving its replacement doesn’t let the same sale be credited again (S5-R24).
- **FR-169 (SV-13718)** · S5-E1 — A customer declining work after parts were ordered does not erase the PO. Received goods use the existing return flow when sent back.
- **FR-170 (SV-13718)** · S5-E2 — Ten filters were ordered and six physically received. Staff cancel the four still waiting with Cancel: preserve ten originally ordered, six received and four cancelled. Clear only those four from this PO’s delivery waiting; do not label all ten received or change the six already received. If staff leave “The job still needs these 4” ticked (S5-R6), the job part stays at ten, four go to the Auth To Order tab and the job’s usable readiness stays incomplete; if they untick it, the job part becomes six at its unit price. Existing invoice or cost follow-up remains independently visible.
- **FR-171 (SV-13718)** · S5-E3 — Paid work order S2-1042 has 6 of 10 filters received. Staff choose Cancel: the tick box shows ticked and locked, 4 appear on the Auth To Order tab, and Order places them. Receiving them changes the part’s cost only; the paid invoice doesn’t change.
- **FR-172 (SV-13718)** · S5-E4 — A rotor, quantity 1, is on PO S2-1057 with nothing received; the vendor discontinues it and the customer declines the line. Staff choose Cancel and untick “The job still needs this 1”. The rotor leaves the work order, nothing goes to Auth To Order, and the PO’s History shows 1 ordered, 0 received and 1 cancelled, with who and when.
- **FR-173 (SV-13718)** · S5-R10 — “The change could not be saved. Your entries are kept.” shows with a Try Again button. Keep the last committed purchase and job records; do not report cancellation or undo as completed on failure.

</details>

<a id="story-6"></a>

<details>
<summary>S6 · Receive actual quantities in one flow</summary>

As an employee receiving parts, I want to record the delivery from the page where I started so I can avoid re-entering the vendor and invoice for every PO.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Receive Parts (modal), from Tasks and from a PO, and today’s bulk receive page from the Purchase Orders list; boards 2.3 (Receive on a PO saved as a Draft), 3.1, 3.2, 3.6, 9.2, 9.4, 9.5, 17.12 Receive disabled on an inventory PO with no vendor, 17.13 Qty Ordered on an invoiced or paid work order or part sale (checked against today’s code), 5.8 Vendor changed on Receive Parts, 20.1–20.11 Quick Receive.

**Jira** [SV-13719](https://shopview.atlassian.net/browse/SV-13719)

**Form factor** Desktop-first receiving. Phone/tablet receiving remains out of scope.

Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
- Each line needs its destination’s receiving permission (S16-R20). The receipt covers one vendor at the active location.

- **FR-174 (SV-13719)** · S6-R1 — Receive from any entry point in S6-R25 through the familiar receiving flow with the originating context visible. Receiving from a work order keeps the work order in context. Receive opened from a part on the work order ticks that part and every other part still waiting from the same vendor on that work order, on any line. A part with no vendor ticks only that part. Choosing Receive in Tasks opens Receive Parts directly with only the selected receiving lines ticked, shown first. Staff check the parts, POs and quantities there before saving. On an actual vendor invoice, show one editable Invoice Date, defaulted to today, and save it on that invoice across all covered POs. Keep the vendor invoice date distinct from the physical receipt date. An invoice date in a closed accounting period follows S13-R32.
- **FR-175 (SV-13719)** · S6-R25 — Every Receive entry point opens the same refreshed receive screen: the work order and part sale, PO detail, a row’s Receive button on the Purchase Orders list, the Work Orders list, Tasks and the Complete work order wizard’s receive step. It builds on today’s PO receive page. Opened from a PO, it is titled “Purchase Order \[number\]” and shows the Purchase Order Details card, as today’s PO receive page does. From every other entry point it is titled “Receive Parts”. It opens as a modal over the page staff started from, with Cancel and X to close it. Saving or closing it returns staff to that page, for example the work order, or Tasks. The work-order receive dialog is replaced by it. Receiving selected POs from the Purchase Orders list keeps the bulk receive page as [SV-14242](https://shopview.atlassian.net/browse/SV-14242) updates it this year, with separate Part Number and Description columns and a subtotal, tax and total on each vendor invoice, calculated as in S6-R19, with breadcrumbs in place of its back arrow (S15-R27) and no freight control: staff add freight on the receive screen (S10-R1) or as a carrier invoice (S10-R18). Its vendor invoices follow Story 13: POs from one vendor with the same invoice number save as one vendor invoice (S13-R1). When POs from one vendor on the page have the same invoice number, compared as in S13-R4, they save together as one vendor invoice. Their Invoice dates must match. The vendor invoice’s tax is the sum of their Tax amounts, each worked out as today. For example, Napa invoice 88123 covers S2-1088 with $10.00 tax and I2-1049 with $5.00 tax: one vendor invoice with $15.00 tax. If the dates don’t match, nothing saves for that invoice and the page shows “POs on invoice \[number\] have different invoice dates. Make them match.” Receive this PO on one of them saves all POs with that invoice number. The duplicate checks in S13-R4 and S13-R18 apply here, with the S13-R10 and S13-R19 messages. It behaves the same way from every entry point, including its tab order. The one exception is who can choose a missing vendor (S6-R2). In this PRD, Receive Parts means this screen. On a PO with parts from more than one vendor, a PO-level entry such as a Purchase Orders row opens the modal with Vendor as a choice of the PO’s vendors with parts still to receive, starting with the first. Choosing another vendor shows that vendor’s parts. If staff have entered anything, a confirm asks first and the entries are cleared (§8).
- **FR-176 (SV-13719)** · S6-R26 — The receiving table has these columns: Part Number, Description, Cost, Sell, Qty Ordered, Qty Received and Total, plus Items Per Package when a line has a package size and Freight when freight is split (S10-R6). Under each part’s description, a line shows its destination and PO, for example “S2-1057 · PO S2-1057”. There is no destination column. Staff choose a destination only when a line matches more than one PO or need (S6-R6, S7-R10), in that step. Staff edit a work-order or part-sale line’s part number and description in place (S6-R37).
- **FR-177 (SV-13719)** · S6-R37 — On Receive Parts, staff edit Qty Received, Cost and Sell (S6-R29) on part lines, plus freight, carrier invoices, Tax and vendor charges (S6-R19). On a work-order or part-sale line, staff also edit the part number and description in place, as on the Tasks Receive tab (S1-R43). The change goes to the PO line and the work-order or part-sale line, with the locks in S14-R1. On an inventory line, staff fill in a missing part number (S14-R1). Staff can change Vendor, as on today’s PO receive page. The parts being received move to that vendor, each showing “Moves to \[vendor\] when received.”, and the vendor invoice is saved under it. Parts are added on Tasks (S1-R44) or with Add Part on PO detail (S2-R4, S2-R29). This is the same from every entry point (S6-R25).
- **FR-178 (SV-13719)** · S6-R38 · [Q4](#answer-Q4) — The save button reads “Receive Parts (N)”, N being the ticked lines, or “Save to Saved Invoice (N)” when continuing a saved vendor invoice (S13-N3). While a receipt can’t be saved, the button is disabled and its tooltip says the first thing missing, in this order: “Tick the parts you received.”, “Enter the vendor invoice number.”, “Vendor invoice number can be at most 100 characters.”, “Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number.” when S13-R72 blocks it, or “Enter the invoice date as MM/DD/YYYY.” A number that matches a saved vendor invoice that can take more parts doesn’t disable it; saving asks first (S13-R10).
- **FR-179 (SV-13719)** · S6-R39 — On the bulk receive page, typing a cost fills in the sell price as Receive Parts does (S9-R1, S9-R33). The sell price stays editable for a fixed price.
- **FR-180 (SV-13719)** · S6-R40 — When staff receive fewer than were ordered on a line, Receive Parts offers Cancel on that line for the quantity not received (S5-R5). Left alone, the rest stays on order and the Tasks row shows “1 remaining” (S1-R6).
- **FR-181 (SV-13719)** · S6-R42 · [Q2](#answer-Q2) — Quick Receive, a secondary button on Tasks (S1-R36) and on the Inventory page next to Search, receives parts that arrived with a vendor invoice before any PO was made. It needs Vendor and order management › Create & Edit; others see it disabled with the tooltip “Receiving needs Vendor and order management › Create & Edit.” Staff without See Financial Data can use it too. Cost, Sell Price and Total are hidden from them (S16-R5). A line saved without a cost holds the vendor invoice as Line cost missing until staff with See Financial Data enter the cost with Edit Vendor Invoice (S6-R50, S13-R28, S13-R63).
- **FR-182 (SV-13719)** · S6-R50 · [Q2](#answer-Q2), [Q8](#answer-Q8) — When staff without See Financial Data use Quick Receive, each part line is saved with its cost missing (S13-R28), even if the part has a saved cost. The first cost entered then prices the line from the pricing matrix (S9-R24). This applies only to Quick Receive. Receiving against a PO keeps the PO’s cost, as today (S9-R1).
- **FR-183 (SV-13719)** · S6-R43 — Quick Receive opens an empty receive window like Receive Parts, with Vendor (a search over the vendor list), Vendor Invoice # and Invoice Date, which defaults to today. Quick Receive opens with the cursor in Vendor.
- **FR-184 (SV-13719)** · S6-R44 — + Add Part sits beside + Add Freight and + Record Carrier Invoice. It adds a part line that works like + Add Part on a work order today, with Part Number, Description, Destination, Cost, Sell Price, Qty and Total. + Add Part puts the cursor in the new line’s Part Number. Tab moves through the line’s fields and its delete icon, then to the next line, and after the last line to + Add Part. Typing a cost fills in the Sell Price from the pricing matrix, as on a work order today (S1-R31). Staff can change it.
- **FR-185 (SV-13719)** · S6-R45 · [Q2](#answer-Q2) — Destination starts as Inventory, and staff can choose an open work order or part sale (S13-R9) instead, as on New PO (S3-R23). A work order with more than one line asks “Which line is this part for?” (S3-R27).
- **FR-186 (SV-13719)** · S6-R46 · [Q2](#answer-Q2) — Receive Parts in Quick Receive is disabled until it has a vendor from the list, a Vendor Invoice # of 100 characters or fewer, an Invoice Date as MM/DD/YYYY and at least one part line, each with a part number, a description, a quantity above 0 and a destination from the list, as today. A work-order or part-sale line also needs a Sell Price, as today. For staff without See Financial Data, the Sell Price takes the part’s sell price, or $0.00, as Add Part does today, and the first cost entered prices it (S9-R24). Cost may be left blank. A Cost or Sell Price that is entered must be a number of 0 or more. Its tooltip says what is still needed, as in S6-R38.
- **FR-187 (SV-13719)** · S6-R47 · [Q2](#answer-Q2), [Q3](#answer-Q3) — Receiving puts the parts on POs as New PO would. Inventory parts go on one new inventory PO. Each work-order or part-sale part goes on that job’s PO, or on a new PO numbered like the job. Each PO is placed and received at once, and its History records that Quick Receive created it.
- **FR-188 (SV-13719)** · S6-R48 — Quick Receive saves one vendor invoice for the receipt, under Story 13, with the same totals and hint as Receive Parts (S6-R19).
- **FR-189 (SV-13719)** · S6-R41 — Receive Parts has a Note field. A note saved with a receipt, for example what the driver said about a short delivery, shows with that receipt in the PO’s History.
- **FR-190 (SV-13719)** · S6-R27 — Opening Receive puts the cursor in Vendor Invoice #. Opening **+ Add Freight** or **+ Record Carrier Invoice** puts the cursor in its first field.
- **FR-191 (SV-13719)** · S6-R28 — Vendor tax fills from the vendor’s tax rate and stays editable, as today, so staff can match the vendor’s invoice. The calculated total isn’t editable.
- **FR-192 (SV-13719)** · S6-R29 — On each receiving line, staff edit Qty Received and Cost (S6-R37). Qty Ordered is read-only; staff change it on Tasks or PO detail. Sell shows only on work-order and part-sale lines, to staff with See Financial Data. Staff who can edit the job part can change it; the saved value becomes that part’s sell price. Inventory lines show no Sell, as today. Prices follow S9-R1 on work-order and part-sale lines and S9-R32 on inventory lines.
- **FR-193 (SV-13719)** · S6-R32 — Core and environmental-fee rows on Receive Parts keep today’s behaviour:
    - A core row follows its parent part’s line and shows its status read-only, “OK · returned” or “Not OK · charged”, as today. Staff choose OK or Not OK on the work order, as today.
    - An environmental-fee row can’t be ticked on its own.
    - Neither row gets a freight share (S10-R6).
- **FR-194 (SV-13719)** · S6-R33 — Each vendor invoice has one Due date, calculated from the invoice date and the vendor’s terms, as today. It shows read-only on the vendor invoice page, not on Receive Parts, as today. Changing the invoice date or the vendor recalculates it, as today. For example, an invoice dated December 6 from a vendor on Net 30 terms is due January 5.
- **FR-195 (SV-13719)** · S6-R2 — A vendor invoice is for one vendor. On the Tasks Receive tab, once a part is ticked, other vendors’ parts can’t be ticked. Their tick boxes are disabled with the tooltip “Receive one vendor at a time. Untick the other vendor to pick this one.” Staff enter invoice details once per actual vendor invoice, and each vendor’s invoice number, parts, freight and totals stay separate. Retrying unfinished work preserves saved receipts and quantities. If the vendor is missing on a work-order PO’s selected parts, show Vendor Missing with an Assign Vendor button, which lets staff choose the actual vendor in Receive before saving the receipt. Who can choose it follows today’s permissions for the page Receive was opened from. From a work order, the Complete work order wizard’s receive step, a part sale or the Purchase Orders list, it needs Vendor and order management › Create & Edit, as today. From PO detail or the Work Orders list, as on today’s PO receive page, and from Tasks, anyone who can receive the line can choose it. Staff who can’t choose it see “Needs Vendor and order management › Create & Edit to set the vendor.” on that line and can save the other lines; that line stays on the Receive tab. No role gains or loses a right. Apply the vendor to the selected parts it covers and leave other lines and vendor orders as recorded. In the same receiving flow, select other permitted POs covered by that same vendor invoice at the active location.
- **FR-196 (SV-13719)** · S6-R3 — Outstanding parts and remaining quantities start selected only for the PO or POs chosen for the receipt and the selected vendor. Staff adjust what actually arrived before saving. When a PO has several vendors, receive only the selected vendor’s covered lines on its invoice. Other vendors’ lines remain on the PO for their own receipts. If a single supplier line serves a work order and stock, prefill the matched split and let staff adjust the destinations under S7-R10.
- **FR-197 (SV-13719)** · S6-R4 — Every receiving line shows its destination and PO (S6-R26) and the quantity being received. For an Inventory line, apply the saved receipt quantity once through the existing PO-to-inventory bin allocation. Stock with no PO is received on an inventory PO made first (S6-R15) or with Quick Receive (S6-R42). Use the existing inventory part’s default bin where one exists. A new inventory part with no bin selected gets the received quantity in the location’s default storage bin. Work-order and part-sale lines do not add to inventory bins. When an Inventory part has more than one bin at the active location, staff choose the bin on Receive Parts, not on the bulk receive page. It starts on the part’s default bin. This keeps Multiple Bin Locations (SV-3707) as shipped.
- **FR-198 (SV-13719)** · S6-R5 — Staff can find an existing PO by vendor or part number when the supplier document has no ShopView PO number. Search ignores spaces, hyphens, dots and asterisks in part numbers, and letter case, as today’s search does (saving a part number counts periods, S14-R11), so OF51, of-51 and OF.51 find the same part. Each match shows its saved part number. For example, searching 332.34 or 33234 shows both eligible lines, 332.34 and 33234, and staff pick one under S6-R6.
- **FR-199 (SV-13719)** · S6-R6 — Search suggestions show outstanding ordered parts first, then requested parts on open jobs and part sales. When an invoice line matches more than one PO or need, show every match and require staff to pick one before saving rather than guessing the oldest PO or Inventory.
- **FR-200 (SV-13719)** · S6-R7 — On an editable receipt in Receive Parts, show + Add Freight and + Record Carrier Invoice side by side directly under the parts list. Each opens its own box with Cancel and X. A part on the vendor invoice that isn’t on the receipt is added first on Tasks (S1-R44) or with Add Part on PO detail (S2-R4, S2-R29), then received. An existing linked order line can still be received after its part is retired or renamed. Preserve the linked part identity. Opening or finishing that receipt does not reactivate the part or create a duplicate.
- **FR-201 (SV-13719)** · S6-R9 · [Q17](#answer-Q17) — A short delivery the vendor hasn’t billed leaves the unreceived remainder on its original PO and on the Receive tab until it arrives or is cancelled. When the vendor bills fewer than arrived, staff receive the billed quantity; the rest stays on the Receive tab and is received on the vendor’s later invoice for it. For example, 4 filters arrive and Napa invoice 88300 bills 3: staff receive 3, and the 4th when Napa invoices it. A billed part that hasn’t arrived follows S13-N5. On an open vendor invoice, if the vendor delivers and bills more of the same ordered part than remains on the PO, the line shows “More than ordered: \[N\] ordered originally, \[M\] already received.” Saving asks “Receive more than is on the order?”, so staff confirm the quantity the client accepts. Preserve the original ordered quantity in history. Goods the client did not buy or accept follow S7-R4.
- **FR-202 (SV-13719)** · S6-R10 — After saving a receipt started in Tasks, return directly to the same Tasks tab, filters, search, grouping and list position. Refresh the list to show what is still waiting. Keep unfinished selections available. Show “Receipt saved” with a link to the vendor invoice only if staff can open that vendor invoice (S16-R5).
    - From a PO, return to its detail after a partial receipt with Remaining and Received refreshed. After its final receipt, open Vendor Invoices searched by that PO’s number, with all linked vendor invoices. The Vendor Invoices list has no breadcrumbs (S15-R27); staff reach the PO list from the Parts navigation. Staff who can’t open Vendor Invoices return to the PO’s detail instead.
    - From Work Orders, return to Work Orders. For other entry points, retain the originating context, search, filters and position. Preserve the accounting-attention route under S18-R7 when posting fails.
- **FR-203 (SV-13719)** · S6-R12 — On a later purchase for the same open work order, make the newly ordered parts available to receive. Keep previously received quantities and their vendor invoice history intact. Receive only the newly arrived quantities from the new purchase when those are the parts being delivered.
- **FR-204 (SV-13719)** · S6-R13 — Receive calculates each line total from Qty Received and unit cost, rounded to the nearest cent, half away from zero, as ShopView does today. For example, 7 × $1.23456 = $8.64192 shows $8.64. It totals the lines across all POs on the vendor invoice and adds the vendor tax, freight and vendor charges entered on the receipt (S13-R6). Before saving, staff with See Financial Data can compare this total with the vendor’s invoice (S6-R19).
- **FR-205 (SV-13719)** · S6-R15 — To receive stock with no PO, staff use Quick Receive (S6-R42) or create an inventory PO with New PO, choosing the vendor and Save as Draft when asked (S3-R14), then choose Receive on it. Receive is offered on such a PO even with no lines. Staff add the parts with Add Part on PO detail (S2-R4); no other PO is created. Saving places the PO and receives the parts. The PO’s history records Added to PO and Ordered (S15-R11), and Part History records Received, as today. Quantities and costs are entered once, in Receive Parts. On an inventory PO with no vendor, Receive is disabled on PO detail and the Purchase Orders list, with the tooltip “Choose a vendor for this PO first.”
- **FR-206 (SV-13719)** · S6-R19 · [Q8](#answer-Q8), [Q16](#answer-Q16) — At the bottom of Receive Parts, below the part lines, show Subtotal, Tax, Freight, each vendor charge and Total. ShopView works out Total (S6-R13), and staff can’t type it. Under Total, a grey hint reads “Check this against the total on the vendor invoice.” Staff with See Financial Data and Vendor and order management › Create & Edit at the active location can change Tax so that Total matches the vendor invoice to the cent. Hovering over Tax shows a box, and clicking it lets staff type. Total follows. Subtotal is the sum of the line totals and can’t be typed. The bulk receive page works the same way. None of this changes the work order’s selling price or the customer invoice amount.
- **FR-207 (SV-13719)** · S6-R49 — Subtotal, Tax, Freight, each vendor charge and Total line up in one right-aligned column. A vendor charge’s delete icon sits to the left of its amount.
- **FR-208 (SV-13719)** · S6-R20 · [Q8](#answer-Q8) — Staff with receiving access but without the S6-R19 permissions can save the quantities received. The financial fields stay hidden under S16-R5, or visible but locked for staff with See Financial Data only.
- **FR-209 (SV-13719)** · S6-R21 — Across the Parts purchasing and receiving screens, display ordinary monetary amounts with a dollar sign, comma thousands separators and two decimal places, for example $1,234.50. Omit the CAD or USD label. Receive unit costs follow S6-R22.
- **FR-210 (SV-13719)** · S6-R22 — In Receive Parts, accept unit costs to five decimal places and display all five. For example, $1.23456 remains $1.23456 when staff save and reopen the receipt, and a unit cost of $2 displays as $2.00000. Use the recorded unit cost to calculate the line total under S6-R13, which sets the rounding.
- **FR-211 (SV-13719)** · S6-R36 — A packaged inventory line (today’s Package option, N items per package) works as today. It is ordered, received and billed in packages, and stock counts units (packages × N). The unit cost that updates Avg Cost is the package cost ÷ N. The Inventory tab suggests and orders units; staff who buy by the box use Add Part with Package on PO detail. On order and On draft PO (S2-R9, S2-R20) count a packaged line in units (packages × N).
- **FR-212 (SV-13719)** · S6-N1 — When staff open Receive Parts from Tasks and close it before saving, they return to Tasks with their selection intact so they can change it. This records no receipt, stock movement or vendor invoice. Saving receives only checked lines. Retrying must not receive the same units twice.
- **NFR-007 (SV-13719)** · S6-N2 · NFR from PRD — The same receipt does not span different vendors or locations.
- **FR-213 (SV-13719)** · S6-E1 — Inventory and work-order lines can arrive on one invoice without first putting job parts into general shelf stock.
- **FR-214 (SV-13719)** · S6-E2 — If an entry-point context no longer matches the selected vendor or location, staff see “This receipt no longer matches the vendor or location you started from.” and must resolve it before saving rather than silently reassigning the parts.
- **FR-215 (SV-13719)** · S6-E3 — A pre-release PO contains Northline and Valley Diesel parts. Receiving a Northline invoice records only its covered Northline quantities against the original PO number. Valley’s lines, original quantities and history remain unchanged until their own permitted receipt. Keep the legacy PO intact and leave every other legacy line’s follow-up state as recorded.
- **FR-216 (SV-13719)** · S6-E4 — Napa delivers a radiator for work order S2-1042 in the morning. The client later orders a hose using PO S2-1042 and records a separate purchase. Staff receive only the hose when it arrives. The radiator remains received and any existing radiator vendor invoice stays intact.
- **FR-217 (SV-13719)** · S6-E5 — The client ordered a radiator and hose together for work order S2-1057, but the placed PO lists only the radiator. When both arrive on one invoice, an authorized receiver confirms the hose belonged to the original order, adds it to the placed PO and receives both on the same vendor invoice. The history records who added the hose and when, with the original placement event intact.
- **FR-218 (SV-13719)** · S6-E6 — Napa delivers a $400 radiator for work order S2-1057 and six $10 oil filters bought for inventory on one $460 invoice before tax. The radiator is on its work-order PO and there is no inventory PO for the filters. Staff create an inventory PO for Napa with New PO, save it as a Draft (S3-R14), add the six filters with Add Part (S6-R15), then receive both POs together in Receive Parts. The same $460 vendor invoice links both POs.
- **FR-219 (SV-13719)** · S6-E7 — Napa delivers a $400 radiator for work order S2-1057 and $150 brake pads for part sale P2-1062 on one $550 invoice before tax. The pads aren’t on a PO yet. Staff order the pads from the part sale or Tasks first, then receive the radiator and the pads together in Receive Parts. The same $550 vendor invoice links both POs.
- **FR-220 (SV-13719)** · S6-E8 · [Q4](#answer-Q4) — Napa sends one $600 invoice for a $400 radiator, $150 brake pads and a $50 hose whose job staff can’t yet identify. Staff receive the radiator and pads, and Total shows $550.00. When staff confirm work order S2-1070 needs the hose, they add and order it there, then receive it on the same vendor invoice with Continue Receiving (S13-R5). Total then shows the printed $600.00.
- **FR-221 (SV-13719)** · S6-E11 — A customer approves a vendor-sourced hose on a work order with Require Ordering Parts off. The hose moves to the Receive tab on the job’s PO even though the supplier is blank. When it arrives with a Napa invoice, staff open Receive, see Vendor Missing, select Napa for the hose and save it on the existing work-order PO. Other vendors’ lines stay unchanged.
- **FR-222 (SV-13719)** · S6-R11 — “The receipt could not be saved. Your entries are kept.” shows as a toast with a Try Again button. Preserve entered quantities, matches and invoice details. If availability changes, offer Refresh. Show the latest permitted details and keep what staff entered so they can review the changes before saving. Refresh does not save the receipt.

</details>

<a id="story-7"></a>

<details>
<summary>S7 · Track delivery problems and corrections</summary>

As a parts person, I want to record problems with delivered parts and resolve their disposition so I can avoid losing shortages or parts for the wrong shop.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · board 7.1 (damaged part received, then returned); Returns › Credits as today, boards 14.1, 14.3–14.5.

**Jira** [SV-13720](https://shopview.atlassian.net/browse/SV-13720)

**Form factor** Desktop-first receiving; issue visibility on existing technician/work-order surfaces remains mobile-optimized.

Phone: later for Tasks and receiving; existing work-order screens apply these rules on every screen size.
- The user can receive through the current entry point; returns retain their existing permissions.
- A failed return or credit save shows the existing Returns flow’s message, as today. A failed receipt save follows S6-R11.

- **FR-223 (SV-13720)** · S7-R4 — An unordered or wrong part delivered to this shop, including goods meant for another shop, isn’t received. Staff sort it out with the vendor, as today.
- **FR-224 (SV-13720)** · S7-R5 — Keeping a misdelivered part requires explicit vendor authorization; a staff preference to keep it is insufficient. An authorization or resolution note alone does not purchase or receive the goods: any subsequent acquisition/receiving must be a separate deliberate permitted action with its destination and financial details.
- **FR-225 (SV-13720)** · S7-R8 — Staff start a return from the original vendor invoice, not from the PO. Create Return on the vendor invoice opens today’s Create Return page, with the same layout and fields and the breadcrumbs in S15-R27. The vendor comes from that vendor invoice and is locked. Its inventory lines are listed, and only those lines can be chosen. Its work-order and part-sale lines are returned from their work order or part sale, as today, and the page links to each of them. A vendor credit starts the same way on today’s Create Credit page. Starting from Returns works as today.
- **FR-226 (SV-13720)** · S7-R19 — Create Return and Create Credit are buttons on the page of an original vendor invoice with part lines, except a carrier invoice. They are grey and sit at the top right, beside the blue Edit Vendor Invoice (S13-R16). They show to staff who can open today’s Create Return and Create Credit pages.
- **FR-227 (SV-13720)** · S7-R9 — Recording a return or credit leaves the original vendor invoice unchanged. The vendor credit is a separate record that names the vendor invoice it started from and the line it credits. Today a return or credit made on the Create Return or Create Credit page doesn’t name a vendor invoice.
- **FR-228 (SV-13720)** · S7-R17 — A core return is linked to the vendor invoice the core came on. Returning a work-order part in full creates its core return automatically and puts both on the same vendor credit, as today.
- **FR-229 (SV-13720)** · S7-R10 — A job-assignment correction requires the new destination’s ordering permission at the active location (S16-R4). It retains the original PO and vendor invoice and records the old/new destination, actor and time. Financial document locks remain. For a single supplier line matching multiple destinations, prefill each matched quantity in Receive and let staff adjust the split before saving. Preserve one supplier line and vendor invoice. Ten filters matched six to a job and four to stock may be changed to five and five. Compare the total delivered now with the combined quantity still outstanding on those matched orders. Confirm any excess under S6-R9.
- **FR-230 (SV-13720)** · S7-R18 — Moving, splitting or reassigning a line to another job keeps it on its original vendor order and PO. The new job then lists that PO among its POs (S13-R8).
- **FR-231 (SV-13720)** · S7-R12 — A physical return and a price-only supplier credit are distinct. A physical return changes the returned quantity once; a price-only credit adjusts value without another physical movement.
- **FR-232 (SV-13720)** · S7-R13 — Recording a supplier credit after a physical return does not deduct the same quantity again. Cost and quantity corrections are traceable to their original receipt, return and vendor invoice.
- **FR-233 (SV-13720)** · S7-R14 — A credit against an already paid vendor invoice can remain available for an authorized later application or refund through the established accounting route; the original vendor invoice remains intact. List it on Returns › Credits as an unapplied credit.
- **FR-234 (SV-13720)** · S7-R16 — A damaged part is received like any other part and returned through the existing Returns flow, as today. Receive has no damaged-part entry.
- **FR-235 (SV-13720)** · S7-N4 — Recording a credit does not automatically apply it to another vendor invoice, issue a refund or satisfy a still-required usable replacement.
- **FR-236 (SV-13720)** · S7-N5 — Goods delivered to the wrong shop create no receipt, stock movement, work-order allocation or vendor invoice.
- **FR-237 (SV-13720)** · S7-E1 — A partial return does not imply all parts on the PO were returned. Retain distinct receipt, return and credit records.
- **FR-238 (SV-13720)** · S7-E3 — A price-only credit for goods the client keeps adjusts the financial value without reducing physical quantity. A partial physical return adjusts only the units actually returned.

</details>

<a id="story-8"></a>

<details>
<summary>S8 · Receive when a packing slip comes before the vendor invoice</summary>

As an employee receiving parts, I want to finish the job when supplier paperwork arrives later so I can keep outstanding receiving visible and preserve the existing controlled invoice exception.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › work order record (Complete) and the part sale; boards 6.1, 6.2, 10.7 Complete follows Require Receiving Parts Before Completion.

**Jira** [SV-13721](https://shopview.atlassian.net/browse/SV-13721)

**Form factor** Desktop-first receiving and financial completion.

Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
- The service work order or part sale has vendor parts waiting to receive. On a service work order, only staff with the existing Work orders › Receive later permission can use the exception.
- Receive Later and Create Invoice keep their existing messages. A failed receipt save follows S6-R11.

- **FR-239 (SV-13721)** · S8-R1 — If staff have only a packing slip, keep the parts on the Receive tab until the vendor invoice arrives.
- **FR-240 (SV-13721)** · S8-R2 — Allow a technician to complete the work line while the supplier receipt is outstanding.
- **FR-241 (SV-13721)** · S8-R3 — Once supplier paperwork arrives, receive the actual quantities once in the usual flow.
- **FR-242 (SV-13721)** · S8-R4 — For service work orders, follow Require Receiving Parts Before Completion. When on, an outstanding vendor receipt blocks work-order completion, review and customer invoicing unless staff receive the part or an employee with Work orders › Receive later uses the existing exception. A technician can still complete the job line under S8-R2. The exception leaves the supplier receipt and vendor invoice outstanding. In Tasks, mark deferred parts Awaiting Vendor Invoice on the Receive tab under S1-R5.
- **FR-243 (SV-13721)** · S8-R6 — Distinguish an unknown supplier cost from a supplier-confirmed no-charge amount. An unknown unit cost shows blank. A vendor-confirmed no-charge cost shows $0.00.
- **FR-244 (SV-13721)** · S8-R7 — A receiver without financial access cannot see or change restricted supplier or customer amounts.
- **FR-245 (SV-13721)** · S8-R16 — When Require Receiving Parts Before Completion is off, an outstanding vendor receipt does not block completing the service work order or invoicing the customer. The receipt stays outstanding for staff to record when the vendor invoice arrives.
- **FR-246 (SV-13721)** · S8-R17 · [Q9](#answer-Q9) — Keep the existing part-sale flow for vendor parts. As today, an outstanding vendor receipt doesn’t stop staff from creating the customer invoice from Finance once the sale is Complete. When the vendor invoice arrives, staff receive the parts with Receive on the part sale, or on its PO in Parts › Purchase Orders (S6-R25). Enter the vendor invoice number and save the receipt. Staff can still receive outstanding parts after the sale is invoiced or paid (S9-R36). Require Ordering Parts applies to part sales too: with it off, a part sale’s vendor parts skip Order (S1-R15). Today it applies only to work orders. Require Receiving Parts Before Completion applies only to work orders, and part sales otherwise keep today’s flow.
- **FR-247 (SV-13721)** · S8-N1 — A packing slip does not change the received quantity or create a supplier payable.
- **FR-248 (SV-13721)** · S8-N2 — Receiving permission does not grant authority to use the customer invoicing exception.
- **FR-249 (SV-13721)** · S8-N3 — A quote estimate or undocumented amount must not become the final supplier cost.
- **FR-250 (SV-13721)** · S8-N4 — The service work order’s Receive Later exception is unavailable on the part-sale path. A part sale doesn’t need it (S8-R17).
- **FR-251 (SV-13721)** · S8-E1 — A technician can complete a work line while the part remains Awaiting. Where receipt is required for customer invoicing, authorized staff can use Receive Later.
- **FR-252 (SV-13721)** · S8-E2 — When the vendor invoice arrives after Receive Later, its covered parts are received once against the existing PO and its history.
- **FR-253 (SV-13721)** · S8-E4 — An approved part sale has one vendor part Awaiting and the client has only a packing slip. Once the sale is Complete, Finance enables Create Invoice, as today, and the part stays on the Receive tab. Staff receive the part on its PO when the vendor invoice arrives, even if the sale has been invoiced (S9-R36).

</details>

<a id="story-9"></a>

<details>
<summary>S9 · Price parts at receipt and complete missing costs</summary>

As a service advisor, I want to record real costs and see when receiving changes a customer price, so I can keep billing moving and margins honest.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Receive Parts and Vendor Invoices; boards 1.10 sell price on Requested, 4.2, 4.3, 17.10 Receive cost notices, 17.5 closed-period correction waiting for confirmation, 17.6 Discard Correction.

**Jira** [SV-13722](https://shopview.atlassian.net/browse/SV-13722); task [SV-13868](https://shopview.atlassian.net/browse/SV-13868)

**Form factor** Mobile-optimized for existing work-order invoicing surfaces; detailed receiving remains desktop-first.

Phone: later for Tasks and receiving; existing work-order screens apply these rules on every screen size.
- Existing cost, pricing and customer-invoicing permissions apply; issuing an invoice does not itself grant cost-edit rights.
- A failed receipt save follows S6-R11. A correction that fails to post follows S17-R7 or S18-R7.

- **FR-254 (SV-13722)** · S9-R1 · [Q8](#answer-Q8) — When a work-order or part-sale line is received at a new cost, its selling price changes automatically to keep the line’s own margin, as today. The new price is the new cost × the current price ÷ the previous cost, rounded to the cent with half a cent rounding up. The new cost has no freight share (S9-R29). Staff without See Financial Data receive at the PO’s cost, as today, so their receipt doesn’t change an existing price. The customer isn’t asked to approve again. For example, a line with a $60.00 cost and a $90.00 price, received at $66, becomes $99.00. A line with no price takes the pricing matrix price at its first cost (S9-R2). Once Tiered Pricing is released, a tier-priced line takes its new tier price instead ([Tiered Pricing](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=938213378) TP-S11-R9).
- **FR-255 (SV-13722)** · S9-R29 — Selling prices are worked out from the part cost without any freight share, whether or not Charge freight to customers is ticked (S10-R10). The customer pays freight only on the Freight line (S11-R20).
- **FR-256 (SV-13722)** · S9-R20 · [Q8](#answer-Q8) · [Q13](#answer-Q13) — A Manual (overridden) price reprices under S9-R1, as today. A part with a Fixed Sell Price keeps its price, as today. On a Fixed Line Total line, the part price and the line total both stay the same and only the cost changes, and a part with no price yet stays unpriced ([Q13](#answer-Q13), following Tiered Pricing). On a Fixed Labor line, the part price reprices and the line total changes with it, as today. For example, $200.00 of Fixed Labor with a $90.00 part that reprices to $99.00 totals $299.00. A part received at $0.00 keeps its price (Tiered Pricing TP-S11-R9). A blank (unknown) cost never reprices a line (S9-N3). A later authorized selling-price override remains a separate action recorded under S9-R15.
- **FR-257 (SV-13722)** · S9-R30 — On an invoiced or paid service work order, a receipt can’t change a part’s filled cost, as today. A part reordered under S5-R24 is the exception: it takes its received cost, and its sell price and the issued invoice don’t change (S13-R59). Receive shows that cost read-only, with the note “Read-only: its work order is invoiced or paid.” A receipt that would change it is refused with today’s message (§8), and nothing in the receipt saves. A receipt at the line’s existing cost saves. A part with no cost yet, or a $0.00 cost, takes its first cost. If that part has no price, it takes the pricing matrix price at its first cost, as today (S9-R2), and the work order shows the new price. A part that already has a price keeps it. The issued customer invoice and payments don’t change (S9-R9). An invoiced or paid part sale follows S9-R36. A part returned to the Receive tab under S13-R59 follows S13-R59. From Tiered Pricing’s release, that first-cost price follows Tiered Pricing TP-S11-R9.
- **FR-258 (SV-13722)** · S9-R36 — An invoiced or paid part sale can receive its outstanding parts. The receipt updates stock and the vendor invoice, and the part’s cost takes the received cost (S9-R33). Its sell prices never change, so S9-R1 doesn’t apply, and its issued invoice and payments stay as they are (S9-R9). Today ShopView refuses this receipt.
- **FR-259 (SV-13722)** · S9-R21 — S9-R1, S9-R2 and Story 11’s customer freight don’t apply to Internal or No Charge work orders, or to a no-charge line on a billable work order, as [Internal Work Orders](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=942243841) defines them (SV-11665). This applies once Internal Work Orders is released; until then there are no Internal or No Charge work orders.
- **FR-260 (SV-13722)** · S9-R32 — Receiving an inventory line works as today, except for its cost. Staff with See Financial Data can edit its unit cost on Receive whether it is $0.00, blank or already filled in from the PO; today only a $0.00 or blank cost can be edited (SV-13868). For example, filters ordered on PO I2-2001 at $8.00 that Napa bills at $8.50 are received at $8.50. A part added for stock on a PO with no cost takes the cost staff type on Receive (S6-R15). The received cost updates the part’s Avg Cost. Stock received with a blank cost goes into Avg Cost at $0.00, as today. When the cost is entered, the Avg Cost of units still in stock is recalculated, and units already used keep $0.00. The sell price follows the part category’s pricing matrix, or the default matrix if the part has no category, with no prompt. A part with a Fixed Sell Price keeps its sell price. The PO line takes the received cost, as today; PO history keeps the ordered cost (S15-R3). This applies on today’s bulk receive page too.
- **FR-261 (SV-13722)** · S9-R33 — On a work-order or part-sale line, the cost entered on Receive Parts becomes the part’s cost. Staff with See Financial Data can edit it on Receive whether or not it is already filled in, as today; on an invoiced or paid service work order, a filled cost can’t be edited (S9-R30). The sell price then follows S9-R1. For example, a line with a $60.00 cost and a $90.00 price received at $66 shows a $66.00 cost, a $99.00 price and the same 33.3% margin. When a line is received over several receipts at different unit costs, each receipt adds its own part to the work order at its own cost, as today. The line’s selling price follows the latest receipt under S9-R1 and applies to every part already received on that line, as today (not on an invoiced or paid work order or part sale; S9-R30, S9-R36). Each part keeps its own cost, so its margin differs. For example, 2 received at $10.00 and 2 at $12.00 on a $10.00 / $15.00 line give $10.00 / $18.00 and $12.00 / $18.00.
- **FR-262 (SV-13722)** · S9-R34 — When a received unit cost becomes a work-order or part-sale part’s cost (S9-R33), it is rounded to two decimals, half away from zero. For example, $1.23456 becomes $1.23.
- **FR-263 (SV-13722)** · S9-R2 · [Q8](#answer-Q8) — For a new part’s initial suggested selling price, use the pricing matrix (Settings › Pricing) at the part cost, as today, without any freight share (S9-R29). Once Tiered Pricing is released, use the work order’s tier instead (Tiered Pricing TP-S10-R1). Fill a blank selling price on an unquoted draft when the actual cost and applicable matrix are available. Until Tiered Pricing is released, a price typed before the part had a cost keeps its price when its first cost arrives, as today. From Tiered Pricing’s release, a first cost prices the part by the work order’s tier, a typed price included (Tiered Pricing TP-S11-R9). Show the suggestion to staff with See Financial Data (S16-R5) and let the advisor choose whether to change the draft before quoting.
- **FR-264 (SV-13722)** · S9-R3 — Job cost, part cost and margin reports include no vendor freight. Vendor freight is tracked in the Freight account (S10-R16). A customer Freight line counts where reports count fees today (S11-R21).
- **FR-265 (SV-13722)** · S9-R4 — Freight allocation alone does not recalculate an existing stock selling price. Existing fixed-price and permitted deliberate price-change rules remain.
- **FR-266 (SV-13722)** · S9-R8 — Where cost is missing, affected amounts and margins show Cost Pending (S9-R14).
- **FR-267 (SV-13722)** · S9-R9 — Later actual supplier-cost recording preserves the issued customer invoice and payments; it does not silently edit or reverse a locked customer document.
- **FR-268 (SV-13722)** · S9-R12 — When staff correct an actual supplier cost, apply the confirmed treatment to the relevant inventory or job cost and profitability reporting. Preserve issued customer documents and payments. In an open accounting period, staff with See Financial Data and Vendor and order management › Create & Edit at that location can post the supplier cost adjustment. It posts once the other holds in S13-R23 clear. Units already used keep their cost; the correction updates the receipt and the Avg Cost of units still in stock, as a vendor invoice-line cost edit does today. Apply S9-R13 for closed periods.
- **FR-269 (SV-13722)** · S9-R18 · [Q4](#answer-Q4) — While a vendor invoice is unpaid and in an open period, posted or not, staff with Vendor and order management › Create & Edit and See Financial Data can change a line’s unit cost and Qty Received without approval (S13-R61). Qty Received changes the vendor invoice amount, stock and job cost. A partially paid vendor invoice counts as paid, as today. Once it is paid or partly paid, or its period is closed, a change to a line’s unit cost or Qty Received is a correction under S13-R16, made by staff with the permissions in S9-R12. For example, Sam swaps the pads and filters unit costs entered on the wrong lines of this morning’s Napa vendor invoice, with no approval; the total doesn’t change.
- **FR-270 (SV-13722)** · S9-R25 — Vendor invoices saved before release export as today. A posted one is corrected under S9-R18. Where today’s work-order receiving saved one vendor invoice per PO under the same vendor invoice number, those vendor invoices stay separate records with their numbers; nothing is merged at release. The S13-R4 check runs only when a vendor invoice number or vendor is entered or changed, so editing one of them without changing its number or vendor saves. Continue Receiving on one of them adds to that vendor invoice only. Search lists each of them (S13-R15). A new receipt that matches more than one of them is added to the most recent one that can still take parts (S13-R72), and the confirmation names its PO, for example “Vendor invoice 88412 from Napa (PO S2-1042) already exists. These parts will be added to it.” (S13-R10). If none of them can, the receipt is blocked (S13-R72).
- **FR-271 (SV-13722)** · S9-R24 · [Q8](#answer-Q8) — A unit cost corrected after receipt, on an unpaid vendor invoice or later, doesn’t reprice the line; it keeps its selling price (Tiered Pricing TP-S11-R10). A cost mistyped at receipt reprices the line under S9-R1; staff fix the price with an override (S9-R15). A cost entered later on a line saved without one (S6-R42) is its first cost, so a line with no price takes the pricing matrix price (S9-R1). A Quick Receive line saved with its cost missing (S6-R50) also takes the pricing matrix price at its first cost, even when it holds the part’s sell price or $0.00. A part with a Fixed Sell Price keeps its price (S9-R20).
- **FR-272 (SV-13722)** · S9-R13 · [Q4](#answer-Q4) — A correction affecting a closed period is dated in the first open period (Fiscal Period Closure FPC-S2-R1). It is held until staff with the S9-R12 permissions at the vendor invoice’s location choose Confirm Correction on it; then it posts like any other correction (S9-R12). While it is held, staff with the S9-R12 permissions can choose Discard Correction instead; the vendor invoice goes back to how it was, and its history records who discarded it and when. Discard Correction asks for confirmation first (§8). A held correction doesn’t change Avg Cost, job cost or stock until it’s confirmed. This hold applies to Accounting Hub clients with Fiscal Period Closure live; QuickBooks clients get no closed-period hold.
- **FR-273 (SV-13722)** · S9-R14 — In existing affected cost/profit reports, keep the job or sale and known revenue visible under existing financial access. Where an item has no reliable cost, show Cost Pending for its profit and margin instead of a completed numeric result based on a guessed zero cost. Affected summaries retain a clear incomplete-cost indication and must not silently treat unknown costs as zero or label incomplete profit as final. This display rule does not block receiving/invoicing, remove revenue, add a new report or change the applicable valuation/tax policy.
- **FR-274 (SV-13722)** · S9-R15 — In the work order’s history, show each selling-price override to staff with the applicable history and financial access. Record the original matrix selling price, the override price, who made the change and when. This history entry is informational and requires no separate approval.
- **FR-275 (SV-13722)** · S9-N1 — Do not block this customer’s invoice because unrelated jobs or stock on the same PO lack costs.
- **FR-276 (SV-13722)** · S9-N2 — Invoicing a customer while a part cost is pending shows no supplier cost to staff without See Financial Data and doesn’t unlock a locked customer document.
- **FR-277 (SV-13722)** · S9-N3 — Do not report an unknown-cost part as full revenue being profit, silently substitute zero, hide the underlying sale/revenue to conceal the missing cost, or expose financial data without the existing permission. Confirmed zero cost remains distinct from an unknown blank; this rule does not turn a genuine supported zero into missing data.
- **FR-278 (SV-13722)** · S9-E1 — A $100 part with no price yet and a $10 split freight share keeps a $100.00 cost. With a matrix of cost × 1.5, its first price is $150.00 (S9-R2), and its Freight column shows $10.00. The matrix is an example, not a new pricing rule.
- **FR-279 (SV-13722)** · S9-E2 · [Q13](#answer-Q13) — A line with a $60.00 cost and a $90.00 price is received at $66 and becomes $99.00. A Manual price of $95.00 on the same cost becomes $104.50. A part with a Fixed Sell Price of $120.00 stays $120.00. On a $250.00 Fixed Line Total line, the part price and the $250.00 total both stay the same ([Q13](#answer-Q13)).
- **FR-280 (SV-13722)** · S9-E3 — If Accounting confirms under S9-R12 that an $80 cost on a paid vendor invoice must be corrected to $93, update the inventory or job cost by $13. The line keeps its selling price, because a correction under S9-R12 doesn’t reprice it (Tiered Pricing TP-S11-R10). The issued invoice and payment stay unchanged. A matching $80 invoice simply confirms the existing amount. A line received with a blank cost is priced by its first cost as S9-R2 describes; that first cost isn’t a correction.
- **FR-281 (SV-13722)** · S9-E4 — A part sale has $200 of known revenue but no reliable part cost. Keep the $200 revenue visible to permitted staff and show Cost Pending for its unknown profit/margin rather than $200 profit. Once a supported amount is available, show the resulting profit and margin, without changing the issued customer invoice or payment.

</details>

<a id="story-10"></a>

<details>
<summary>S10 · Enter vendor and carrier freight on Receive</summary>

As an employee recording a vendor invoice, I want to record freight where I enter the vendor invoice so I can keep the supplier document intact and track freight spend in one account.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Receive Parts (+ Add Freight, Split evenly, + Record Carrier Invoice) and Parts › Vendors; boards 4.1, 4.4 Freight account row on the QuickBooks page, 5.1, 5.2, 5.3 Vendor Invoices › Record Carrier Invoice, 5.6 and 5.7 the Carrier search, 18.1–18.9 Vendors.

**Jira** [SV-13723](https://shopview.atlassian.net/browse/SV-13723)

**Form factor** Desktop-first receiving.

Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
- Staff have the existing receiving and applicable financial permissions. Account mappings and tax treatment follow the client’s accountant-confirmed policy.
- A failed carrier invoice save follows S10-R3. A failed receipt save follows S6-R11. A missing Freight account follows S18-R5 and S18-R12.

- **FR-282 (SV-13723)** · S10-R1 — Enter the vendor freight amount in the existing Receive flow. The vendor invoice shows its parts and freight as the vendor charged them. On a new receipt, + Add Freight (S6-R7) sits under the parts list. Staff can save a receipt with no freight without opening it. + Add Freight opens a box with Vendor Freight Amount, Split evenly or Don’t split, and Charge freight to customers (S11-R1). Its buttons are Cancel and Add Freight; Add Freight is disabled until the amount is more than $0.00. After Add Freight, the receipt summary shows a Freight row. + Add Freight reopens the box with the amount entered, and Cancel or X removes it. A receipt that already has freight opens with it shown.
- **FR-283 (SV-13723)** · S10-R17 — Entering freight, choosing the split, ticking Charge freight to customers and Record carrier invoice need See Financial Data and Vendor and order management › Create & Edit at the location. Others don’t see **+ Add Freight** or **+ Record Carrier Invoice**.
- **FR-284 (SV-13723)** · S10-R2 · [Q1](#answer-Q1) — Staff choose once per receipt: Split evenly, ticked by default, or Don’t split. Show the choice beside the freight amount. Split evenly follows S10-R6. Either choice posts the full freight charge to the Freight account (S10-R16).
- **FR-285 (SV-13723)** · S10-R3 — When a carrier sends its own freight vendor invoice, record a separate payable under that carrier. Staff receive it like any vendor invoice. The Record Carrier Invoice box has Carrier (S10-R26), Invoice number, Invoice date and Subtotal. ShopView adds the carrier’s default tax; there is no tax field. Save Carrier Invoice is disabled until the invoice number and a subtotal above $0.00 are entered. From Receive Parts, staff with the S10-R17 permissions can select **+ Record Carrier Invoice**, beside + Add Freight under the parts list. Save Carrier Invoice and Cancel both return staff to the same open parts receipt with all entries intact. If the save fails, show “The carrier invoice could not be saved. Your entries are kept.” with a Try Again button and keep the carrier entries. Cancel closes the carrier form without creating a carrier payable. The client’s accountant configures the freight account mappings and applicable tax rules for carrier invoices.
- **FR-286 (SV-13723)** · S10-R25 — Carriers are vendors. Staff add a carrier with New Vendor on today’s Vendors page, which is unchanged.
- **FR-287 (SV-13723)** · S10-R26 — The Carrier field in Record Carrier Invoice searches the whole vendor list. It starts empty, and staff must choose a vendor from the list.
- **FR-288 (SV-13723)** · S10-R18 — Staff can also record a carrier invoice from Vendor Invoices › Record Carrier Invoice, with the same fields and save-failure message. Save Carrier Invoice and Cancel both return staff to the Vendor Invoices list with its search and filters kept. Record Carrier Invoice needs the same permissions as on Receive (S10-R17); others don’t see it.
- **FR-289 (SV-13723)** · S10-R4 — A carrier invoice isn’t linked to work orders, part sales or POs. It posts to the mapped freight account. Preserve the carrier’s invoice information and freight cost.
- **FR-290 (SV-13723)** · S10-R6 · [Q1](#answer-Q1) — Split evenly gives each covered part line an equal share of the supplier freight charge, whatever its value or quantity. Show each line’s share in a Freight column in the receiving table (S6-R26). If the split leaves a cent over or short, the first line in the receiving table’s order (the order parts were added) takes it. The split is set when the receipt is first saved. Lines added later by Continue Receiving carry no freight share. An edit doesn’t re-split. Keep each share traceable to its line and the original charge. Put a new Freight account setting in Accounting settings for Accounting Hub clients. For QuickBooks clients, add a Freight account row beside Cost of Parts in the Accounts section of Administration › Integrations › QuickBooks, under its ShopView Accounts and QuickBooks Accounts headings. That section is always shown, not behind Advanced mapping, as today. Every freight line on any vendor invoice, including a carrier invoice, exports to that account.
- **FR-291 (SV-13723)** · S10-R19 — The Freight column shows a line’s freight share. The share isn’t added to the line’s unit cost or Total. For example, a $20.00 part with a $2.00 share keeps a $20.00 unit cost and a $20.00 Total.
- **FR-292 (SV-13723)** · S10-R7 · [Q1](#answer-Q1) — Account for the full applicable supplier freight cost at the supported currency precision. With Split evenly, the shares add up to the supplier freight cost. Preserve the original vendor invoice amounts and applicable taxes.
- **FR-293 (SV-13723)** · S10-R10 — With Split evenly, each line’s share is for display and tracing only. It doesn’t add to the line’s cost, inventory value, job cost or Avg Cost (S9-R32).
- **FR-294 (SV-13723)** · S10-R16 — Whether staff choose Split evenly or Don’t split, the whole vendor freight charge posts to the Freight account (S10-R6), so the client can track freight spend. Charging freight to customers, or not, leaves that posting unchanged (S11-R3).
- **FR-295 (SV-13723)** · S10-N1 — Splitting freight doesn’t change the supplier’s invoice line amounts.
- **FR-296 (SV-13723)** · S10-N2 — A separate carrier charge does not change the parts vendor’s payable.
- **FR-297 (SV-13723)** · S10-N3 — Supplier freight accounting does not grant access to customer pricing or change an issued customer invoice.
- **FR-298 (SV-13723)** · S10-E1 — Five inventory part lines cost $20 each and the supplier charges $10 freight. The vendor invoice shows $100 parts and $10 freight. Split evenly, each line shows a $2 share, and each part keeps its $20 cost and Avg Cost. For a mixed delivery with three job lines, two stock lines and $30 of shared freight, each line shows $6. The full $30 posts to the Freight account; job cost and inventory value don’t change. The vendor invoice still shows the original $30 freight charge.
- **FR-299 (SV-13723)** · S10-E2 — Napa bills the parts on Monday and Purolator bills $30 for freight on Wednesday. Staff record one Purolator payable like any vendor invoice. Napa’s payable stays intact.

</details>

<a id="story-11"></a>

<details>
<summary>S11 · Show work-order freight and vendor extras</summary>

As a service advisor, I want to see and manage a separate freight line on the affected work order so I can record freight accurately.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Work Orders (Freight line); boards 4.2, 4.3.

**Jira** [SV-13724](https://shopview.atlassian.net/browse/SV-13724)

**Form factor** Desktop-first receiving; permitted customer charge actions keep existing work-order behavior.

Phone: same as desktop.
- The vendor invoice identifies its supplier charges and related jobs/part sales. Existing customer-document and pricing permissions/locks apply.
- A covered job that can’t be edited follows S11-R20. A failed receipt save follows S6-R11.

- **FR-300 (SV-13724)** · S11-R1 · [Q1](#answer-Q1) — In Receive, when staff with the S10-R17 permissions split a positive Vendor Freight Amount evenly (S10-R2), show a **Charge freight to customers** checkbox beside it, off by default. Internal and No Charge work orders get no customer freight (S9-R21). Preserve existing pricing permissions and issued customer documents.
- **FR-301 (SV-13724)** · S11-R20 · [Q1](#answer-Q1) — When the box is ticked, saving the receipt adds a Freight line to each covered, editable work order or part sale. The line equals the sum of that job’s line shares (S10-R6). A job has one Freight line. A later receipt adds its share to it, and the Audit Log shows the old and new amounts. If a covered job can’t be edited, save the receipt and show “Freight not added to \[job\]: it’s invoiced.” Staff change or remove it with the Freight row’s ⋮ (S11-R25). On a job not yet invoiced, a vendor credit for freight takes the credited amount off it, and the line is removed when nothing is left.
- **FR-302 (SV-13724)** · S11-R21 — The Freight line is its own line type on the work order, separate from fees and adjustments. It has a Taxable setting, ticked by default, and is taxed at the work order’s rate when ticked. Staff change it with Edit Freight (S11-R25). An unticked Freight line shows Not taxable on the work order. On the work order’s Lines tab it shows as a row labelled Freight after the job lines, with “Vendor freight charged to the customer” under it. On the Parts tab, a Freight group has one Freight row with the status Charged. It is included in the Work Orders list Total Price, the Finance tab totals, the invoice and its PDF. Reports count it where they count fees today. Every other place that shows or sends a job’s fees today treats it as a fee: the estimate and its PDF, the customer portal, the Open API invoice, the Customer Invoice Export, IBS batch invoices and invoice reversal. For an Accounting Hub client, it posts to a new Freight income mapping, set beside the freight cost account (S10-R6) in Accounting settings. Until a client sets it, the Freight line posts to the client’s existing fee income mapping. QuickBooks follows S11-R22. On the customer approval page, the Freight line is left out of the Price Summary, as fee lines are today.
- **FR-303 (SV-13724)** · S11-R25 — On the work order and the part sale, the Freight row’s ⋮ offers Edit Freight and Delete line to staff with the right to edit that work order or part sale, as for its other lines today. Others, and everyone on an invoiced job, see the row without the ⋮. Edit Freight has the amount and a Taxable box, with Cancel and Save. Delete line asks “Are you sure you want to delete this line? This cannot be undone. The vendor invoice keeps its freight.” It removes only the Freight line.
- **FR-304 (SV-13724)** · S11-R22 — For a QuickBooks client, the customer Freight line exports on the customer invoice as the Freight Item, as fee lines use the Fee Item today. The item carries its own income account. Freight Item is a row in the Fees & Discounts Items panel on Administration › Integrations › QuickBooks, after Discount Item. Until a client sets it, the Freight line exports as the client’s existing Fee Item. For a QuickBooks client with neither a Freight item nor a Fee Item mapped, Charge freight to customers is disabled on Receive (§8).
- **FR-305 (SV-13724)** · S11-R23 · [Q14](#answer-Q14) — Percentage fees and shop supplies are worked out without the Freight line. The exception is the card processing fee, which includes it: the Processing Fee is the only fee that can be set as a percentage of the grand total, and its base includes Freight ([Q14](#answer-Q14)). For example, a 5% shop supplies fee on a work order with $200 of lines and a $15 Freight line is $10.00.
- **FR-306 (SV-13724)** · S11-R24 — On a part sale, the Freight line shows as a row labelled Freight after the part lines. It is included in the part sale total, its invoice and the invoice PDF.
- **FR-307 (SV-13724)** · S11-R3 — Keep the full freight charge on the vendor invoice and preserve its accounting treatment whether staff add, lower or leave off the work-order freight charge.
- **FR-308 (SV-13724)** · S11-R7 — Named supplier charges such as handling or environmental fees remain separately identifiable on the vendor invoice.
- **FR-309 (SV-13724)** · S11-R8 — Any customer pass-through of named charges other than freight follows the existing permitted pricing and customer-document rules.
- **FR-310 (SV-13724)** · S11-R11 — Post the work-order Freight line’s revenue under S11-R21, independently of the supplier’s cost treatment.
- **FR-311 (SV-13724)** · S11-R12 — A deliberately added customer Freight line or named-charge line follows the existing customer invoice-line and payment-total behavior. A named-charge line keeps its existing category and tax; the Freight line’s tax follows S11-R21. Representations of the same saved customer invoice show that chosen charge once and consistently on the invoice, its PDF/emailed copy, the customer portal and payment total. Supplier freight entry/allocation alone does not add a customer charge; the supplier amount is not charged again. Preserve existing approved-price, issued-document and payment locks; later supplier cost/allocation does not silently rewrite issued customer documents. This does not add automatic email/notifications or new portal controls.
- **FR-312 (SV-13724)** · S11-R16 — A customer recovery choice does not set the accounting allocation. Keep the full supplier or carrier charge traceable and record it once. Vendor freight posts to the Freight account (S10-R16).
- **FR-313 (SV-13724)** · S11-R17 — If a later supplier credit reduces the applicable freight cost below the freight on an issued customer invoice, show a Needs Freight Review flag on the supplier credit on Returns › Credits and on the original vendor invoice’s page. Link to the affected work order or customer invoice for users who can access it. Show authorized reviewers the related supplier charge and credit, the customer charge and the difference. Preserve the issued customer invoice and its payments. An authorized reviewer decides whether to issue a separate customer credit through the permitted correction workflow. Do not issue one automatically. When a deleted vendor invoice (S13-R57) leaves an invoiced job’s Freight line above the vendor freight left on it, the flag shows in the deletion message and the job’s Audit Log, with the same amounts. Mark Reviewed clears the flag, for staff with the right to edit the work order or part sale; the job’s Audit Log records who and when. Deciding whether to issue a separate customer credit requires both See Financial Data and Invoicing & payments › Create & Edit at that customer invoice’s location.
- **FR-314 (SV-13724)** · S11-N1 — Editing the freight sell price does not change the supplier’s billed amount or the freight cost posted to the books.
- **FR-315 (SV-13724)** · S11-N2 — Copies and views of the same saved customer invoice show the same charge once under the existing price, tax and rounding rules.
- **FR-316 (SV-13724)** · S11-E1 — The vendor invoices $15 freight for one editable work order, split evenly across its two part lines. With Charge freight to customers ticked, the job gets a $15 Freight line on save, and staff can lower it to $10 on the work order. Unticked, the job gets no freight charge. The vendor invoice and freight posting keep the full $15 either way.
- **FR-317 (SV-13724)** · S11-E2 — The client charged $30 freight on an issued customer invoice. The supplier later credits $10 against the same freight, leaving $20 of applicable cost. Flag the $10 difference for an authorized reviewer. Keep the customer invoice and any payment intact. The reviewer can decide whether to issue a separate customer credit.
- **FR-318 (SV-13724)** · S11-E3 — Napa charges $30 freight for four part lines: three on work order S2-1057 and one on work order S2-1060. Split evenly, each line carries $7.50. With the box ticked, S2-1057 gets a $22.50 Freight line and S2-1060 gets $7.50. The vendor invoice keeps the full $30.
- **FR-319 (SV-13724)** · S11-E4 — Napa bills $30 freight across two job lines and one stock line. Split evenly, the job’s two lines show $10 each and the stock line shows $10. With the box ticked, the job gets a $20 Freight line. The full $30 posts to the Freight account, and the vendor invoice keeps its original amount.

</details>

<a id="story-12"></a>

<details>
<summary>S12 · Open Receive Parts from Waiting On Parts</summary>

As a service advisor, I want to open a work order’s waiting parts from the Work Orders list so I can receive them when they arrive.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Work Orders list (Waiting On Parts); boards 10.1 and 10.3 Tech View.

**Jira** [SV-13725](https://shopview.atlassian.net/browse/SV-13725)

**Form factor** Desktop. The phone has no such column, as today.

- The user can view the Work Orders list. The link grants no receiving or financial permission.

- **FR-320 (SV-13725)** · S12-R9 — In the Work Orders list, today’s Waiting On Parts column keeps its name and shows a blue “N Parts Waiting” link (“1 Part Waiting” for one), or “—” when no parts are waiting or the work order has no PO, as today. The link shows only to staff who can receive the work order’s lines (S16-R20); others see the same text, not a link, as today. The column’s default stays as today in the Work Orders list and in Tech View. The phone has no such column, as today.
- **FR-321 (SV-13725)** · S12-R10 — In the Work Orders list, “N Parts Waiting” opens Receive Parts (S6-R25) for the work order’s PO. Today it opens that PO’s Receive page. For staff who can’t open it, it is plain text.

</details>

<a id="story-13"></a>

<details>
<summary>S13 · Keep one vendor invoice across POs</summary>

As a parts person, I want to receive one actual vendor invoice across its POs so I can keep ShopView’s record and books aligned with the supplier document.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Receive Parts and Vendor Invoices; boards 3.2–3.5, 3.7, 3.8, 3.10, 16.11, 17.1 row ⋮, 17.2 and 17.3 Edit Vendor Invoice and Save Correction, 17.4 linked credits and additional vendor invoices, 17.14 search by work-order or part-sale number, 17.15 Delete Vendor Invoice, 3.12–3.14, 9.9, 17.19 and 17.20 Cost missing.

**Jira** [SV-13726](https://shopview.atlassian.net/browse/SV-13726)

**Form factor** Desktop-first invoice/receiving work.

Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
- Depends on a change to Accounting Hub Two-Way Vendor Payments and Payment Runs (S13-R35), built by Engineering as part of this feature (Story 18).
- The receiving action is for one actual invoice from the same vendor, legal entity and currency. Staff receive only for their active location.

- **FR-322 (SV-13726)** · S13-R1 — Record one vendor invoice for one actual vendor invoice, even when it covers lines from several original POs. When one invoice covers more than one location, each location records its own share vendor invoice (S13-R37).
- **FR-323 (SV-13726)** · S13-R2 — Keep all original POs and their history. Make each PO and related part destination traceable from the vendor invoice in ShopView.
- **FR-324 (SV-13726)** · S13-R3 — Use the full vendor invoice number as the ShopView vendor invoice number. S17-R1 defines its QuickBooks reference when the full number exceeds 21 characters. Two different vendors can use the same invoice number. Receive and editing a vendor invoice accept vendor invoice numbers up to 100 characters, as Accounting Hub stores; today’s 21-character limit in ShopView is removed. This includes the bulk receive page and the Open API. A longer number shows “Vendor invoice number can be at most 100 characters.” and keeps the entries.
- **FR-325 (SV-13726)** · S13-R51 — The older Accept Delivery screen is retired at release. Its address opens the same receive screen (S6-R25).
- **FR-326 (SV-13726)** · S13-R4 · [Q1](#answer-Q1), [Q4](#answer-Q4), [Q6](#answer-Q6) — If the same vendor and vendor invoice number already exist at this location, including on another PO, Receive Parts, the bulk receive page and Quick Receive ask before saving (S13-R10). Add to Vendor Invoice saves the receipt on the saved vendor invoice, as Continue Receiving does (S13-N3, S13-R5). The saved vendor invoice keeps its invoice date. The tax, freight and vendor charges typed on the receipt are added to its own. Compare invoice numbers ignoring letter case and surrounding spaces. Continuing the same vendor invoice isn’t a duplicate. Each line they receive needs its destination’s receiving permission (S16-R20).
- **FR-327 (SV-13726)** · S13-R72 · [Q4](#answer-Q4), [Q6](#answer-Q6) — A receipt is added only to an original parts vendor invoice that is unpaid and in an open period, as Continue Receiving is (S13-N3). Otherwise the receipt is blocked and stays separate, and the saved vendor invoice keeps its number, PO links and receipt history. Changing a saved vendor invoice’s number or vendor to one that already exists is blocked too. A carrier invoice’s duplicate stays blocked (S10-R3). The Open API adds nothing to a saved vendor invoice; it rejects the duplicate.
- **FR-328 (SV-13726)** · S13-R5 · [Q1](#answer-Q1), [Q4](#answer-Q4) — Continuation retains already recorded receipts and charges; later sessions cannot receive the same units, duplicate tax/freight/fees or create another vendor invoice for the same actual invoice.
- **FR-329 (SV-13726)** · S13-R6 · [Q8](#answer-Q8) — Staff record one vendor tax amount for the whole invoice (on the bulk receive page, the sum under S6-R25). The accounting system applies the client’s tax treatment ([Canadian Purchase Tax](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=1015808001) PD-1). Keep refundable cores separately identifiable. Preserve the vendor document total and traceable charge/tax/credit amounts. Customer tax continues to follow existing category and confirmed client settings; collected customer tax is not additional freight recovery. On an editable vendor invoice, staff with financial access see Tax and + Vendor charge as soon as Receive Parts opens. + Vendor charge adds a row with a name and an amount. Each vendor charge has a trash icon that removes it. A discount is a vendor charge with a negative amount; the tooltip on + Vendor charge reads “To enter a discount, type a negative amount.” Staff can enter a vendor charge even when vendor tax is zero. Every vendor charge posts to the account in S18-R13.
- **FR-330 (SV-13726)** · S13-R37 · [Q5](#answer-Q5) — When one vendor invoice covers parts delivered to more than one location, each location records its own vendor invoice for the parts it received and its vendor invoice totals only the parts this location received. Each vendor invoice after the first needs the confirmation in S13-R42, which also records the total printed on the vendor invoice. A later vendor credit goes on the vendor invoice of the location that received the credited part. Freight and fees printed once for the whole invoice go on one share only. Tax goes with the parts: each share works out tax on its own parts, as a vendor invoice does today. For example, with 5% tax, Calgary’s $300 radiator carries $15 and Edmonton’s $160 pads carry $8. For example, Napa invoice 123 for $500 with no tax: Calgary records $340 (the $300 radiator plus $40 freight), and Edmonton records $160 for its pads. The share that carries the freight splits it over its own lines only. The other location’s parts carry no freight from that invoice.
- **FR-331 (SV-13726)** · S13-R39 — When a new location share would bring the shares for the same vendor and invoice number above the printed invoice total, hold only that new share’s invoice, for location shares above the printed total (S13-R23). The vendor invoice shows the total already recorded, for example “$340 of $500 already recorded”. Vendor invoices already recorded keep their status.
- **FR-332 (SV-13726)** · S13-R45 — Rerun the S13-R39 check whenever any share’s total or charges change, including a linked additional vendor invoice (S13-R16). If the shares then exceed the printed total, hold the changed share’s own document: the linked credit or additional vendor invoice (S13-R16) when the change came through one. The original vendor invoice keeps its status and period.
- **FR-333 (SV-13726)** · S13-R40 — For S13-R39, the first vendor invoice and shares confirmed under S13-R42 count; supplier documents confirmed as separate don’t. Shares that add up to less don’t hold, because another location may not have recorded its share yet. The hold clears when the shares add up to no more than the printed total, including after an earlier share is corrected under S13-R61 or S13-R16. For example, if Edmonton also includes the $40 freight, $340 + $200 = $540 on a $500 invoice, so only Edmonton’s invoice holds.
- **FR-334 (SV-13726)** · S13-R7 — Each vendor invoice line shows its destination: a work order, a part sale or Inventory. The vendor invoice is owed, posted, paid and exported for its received total: its received lines with their tax, freight and vendor charges.
- **FR-335 (SV-13726)** · S13-R8 — A PO shows the work orders its lines belong to. A vendor invoice line shows its own destination, which can differ after reassignment.
- **FR-336 (SV-13726)** · S13-R9 — Receive, New PO and Quick Receive offer only open jobs as destinations, as today: a work order before Complete, and a part sale before it is invoiced. There is no future-visit placeholder.
- **FR-337 (SV-13726)** · S13-R12 — Keep the physical receiving progress separate from the vendor invoice’s payment status. Paying or exporting the vendor invoice does not itself receive any outstanding part.
- **FR-338 (SV-13726)** · S13-R14 — One PO may have several actual deliveries and distinct vendor invoices over its life. Each genuine vendor invoice remains its own vendor invoice under the agreed vendor/location identity, and retains the original PO references. Keep invoices from different vendors on separate vendor invoices even when they share a work-order PO number. Several POs on one vendor invoice still produce one vendor invoice. Record a new purchase as a separate vendor order under S4-R5 when it belongs to an open work order.
- **FR-339 (SV-13726)** · S13-R15 — Global search finds each permitted vendor invoice once by vendor invoice number or any linked PO. Show its original PO numbers and permitted line destinations. The vendor invoice’s page shows every PO, work order and part sale on the vendor invoice. Its line quantity column is labelled Qty Received. On the Vendor Invoices list, the Order number cell shows the PO number when the vendor invoice has one PO. With more than one, it shows “Multiple orders”, and its tooltip lists every PO in the order S19-R2 uses for the lowest PO. It sorts by its first value. The list keeps today’s Work Order column. With more than one work order or part sale, it shows “Multiple work orders”, and its tooltip lists them all. The list search also matches work-order and part-sale numbers, including those on POs with other numbers; today it finds them only through a PO numbered as its work order. The Vendor Bill Export requires Reports access and keeps today’s rows, one per vendor invoice line with that line’s PO. It adds one row each for freight and each vendor charge, so the rows add up to the received total (S13-R7). Freight and vendor charge rows show $0.00 tax; the vendor invoice’s tax stays on the part rows. A vendor invoice with no part rows, such as a carrier invoice, puts its tax on its first row, and one with no rows, such as a tax-only correction, gets one Tax row; for example, a $30.00 carrier invoice with $1.50 tax exports one Freight row of $30.00 with $1.50 tax. A linked additional vendor invoice appears in the Vendor Bill Export and the Open API as a vendor invoice; a linked credit appears in the Vendor Credit Memo export (new); the Open API is unchanged. The Vendor Bill Export lists a vendor invoice’s lines together, ordered by its lowest PO (S19-R2), each line showing its own PO. A deleted vendor invoice drops out of the export; its deletion stays in PO history and the Audit Log.
- **FR-340 (SV-13726)** · S13-R16 · [Q4](#answer-Q4) — For a permitted financial correction of a paid or partially paid vendor invoice, or one in a closed period (S9-R18), retain the original vendor invoice and record a linked vendor credit when the amount falls, or a linked additional vendor invoice when it rises, with a traceable relationship to the original charges. Cores, freight and fees do not create an automatic exception to the financial locks or the closed-period rule in S9-R13. A price-only correction does not change physical quantities; a physical return affects stock only once under S7-R12/S7-R13. An additional correction vendor invoice does not itself create another receipt or a new physical purchase. Preserve the issued customer invoice and payment. Staff start a correction with Edit Vendor Invoice, the blue button at the top right of the vendor invoice page (not Accounting Hub’s Edit Bill page). Edit Vendor Invoice in the row ⋮ on Vendor Invoices opens that page in edit mode. Editing turns the page itself into the form. The page keeps its Vendor Invoice and PO panels, its Delivery items table and its totals. Every field of today’s Edit Vendor Invoice panel becomes a field in place on the page: the header (vendor, invoice number and invoice date), each line’s part number, description, quantity and cost, and the totals and tax. A line’s core can’t be changed after receipt, as today (SV-13423 is outside this release). The correction rules in this requirement apply unchanged. Subtotal and Total update as values change. No edit dialog opens, and a line has no Edit Item. On an unpaid vendor invoice in an open period, staff with Vendor and order management › Create & Edit edit the invoice number and invoice date, and the vendor and the tax too if they also have See Financial Data; a line’s quantity can be 0 (S13-R61). While staff edit, Save Vendor Invoice and Cancel replace Edit Vendor Invoice at the top right. Save Vendor Invoice becomes Save Correction once the Credit memo number or Additional Invoice Number field appears. Its number is suggested as the vendor invoice’s number with -C1 for a credit or -A1 for an additional vendor invoice, for example 88421-C1; staff can change it to the vendor’s own number. A later correction of the same kind suggests -C2 or -A2. The field is labelled Additional Invoice Number for an additional vendor invoice and Credit memo number for a credit, and the S13-R3 limits, the S13-R4 duplicate check for that vendor at the location and, in QuickBooks, the S17-R1 21-character rule apply. A correction that leaves the vendor invoice total unchanged updates the vendor invoice’s lines in place, with old and new values in its history and an update sent to QuickBooks or Accounting Hub, as an unpaid edit does today; no linked document is created. A Qty Received correction moves stock and job cost by the corrected quantity once, as on an unpaid vendor invoice (S9-R18); it isn’t a return. Changes that don’t touch money (invoice number, invoice date, description) save in place as today, with the due date following the invoice date as today, need only Vendor and order management › Create & Edit, and update QuickBooks or Accounting Hub; staff without See Financial Data get Edit Vendor Invoice with only these fields. A part-number change on an inventory line moves stock and Avg Cost, so it is a correction. A tax change always changes the total, so it is a correction. A quantity or cost change on a taxed line updates the Tax field at the vendor’s tax rate (S6-R28). The Tax field never goes below $0.00. A linked credit or additional vendor invoice still carries the full tax difference. Changing the vendor of a paid vendor invoice, or one in a closed period, isn’t allowed: staff set every line’s Qty Received to 0 in Edit Vendor Invoice, which saves a linked credit for the full vendor invoice total, including its tax, freight and vendor charges. Its stock and job cost come off and its parts go back to the Receive tab, to be received under the right vendor (S13-R60). On an invoiced or paid work order or part sale, the part’s cost and price don’t change (S13-R59). In Edit Vendor Invoice, a line’s quantity can be 0. On an unpaid vendor invoice, the vendor invoice and its credit are settled with a $0.00 vendor payment, as today, which closes both in QuickBooks too; on a paid vendor invoice, the credit stays open on Returns › Credits. On a paid vendor invoice, a correction that leaves the total unchanged still saves in place, since the amount owed doesn’t change; in a closed period it is held under S9-R13. A confirmed same-total correction in a closed period reaches Accounting Hub as an adjustment dated in the first open period; the closed period’s entries stay as they are. On a paid vendor invoice, or in a closed period, Edit Vendor Invoice’s header fields stay disabled with today’s reasons as tooltips: “A delivery has already been paid. Delete payment before editing.” and “This transaction is in a closed accounting period.” On a paid vendor invoice, Edit Vendor Invoice is disabled for staff without See Financial Data, with today’s paid reason as its tooltip. Money changes follow S9-R13. A linked additional vendor invoice is its own row on Vendor Invoices under its number, with its own status and hold badge. A linked credit is a vendor credit: it is listed on Returns › Credits under its number in Credit memo number and stays open until staff apply it to a vendor payment, as today. Both are listed on the original vendor invoice’s page, and the original keeps its status. Saving a linked document shows “Correction \[number\] saved.”; a save that creates none shows “Vendor Invoice \[invoice number\] saved.”
- **FR-341 (SV-13726)** · S13-R61 · [Q4](#answer-Q4), [Q6](#answer-Q6) — An unpaid vendor invoice in an open period is edited in place with Edit Vendor Invoice, including its vendor, as an unpaid vendor invoice edit works today. QuickBooks gets the updated vendor invoice, and Accounting Hub reverses and reposts it. No linked credit or additional vendor invoice is created. Changing the vendor moves only this vendor invoice’s lines to the new vendor, as S13-R60 does, and the S13-R4 check runs against the new vendor. Lowering a work-order or part-sale line’s quantity keeps the job part’s quantity; the rest goes back to the Receive tab, as with S13-R16 and Delete Vendor Invoice. A quantity of 0 is allowed.
- **FR-342 (SV-13726)** · S13-R64 · [Q6](#answer-Q6) — For a QuickBooks client, before Delete Vendor Invoice (S13-R57) or an in-place change to the total of a vendor invoice already exported to QuickBooks (S13-R61), ShopView checks the bill in QuickBooks. If QuickBooks shows a payment on it, or QuickBooks’ closing date covers the vendor invoice date, nothing changes in ShopView and the message says where to fix it (§8). If QuickBooks can’t be reached, nothing changes. A vendor invoice not yet exported isn’t checked. A linked credit or additional vendor invoice (S13-R16) leaves the original bill untouched, so it isn’t checked; it exports as its own document (S17-R1).
- **FR-343 (SV-13726)** · S13-R60 — When a full credit for the wrong vendor (S13-R16) returns lines to the Receive tab, staff choose the right vendor for those lines in Receive Parts. Only those lines move to the vendor chosen in the header Vendor field. Other lines and vendor orders stay as recorded, as with a missing vendor (S6-R2). On a work-order or part-sale PO, the lines join that vendor’s vendor order under the same PO (S3-R11). On an inventory PO, they go on a new inventory PO for that vendor, created and placed when the receipt saves.
- **FR-344 (SV-13726)** · S13-R17 — When one vendor invoice covers parts across work-order, part-sale or inventory POs, record one vendor invoice. Link all covered POs. Retain the work order, part sale or inventory destination for each received line. For PRD-27 receiving, this supersedes Simple Mode SM-S9-R2 and Simple Flow V2 Stories 13–14 where they describe applying an invoice number per PO or creating one vendor invoice per PO. Keep every covered PO and its history. A later, genuinely separate vendor invoice against the same PO creates its own vendor invoice. This delivers SV-10030 (receive multiple POs under a single vendor invoice).
- **FR-345 (SV-13726)** · S13-R18 · [Q5](#answer-Q5) — If the same vendor and invoice number already appear at another location on the same company books, warn of a possible duplicate. Save the receipt and stock, and hold the new vendor invoice under S13-R19 until an authorized staff member confirms it. Record the confirmation and retain both original invoice numbers. Show only information the user is permitted to see.
- **FR-346 (SV-13726)** · S13-R41 · [Q5](#answer-Q5) — Staff can confirm that the supplier documents are genuinely separate. This requires See Financial Data and Vendor and order management › Create & Edit at both locations. The vendor invoice then posts or exports under S18-R1 or S17-R3.
- **FR-347 (SV-13726)** · S13-R42 · [Q5](#answer-Q5) — Staff can confirm that this vendor invoice is this location’s share of one invoice under S13-R37 with Confirm Location Share. This requires See Financial Data and Vendor and order management › Create & Edit at this location; access to the other location isn’t needed. It shows the total already recorded (S13-R39). The confirmation shows only the other location’s invoice number, date and total, not its lines. Unless S13-R39 holds it, the vendor invoice then posts or exports under S18-R1 or S17-R3.
- **FR-348 (SV-13726)** · S13-R47 — The first printed total recorded for a vendor and invoice number is stored. Later share confirmations show it read-only as Printed invoice total. A later confirmer whose vendor invoice shows a different total records that figure in Different total on this vendor invoice, and their share’s invoice holds under S13-R39.
- **FR-349 (SV-13726)** · S13-R48 · [Q5](#answer-Q5) — Staff with the S13-R42 permissions can correct a mistyped printed total with Correct Printed Total, then Save Printed Total, after checking the supplier document. When another location recorded that printed total, the correction needs the S13-R42 permissions at both locations. S13-R39 then reruns against the corrected total.
- **FR-350 (SV-13726)** · S13-R23 — In Vendor Invoices, show one Needs Export Review badge per vendor invoice held for any of these reasons: location shares above the printed total (S13-R39), a duplicate invoice number awaiting confirmation (S13-R19), a missing line cost (S13-R28), a correction affecting a closed period awaiting confirmation (S9-R13), a missing freight account in Accounting Hub (S18-R5) or a missing Other Vendor Charges account in Accounting Hub (S18-R14). This is the one list of export holds; other stories refer to it. Vendor Invoices has a Status filter (All, Pending/Held, Unpaid, Partial, Paid) and an Export filter (All, Needs Export Review, and QB Unexported for QuickBooks clients). The filters show only matching vendor invoices the user can access. Keep the badge while any reason remains.
- **FR-351 (SV-13726)** · S13-R53 — On an opened held vendor invoice, list each remaining hold reason from S13-R23 in plain words under the badge, for example “Duplicate invoice number waiting for confirmation”. A reason leaves the list when it clears. The badge goes when the list is empty. The Vendor Invoices list has a Status column showing Pending/Held, Unpaid, Partial or Paid. A posted vendor invoice that is later held keeps its Unpaid, Partial or Paid status; its hold reasons show in the Status tooltip. The tooltip on a held vendor invoice’s status lists the same reasons, in these words:
    - Over the printed total
    - Duplicate invoice number waiting for confirmation
    - Line cost missing
    - Closed period correction waiting for confirmation
    - Freight account needed
    - Vendor charges account needed
- **FR-352 (SV-13726)** · S13-R55 — In the Vendor Invoices list, a row with a note shows the word “Note” in the Note column, and hovering over it shows the full note. A row without a note shows nothing. Today the full note shows and the column widens to fit it.
- **FR-353 (SV-13726)** · S13-R58 — In the Vendor Invoices list, the Received By column shows the full name of the staff member who received the vendor invoice, as plain text. With no receiver recorded, it shows N/A, as today. Today it shows their initials in a circle, with the name on hover.
- **FR-354 (SV-13726)** · S13-R56 — In the Vendor Invoices list, each vendor invoice has a ⋮ menu right after the row’s last column, not pushed to the far edge, with the actions that apply to it, in this order: History (S15-R19), the hold’s next steps (S13-R63), Continue Receiving (S13-N3, on an unpaid vendor invoice in an open period whose POs still have parts to receive), Edit Vendor Invoice (S13-R16, S13-R61), Confirm Correction and Discard Correction (S9-R13, on a vendor invoice with a correction waiting for confirmation) and Delete Vendor Invoice (S13-R57, on an unpaid vendor invoice in an open period with no payment, credit or return recorded against it). Continue Receiving, Edit Vendor Invoice and Delete Vendor Invoice are only on original vendor invoices; a linked document is corrected through its original. A linked additional vendor invoice held under S9-R13 shows Confirm Correction and Discard Correction on its own row. A held linked credit isn’t listed on Returns › Credits until it is confirmed; its Confirm Correction and Discard Correction are on the original vendor invoice’s row, whose Status tooltip lists Closed period correction waiting for confirmation. Discard Correction removes the held document. Actions the user doesn’t have permission for aren’t shown, and a row with no actions has no ⋮. Continue Receiving opens Receive Parts for that vendor invoice (S6-R25). Today the list has no row actions.
- **FR-355 (SV-13726)** · S13-R62 — Vendor invoice rows, on Vendor Invoices and on a PO, show Posted once the vendor invoice has been sent to QuickBooks or Accounting Hub, beside its Unpaid, Partial or Paid status. On a paid or partly paid vendor invoice, or one in a closed period, Edit Vendor Invoice shows S13-R16’s message before staff change a quantity or cost (§8).
- **FR-356 (SV-13726)** · S13-R67 — On a vendor invoice already sent to QuickBooks or Accounting Hub, Edit Vendor Invoice says what saving sends in a blue information alert, full width at the top of the page, below the title (§8). When S13-R16’s paid or closed-period alert shows, this alert sits below it. It adds no confirm step. A vendor invoice not yet sent, or a shop with neither connected, shows no notice. It uses the shop’s connected accounting system, as today; there’s no new setting.
- **FR-357 (SV-13726)** · S13-R63 — Each hold reason on a held vendor invoice shows its next step as a working button, on the vendor invoice page and in the row ⋮: Correct Printed Total for Over the printed total (S13-R39, S13-R48), the duplicate confirmation for Duplicate invoice number waiting for confirmation (S13-R19), Edit Vendor Invoice for Line cost missing (S13-R28), where staff enter the cost (S13-R70), with Continue Receiving too while its POs still have parts to receive (S13-R56), Confirm Correction for Closed period correction waiting for confirmation (S9-R13), Open Accounting Hub settings for Freight account needed (S18-R5) and Choose Vendor Charges Account for Vendor charges account needed (S18-R14). On a vendor invoice held for a duplicate invoice number, the duplicate confirmation is the Confirm Separate Documents button (S13-R41) and the number fix is the Correct Number button, for staff with the S13-R41 permissions (S13-R19). Correct Number opens New invoice number, with Save Number and Cancel. Staff who can’t take the step see who can, for example “An accountant clears this hold.” A paid vendor invoice, or one in a closed period, that is held shows the same next steps; when the user can take none of them, it offers Open Vendor Invoice To Correct. On Vendor Invoices, the duplicate and location-share steps also show as buttons in the row, before the ⋮.
- **FR-358 (SV-13726)** · S13-R68 — The vendor invoice page lists its parts one per row with their cost, quantity received and line total. Below the table, at the right, a summary shows the subtotal, tax, freight, each vendor charge and total, in Receive Parts’ order (S6-R13). Only amounts the vendor invoice has are shown.
- **FR-359 (SV-13726)** · S13-R57 · [Q6](#answer-Q6) — Staff with Vendor and order management › Delete can delete an unpaid vendor invoice in an open period with no payment, credit or return recorded against it, including one held with Duplicate invoice number waiting for confirmation, with Delete Vendor Invoice in its row ⋮. A return or credit counts here only when it names the vendor invoice (S7-R9). Staff without that right don’t see Delete Vendor Invoice, as with Delete PO (S5-R13). Delete Vendor Invoice isn’t offered on a carrier invoice. A confirmation asks “Delete vendor invoice \[number\]?” and says “Its parts go back to Receive, and the stock they added comes off. Job costs come off too, except on an invoiced, paid or closed job.”, with Cancel and Delete Vendor Invoice. Deleting returns the vendor invoice’s lines to the Receive tab and removes the stock it added, and the job cost except on an invoiced, paid or closed job (S13-R65, S13-R66). Total Qty can go below zero, as in S13-N4. It also reverts the receipt’s other effects, as Not A Separate Vendor Invoice does (S13-R50): the price set at receipt, this vendor invoice’s share of the Freight line on each job not yet invoiced (the line is removed when nothing is left) and, on inventory lines, the Avg Cost and matrix sell price. On an invoiced or paid work order or part sale, deleting a vendor invoice or crediting it in full (S13-R16) removes the stock and returns the PO lines to the Receive tab, but the part’s cost and price on the job don’t change (S13-R59). The job’s customer Freight line also stays and is flagged Needs Freight Review; an authorized reviewer decides on a separate customer credit (S11-R17). The deletion is recorded with who, when, the vendor invoice number and its vendor in each PO’s history and in each affected work order’s or part sale’s Audit Log (S15-R18). If the vendor invoice was sent to QuickBooks, it is deleted there. If it was sent to Accounting Hub, the hub posts a reversing entry, dated as S18-R11 sets out. For a QuickBooks client, S13-R64 is checked first. A vendor invoice not yet sent loses its hold (S18-R11). The vendor invoice API stops returning it (S19-R9). A carrier invoice recorded on the same receipt stays, with its freight. A paid or partly paid vendor invoice, or one in a closed period, can’t be deleted; it is corrected under S13-R16. Today a vendor invoice can’t be deleted.
- **FR-360 (SV-13726)** · S13-R71 — Deleting a vendor invoice takes off the lines Quick Receive created (S6-R48), instead of returning them to the Receive tab. Its other lines go back to the Receive tab (S13-R57). A PO left with no lines is deleted. A part Quick Receive added to a work order or part sale comes off the job. On an invoiced, paid or closed job, S13-R59 applies instead. When every line came from Quick Receive, its confirmation says “Its parts and the stock they added come off. Job costs come off too, except on an invoiced, paid or closed job.” The rest of S13-R57 applies.
- **FR-361 (SV-13726)** · S13-R69 — A core follows its part. Deleting a vendor invoice (S13-R57) or crediting it in full (S13-R16) sends each core back to the Receive tab with its part. On a job not yet invoiced, the job’s core part and core charge come off with its part. A core return or core credit, including a core marked Ok on the work order, counts as a return or credit under S13-R57, so Delete Vendor Invoice isn’t offered. Once one is recorded, a full credit credits the part, not its core.
- **FR-362 (SV-13726)** · S13-R59 — After Delete Vendor Invoice or a full credit (S13-R16) on an invoiced or paid job, the part shows on the Receive tab on Tasks and as Awaiting on the job, and its cost and price don’t change. A Not OK core charge on the customer’s invoice stays. Receiving it again works as S9-R36 does: staff with See Financial Data enter the cost on Receive, stock and the vendor invoice update, and the part’s cost takes the received cost. Its sell price and the issued invoice don’t change. S9-R30 doesn’t apply. A closed Internal or No Charge work order follows S13-R66.
- **FR-363 (SV-13726)** · S13-R65 — On a Complete work order that isn’t invoiced, Delete Vendor Invoice or a full credit (S13-R16) takes the part’s job cost off and shows the part as Awaiting; the work order stays Complete. With Require Receiving Parts Before Completion on, Create Invoice is then refused until the part is received again or someone with Work orders › Receive later defers it (S8-R4). With it off, Create Invoice stays available and the receipt stays outstanding (S8-R16).
- **FR-364 (SV-13726)** · S13-R66 — On a closed Internal or No Charge work order (Internal Work Orders, SV-11665), Delete Vendor Invoice or a full credit works as on an invoiced job (S13-R59): the part goes back to the Receive tab and its cost on the work order doesn’t change. The books follow the vendor invoice: the cost moved to the internal category at Close for those lines is reversed, and receiving the part again moves the new cost to that category, as a vendor invoice edit after Close does today.
- **FR-365 (SV-13726)** · S13-R28 · [Q8](#answer-Q8) — A blank line cost, or a $0.00 cost a line took under S2-R23 that staff with See Financial Data haven’t entered or confirmed, holds the vendor invoice from QuickBooks and Accounting Hub export. The hold clears when staff with See Financial Data and Vendor and order management › Create & Edit at that location enter the cost. The receipts and the vendor invoice number are kept. Vendor invoices saved through the Open API or the bulk receive page hold the same way. A Quick Receive line saved with its cost missing (S6-R50) holds its vendor invoice the same way.
- **FR-366 (SV-13726)** · S13-R70 · [Q8](#answer-Q8) — On Receive, the bulk receive page and Edit Vendor Invoice, a line with a blank cost shows its cost box with an amber warning border and the hint “Cost missing”. It isn’t red, and saving stays allowed; the vendor invoice holds from export under S13-R28. The highlight clears once a cost is typed.
- **FR-367 (SV-13726)** · S13-R31 — A held vendor invoice keeps its receipt saved and shows in Vendor Invoices under Needs Export Review. An unposted vendor invoice held for any reason in S13-R23 stays in Pending/Held, outside posted Unpaid totals and the vendor’s payable balance. It is also left out of A/P Aging Summary, A/P Aging Detail and A/P Unpaid Invoices until it posts; Accounting Hub’s reports see a vendor invoice only once it posts (S18-R1). The Vendor Bill Export lists held vendor invoices, as today. Block payment and credit application until the applicable holds clear. A QuickBooks-only export problem doesn’t block payment (S17-R4). If a vendor invoice was already posted when a hold was applied, retain its outstanding amount in posted Unpaid totals and the vendor balance. At period-end, held vendor invoices follow S13-R33. A posted vendor invoice that is later held keeps its applied payments, credits and history, and blocks new payments and credits until the hold clears, in ShopView and in Accounting Hub (S13-R35).
- **FR-368 (SV-13726)** · S13-R54 — A vendor invoice waiting in QB Unexported stays in Unpaid, Partial or Paid as usual. QB Unexported only lists it.
- **FR-369 (SV-13726)** · S13-R52 — When a linked credit or additional vendor invoice on a posted vendor invoice (S13-R16) is held, the original vendor invoice keeps its status and its posted amount in Unpaid. Payments and credits on the original are blocked until the hold clears. The held change is dated on the day of the edit, in the vendor invoice location’s time zone. It counts as unposted work in that period, so it blocks that period’s close (S13-R33), not the vendor invoice’s original period.
- **FR-370 (SV-13726)** · S13-R32 — For a client using Accounting Hub with [Fiscal Period Closure](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=980910089) live, a receipt whose vendor invoice date is in a closed accounting period follows Fiscal Period Closure FPC-S1-R2: nothing saves, and the entries stay on screen. Show Fiscal Period Closure’s Story 1 message, for example “This can't be saved because November 2026 is closed in Accounting. Choose a date in an open period, or ask your accounting administrator to reopen November 2026.”
- **FR-371 (SV-13726)** · S13-R33 — For a client using Accounting Hub with Fiscal Period Closure live, a held vendor invoice counts as work ShopView has accepted but not posted (Fiscal Period Closure FPC-S3-R1). Closing its period is refused until the vendor invoice posts, is deleted (S13-R57) or is cancelled through an existing authorized workflow (Fiscal Period Closure FPC-S3-R2). Accounting Hub lists it among the blocking transactions (Fiscal Period Closure FPC-S3-R2). A held correction on a posted vendor invoice blocks a period under S13-R52 instead.
- **FR-372 (SV-13726)** · S13-R34 — For a client using Accounting Hub with Fiscal Period Closure live, a held vendor invoice dated in a closed period follows Fiscal Period Closure FPC-S6-R1: its header can’t be edited until the period reopens. Corrections are dated in an open period (Fiscal Period Closure FPC-S2-R1).
- **FR-373 (SV-13726)** · S13-R35 — Accounting Hub vendor payments and payment runs treat a held vendor invoice as not eligible for new payments or credit applications until the hold clears.
- **NFR-008 (SV-13726)** · S13-N1 · NFR from PRD — A warning alone must not allow two simultaneous saves to produce duplicate physical or financial records. When two staff save from separate sessions, preserve each committed receipt. Separate vendor invoices retain their own receipts. For the same vendor invoice, keep unsaved entries, apply the access rule for Open existing invoice in S13-R10 and support authorized Continue Receiving on the same vendor invoice. Reopening shows both receipts after confirmation, with each quantity recorded once.
- **FR-374 (SV-13726)** · S13-N2 — Continuing an invoice does not bypass existing paid or partially paid financial locks (S13-R16) or silently rewrite an issued customer document.
- **FR-375 (SV-13726)** · S13-N3 · [Q4](#answer-Q4) — Continue Receiving is offered on any unpaid parts vendor invoice in an open period whose POs still have parts to receive. No hold is needed. It isn’t available on a carrier invoice (S10-R4). Staff add a part printed on the same vendor invoice to its PO on Tasks or PO detail (S1-R44, S2-R4, S2-R29), then receive it on the same vendor invoice with Continue Receiving. A part not on that vendor invoice is received on its own invoice. A billed part that hasn’t arrived follows S13-N5; a part the vendor forgot to ship arrives without a new invoice and changes no money.
- **FR-376 (SV-13726)** · S13-N5 · [Q4](#answer-Q4) — When the vendor bills a part that hasn’t arrived yet, staff receive only what arrived. The vendor invoice saves for what was received, and the rest stays on the Receive tab. When the rest arrives, staff receive it on the same vendor invoice with Continue Receiving, which is offered while the vendor invoice is unpaid and in an open period and its POs still have parts to receive (S13-N3). No hold is needed. For example, Napa invoice 88200 bills 2 radiators for $400.00 and 1 arrives: staff receive 1, and the vendor invoice is $200.00. When the second radiator arrives, Continue Receiving receives it, and the vendor invoice is $400.00, with no second vendor invoice. If the vendor cancels the rest instead, staff cancel the unreceived quantity (S5-R5).
- **FR-377 (SV-13726)** · S13-N4 — Not A Separate Vendor Invoice is blocked for the whole receipt when any work order or part sale on it is invoiced, or when any stock it added has since been used or sold. In its place, show “Some parts on this receipt are invoiced or used. Correct the invoice number, or delete the duplicate vendor invoice.” Staff correct the vendor invoice number if it was mistyped (S13-R19), which clears the duplicate hold. If the same supplier document really was entered twice, staff delete the duplicate vendor invoice with Delete Vendor Invoice (S13-R57). Deleting follows S13-R57 and S13-R59; the stock comes off and Total Qty can go below zero, as today. Issued customer invoices don’t change.
- **FR-378 (SV-13726)** · S13-E2 — Continuing a receipt does not itself authorize destructive reversal of a paid or partially paid financial document.
- **FR-379 (SV-13726)** · S13-E4 — Calgary has recorded Napa invoice 123 on shared books. When Edmonton enters Napa invoice 123, show the possible duplicate warning. Edmonton’s receipt and stock save, and its vendor invoice stays held under S13-R19. If an authorized user confirms two separate supplier documents, retain both vendor invoices under their original numbers. Until someone with that authorization confirms, the vendor invoice stays held.
- **FR-380 (SV-13726)** · S13-R10 · [Q4](#answer-Q4) — When a receipt matches a saved vendor invoice under S13-R4, a confirmation titled “Add to vendor invoice \[number\]?” says “Vendor invoice \[number\] from \[vendor\] already exists. These parts will be added to it.”, with Cancel and Add to Vendor Invoice. Staff with See Financial Data also see the vendor invoice’s new total in it. Cancel keeps the receipt on screen so staff can correct the number. When S13-R72 blocks it, show “Vendor invoice already exists” directly under Vendor Invoice #. Below it, show “Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number.” Show the Open existing invoice link beside the warning only to staff who can open that vendor invoice. Keep the unsaved receipt available for correction, including when staff return from the vendor invoice.
- **FR-381 (SV-13726)** · S13-R11 — “This invoice changed. Refresh to see the latest details. Your entries will be kept.” shows as a yellow alert, full width under the page title, with Refresh. Preserve unsaved entries, identify the changed record and prevent a duplicate or stale save.
- **FR-382 (SV-13726)** · S13-R19 · [Q5](#answer-Q5) — “This vendor invoice number is already used at another location.” Save the receipt and stock, and hold the vendor invoice under S13-R23. Keep restricted vendor invoice details hidden. The hold clears when any of these happens:
    - an authorized staff member confirms a separate supplier document (S13-R41) or this location’s share of the same invoice (S13-R42);
    - staff with the S13-R41 permissions correct a mistyped number on the vendor invoice. The corrected number must pass the S13-R4 check and match no other location’s invoice; or
    - when S13-N4 blocks Not A Separate Vendor Invoice, staff delete the duplicate vendor invoice with Delete Vendor Invoice (S13-R57).
- **FR-383 (SV-13726)** · S13-R44 — If a vendor invoice held under S13-R19 repeats the supplier document already recorded at the other location, staff with the permissions in S13-R41 can choose Not A Separate Vendor Invoice. This cancels the held vendor invoice, and the vendor invoice history records who chose it and when. Other receipt reversal stays out of scope, apart from Delete Vendor Invoice (S13-R57) and the full linked credit for a paid vendor invoice, or one in a closed period, under the wrong vendor (S13-R16).
- **FR-384 (SV-13726)** · S13-R49 — Not A Separate Vendor Invoice returns the receipt’s PO lines to the Receive tab and removes the stock the receipt added.
- **FR-385 (SV-13726)** · S13-R50 — Not A Separate Vendor Invoice also reverts the receipt’s effects on its lines: the price set at receipt, the receipt’s share of each job’s Freight line, as in S13-R57, and the job cost. On inventory lines, it restores the part’s Avg Cost and matrix sell price to their values before the receipt. When later receipts or price changes exist for the part, Avg Cost and the matrix sell price are recalculated from the stock cost that remains, as a vendor invoice edit does today, instead of restored.

</details>

<a id="story-14"></a>

<details>
<summary>S14 · Keep confirmed alternate part numbers searchable</summary>

As a parts person, I want to record the actual number delivered without losing old references so I can find the same part and stock after a confirmed supersession.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Inventory › Part numbers; boards 12.1–12.5, 12.6 lookup at another location.

**Jira** [SV-13727](https://shopview.atlassian.net/browse/SV-13727); bug [SV-13874](https://shopview.atlassian.net/browse/SV-13874)

**Form factor** Desktop-first catalog/receiving work; existing lookup surfaces retain their current form-factor support.

Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
- Linking confirmed alternate/superseded part numbers or changing the Current part number requires Part Library and Inventory › Create & Edit. Existing permitted lookup can use already confirmed references. Confirmed reference links apply across the company, with stock/access still location-specific as below. The conflicting-link rule is stated below. Scope is staff-confirmed known references as stated below.

- **FR-386 (SV-13727)** · S14-R1 — When the vendor sends a different part number, staff edit the part number in place on its Tasks row (S1-R21, S1-R25, S1-R43), in Receive Parts (S6-R37) or on PO detail: the PO line and the work-order or part-sale line take the new number. The PO’s history keeps the number originally ordered (S14-R5). The edit doesn’t change the catalog part or create an alternate-number link; staff with Part Library and Inventory › Create & Edit link numbers in the Part Library (S14-R6, S16-R12). As today, the number can’t be edited once any of the line is received, or, when it is filled, once the work order or part sale is invoiced or paid. Part numbers are edited in place on work-order and part-sale PO lines (S6-R37). Inventory PO lines work as today. On PO detail, staff with Vendor and order management › Create & Edit pick a different part for an inventory line until any of it is received. In Receive Parts and on the Tasks Receive tab, staff fill in an inventory line’s missing part number. Anyone who can receive the line can edit its part number, as on today’s PO receive page; it needs no Part Library and Inventory › Create & Edit. A cancelled line’s part number can’t be edited either. A line the user can’t receive shows read-only with no part-number tooltip, whatever else applies (S16-R20). Any other locked part number shows as read-only text with a tooltip. The tooltip gives the first reason that applies, in section 8’s order. On a closed Internal or No Charge work order the part number is read-only, filled or empty, as today; staff reopen the work order from the Finance tab to change it. The description follows today’s locks: it stays editable after receipt on a work-order or part-sale vendor part, and is read-only on an inventory part and once the work order or part sale is invoiced, paid or closed.
- **FR-387 (SV-13727)** · S14-R2 — Old and current accepted numbers remain searchable references to the same confirmed company catalog part. At each location, lookup uses that location’s stock records and quantities under the user’s existing access.
- **FR-388 (SV-13727)** · S14-R3 — Staff deliberately designate the Current part number; Last received number separately reflects the observed number on the most recent receipt.
- **FR-389 (SV-13727)** · S14-R4 — Receiving old stock under an older number does not automatically replace the designated Current number.
- **NFR-009 (SV-13727)** · S14-R5 · NFR from PRD — Preserve the originally ordered and actually received numbers in transaction history; do not rewrite old purchases or issued customer invoices.
- **FR-390 (SV-13727)** · S14-R7 — An authorized confirmed alternate/superseded part-number link applies across the company’s shared catalog, so permitted staff at another location can find that same part using either confirmed number. Keep stock quantities, receiving and stock visibility location-specific; reference sharing does not merge or transfer stock, grant another location’s access or expose another company’s catalog. Existing Part Library and Inventory › Create & Edit authority still governs reference changes.
- **FR-391 (SV-13727)** · S14-R8 — If a proposed alternate/superseded number already identifies a different catalog part, show the permitted conflicting part and stop saving that disputed link until authorized staff verify or correct it. The conflict must not itself merge, rename or reassign either part, combine stock balances or alter transaction history. Block only the conflicting reference change: receiving remains available without applying it, under the existing explicit part-matching, quantity, destination and financial-access rules. Do not guess a catalog identity or bypass another receiving safeguard to continue.
- **FR-392 (SV-13727)** · S14-R10 — This release records known alternate/superseded part-number relationships explicitly confirmed by authorized staff, including a verified replacement part. Searching or finding a different number/manufacturer does not automatically establish compatibility. Automatic manufacturer-catalog lookup and automatic discovery/recommendation of equivalent replacement parts are outside this release and remain separate parts cross-reference work requiring its own catalog-data and compatibility validation. Recording and searching staff-confirmed links does not depend on that external lookup.
- **FR-393 (SV-13727)** · S14-R11 — When ShopView checks for a duplicate inventory part number at a location, periods count. 332.34 and 33234 are different numbers, so both can be saved at one location. Letter case, spaces, hyphens and asterisks are still ignored, as today.
- **FR-394 (SV-13727)** · S14-R12 — S14-R11 applies everywhere ShopView checks an inventory part number for duplicates at a location, including creating or renaming a part, the inventory import, Add Part on Tasks (S1-R48) and the Open API. Periods also count whenever ShopView matches a part number to an inventory or Part Library part, including on receipt, return and a part number saved from the Requested tab (S1-R19). It supersedes Part Lifecycle PL-S7-N5 for periods only.
- **FR-395 (SV-13727)** · S14-N1 — Different numbers or manufacturers alone do not prove equivalence and must not trigger an automatic merge.
- **FR-396 (SV-13727)** · S14-N2 — A confirmed same-part number change must not create duplicate stock solely to retain the old search reference.
- **FR-397 (SV-13727)** · S14-N3 — A second inventory part with exactly the same number at the same location is still blocked, with today’s message, for example “33234 already exists at this location.” An inactive match shows today’s inactive message.
- **FR-398 (SV-13727)** · S14-E1 — An old number received after the new Current number was set changes Last received, not the authoritative designation.
- **FR-399 (SV-13727)** · S14-E2 — Location A has five units and Location B has eight of the same company catalog part. After an authorized confirmed number link at A, permitted lookup at either branch can find that catalog part using either number; A still has five and B eight. A user lacking access to B does not gain its stock visibility through the shared reference.
- **FR-400 (SV-13727)** · S14-E3 — Staff try linking AB-456 to AB-123, but AB-456 already identifies another Part Library part. Show the permitted match and leave the new link unsaved; neither catalog identity or stock balance changes because of that link attempt. Staff may continue a valid receipt without applying the disputed link; normal receiving effects remain separate from any catalog-reference resolution.
- **FR-401 (SV-13727)** · S14-E4 — At one location, staff save inventory part 332.34 and then 33234. Both save. Saving another 332.34 or another 33234 there is blocked (S14-N3). On Receive, searching 332.34 or 33234 shows both parts with their saved numbers (S6-R5).
- **FR-402 (SV-13727)** · S14-R6 — “Confirm that these numbers identify the same part before saving the reference.” Keep the original part and transaction intact while staff verify the identity; do not merge on a number suggestion alone. Show it every time staff save a new alternate part-number link, with Cancel and Save Link.
- **FR-403 (SV-13727)** · S14-R9 — Directly under the part number field, show the short text “This part number already exists.”, with no box. Its tooltip reads “Already used by: \[part\].”, naming the permitted conflicting part. Keep the proposed link unsaved until authorized verification/correction. Preserve receiving access and entered work under the existing matching/access rules; do not automatically merge, rename or reassign parts.

</details>

<a id="story-15"></a>

<details>
<summary>S15 · Find POs and trace purchasing history</summary>

As a parts person, I want to find the original order and trace a part’s purchasing events before and after arrival so I can trace a purchase without changing historical obligations.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Purchase Orders (list, list Audit Log, PO detail, history page), Vendor Invoices history and the work order’s Audit Log; boards 9.1–9.3, 9.6 list Audit Log button, 9.7 list Audit Log, 16.11.

**Jira** [SV-13728](https://shopview.atlassian.net/browse/SV-13728)

**Form factor** Desktop-first.

Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
- The user can access the PO record, which includes its activity history (S16-R13). Financial details additionally require See Financial Data. Ordinary record access retains current operational state and outstanding issues.
- PO links expose only permitted records; monetary history additionally requires See Financial Data. History access grants no editing or other financial authority.

- **FR-404 (SV-13728)** · S15-R1 — A fully received PO leaves the Purchase Orders list (S15-R28). Global search finds it by original PO number, by part number and by a covered work-order or part-sale number; Vendor Invoices finds its vendor invoices (S13-R15). Exact PO-number lookup finds older permitted records regardless of age; it does not grant access to another location, job or financial detail.
- **FR-405 (SV-13728)** · S15-R2 — The Purchase Orders list shows open POs, with their related receipts, vendor invoices and current operational issues where permitted. It keeps today’s columns. A fully received PO opens from global search or Vendor Invoices (S15-R1, S15-R28).
- **FR-406 (SV-13728)** · S15-R3 — The permitted detailed history identifies the actor and time; quantity/cost changes retain old and new values. Moves retain both destinations and appear in affected work-order history under the applicable access controls. Monetary history values remain hidden without See Financial Data.
- **FR-407 (SV-13728)** · S15-R4 — Older POs show reliable available history, with “History before release may be incomplete.” above it. Do not invent missing emails or events.
- **FR-408 (SV-13728)** · S15-R5 — At release, existing open POs retain their numbers, vendors, recorded quantities and purchasing commitments and remain treated as placed until resolved. Their unreceived parts show on the Tasks Receive tab like any PO’s. Staff can sort by PO Created to find them (S1-R54).
- **FR-409 (SV-13728)** · S15-R32 · [Q9](#answer-Q9), [Q18](#answer-Q18) — At release, in a shop with Require Ordering Parts off, the vendor parts of an open part sale that haven’t been ordered go to the Receive tab, as part-sale parts do from then on (S8-R17, S1-R15). Their Overdue clock starts on release day (S15-R10).
- **FR-410 (SV-13728)** · S15-R6 — Release does not silently combine, split, renumber, cancel or receive existing POs. The client’s configured numbering applies to new records only.
- **FR-411 (SV-13728)** · S15-R7 — Existing vendor invoices already in QuickBooks or Accounting Hub remain unchanged, including invoice-number suffixes.
- **FR-412 (SV-13728)** · S15-R8 — Keep the existing Receive Later exception and preserve prior outstanding work and quantities on release.
- **FR-413 (SV-13728)** · S15-R10 · [Q9](#answer-Q9) — For a PO open on release day, the Overdue clock (S1-R7) starts on release day. Its age before release never raises an Overdue pill.
- **FR-414 (SV-13728)** · S15-R31 — Deleting a PO that was open on release day, with Delete PO on PO detail (S5-R13), removes its unreceived lines. None return to a Tasks tab, for work-order, part-sale and inventory lines alike. Received lines and their vendor invoices stay.
- **FR-415 (SV-13728)** · S15-R11 — When a part is added to a PO, before any receipt, the PO’s history records Added to PO with the actor and the date/time, for inventory, work-order and part-sale parts alike. Part History stays as today. Added to PO and Ordered show the quantity added or ordered. Adding the part to a Draft PO does not show it as ordered. Record the actual addition time immediately, including authorized original-order details entered after phone-order placement. Do not wait for receiving to make purchasing preparation traceable or backdate the addition merely to make its order in history look conventional.
- **FR-416 (SV-13728)** · S15-R12 — Adding a part to a Draft PO does not record it as ordered. Explicit placement records Ordered for the parts actually ordered. Saving, emailing, printing or downloading a draft does not place it. When original order details are entered after an actual phone-order placement, keep the original placement event separate from the later employee/data-entry time; that entry does not create another placement or a new purchase.
- **FR-417 (SV-13728)** · S15-R13 — Each actual receipt retains its separate receiving event and preserves the earlier Added to PO and Ordered history. Adding or placing a part does not create a receipt event or duplicate existing receipt history. Physical receipt remains separate from supplier-invoice/cost completion.
- **FR-418 (SV-13728)** · S15-R14 — These events show to staff who can open the PO. PO links need access to the referenced records. Only POs the user may access are exposed. Monetary history remains hidden without See Financial Data; history access grants no editing or financial authority.
- **NFR-010 (SV-13728)** · S15-R15 · NFR from PRD — Preserve pre-release POs, whether open or completed, without bulk conversion to the new structure: retain original PO numbers, line vendors, recorded quantities, history and existing vendor invoice references. A legacy multi-vendor PO keeps its original identity; authorized receiving records only the selected vendor’s covered lines against that vendor’s invoice, without splitting, renumbering, consolidating or rewriting other lines. Normal authorized receiving and resolution can still record actual progress; this protection is not a freeze on working with old POs. For new work-order purchases, record each vendor order separately on the work-order PO. Inventory POs stay scoped to one vendor at the active location.
- **FR-419 (SV-13728)** · S15-R18 — The work order’s or part sale’s Audit Log (⋮ › Audit Log) records each change made through this feature, with who, when, and the value before and after:
    - Line authorized, Quoted, Part ordered, Part received and Freight added;
    - a placement undone from Tasks (S5-R16);
    - vendor, part, quantity and cost changes;
    - the price set at receipt (S9-R1) and each Sell override (S9-R15);
    - Freight line edited and Freight line removed (freight doesn’t appear on Part History);
    - a vendor invoice deleted or cancelled as not a separate vendor invoice (S13-R57, S13-R44);
    - a part on a placed vendor order deleted (S5-R20);
    - PO number assignment;
    - Receive Later.
- **FR-420 (SV-13728)** · S15-R19 — In the Purchase Orders and Vendor Invoices lists, the row’s ⋮ menu offers History, after Audit Log where both apply, and opens that record’s history page, with Who, Event, Date and Time columns, in that order, and Search. Events are listed newest first. The page loads 50 events at a time, and more as staff scroll, as the Audit Log does (S15-R23).
- **FR-421 (SV-13728)** · S15-R20 — The Purchase Orders list shows one row per PO, as today. Its Vendor column shows the first vendor with an order on that PO and “+N” for the others, with every vendor in a tooltip, as today. For example, “Napa +1”.
- **FR-422 (SV-13728)** · S15-R21 — PO detail lists each vendor order on the PO with its vendor, its lines, its placement state (S3-R10) and its delivery state (S5-R12).
- **FR-423 (SV-13728)** · S15-R22 — On a work order open at release that already has several POs, those POs keep their numbers, vendors and lines (S15-R15). Purchases recorded after release go on the work order’s most recently created PO.
- **FR-424 (SV-13728)** · S15-R23 — The Purchase Orders list has a ⋮ menu to the right of New PO, with Audit Log first. Audit Log opens a modal like the work order’s Audit Log, with Search and Event, User, PO, Details, Date and Time columns, newest first. It loads 50 events at a time, and more as staff scroll, as the work order’s Audit Log does. Other Audit Logs are unchanged.
- **FR-425 (SV-13728)** · S15-R27 — PO detail shows breadcrumbs in place of today’s back arrow: Tasks › Purchase Orders › \[PO number\] when opened from Tasks, otherwise Purchase Orders › \[PO number\]. The vendor invoice page shows Vendor Invoices › Delivery: \[number\] at the top left, or Receive Parts › Delivery: \[number\] when opened from Receive Parts. Create Return opened from a vendor invoice shows Vendor Invoices › Vendor Invoice \[number\] › Create Return, and from the Returns list Returns › Create Return. Create Credit shows the same, with Create Credit. Today’s bulk receive page shows Purchase Orders › Receive vendor parts in place of its back arrow (S6-R25). The History pages show Purchase Orders › History and Vendor Invoices › History. A work order opened from Tasks shows Tasks › Work Order \[number\]. List pages, such as Vendor Invoices, have no breadcrumbs. No page or message in this feature offers a Back button; staff go back with the breadcrumbs.
- **FR-426 (SV-13728)** · S15-R28 — The Purchase Orders list shows a PO until it is fully received, as today. A PO with no lines counts as not fully received and stays listed. A fully received PO leaves the list; its vendor invoices are on Vendor Invoices, and search still finds it (S13-R15).
- **FR-427 (SV-13728)** · S15-R29 — Each Purchase Orders row shows a Receive button, as today, including a PO with no lines (S6-R15); it is disabled on an inventory PO with no vendor (S6-R15). Add Part and History are in the row’s ⋮ (S2-R4, S15-R19).
- **FR-428 (SV-13728)** · S15-R24 — The list Audit Log shows the events from every PO’s history page at the active location (S15-R19), including POs that were deleted (S5-R15). A deleted PO’s events stay in it with its PO number.
- **FR-429 (SV-13728)** · S15-R25 — Anyone who can open the Purchase Orders list sees its Audit Log. Monetary values stay hidden without See Financial Data, as on the PO history page (S16-R13). If it fails to load, it shows “PO history could not be loaded.” with a Try Again button (S15-R9). Work-order and part-sale part events show to anyone who can open the list, with money hidden without See Financial Data, even though the work order’s own Audit Log needs Work orders › Create & Edit.
- **FR-430 (SV-13728)** · S15-R26 — Every PO on the Purchase Orders list can be ticked, one at a time or all at once with the header checkbox. Receive Selected opens today’s bulk receive page for the ticked POs that have parts to receive (S6-R25). When none of them do, it is disabled with the tooltip “Nothing to receive on the ticked POs.” As today, only staff with Vendor and order management › Create & Edit can tick POs. Receive Selected shows once one PO is ticked; today it shows only once two are ticked. The header checkbox shows a dash when some, but not all, POs are ticked.
- **FR-431 (SV-13728)** · S15-N1 — Fully received does not make the PO inaccessible or replace its history with only the vendor invoice.
- **NFR-011 (SV-13728)** · S15-N2 · NFR from PRD — A migration must not fabricate an action performed by an employee.
- **FR-432 (SV-13728)** · S15-N3 — Adding a part to a Draft PO must not label it already ordered or received. Part-history events and links do not bypass existing PO, part, location or financial access, and do not fabricate missing historical events.
- **FR-433 (SV-13728)** · S15-E1 — A legacy record with incomplete history still shows the information known and clearly distinguishes unavailable events.
- **FR-434 (SV-13728)** · S15-E2 — An older open PO in Purchase orders does not get a new overdue flag from its age alone.
- **FR-435 (SV-13728)** · S15-E4 — A part added to PO I2-1050 at 09:00 shows Added to PO in the PO’s history with its employee and date while the draft remains Draft. Actual order confirmation at 11:00 adds Ordered as a separate event. The later physical delivery adds Received; neither the draft addition nor placement pretends the part has already arrived.
- **FR-436 (SV-13728)** · S15-R9 — “PO history could not be loaded.” shows with a Try Again button. Keep the record visible and distinguish a load failure from an empty history.

</details>

<a id="story-16"></a>

<details>
<summary>S16 · Preserve page permissions and financial visibility</summary>

As a client’s administrator, I want to let staff do their permitted parts work so I can avoid granting financial or destructive access through a new entry point.

**Design** [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Settings › Roles & Permissions and Edit Role, as today; boards 13.1, 13.2, 1.7 and 1.8. Boards 1.7 and 1.8 show a role with Part Library and Inventory › Create & Edit but not Vendor and order management › Create & Edit: on Tasks it sees Inventory parts read-only, with each row’s Order button disabled and no Receive (1.7), and it can still set the current part number and add part numbers (1.8).

**Jira** [SV-13729](https://shopview.atlassian.net/browse/SV-13729)

**Form factor** Mobile-optimized for existing technician/work-order surfaces; desk receiving remains desktop-first.

Phone: same as desktop; permissions apply on every screen.
- Existing permission settings are configured for the user. PRD-27 adds no permission and no new role.

- **FR-437 (SV-13729)** · S16-R1 — Purchase Orders viewing uses Vendor and order management › View; normal purchase-order actions use Vendor and order management › Create & Edit. Receiving a work-order or part-sale line also works with Work orders › Order parts (Part sales › Create & Edit on a part sale), as today (S16-R20).
- **FR-438 (SV-13729)** · S16-R2 — Removal (except an unplaced part on a work-order PO, under S16-R4), draft discard and Delete PO use the right that removes a PO line today, Vendor and order management › Delete, as today. Cancel uses the right to receive the line (S5-R5).
- **FR-439 (SV-13729)** · S16-R19 — Delete PO (S5-R13) uses the right that removes a PO line today, Vendor and order management › Delete. No role gains or loses this right at release. Whole-PO delete is new. Delete Vendor Invoice (S13-R57) uses the same right, and no role gains or loses it at release.
- **FR-440 (SV-13729)** · S16-R20 · [Q2](#answer-Q2) — In Receive Parts, each line needs its destination’s receiving permission, whichever page Receive was opened from: Vendor and order management › Create & Edit for inventory lines, and Vendor and order management › Create & Edit or Work orders › Order parts (Part sales › Create & Edit on a part sale) for work-order and part-sale lines, as today. A line the user can’t receive shows read-only and isn’t saved. For example, a role with Work orders › Order parts and Vendor and order management › View, but not Vendor and order management › Create & Edit, can receive work order S2-1057’s radiator but sees the filters on PO I2-2001 read-only. Showing the line read-only is new; today the save is refused.
- **FR-441 (SV-13729)** · S16-R4 · [Q2](#answer-Q2) — Use the existing work-order ordering and undo permissions for the affected lines. Applying the same action in the Tasks workspace requires the same permission and access. Apply that destination’s existing ordering permission at the active location to add a confirmed original-order omission to a placed PO. Work-order placement and undo use Work orders › Order parts for the relevant PO; Part sales actions keep Part sales › Create & Edit.
- **FR-442 (SV-13729)** · S16-R5 — Staff with receiving permission can record quantities. Only staff with See Financial Data can see costs, selling prices, margins, taxes and totals. This includes any part cost displayed in Tasks or Receive, whether Tasks is grouped by work order or vendor. Viewing and exporting grant no authority to edit, release or post. The vendor copy is the one exception: it shows costs and the total, as today (S3-R7).
- **NFR-012 (SV-13729)** · S16-R6 · NFR from PRD — A user who cannot see/edit money cannot supply financial overrides through the receiving action.
- **FR-443 (SV-13729)** · S16-R7 — Without action permission, the action is unavailable and direct navigation/submission cannot perform it. Preserve permitted read-only work instead of a broken page.
- **NFR-013 (SV-13729)** · S16-R8 · NFR from PRD — Aggregating needs in the Tasks workspace does not silently grant new financial, destructive, location or job access.
- **FR-444 (SV-13729)** · S16-R9 — Apply existing financial and document permissions to freight allocation, a separate carrier payable and customer sell-price changes. Use the location-specific financial, vendor invoice-edit, customer-credit, settings and posting checks in S9-R12, S10-R17, S11-R17, S13-R41/R42, S18-R5 and S18-R12. Enforce the same checks on save, release and retry.
- **FR-445 (SV-13729)** · S16-R11 — Allow staff to open the Tasks workspace when they have Part Library and Inventory › View or Vendor and order management › View. Supply Chain shows in the Parts menu for staff with either permission. Within it, show only the records, locations, job links and actions their existing permissions allow. Opening the workspace does not grant the other area’s record access, receiving/edit/delete authority or financial visibility.
- **FR-446 (SV-13729)** · S16-R12 — Linking confirmed alternate/superseded part numbers or changing the designated Current part number requires Part Library and Inventory › Create & Edit. Receiving through another permission does not itself grant permanent catalog-reference editing. Staff with existing lookup access can search already confirmed numbers within their permitted records. Keep physical receiving available while an authorized catalog editor confirms a new reference, without silently merging parts or changing the catalog.
- **FR-447 (SV-13729)** · S16-R13 — Anyone who can open a PO sees its activity history, as work-order history follows access to the work order. Anyone who can open Vendor Invoices sees a vendor invoice’s history (S15-R19). Costs, prices, margins and other monetary details, including old/new monetary values in history, remain hidden without See Financial Data. Staff with permitted ordinary record access still see current ordering/receiving state and outstanding issues/follow-up needed for their work; they do not need history access for that operational context. History access does not grant financial or editing authority.
- **FR-448 (SV-13729)** · S16-R14 — Use the existing Work orders › Receive later permission for the service work-order exception. A user without it cannot use the exception through Tasks or another entry point.
- **FR-449 (SV-13729)** · S16-N1 — Receive Later does not grant financial access or cost-edit rights.
- **FR-450 (SV-13729)** · S16-N2 — Receiving permission does not grant return, default-setting or customer-invoicing permission. Of the cancelling actions, it grants only Cancel on lines staff can receive (S5-R5).
- **FR-451 (SV-13729)** · S16-E2 — A staff member with Part Library and Inventory › View but no purchasing view can open the workspace for permitted inventory context without gaining full PO details. Receiving inventory lines or adding to an inventory PO requires Vendor and order management › Create & Edit, as today, and money stays hidden without See Financial Data, as today. A view-only user does not gain receiving just by opening the page.
- **FR-452 (SV-13729)** · S16-R10 — “You do not have permission to perform this action.” Keep permitted read-only context, with breadcrumbs back to the page staff came from (S15-R27); do not apply any part of the denied change.

</details>

<a id="story-17"></a>

<details>
<summary>S17 · Keep QuickBooks bills complete and recoverable</summary>

As a bookkeeper, I want to have the completed vendor invoice appear in QuickBooks with the same total, lines and invoice number so I can avoid missing or duplicated supplier charges.

**Design** no board. Badges and messages on Vendor Invoices and Receive Parts in the [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV); the export itself is backend.

**Jira** [SV-13730](https://shopview.atlassian.net/browse/SV-13730)

**Form factor** Desktop-first.

Phone: not needed, because these stories change no screen a phone user opens.
- The location intends to use an already supported QuickBooks configuration, with required account mappings and tax treatment confirmed against the client’s accountant-approved policy. An intentionally unconnected client can receive without a failed-export state. This feature does not automatically configure the customer’s books or add QuickBooks Desktop support.

- **FR-453 (SV-13730)** · S17-R1 — For an eligible vendor invoice, create one QuickBooks bill. Use the full vendor invoice number if it fits. When the vendor’s invoice number is longer than 21 characters, the QuickBooks reference is its last 21 characters. The vendor invoice shows it as QuickBooks reference. If that shortened reference is already used by another vendor invoice for the same vendor in the same QuickBooks company, show the vendor invoice in QB Unexported under S17-R4 with the reason “QuickBooks reference already used by another vendor invoice”, and generate a distinct shortened reference on retry. Receive accepts and preserves the full printed number in ShopView and Accounting Hub. Keep the original PO links traceable in ShopView. Distinct invoices against one PO export as distinct vendor invoices under their own vendors and invoice numbers. A linked vendor credit or additional vendor invoice (S13-R16) exports to QuickBooks with the original vendor invoice’s number in its memo, whether or not it comes from a return; a failure follows S17-R4. New: today only return credits reach QuickBooks (related: SV-12298).
- **FR-454 (SV-13730)** · S17-R2 — The QuickBooks bill has the same total, part lines, tax, freight and vendor charge amounts as the ShopView vendor invoice, each on its mapped account. Export a separately invoiced carrier amount as the carrier’s own vendor invoice. Each QuickBooks bill line carries the ShopView line total rounded to the cent (S6-R13), so the QuickBooks bill total equals the received total (S13-R7).
- **FR-455 (SV-13730)** · S17-R3 — Different vendors may use the same vendor invoice number. If authorized staff confirm under S13-R41 that the same vendor issued separate vendor invoices to two locations on the same books, or confirm location shares under S13-R42, export each eligible vendor invoice with its own QuickBooks bill ID. Keep the same printed number on both QuickBooks bills when it fits under S17-R1.
- **FR-456 (SV-13730)** · S17-R4 · [Q6](#answer-Q6) — If an intended export fails or required setup is missing, retain the saved receipt and show the vendor invoice in QB Unexported. On Vendor Invoices, its Status cell shows a QB Unexported badge, with the reason and a Retry button under it. Only staff with See Financial Data and Vendor and order management › Create & Edit at the vendor invoice location can retry. A QuickBooks-only problem is not a hold under S13-R23 and doesn’t block payment. A delete or in-place total change that QuickBooks would refuse is caught before anything changes (S13-R64), so it doesn’t land in QB Unexported.
- **NFR-014 (SV-13730)** · S17-R5 · NFR from PRD · [Q6](#answer-Q6) — If QuickBooks already created the vendor invoice, retrying its export reuses that ShopView vendor invoice’s own QuickBooks bill ID, including after a lost response. A matching vendor invoice number alone cannot identify the vendor invoice to reuse. Correcting setup or retrying does not receive parts again or create a duplicate.
- **FR-457 (SV-13730)** · S17-R6 — Existing exported legacy vendor invoices remain unchanged on release. Authorized later financial corrections follow S13-R16 and the confirmed inventory/job-cost and closed-period treatment, rather than an unrequested receipt reversal. Preserve the original vendor invoice and the separately traceable correction without receiving parts or counting the supplier charge again.
- **FR-458 (SV-13730)** · S17-R10 — Authorized later actual-cost adjustments follow the confirmed inventory/job-cost outcome. For a client using Accounting Hub with Fiscal Period Closure live, they are dated under S9-R13; otherwise they post in an open period as corrections do today. Either way, there is no automatic backdating, period reopening or changes to the issued customer invoice or payment. Preserve original dates and trace the separate correction to its source vendor invoice/receipt.
- **FR-459 (SV-13730)** · S17-R11 — Include every PO number linked to the vendor invoice in the note on its single QuickBooks bill, including any work-order, part-sale or inventory PO created during receiving. Use the vendor invoice reference under S17-R1 and retain the full printed supplier number in ShopView.
- **FR-460 (SV-13730)** · S17-N1 — A client intentionally not connected to QuickBooks is not presented as a sync failure.
- **FR-461 (SV-13730)** · S17-N2 — A vendor invoice not sent to QuickBooks, because the client isn’t connected or the vendor invoice is held, does not count as a successful export or silently remove unresolved work.
- **FR-462 (SV-13730)** · S17-E1 — Napa issues invoice 123 for $300 to Calgary and a separate invoice 123 for $200 to Edmonton. After confirmation under S13-R41 and export of both, QuickBooks shows two vendor invoices numbered 123 with distinct IDs. Retrying either export, even after a lost response, preserves both IDs and amounts. The count stays at two.
- **FR-463 (SV-13730)** · S17-R7 — “Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported.” Keep the receipt and unresolved export visible; show the actual actionable reason in QB Unexported.

</details>

<a id="story-18"></a>

<details>
<summary>S18 · Keep Accounting Hub bills and credits aligned</summary>

As a bookkeeper, I want to see the vendor invoice in Accounting Hub with the same total and lines so I can keep parts and accounting records consistent.

**Design** no board. Badges and messages on Vendor Invoices and Receive Parts in the [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV); Accounting Hub changes are backend.

**Jira** [SV-13731](https://shopview.atlassian.net/browse/SV-13731)

**Form factor** Desktop-first.

Phone: not needed, because these stories change no screen a phone user opens.
- Per-line credit routing depends on SV-13611 (vendor credits back to COGS).
- Engineering builds the Accounting Hub changes this feature needs as part of PRD-27: vendor payments and payment runs skip held vendor invoices (S13-R35), and Accounting Hub receives each vendor invoice’s hold status (S18-R11).
- Engineering verifies Delete Vendor Invoice (S13-R57) and in-place edits (S13-R61) against a vendor invoice line that Accounting Hub has registered as a fixed-asset source. Accounting Hub flags a voided or changed vendor invoice and refuses an amend that would drop a live asset source claim; a refused amend follows S18-R7.
- The client uses Accounting Hub. Each part and charge follows the client’s accountant-confirmed recognition, account-mapping and tax treatment, including its work-in-progress/cost-of-sales or cash-basis policy where applicable. This does not introduce automatic work-in-progress journals or silently configure accounting policy.

- **FR-464 (SV-13731)** · S18-R1 — Create one Accounting Hub bill per eligible vendor invoice at each location, for the received total (S13-R7), with the original PO references kept in ShopView. A separately invoiced carrier charge has its own payable. Keep an unposted vendor invoice under review in ShopView’s Vendor Invoices. Send one vendor invoice, with the full vendor invoice number, to Accounting Hub once all holds clear. A vendor invoice with no hold posts automatically, as today.
- **FR-465 (SV-13731)** · S18-R2 — Mixed stock and job/part-sale lines post to the accounts mapped for stock and for job or part-sale cost, on one vendor invoice. Every freight line posts to the Freight account (S10-R16). Every vendor charge, including a negative one for a discount, posts to the Other Vendor Charges account (S18-R13). Internal Work Orders’ category routing applies once it is released (SV-11665). A linked credit or additional vendor invoice posts each line to the account its original line used, and a tax-only correction to the tax account the original vendor invoice used. ShopView’s vendor invoices, linked credits and additional vendor invoices are corrected only in ShopView; Accounting Hub keeps them read-only.
- **NFR-015 (SV-13731)** · S18-R3 · NFR from PRD — Repeating or replaying a previously recorded action does not create another payable, stock movement or vendor invoice.
- **FR-466 (SV-13731)** · S18-R4 — Keep the original vendor invoice and each separately recorded correction distinct and traceably related. Record the correction as S13-R16 defines; a correction does not itself duplicate physical stock or supplier liability.
- **FR-467 (SV-13731)** · S18-R5 — Receipt and financial follow-up remain recoverable when accounting processing is incomplete. Do not present a missing vendor invoice as successfully posted. When a receipt with freight or a carrier invoice needs the Freight account and it isn’t set, save the receipt and vendor invoice, and the vendor invoice holds as Freight account needed (S13-R23). Staff with Accounting › Accounting settings can use Open Accounting Hub settings on that vendor invoice and return to the same vendor invoice. Only staff with See Financial Data and Vendor and order management › Create & Edit at the vendor invoice location may retry after other checks clear. Post the same vendor invoice once without repeating stock movement.
- **FR-468 (SV-13731)** · S18-R12 — For a QuickBooks client with no freight account mapped, save the receipt and vendor invoice and show the vendor invoice in QB Unexported with Freight Account Needed (S17-R4). Once staff with access to the QuickBooks account mappings set the freight account, Retry exports it. It doesn’t block payment.
- **FR-469 (SV-13731)** · S18-R13 — Other Vendor Charges has an account setting beside Freight: in Accounting settings for Accounting Hub clients, and as a row in the Accounts section of Administration › Integrations › QuickBooks, after the Freight account, for QuickBooks clients. Every vendor charge posts to it. Part cost, job cost and Avg Cost don’t change.
- **FR-470 (SV-13731)** · S18-R14 — For an Accounting Hub client, when a vendor invoice with a vendor charge needs the Other Vendor Charges account and it isn’t set, the receipt and vendor invoice save and the vendor invoice holds as Vendor charges account needed (S13-R23), with a Choose Vendor Charges Account button for staff with Accounting › Accounting settings.
- **FR-471 (SV-13731)** · S18-R15 — For a QuickBooks client, when a vendor invoice with a vendor charge needs the Other Vendor Charges account and it isn’t mapped, the vendor invoice shows in QB Unexported with Vendor Charges Account Needed (S17-R4). Retry exports it once the account is mapped, as S18-R12 does for freight. It doesn’t block payment.
- **FR-472 (SV-13731)** · S18-R6 — Existing Accounting Hub bills remain unchanged at release, including historical supplier numbers.
- **FR-473 (SV-13731)** · S18-R9 — A supplier credit follows the originating charge’s confirmed stock/job/freight/tax treatment and remains distinct from the original vendor invoice. Keep refundable cores separate, and do not treat core, freight or fee involvement as an automatic correction exception. Distinguish price-only value adjustments from physical-return quantity effects so each occurs once. A supplier credit posts to the same accounts as the vendor invoice lines it credits. A credit against freight posts to the Freight account and changes no line’s cost.
- **FR-474 (SV-13731)** · S18-R11 — Send each vendor invoice’s hold status to Accounting Hub when a hold is applied or cleared, including on an unposted vendor invoice, so Accounting Hub can apply S13-R33 and S13-R35. When a held vendor invoice is deleted (S13-R57) or cancelled with Not A Separate Vendor Invoice (S13-R44), tell Accounting Hub, so the vendor invoice no longer blocks its period under S13-R33. For a hold under S13-R52, send the held change’s date with the hold status. When Accounting Hub reverses a deleted vendor invoice (S13-R57), the reversing entry is dated on the vendor invoice’s own date; Delete is offered only while that period is open.
- **FR-475 (SV-13731)** · S18-R10 — Actual-cost changes update the relevant inventory/job cost/cost of sales and profitability while preserving the issued customer invoice and payment. Before posting an adjustment affecting a closed period, apply S9-R13. Do not automatically backdate, reopen a period or infer an exception from a paid or partially paid vendor invoice, core, freight or fee.
- **FR-476 (SV-13731)** · S18-N1 — Do not split a vendor invoice merely to route stock and job costs differently.
- **FR-477 (SV-13731)** · S18-N2 — Do not assume QB Unexported is Accounting Hub’s recovery screen or silently convert an accounting-processing problem into another receipt.
- **FR-478 (SV-13731)** · S18-E1 — Onboarding or replay of older accounting records must preserve the same original invoice identity and total without duplicating it.
- **FR-479 (SV-13731)** · S18-R7 — “Receipt saved. Accounting completion still needs attention.” Keep the saved receipt and outstanding financial state visible; do not show the vendor invoice as successfully posted or require receiving the parts again.

</details>

<a id="story-19"></a>

<details>
<summary>S19 · Expose truthful vendor invoice line destinations</summary>

As an integrator, I want to read each vendor invoice line’s current destination and trace its original purchase so I can keep connected records truthful after an authorized reassignment.

**Design** no board (API only).

**Jira** [SV-13732](https://shopview.atlassian.net/browse/SV-13732)

**Form factor** API only.

Phone: not needed, because these stories change no screen a phone user opens.
- Depends on an update to the vendor invoice API (SV-14670), owner Dusan Bulovan, before or with this release. Engineering defines the fields with him.
- The organization has the existing Open API access for vendor invoices.

- **FR-480 (SV-13732)** · S19-R1 — Each readable vendor invoice line identifies its current permitted destination: work order, part sale or Inventory, with the relevant job reference where applicable.
- **FR-481 (SV-13732)** · S19-R2 — Retain existing PO references on vendor invoices. This feature does not add a purchase-order endpoint. The Open API’s Purchase Orders endpoints keep creating placed POs, as today; list and view show each line’s placed state, and receiving a Draft line places it. On a vendor invoice with several POs, the existing PO fields (purchase\_order\_id and purchase\_order\_number) return the lowest PO, and a new field lists every PO. Lowest compares the sequence after the dash as a whole number, and otherwise compares the full number as text ignoring letter case, so PO I2-998 is lower than PO S2-1050. Equal sequences, such as I2-3001 and A2-3001, compare the full number as text. An Open API receive call covers one PO. A second call with the same vendor and vendor invoice number as a saved vendor invoice is refused with a message naming that vendor invoice and Continue Receiving in ShopView.
- **FR-482 (SV-13732)** · S19-R3 — Do not infer all destinations from a vendor invoice-wide type or an order-number letter when one invoice contains mixed destinations.
- **FR-483 (SV-13732)** · S19-R4 — When an original source reference is unavailable, deleted or not reliably recorded in historical data, identify it as unavailable rather than guessing a job, recreating a deleted reference or silently presenting the current destination as the original purchase. Expose a current destination only where it is reliable and permitted; the original PO/vendor invoice identity and amount remain intact.
- **FR-484 (SV-13732)** · S19-R5 — After an authorized reassignment or correction, connected systems can read the current permitted destination while the original purchasing attribution and correction history remain separately traceable within existing access. Do not overwrite the original purchasing reference merely to show the current job. Preserve the original PO/vendor invoice identity and total, and existing customer-document and accounting locks; exposing current data does not itself authorize a financial reposting or a new purchase-order endpoint.
- **FR-485 (SV-13732)** · S19-R6 — Integrators can continue to identify the permitted source of each vendor invoice line with either supported PO-numbering choice.
- **FR-486 (SV-13732)** · S19-R8 — If one vendor invoice line is split between permitted destinations, connected systems can read each current destination and its assigned quantity linked to the same original invoice line. The destination quantities reconcile to the original line quantity, with one unchanged invoice total and no duplicated purchased quantity, invoice line amount or vendor invoice. Preserve separately traceable original purchasing attribution and authorized correction history; reading the split grants no new reassignment, stock, financial or record access.
- **FR-487 (SV-13732)** · S19-R9 · [Q20](#answer-Q20) — Return every vendor invoice under review through the vendor invoice API list, detail and updates, with its hold status. A deleted vendor invoice, or one cancelled with Not A Separate Vendor Invoice (S13-R44), no longer appears in list or detail, and updates report it as deleted (S13-R57). Keep existing record, location and financial access rules. Per [Q20](#answer-Q20), updates don't report a deleted or cancelled vendor invoice in this release; it drops out of list and detail, and the API docs tell integrations to recheck the full list.
- **FR-488 (SV-13732)** · S19-R10 — A vendor invoice covering several POs lists every PO number, and each line keeps its destination under S19-R1.
- **FR-489 (SV-13732)** · S19-N1 — An invoice with work-order and Inventory lines returns each line’s own destination, even when the invoice-level type says Work order.
- **NFR-016 (SV-13732)** · S19-N2 · NFR from PRD — Apply the connected app’s existing record, financial and location access to vendor invoice list, detail and updates.
- **FR-490 (SV-13732)** · S19-E1 — An invoice mixing two work orders and stock cannot be presented as three separate copies merely to supply a single type.
- **FR-491 (SV-13732)** · S19-E2 — A part received against work order S2-1042 is reassigned to S2-1057 by an authorized user. Connected systems read S2-1057 as the current permitted job destination, while original S2-1042 purchasing attribution and the correction remain traceable. The original PO/vendor invoice identity and amount remain intact. This does not infer that every connected system automatically rewrites its historical financial records.
- **FR-492 (SV-13732)** · S19-E3 — One original vendor invoice line contains 10 filters: six assigned to work order S2-1042 and four to Inventory. Connected systems can read six for that job and four for Inventory, tied to that original line. The purchased quantity is still 10 and the invoice total is counted once; the split is not two copies of the ten-filter purchase. Existing authorized movement and financial safeguards still apply.
- **FR-493 (SV-13732)** · S19-E4 — Staff save one vendor invoice with a blank line cost, so it holds (S13-R28). The vendor invoice remains visible to permitted staff in ShopView. A connected app can read the vendor invoice with its hold status while the hold remains. After the hold clears, it sees the status change on the same vendor invoice, with the original vendor invoice number and the same PO links.
- **FR-494 (SV-13732)** · S19-R7 — “Vendor invoice information could not be loaded.” shows with a Try Again button. Return the existing readable record where available without fabricating a source; detailed external error wording follows the existing API conventions.

</details>

<a id="architecture"></a>

## 2. Architecture Overview

Keep the existing Inventory, VehicleService, Pricing and Accounting boundaries. The change that connects them is a **receipt** with immutable provenance. A PO number identifies a purchase record, a vendor order identifies a buying action, a receipt identifies what arrived together, and a vendor invoice identifies the amount owed. A single invoice can have many receipts and POs. A single PO can supply many invoices.

```text
Tasks / PO / work order / part sale / bulk / Quick Receive / public receive
    → scoped command + current permissions + expected versions
    → one vendor × workplace × legal entity × currency
    → PO → vendor order → original order line
                           ↓ quantity applied
      invoice ← receipt ← receipt line → current destination allocations
         │         │                  → inventory movement or job cost
         │         └ immutable event → authorized history
         ├ review reasons → payment / close eligibility
         ├ posting revision → Accounting outbox → Hub bill and journal
         └ sync revision → QuickBooks bill or actionable retry

Carrier invoice → its own payable, tax and freight. No PO, stock or job allocation.
```

**Current boundaries.** ShopView was inspected at `60cc5aeeff` against develop `77e9b55263`. The accounting UI lives here. Hub paths below refer to the separate shopview-accounting repository at origin/develop `956b04345`. Its local checkout predates these processors. The tables in §6 use root-relative paths in each repository.

- Today `useReceiveView` can write a vendor and submit an order at a time. `RequestedPartsReceived` constructs Delivery inside the PO loop. `ReceiveADelivery` has a second creation path. Shift those entry points to one application service. After a successful commit, inventory, job and history subscribers consume the same persisted IDs. Each effect has one owner. Remove the second dispatch for the same fact while preserving legacy caller responses.
- `resolveOrders` and `stampBillLineRouting` cannot rediscover the just-written delivery by invoice text. Pass the saved document and line IDs through directly. Include a separate source link per allocation in accounting. The Hub's current `BillCreatedProcessor` uses a header boolean. It cannot distinguish a job radiator from a stock filter on one bill.
- `Delivery` owns the invoice number, tax, terms, settlement, holds and export identity. One `Receipt` groups the lines received together, including lines from several POs. A carrier invoice is a separate `Delivery` with no physical receipt or PO. S13-R4 appends a new receipt after confirmation, preserving earlier receipt facts. A reassignment changes current allocations, keeping original quantity and provenance. Supplier credits and customer credits are different documents.
- The server computes eligible actions and authoritative totals. Vue renders the permitted projection and keeps unsaved values local. Change of workplace cancels outstanding requests and clears selections, edits, cached financial projections and links. A late response must still match the session and workplace before being applied.

<a id="decisions"></a>

## 3. Technical Decisions

| ID | Engineering choice | Reason | Owner |
|---|---|---|---|
| D1 · Authorization | Resolve the existing permission grants at the server per action, source, location and field. Share the result with Vue. | Catalog permissions on delete and coarse work-order edit rights cannot express S16. A missing field or a hidden button cannot secure a direct request. | Planner |
| D2 · References | Use durable, transactionally allocated PO references and resolve job ownership by ID. Recheck collisions at reservation. | Redis can lose a consumed number. Display numbers diverge when alternate numbering is enabled. | Planner |
| D3 · Atomicity | Give each vendor and location submission an idempotency key. Lock the duplicate group, payable and affected PO IDs consistently and revalidate the version before commit. | The current loop across POs can split one bill. A uniqueness constraint on the printed number alone rejects valid repeats. | Planner |
| D4 · Wire format | Use camelCase in new private command DTOs and Vue types. Preserve existing keys through adapters. Use snake_case additions in public and accounting contracts. | The consumers have distinct conventions and deployed clients must keep working. | Planner |
| D5 · Current reads | Use the writer for mutation dependencies, financial state, immediate receipt results, Tasks and current document detail. Return changed rows to the Vue cache. | A stale balance or hold can allow an invalid follow-up. A time-limited replica pin cannot guarantee freshness. | Planner |
| D6 · Bounded lists | Keep lag-tolerant DBAL reads on the reader. Page stable group IDs before fetching lines and batch enrichments. | Fan-out distorts group counts. Independent reporting and browsing can tolerate lag once direct refreshes use the write result. | Planner |
| D7 · Q10 · Release sequencing | Option A. Deploy compatible storage, readers and Accounting Hub consumers first. Launch the new purchasing and receiving behavior for all clients together in the following release. | The extra deployment gives ShopView and Accounting Hub a compatible rollback target before new invoice shapes and events are written. A single coordinated deployment would require the current releases to understand those records. | Engineering · 2026-12-22 |
| D8 · Q11 · Invoice ownership | Option A. Extend Delivery as the vendor invoice. Each physical receipt belongs to one Delivery and its lines identify the originating PO items. | Existing invoice IDs, settlements and accounting links stay intact. A separate payable would require a new identity bridge and reconciliation across payments, reporting and integrations. | Engineering · 2026-12-22 |
| D9 · Precision | Use decimal quantities and five-place cost with the existing line-total rounding boundary. Keep confirmed zero separate from unknown. | Using rounded cents as the source cost changes extended amounts and conceals which invoices must be held. | Planner |
| D10 · Delivery to accounting | Version the outbox schemas, deploy compatible consumers first and key retries by document identity and revision. | One logical bill can contain several routes. Replaying an old event must retain its original posting meaning. | Planner |
| D11 · Q12 · Legacy part assignees | Resolve the last qualifying action per open part using either a direct request ID or the received part’s verified request link. Preserve Unassigned where evidence is insufficient. | The sample directly matched 16 of 282 receipts. WorkOrderEventDispatcher can record a partId without a partRequestId. Ignoring this path can assign the earlier buyer instead of the receiver. | Planner |
| D12 · Receipt correction and PO remainder | Apply the quantity difference once against the original order line, its dependent core and the relevant stock or job cost. Link the financial difference separately and exclude it from physical receipt processing. | Product Q4 applies S13-R16 to late units on a paid or closed line. The current edit handler already adjusts the PO by the quantity difference for unpaid edits and refuses paid edits. | Planner |
| D13 · Existing parts after the setting changes | Use a transition scoped to already authorized, unplaced vendor parts. Share eligibility between launch and later switches off, with an idempotent update keyed to the transition. | Q9 needs retroactive visibility and an overdue date. Replaying approval would also risk picking stock or recording unrelated staff actions. | Planner |
| D14 · Two Tasks save modes | One `POST /orders/tasks/save` with `mode`. `allOrNone` for the Requested-tab bar Save: precheck, then one transaction for every ticked row. `independent` for the leave-page Save Changes prompt: each row on its own, successes acknowledged. A row's Save is a one-edit call. | S1-R21 requires all-or-none on the bar; Q7 answered only the Save Changes prompt (S1-R52). One endpoint keeps field rules and audit in one place. | Planner |
| D15 · Schema ownership | Persisted entities get a Doctrine XML mapping in their module: ExportReview, InvoiceCorrection, FreightReview, PurchasingActivity and the ReceiptCost embeddable on DeliveryItem; revision-to-external-ID tracking extends the existing Bookkeeping mapping (P11). Tables written only through DBAL (purchase_order_reservation, purchasing_submission, invoice_identity) are created by hand-written migrations and added to `schema_filter` in `api/config/packages/doctrine.yaml`, as the repository already does for DBAL-only tables. Each is written through a Domain repository interface with a DBAL implementation in Infrastructure; application services never touch the connection. | `migrations:diff --allow-empty-diff` must stay empty, and an unmapped table outside `schema_filter` would be proposed for removal. | Planner |
| D16 · Activity journal in Phase 3 | Create PurchasingActivity and its mapping in Phase 3, the first phase that places, undoes and cancels. Store the last eligible actor and the overdue origin there and on OrderItem. Phase 4 reads them for Assignee and overdue; Phase 12 adds the history read side, backfill and search. | Phase 4 depends only on Phases 1–3, so storage created in Phase 12 could not serve S1-R7 or S1-R22. | Planner |
| D18 · Excess confirmation scope | The new receipt command and the correction endpoint require `confirmExcess` for a supplier line above the combined quantity still outstanding on its matched orders (S6-R9, S7-R10). Legacy private payloads and the public API keep today's acceptance of an excess, their request standing as the confirmation. | The confirmation is a Receive screen rule; an open older page or an API client has no prompt to show, and refusing them would break working callers during the release. | Planner |
| D19 · Success-measure data | Record `purchase_receipt.origin` on every receipt and a nullable `inventory_delivery.posted_at`, set once by whichever accepts the vendor invoice first: Accounting Hub (Phase 10), QuickBooks (Phase 11), or, with no accounting connection, a save with no hold (Phase 6). Nothing is backfilled. The pre-release baselines the PRD asks for are read in FoxyDB from today's records before release; these columns serve the measures from release on. | The PRD's Success measures need the retro check's per-screen receipt counts and the 7-day not-posted guardrail, and neither can be derived from today's tables. Derived data for a PRD requirement, so a decision, not an addition. | Wizard |
| D17 · Vendor invoice number length | No DDL. `inventory_delivery.invoice_number` is already VARCHAR(255) and its mapping has no length. Raise the three private request DTO limits, the FE constant and its test from 21 to 100 (Phases 5 and 6), and the public API's `ReceivePurchaseOrderInput::INVOICE_NUMBER_MAX_LENGTH` with its message and documentation (Phase 12). Keep QuickBooks' own 21-character rule in Phase 11. After a rollback to release A, an invoice whose number is 22–100 characters still opens, but A refuses edits to it (§8). | “Widen to 100” would have narrowed a financial column and broken the empty-diff gate. | Planner |

Use the Q12 results as fixtures for the migration rehearsal. Preserve each legacy Delivery, including distinct documents that share a printed number.

**Dependencies.** Reuse the existing locks, decimal values, DBAL query ports, cache and outbox machinery. No new runtime library is proposed. Publish a compatible version of `shopview/accounting-contracts` and update the Hub lockfile before emitting its schemas. Coordinate the vendor invoice API with Dusan Bulovan under SV-14670. Its December 23 scope update leaves out the hold status (S19-R9), the PO line's placed state and placing a draft line on receive (S19-R2), and deletion reporting (Q20). Product still needs the first two for this release, once Phases 6 and 3 build holds and placement, under a separate ticket (B3). Dusan extends the public API last, once the feature is signed off (his comment on SV-14670), still within this release as the PRD's prerequisite requires. Preserve the per-line credit routing already delivered by SV-13611. Respect deployed Fiscal Period Closure, tier pricing and Internal Work Orders behavior when present. These integrations do not expand this project into their implementation.

<a id="schema"></a>

## 4. Database Changes

### New tables / modified tables

Proposed logical shape. Match mapped ID types, decimal precision, character sets, timestamp conventions and tenant keys to the target schema. Core uses Doctrine XML in each module's Infrastructure/Doctrine directory. Add a mapping for each persisted entity and register owned value objects or embeddables. Hub owns its own migrations, workspace scoping and UUID conventions.

**Schema ownership (D15).** Mapped: `vendor_order` (P3), `purchasing_activity` (P3), `part_number_alias` (P2), `purchase_receipt` and `receipt_allocation` (P5), `invoice_review` as ExportReview (P6), `invoice_correction` as InvoiceCorrection (P9), `freight_review` as FreightReview (P9), `invoice_charge` and `freight_allocation` (P8), and the ReceiptCost embeddable on `inventory_delivery_item` (P7). DBAL-only, hand-written migration plus a `schema_filter` entry: `purchase_order_reservation` (P3), `purchasing_submission` (P5), `invoice_identity` (P6). Each phase that owns a table lists its mapping or the `doctrine.yaml` change in its file table.

| Phase · storage | Entity or writer and fields | Key and constraint |
|---|---|---|
| 1, 3 · inventory_order and inventory_order_item | Order / OrderItem. Nullable purchase lifecycle metadata, release-day marker, original quantities, placement origin, remaining cancellation, draft destination, ordered number snapshot, revision. Keep legacy status interpretable. | (workplace_id, work_order_id, created_on, id), (order_id, vendor_order_id, id), part_request_id. Compare exact quantities before applying deltas. |
| 3 · purchase_order_reservation, vendor_order | Number allocator and VendorOrder. Durable counter or consumed reference ledger, owner, retired timestamp, vendor, PO, actor and placement time. Keep the same-job exception explicit. | Unique location and reserved reference for independent reservations, scoped vendor order ID and PO lookup. One vendor can have several orders on one PO. |
| 2 · part_number_alias | PartNumberAlias. Organization, canonical part identity, original spelling, normalized comparison key, confirmed-by/time, current and last-received references. | Organization and key lookup plus location and exact comparison key on the stock identity. Serialize changes to competing keys. One current reference. |
| 3, 12 · purchasing_activity and part metadata · D16 | Append-only source action, actor when known, timestamp, targets, before/after and reason. Created in Phase 3 with its mapping. Store last eligible actor and overdue origin on the actionable part or its scoped companion row (OrderItem for placed lines). Phase 4 reads them; Phase 12 adds the history read side and backfill. | (workplace_id, target_id, occurred_at, id), (workplace_id, occurred_at, id), (workplace_id, assignee_id, part_id). Unique source event and target. |
| 1, 5, 6, 7 · inventory_delivery and inventory_delivery_item · D8 | Delivery keeps its primary key as invoice ID. Leave `invoice_number` unchanged: it is already VARCHAR(255) and its mapping has no length (D17). Add the comparison key, kind, revision and financial state, plus a nullable posted_at: when the accounting system first accepted the vendor invoice, as the PRD defines Posted (Phase 5 names who writes it). Keep delivery_id on DeliveryItem and add nullable receipt_id, cost evidence and ordered/received snapshots. Each physical line keeps its original order_item_id. | (workplace_id, vendor_id, number_key, id), (workplace_id, updated_at, id), (delivery_id, receipt_id, id), (order_item_id, delivery_id). Only link a receipt belonging to that same delivery. Header order_id and order_number become optional once compatible readers can handle a carrier. |
| 5, 6 · purchase_receipt, receipt_allocation, purchasing_submission | Receipt stores delivery_id, actor, received_at, note and origin, the screen or API it was saved from (values in Phase 5; PRD Success measures). Each DeliveryItem in that receipt carries its quantity and source item. ReceiptAllocation links the original delivery item to the current destination, quantity and effect references. Submission stores request fingerprint and committed IDs. | (delivery_id, received_at, id), (delivery_item_id, id), unique (workplace_id, actor_id, request_id). Active allocations reconcile to the original line quantity. |
| 6, 9 · invoice_identity, invoice_review, invoice_correction | Identity lock and reviewed group, printed total, confirmation history, active reasons, held change's local date, original and related document IDs, deletion marker and version. | Unique lock per authorized comparison scope, vendor and normalized number. Separate location claim from cross-location group. Index holds by workplace, state, accounting date and ID. Keep the deletion marker for identity and history; updates don't report deleted or cancelled vendor invoices (Q20). Key the books group by organization and Hub workspace or QuickBooks company, falling back to the organization when unconnected (Q5). |
| 7, 8 · invoice_charge, freight_allocation, customer freight | InvoiceCharge and FreightAllocation. Charge kind, source receipt for parts freight, label, signed amount, tax treatment and stable line order. Each receipt’s new freight owns its own frozen allocation. Store shares and each contribution to a distinct editable customer freight row, including taxability and recovery status. | (invoice_id, id), unique (charge_id, receipt_line_id), (job_id, charge_id). Retain source and customer overrides independently. |
| 10, 11 · accounting integration | Extend Bookkeeping mappings and revision-to-external-ID tracking. Hub adds scoped hold records even before a bill exists, mapping keys and last-applied revision. | Unique destination, company/workspace, source document, operation and revision. Support workspace, effective date and unresolved status lookups. Preserve old external IDs. Keep the QB delete operation and remote bill reference available after removal of the local invoice (Q6). |
| 12 · public changes and reports | Keep the invoice revision queryable under existing organization scopes. Use the existing updated_at and ID cursor wherever possible. | Update on allocations and hold transitions. Deleted and cancelled vendor invoices leave list and detail and aren't reported through updates (Q20). No aggregate report table unless evidence warrants a separate decision. |

```sql
-- Shape only. Derive actual column definitions from the mapped production schema.
ALTER TABLE inventory_delivery ADD COLUMN number_key VARCHAR(100) NULL;
CREATE INDEX idx_delivery_vendor_key
    ON inventory_delivery (workplace_id, vendor_id, number_key, id);
CREATE INDEX idx_purchase_job_created
    ON inventory_order (workplace_id, work_order_id, created_on, id);
```

Use `bin/console doctrine:migrations:generate` for the actual timestamp. Write the SQL by hand after inspecting already-existing indexes and production column definitions. Register hand-managed foreign keys in `MANUALLY_MANAGED_FOREIGN_KEYS`. Verify `bin/console doctrine:migrations:diff --allow-empty-diff` reports no changes. Avoid autogenerated SQL against expression indexes. Do not select a version number in advance.

### Data migrations

1. Expand with nullable columns, side tables and compatible indexes. Check old writers against the expanded schema. Prefer immutable IDs as bridging keys. Deploy fallback readers before the first new shape is written.
2. Capture the launch boundary per location. In a restartable, keyset-paged CLI, watermark each tenant and commit short batches. Read only the remaining cohort, compare source revisions and skip newer rows. Re-run catch-up after the old writer drains. Log counts, unmatched sources and duplicates without invoice text or customer data.
3. Seed number floors and confirmed legacy links from existing IDs. Preserve actual numbers including UUID-like text, duplicate histories, accounting IDs, paid states and vendor splits. No bulk merge, split, renumber, synthetic order, staff action, re-export or new hold on old invoices. Retain a fallback to legacy read paths where links cannot be proven. Preserve release-day deletion and overdue rules separately from current status.
4. For S1-R22, read quoted, ordered and received work-order history for open requests as of the release cutoff. Exclude technician requests. Use the indexed organization, entity type, work-order ID, occurred_at and event ID lookup. Read the full relevant history in pages, independent of the sample window. Resolve the direct `payload.partRequestId` or, for a receipt with only `payload.partId`, batch-load the matching `work_order_part` rows by primary key and read `part_request_id`. Convert validated UUIDs using the existing binary mapping. Require the same organization, workplace and work order, check line ownership where available and reject contradictory links. Never guess from a part number, vendor, time or invoice alone.
   - For each open request, order attributable actions by occurred_at and event ID, newest first. Use the recorded actor of the last qualifying action. Leave the assignee unset when no qualifying action can be linked. Every `entity_event` row has an actor (`user_id` is NOT NULL); keep the actor check only as a guard for a user that no longer resolves. Preserve source events, log unresolved cases as counts and avoid overwriting newer assignments on catch-up.
   - New writes record the authenticated actor and stable part or request identity with the action in the same transaction. Apply S15-R32 and Q9 to service and part-sale vendor parts. At release B, select only already authorized, still unplaced eligible lines in locations with Require Ordering Parts off. Create or reuse the job PO, preserve quantity and missing-vendor status, and set Receive eligibility and the local overdue origin to launch day. Keep earlier receipt and placement history intact.
5. Reconcile order, physical receipt, stock, payable, credit, payment and external reference counts and amounts per location and status before switching writers. Re-running the CLI must produce no new movement, outbox message or staff event. See §8 for mixed-version tests.


<a id="interfaces"></a>

## 5. API Changes

### New endpoints

These are proposed private routes under `/api/inventory`. Keep Symfony's existing authenticated workplace resolver, DTO validation, command/query handlers and response/error envelope. Match controller DTO and TypeScript names using D4. Braced values are scoped IDs. No request may substitute a workplace, actor, role, period state or accounting account for server resolution.

| Method and suffix | Request → permitted result | Authority and failure cases |
|---|---|---|
| GET /orders/tasks | tab, groupBy, search, assigneeIds, sort, direction, page → counts, 50 groups, matching rows or continuation keys, revision, allowedActions | S16-R11 then scope records and fields individually. Reject unsupported sorts. Return an empty result for an empty filter match. |
| GET /orders/tasks/{groupId}/lines | Same filter, snapshot, cursor → up to 100 matching rows and nextCursor | Recheck group membership and page permission. Fetch all chunks for the expanded group without splitting the visible group. Stale snapshot triggers reload. |
| GET /orders/drafts | search, cursor → permitted draft and Parts Missing summaries, nextCursor | PO View, workplace. 50 POs per page, including Parts Missing (Q7). |
| GET /orders/destinations | search, kind, cursor → up to 25 open permitted jobs, part sales or Inventory and line choices via a scoped next cursor | Filter by action and destination rights. Quick Receive needs vendor edit plus the chosen job’s ordering right. Recheck job status, line membership and grants on save (Q2). |
| POST /orders/tasks/save | mode (`allOrNone` or `independent`), edits[{partId, expectedVersion, fields}] → per-row result, validation errors and replacement projection | Allow only the fields for the current tab and role. A row's Save sends one edit and preserves entries on failure. The Requested-tab bar Save sends `allOrNone`: precheck every ticked row, then write all in one transaction or none, returning the failed rows so “Couldn’t save.” and Try Again show with every typed value kept (S1-R21). The leave-page Save Changes prompt sends `independent`: after the required-field precheck save each row on its own and return IDs and versions of successes plus errors for failed rows (Q7, D14). |
| POST /orders/placement | requestId, action, targets[{id, expectedVersion, quantity?}], reason? → orderIds, numbers, updated row states and versions | Validate the whole selected set before Order or Undo. Actions include reserve, saveDraft, place, markPartsMissing, finishDetails, undo, cancel, discard and delete. Return every resulting PO reference and destination after a mixed save. Apply S5/S16 per action. Reject missing vendor for placement, received undo and invalid residuals. |
| POST /parts/{partId}/aliases | number, confirmSamePart, makeCurrent, expectedVersion → references, current, lastReceived | Part Library and Inventory Create & Edit. Reject unconfirmed or conflicting identity without saving a link. |
| GET /deliveries/receive-options | vendorId, search, sourceId, cursor → up to 25 eligible matches in S6 order, PO, remainder, versions and allowedActions | Authenticate entry point and destination. Suppress unrelated records. A supplied origin never grants extra rights. |
| POST /deliveries/receive-parts | ReceiptInput below → receiptId, invoiceId, version, purchaseOrders, changedRows, holds, nextActions, status | Use S16-R20 for existing lines and Q2 for Quick Receive. Scope one invoice group per command. A supplier line whose quantity exceeds the combined quantity still outstanding on its matched orders needs `confirmExcess` (S6-R9, S7-R10, D18). Destination rows split from one supplier line are compared together, so ten filters matched six and four and changed to five and five need no confirmation. Without it return 409 `excess_unconfirmed` with the originally ordered and already received quantities, and keep the original ordered quantity in history. A changed part number travels as the line's `partNumber` and commits with the receipt (S14-R1). An Inventory line may carry `binAllocations` (S6-R4), checked by the existing StockedLineBinAllocations rules. Reject mismatched dates, stale links, unknown vendor, closed period, invalid continuation and below-zero totals (Q4, Q8). |
| POST /deliveries/carrier | requestId, carrierId, invoiceNumber, invoiceDate, subtotal → independent invoiceId, version, holds | S10-R17. Vendor scope and default tax from server. Reject nonpositive subtotal and duplicates, preserve the open parts form. |
| POST /deliveries/{id}/review | requestId, expectedVersion, action, printedTotal?, reason? → updated review state and permitted next steps | Separate documents, location share, printed-total edit, duplicate cancellation, confirm/discard correction and retry use independent S13 and S18 grants. Recheck all affected locations and linked changes. |
| POST /deliveries/{id}/correct | requestId, expectedVersion, action, field patch, lines, allocations, correctionNumber?, confirmExcess? → invoiceId, revision, linkedDocument?, effects, holds | Edit, split, reassign or delete with S7/S9/S13 rights. Reject orphan quantities, locked fields, payment conflicts or a failed required remote check. When a split's total exceeds the combined quantity still outstanding on the matched orders, require `confirmExcess` as in S6-R9 rather than refusing (S7-R10). Refuse a discount that takes the vendor invoice below $0.00 with the Q16 message, as on Receive (Q8, Q16). |
| POST /freight-reviews/{id}/reviewed | expectedVersion → cleared review | Staff who can edit the work order or part sale the review belongs to. Clears a Needs Freight Review raised by a supplier credit or a deleted vendor invoice (S13-R57) and writes who and when to the job's Audit Log. Issues no customer credit (S11-R17). 404 for a review outside the active location. |
| GET /orders/history | targetType, targetId if scoped, cursor, active filters → up to 50 events, nextCursor, incompleteHistory | List or record view per S15/S16, including removed targets. Omit forbidden links and amounts. |

**Proposed ReceiptInput**. This example is for a receiver with financial rights. Carry decimals as strings across the new wire boundary. Optional properties must be absent where the user lacks financial access. Quick Receive uses new part descriptors and permitted destinations instead of an order item ID. A continuation supplies the existing invoice ID and its expected revision. Server responses use the same shape for related orders and destinations throughout.

```json
{
  "requestId": "<uuid>",
  "mode": "po",
  "origin": "receive_parts",
  "entryPoint": "tasks",
  "vendorId": "<vendor>",
  "invoiceNumber": "88123",
  "invoiceDate": "2027-01-05",
  "tax": "15.00",
  "note": "Two boxes",
  "lines": [
    {"orderItemId":"<job-line>","expectedVersion":7,"quantity":"1.00","unitCost":"200.00000","partNumber":"RAD-2231","confirmExcess":false},
    {"orderItemId":"<stock-line>","expectedVersion":3,"quantity":"10.00","unitCost":"10.00000","binAllocations":[{"binLocationId":"<bin>","quantity":"10.00","isDefault":false}]}
  ],
  "charges": [{"kind":"freight","amount":"10.00","splitEvenly":true,"chargeCustomer":false}]
}
```

`binAllocations` appears only on an Inventory line whose part has more than one bin at the active location; it must place exactly the received quantity. Without it the existing default-bin rule applies. A line above its PO remainder adds `"confirmExcess": true` after the operator answers “Receive more than is on the order?”.

A permitted server-derived preview supplies totals, tax, due date and action state before commit. Validate and recalculate on save. For the example the subtotal is 300.00 and the total is 325.00. Both lines have a 5.00 share. A cost entry of zero must carry valid confirmation evidence. Omission in ordinary receive preserves authorized PO cost. Omission in restricted Quick Receive creates missing cost (S6-R50). Do not allow zeros injected by a legacy adapter to override this distinction.

For a restricted receiver omit the totals and financial preview fields. For a financial viewer with an incomplete cost, return the known subtotal and provisional total with `isTotalProvisional` and keep the missing-cost hold. Validate negative charges on the server and in the form. Exactly zero passes the amount check. Below zero, preserve entries, refuse the write and direct staff to Create Credit from the saved invoice (Q8), with “A discount can't take the vendor invoice below $0.00. Record the rest with Create Credit once the vendor invoice is saved.” under the discount (Q16).

The correction input names the original invoice line, expected revision and new absolute quantity. The server computes the difference from the locked effective quantity. Return the linked document reference, affected order item IDs and updated outstanding quantities. For QuickBooks, a pending delete retry must remain addressable by operation ID after the invoice disappears. Reuse the authorized QB Unexported retry path, preserving the original remote identity and operation type (Q4, Q6).

Use existing validation envelopes with a stable code, permitted field errors and row IDs. For new routes use 403 for denied action, scoped 404 for unreadable IDs, 409 for changed versions, duplicate confirmation or retry conflict, and 422 for invalid data. Return only authorized conflict facts. Map codes to the exact PRD §8 messages. Preserve input, focus and selection. Retry an unknown commit outcome with the same request ID and identical fingerprint. A changed payload requires a fresh submission after reconciliation. Use the existing transport error pattern for unavailable dependencies. A saved receipt with an export failure must still return its ID.

### Modified endpoints

| Existing surface | Contract and compatibility |
|---|---|
| GET /api/inventory/orders and /{orderId}, POST /api/inventory/orders/create, /add-item, /change-item, /remove-item, /delete | Keep old wire keys and response shape for legacy clients. Add lifecycle, vendor orders, destination and action metadata to the appropriate read DTOs. Map mutations through the same placement policy. Page the list and load large child collections in scoped chunks. |
| POST /api/work-orders/{id}/order-vendor-parts, GET /api/orders/{orderId}/pdf, POST /api/parts/order/{orderId}/send-email | Carry selected request IDs or vendorOrderId where required. Require one unambiguous authorized vendor purchase for a vendor copy. Viewing or sending never places it. |
| POST /api/inventory/orders/receive-view, /api/inventory/orders/accept and /api/orders/receive-requested-parts | Preserve old payloads and origin checks, reuse the same write boundary, keep today's acceptance of an excess (D18), remove navigation to the old Accept Delivery screen at activation. The bulk receive page keeps loading through `receive-view` but stops saving through `/accept` and `/receive-requested-parts` (Q17, Phase 5): it groups same-vendor normalized numbers, submits each group once through the new receipt command, and shows the S6-R9 warning and question before sending `confirmExcess`, like Receive Parts. |
| GET /api/inventory/deliveries and /{deliveryId}, POST /api/inventory/deliveries/change and /change-item | Add filtered page, receipt, PO and allocation references, review and posting status, note and actor, due date and permitted edit projection. Route legacy writes through the same locks, permission checks and correction classifier. Keep snake_case fields where already consumed. |
| Existing returns, credits, payments, reports, exports and accounting settings | Resolve original invoice and line, retain allocation links and separate physical and financial effects. Check settlement eligibility server-side. Expose mapping choices for supplier freight, other charges and customer freight income only on applicable integrations. |
| GET /api/v1/purchase-orders and /{id}, POST /api/v1/purchase-orders and /{id}/receive | Existing create still places. List and detail expose placed state per line. Receive accepts 100 characters, places a draft line and stays single-PO. SV-14670 defers the placed state and placing on receive to the B3 ticket; both still ship in this release. Refuse same-location duplicates with the authorized invoice reference and Continue Receiving guidance. No new public PO endpoint. |
| GET /api/v1/vendor-invoices and /{id} | Retain current paging, financial scopes and updated_since cursor. Proposed additions for SV-14670 are purchase_orders[], line destinations[{type,id,quantity}], original_line_id and original_source; hold_status moves to the B3 ticket. Return applicable order references, current permitted quantities and a single line amount. Updates don't report deleted or cancelled vendor invoices (Q20); the sync guide says so and tells integrations to recheck the full list. Confirm names and fixtures with the API owner. |

The public adapter selects the lowest accessible PO by numeric suffix, then case-insensitive full text for ties or nonnumeric references. Retain the matching singular `purchase_order_id` and `purchase_order_number` together. Preserve all authorized PO numbers on the multi-reference projection. Never manufacture an order for a carrier or choose a header default for missing destinations. Omit or mark unavailable restricted sources according to the endpoint's existing disclosure rules. Keep deleted and cancelled invoices out of list and detail. Propagate hold changes through updates with revision and stable ID; updates don't report deletions (Q20). Publish the OpenAPI examples alongside the implementation.


<a id="phases"></a>

## 6. Implementation Phases

Each phase is independently testable. Order below is build order. Deploy compatible consumers and readers ahead of new writers as described in §8. Numbered phases here refer to implementation, separate from the planning workflow in §0. UI work follows the design boards named per phase; the canvas was verified on 2026-12-23 (B1 closed). Use the Product decisions in §1 for the affected branches.

| Phase | Scope | Product decisions | Depends on |
|---|---|---|---|
| [P1](#phase-1) | Preserve access and legacy reads | Q1, Q2, Q3, Q4, Q5, Q6, Q8, Q9 | None |
| [P2](#phase-2) | Confirm alternate numbers and correct matching | — | 1 |
| [P3](#phase-3) | Reserve, place and correct purchases | Q2, Q3, Q4, Q6, Q7, Q8, Q9, Q15, Q18, Q19 | 1, 2 |
| [P4](#phase-4) | Build Tasks and inventory replenishment | Q2, Q3, Q7, Q9 | 1–3 |
| [P5](#phase-5) | Receive physical quantities through one command | Q1, Q2, Q3, Q4, Q6, Q7, Q8, Q9, Q17 | 1–4 |
| [P6](#phase-6) | Keep one payable, manage duplicate decisions and holds | Q1, Q2, Q4, Q5, Q6, Q8 | 1, 3, 5 |
| [P7](#phase-7) | Price receipts and preserve unknown costs | Q2, Q4, Q8, Q13 | 5, 6 |
| [P8](#phase-8) | Route supplier charges and customer freight | Q1, Q4, Q6, Q8, Q14, Q16 | 5–7 |
| [P9](#phase-9) | Correct, return, credit and reverse | Q4, Q6, Q8, Q16 | 5–8 |
| [P10](#phase-10) | Deliver Accounting Hub postings and hold changes | Q1, Q4 | 6–9, D7 for deployment |
| [P11](#phase-11) | Synchronize QuickBooks and recover failures | Q1, Q4, Q6 | 6–9, shared mappings in 10 |
| [P12](#phase-12) | Expose history, reports and public changes and verify activation | Q4, Q6, Q9, Q20 | 1–11 |

Paths use the root of ShopView. The rows under **Accounting Hub changes** in Phase 10 are relative to the root of shopview-accounting (Laravel), so their `app/` is not the Vue SPA. Each file group names the change shared by its rows. Create paths are proposals. Use sibling command, handler, query port, DTO, mapping, schema fixture and test files per the area's conventions. Each group is referenced in §10. Snippets show proposed local logic within the stated authorization and transaction boundaries.

**Verification keys** apply to every phase as specified. A failed gate keeps that phase open.

- **API** · scoped cs-fix, PHPStan and Pest, then the running API's bin/smoke-test.sh with no 500s. Use class-based unit tests and FunctionalTestCase for HTTP and persistence.
- **DB** · on schema changes migrate the development fixture, validate old reads and writes, then verify the no-op diff from §4. Add MySQL lock tests where SQLite cannot reproduce contention.
- **App** · scoped ESLint, Vitest with MSW and vue-tsc. Compile in Quasar/Vite and run the role-specific browser check, watching console and response errors.
- **Hub** · run the sibling project's Sail lint:fix, analyse and affected tests, migration and rollback-compatibility fixtures, plus producer/consumer contract validation.

<a id="phase-1"></a>

### Phase 1 · Preserve access and legacy reads

**Implements** FR-011, FR-018, FR-026, FR-032, FR-048, FR-058, FR-063–FR-064, FR-074, FR-092, FR-118, FR-126–FR-128, FR-161, FR-181–FR-182, FR-185–FR-187, FR-192, FR-195, FR-204, FR-206, FR-208, FR-229, FR-244, FR-248, FR-251, FR-254, FR-260–FR-261, FR-263, FR-268–FR-269, FR-272, FR-276–FR-277, FR-283, FR-285, FR-288, FR-300, FR-313, FR-326, FR-329–FR-330, FR-340, FR-345–FR-347, FR-349, FR-354, FR-357, FR-362, FR-365–FR-366, FR-380, FR-382–FR-383, FR-391–FR-392, FR-406, FR-408–FR-414, FR-418, FR-423, FR-429, FR-433–FR-434, FR-437–FR-452, FR-455–FR-456, FR-467, NFR-010–NFR-013  
**Depends on** None  
**Ships** The compat group in Release A; the rights group in Release B, because it changes what clients see (§8).

#### Database changes

| Change | Description |
|---|---|
| §4 · P1 | Expand existing mappings and optional lifecycle metadata as described in §4. Allow old and new reads before enabling new writers. Keep existing Delivery IDs and read legacy lines with no receipt_id. Resolve all linked POs from line sources, falling back to the header only for proven legacy links. |

<a id="files-rights"></a>

**rights** · Enforce effective permissions for each destination and filter response fields. Replace mismatched guards, using the part-sale voter as a model.

<a id="files-compat"></a>

**compat** · Read legacy and expanded links safely in domain and query paths. Preserve defaults and unknown values.

#### Backend changes

| File | Action | Change group |
|---|---|---|
| `api/src/Inventory/Orders/Application/HTTP/Delete/DeleteController.php` | Modify | rights |
| `api/src/Inventory/UI/HTTP/Order/RemoveOrderItemController.php` | Modify | rights |
| `api/src/Inventory/UI/HTTP/Delivery/ChangeDeliveryController.php` | Modify | rights |
| `api/src/Inventory/Application/Service/PurchasingAccess.php` | Create | rights |
| `api/src/Inventory/Deliveries/Domain/Delivery.php` | Modify | compat |
| `api/src/Inventory/Deliveries/Domain/DeliveryItem.php` | Modify | compat |
| `api/src/Inventory/Deliveries/Infrastructure/Doctrine/Delivery.orm.xml` | Modify | compat |
| `api/src/Inventory/Deliveries/Infrastructure/Doctrine/DeliveryItem.orm.xml` | Modify | compat |
| `api/src/Inventory/Deliveries/Infrastructure/Doctrine/OrderId.orm.xml` | Modify | compat |
| `api/src/Inventory/Deliveries/Infrastructure/Doctrine/OrderNumber.orm.xml` | Modify | compat |
| `api/src/Inventory/Orders/Infrastructure/Doctrine/Order.orm.xml` | Modify | compat |
| `api/src/Inventory/Orders/Infrastructure/Doctrine/OrderItem.orm.xml` | Modify | compat |

#### Frontend changes

| File | Action | Change group |
|---|---|---|
| `app/src/components/ts/parts/PartsLeftMenuNav.vue` | Modify | rights |
| `app/src/components/ts/parts/orders/order/OrderItems.vue` | Modify | rights |
| `app/src/components/ts/parts/usePurchasingAccess.ts` | Create | rights |
| `app/src/api/orders/OrdersModel.ts` | Modify | compat |
| `app/src/api/parts/PartsModel.ts` | Modify | compat |

#### Key code changes

Build a per-request policy using actual assigned grants and object scope. Compare the existing FEPermissionMappings with effective runtime authorization. Do not use the one-off migration as an authorization service. The current catalog guards on PO delete and remove do not encode Vendor and order management Delete. Preserve S5-R20/21's job-side exception. Express stock, job and part-sale receipt separately. Opening Tasks with either allowed view right only returns the rows that right permits.

Use the same policy for list, detail, history, search, exports and mutations. Return allowed actions and omit hidden amounts, including aggregate and sort leaks. Reject submitted financial changes even if the caller already knows the value. Preserve S3-R7's vendor-copy exception. Establish fallback reads for old status values, header-only links and rows without order links. Capture events at each source change from phase 3 onward, even though the history reader ships in phase 12.

Receiving a line already on a PO and adding a new line are different rules. Receiving takes Create & Edit *or* the destination's ordering permission (S16-R20). Add Part, New PO job lines and Quick Receive job lines take Create & Edit *and* the destination's ordering permission (S2-R29, S16-R4, Q2).

```php
// PurchasingAccess.php · proposed policies after access to the record is established
public function canReceive(string $destination): bool // S16-R20
{
    return match ($destination) {
        'inventory' => $this->vendorEdit,
        'workOrder' => $this->vendorEdit || $this->canOrderWorkOrderParts,
        'partSale' => $this->vendorEdit || $this->canEditPartSale,
        default => false,
    };
}

public function canAddLine(string $destination): bool // S2-R29, S16-R4, Q2
{
    return match ($destination) {
        'inventory' => $this->vendorEdit,
        'workOrder' => $this->vendorEdit && $this->canOrderWorkOrderParts,
        'partSale' => $this->vendorEdit && $this->canEditPartSale,
        default => false,
    };
}
```

#### Unit / Integration tests

- **API** · Vary both view rights, each action grant, location, financial flag and job access in direct HTTP tests. Include restricted mixed-line requests, guessed IDs, an old order with no side records and an old client sending a price.
- **App** · Render a mixed PO for a job-only buyer. Check hidden values in the response and DOM, allowed quantities and inaccessible links. Switch the active location while the first request is in flight.

#### Verification (Definition of Done gates)

**API · DB · App**. At /order/:id and /parts/orders compare a vendor viewer with a job buyer. Verify denied deletion and absence of hidden totals. Revisit /parts/tasks after phase 4 with each view-only role.

<a id="phase-2"></a>

### Phase 2 · Confirm alternate numbers and correct matching

**Implements** FR-386–FR-403, FR-446, NFR-009  
**Depends on** 1

#### Database changes

| Change | Description |
|---|---|
| §4 · P2 | Add alias mapping and the exact comparison column/index. Rebuild keys in batches before relying on them. |

<a id="files-numbers"></a>

**numbers** · Use a shared location conflict predicate on create, edit, import and receipt. Keep exact identities and separate search keys.

#### Backend changes

| File | Action | Change group |
|---|---|---|
| `api/src/Inventory/Parts/Infrastructure/Persistence/Query/Dbal/DbalPartNumberAtLocationFetcher.php` | Modify | numbers |
| `api/src/PartsCatalogue/CataloguePart/Domain/PartNumber.php` | Modify | numbers |
| `api/src/PartsCatalogue/CataloguePart/Application/Service/Import/InventoryCataloguePlanner.php` | Modify | numbers |
| `api/src/PartsCatalogue/CataloguePart/Domain/Service/PartLibraryNumberCollisionChecker.php` | Modify | numbers |
| `api/src/Inventory/Parts/Domain/PartNumberAlias.php` | Create | numbers |
| `api/src/Inventory/Parts/Infrastructure/Doctrine/PartNumberAlias.orm.xml` | Create | numbers |
| `api/src/Inventory/Parts/Application/HTTP/ConfirmAlias/ConfirmAliasController.php` | Create | numbers |

#### Frontend changes

| File | Action | Change group |
|---|---|---|
| `app/src/components/ts/parts/catalogue/CataloguePart.vue` | Modify | numbers |
| `app/src/components/ts/parts/inventory/InventoryPartDialog.vue` | Modify | numbers |
| `app/src/api/parts/index.ts` | Modify | numbers |
| `app/src/components/ts/parts/inventory/PartNumbersDialog.vue` | Create | numbers |

#### Key code changes

Keep the broad catalogue search candidate strategy. The final equality comparison used in DbalPartNumberAtLocationFetcher and every duplicate or import path must retain periods. Centralize normalization and compare the same way when linking an existing number. Lock the company identity and affected location keys before confirming. Reject conflicts with another part without merging stock, moving quantities or changing the current reference. A confirmed alternate is company-wide. Balances, costs and access remain location-specific.

Store ordered and received number snapshots, current status, last received and who confirmed. The operator chooses Current explicitly. Keep an older number searchable after a new receipt. Use the same lookup for manual edits, imports, order entry and receipt suggestions.

```php
// PartNumber.php · exact comparison after preserving the existing case rules
$key = preg_replace('/[\\s*\\-]+/u', '', mb_strtolower($number));
// 332.34 and 33234 must produce different keys.
```

#### Unit / Integration tests

- **API** · Test 332.34 and 33234 side by side through create, import and matched receipts. Race two attempted links, verify company alias reuse and unchanged location stock. Keep unrelated catalogue lookups working.
- **App** · Exercise direct conflict text, confirmation and cancel. Receiving an older alias changes Last received only.

#### Verification (Definition of Done gates)

**API · DB · App**. At /parts/inventory as a catalogue editor, link an alternate, choose Current, then look up the old number as a viewer. Verify no edit action and no cross-location quantity.

<a id="phase-3"></a>

### Phase 3 · Reserve, place and correct purchases

**Implements** FR-008, FR-011, FR-013–FR-014, FR-018, FR-025, FR-033, FR-037–FR-040, FR-054–FR-173, FR-181–FR-188, FR-203, FR-205, FR-246, FR-269, FR-272, FR-327, FR-340–FR-341, FR-376, FR-386, FR-409, FR-413–FR-414, FR-416, FR-422–FR-423, FR-430, FR-437–FR-439, FR-441, FR-481, NFR-005–NFR-006  
**Depends on** 1, 2

#### Database changes

| Change | Description |
|---|---|
| §4 · P3 | Add the location sequence, reservation ledger, order snapshots, vendor orders, setting and action journal. Seed floors without changing assigned numbers. |

<a id="files-reservation"></a>

**reservation** · Persist and allocate references under lock. Link by job ID. Retain consumed reservations. Expose alternate numbering in existing settings.

<a id="files-commitment"></a>

**commitment** · Split preparation from placement. Record each vendor purchase and undo, enforce cancellation limits and retain the received portion on deletion.

<a id="files-copy"></a>

**copy** · Generate the selected vendor order’s document and preserve placement on print or send.

#### Backend changes

| File | Action | Change group |
|---|---|---|
| `api/src/Organization/Setting/Domain/Setting.php` | Modify | reservation |
| `api/src/Organization/Setting/Infrastructure/Doctrine/Setting.orm.xml` | Modify | reservation |
| `api/src/Organization/Setting/Application/Dto/SettingDto.php` | Modify | reservation |
| `api/src/Organization/Setting/UI/HTTP/DTO/ChangeSettingRequestDto.php` | Modify | reservation |
| `api/src/Organization/Setting/Application/Command/ChangeSettingCommand.php` | Modify | reservation |
| `api/src/Organization/Setting/Application/Handler/ChangeSettingCommandHandler.php` | Modify | reservation |
| `api/src/Inventory/Orders/Infrastructure/Numbering/RedisPurchaseOrderNumberGenerator.php` | Modify | reservation |
| `api/src/Inventory/Orders/Application/Integration/EventSubscriber/RequestPartFromVendorSubscriber.php` | Modify | reservation |
| `api/src/Inventory/Orders/Application/Handler/CreateOrder/CreateOrderCommandHandler.php` | Modify | reservation |
| `api/src/Inventory/Orders/Infrastructure/Numbering/DbalOrderNumberReservation.php` | Create | reservation |
| `api/src/Inventory/Orders/Domain/Order.php` | Modify | commitment |
| `api/src/VehicleService/WorkOrders/Application/Service/Part/Request/OrderingRequirementTransition.php` | Create | commitment |
| `api/src/Organization/Setting/Infrastructure/Persistence/Sweep/DbalSweepRecordFinder.php` | Modify | commitment |
| `api/src/Inventory/Orders/Domain/OrderItem.php` | Modify | commitment |
| `api/src/Inventory/Orders/Application/HTTP/Delete/DeleteCommandHandler.php` | Modify | commitment |
| `api/src/Inventory/Orders/Application/HTTP/AddOrderItem/AddCommandHandler.php` | Modify | commitment |
| `api/src/VehicleService/WorkOrders/Application/Handler/WorkOrder/OrderVendorPartsCommandHandler.php` | Modify | commitment |
| `api/src/VehicleService/WorkOrders/Application/Service/Part/Request/VendorPartRequestOrderer.php` | Modify | commitment |
| `api/src/VehicleService/WorkOrders/Domain/PartRequest/Service/AutoOrderService.php` | Modify | commitment |
| `api/src/VehicleService/WorkOrders/Domain/PartRequest/ChangeRequestsSinceLineGotAuthorized.php` | Modify | commitment |
| `api/src/Inventory/Orders/Domain/VendorOrder.php` | Create | commitment |
| `api/src/Inventory/Orders/Infrastructure/Doctrine/VendorOrder.orm.xml` | Create | commitment |
| `api/src/Inventory/Orders/Domain/PurchasingActivity.php` | Create | commitment |
| `api/src/Inventory/Orders/Infrastructure/Doctrine/PurchasingActivity.orm.xml` | Create | commitment |
| `api/src/Inventory/UI/HTTP/Order/ChangeOrderItemController.php` | Modify | commitment |
| `api/src/Inventory/Application/Handler/Order/ChangeOrderItemCommandHandler.php` | Modify | commitment |
| `api/config/packages/doctrine.yaml` | Modify | reservation |
| `api/src/Inventory/Orders/Application/HTTP/Placement/PlacementController.php` | Create | commitment |
| `api/src/Inventory/Orders/Application/Pdf/PurchaseOrderPdfQueryHandler.php` | Modify | copy |
| `api/src/Inventory/Orders/Application/HTTP/EmailOrder/EmailOrderCommandHandler.php` | Modify | copy |

#### Frontend changes

| File | Action | Change group |
|---|---|---|
| `app/src/components/ts/administration/WorkOrderSettings.vue` | Modify | reservation |
| `app/src/components/orders/AddOrderDialog.vue` | Modify | reservation |
| `app/src/api/orders/index.ts` | Modify | reservation |
| `app/src/components/ts/parts/orders/order/Order.vue` | Modify | commitment |
| `app/src/components/ts/administration/SettingChangeConfirmDialog.vue` | Modify | commitment |
| `app/src/components/ts/parts/orders/order/OrderItems.vue` | Modify | commitment |
| `app/src/components/ts/parts/orders/order/OrderItemModal.vue` | Modify | commitment |
| `app/src/components/ts/parts/orders/order/OrderDetailsCard.vue` | Modify | commitment |
| `app/src/components/ts/work-orders/WorkOrderPartRequests.vue` | Modify | commitment |
| `app/src/components/ts/parts/part-sale/PartSale.vue` | Modify | commitment |
| `app/src/components/ts/parts/orders/order/PlacementDialog.vue` | Create | commitment |
| `app/src/components/ts/parts/orders/order/OrderDetailsCard.vue` | Modify | copy |

#### Key code changes

**Part swap on PO detail (S14-R1).** On an inventory line with nothing received, staff with Vendor and order management › Create & Edit pick a different part through the existing part search. Reuse `POST /api/inventory/orders/change-item`: move `ChangeOrderItemController`'s guard from Part Library and Inventory › Create & Edit to the vendor-edit grant from `PurchasingAccess`, change the line's part ID and number under the PO lock in `ChangeOrderItemCommandHandler`, record the change in the activity journal and refuse once any quantity is received.

Lock the job identity and relevant counters. Reuse a job PO by ID, including a fulfilled one for a later purchase. Existing multi-PO jobs use the newest created record. At first assignment read the current setting, use the job number by default or the independent A sequence, and collision-check new references against both jobs and POs. Redis may accelerate previews but cannot authorize reuse. Retire discarded numbers. Preserve S3-R5's same-job default and S3-R17's placed phone exception. On a mixed New PO form, place stock on one inventory PO and group job lines by work order or part sale. A mixed draft keeps its reserved reference for stock. Move job lines to their own POs when destinations are confirmed, and return every resulting number. On Add Part, a different job uses its own existing or new PO even when launched on another job’s PO. Preserve a placed phone order and its reference (Q3).

Keep draft and placed state per purchase. Approval, PO creation, preview, email and PDF have no placement effect. Vendorless drafts can be kept. Parts Missing requires the actual vendor call. Add missing lines without a second placement. The PDF filters to one selected vendor order. Validate all selected versions and report every stale part before writing anything. Apply S5's reasoned undo to only the selected parts, refusing it if any unit of their vendor order was received. Keep original, received and cancelled quantities separately. Cancel only the remainder with the job-needs checkbox and job lock rules.

For Q9, use a dedicated ordering transition after the existing settings confirmation. Today ChangeSettingCommandHandler and AutoOrderService intentionally leave the backlog alone. Capture the effective switch time once and reuse the release eligibility test from §4. The setting preview and confirmation must describe eligible existing parts moving to Receive. Today `SettingChangeConfirmDialog.vue` says “Parts already on a work order keep the state they are in.” for both directions of `requireOrderingParts`; the “off” text becomes “Approved work-order parts and authorized part-sale parts that haven't been ordered move to the Receive tab, keeping their quantities. Their Overdue clock starts today.” (Q15). Switching on keeps today's text. The dialog also shows a count line in both directions, “[N] parts at this location are affected by this requirement today. No record is changed by this switch.”, and `DbalSweepRecordFinder::unorderedVendorParts` counts requested, quoted and authorized-to-order vendor parts on open work orders and part sales, not the parts that move. When switching off, count with the transition's own eligibility test, so [N] is the approved work-order parts and authorized part-sale parts that haven't been ordered, and show “[N] parts at this location are affected by this requirement today.” without “No record is changed by this switch.” (Q19). Switching on keeps today's count and line. A later switch-off moves authorized part-sale parts that haven't been ordered as well as service parts (Q9, Q18); S15-R32 covers part sales at release. Recheck eligibility under lock, keep the original quantity, resolve or reuse a PO by job ID and leave the vendor blank where needed. Refresh the active job and Tasks projections together. Do not replay estimate approval, picking, receipt, manual Order or supplier contact. A repeated save while already off must not restart the overdue clock. Leave unrelated setting transitions unchanged.

Replace the blanket invoice-linked delete refusal in Order::assertDeletable with the received-line retention policy. Preserve PO and invoice history, restore qualifying job needs without automatic placement and apply the release-day exception in S15-R31. Limit the exception to the Complete job order guard to proven replacement needs in S5-R24. Keep deletion initiated by job removal distinct from PO removal.

```php
// PlacementController handler · proposed single transactional decision
$conflicts = $selection->alreadyOrderedOrChanged($lockedLines);
if ($conflicts !== []) {
    throw new StaleOrderSelection($conflicts);
}
foreach ($selection->byDestinationAndVendor() as $purchase) {
    $orders->placeSelected($purchase, $actor, $now);
}
```

#### Unit / Integration tests

- **API** · Race two reservations with an identical preview. Repeat after Redis loss, draft discard and deletion. Test approval-only, second purchase, one stale selection, partial undo after a sibling receipt, 6/10 cancellation and the launch-day delete exception. For Q19, the “off” count equals the parts the transition then moves: approved service and authorized part-sale parts, never requested or quoted ones.
- **App** · Check draft save versus place, vendor-only PDF and resend, undo reason, missing parts, mixed and disabled actions and failed edits retaining input. The Require Ordering Parts “off” count line has no second sentence; the “on” line is unchanged (Q19).

#### Verification (Definition of Done gates)

**API · DB · App**. At /parts/orders and /order/:id as a buyer reserve an empty draft, place a phone order and finish its lines. Open /workorders/:id as an advisor and confirm the assigned PO survives a subsequent order.

<a id="phase-4"></a>

### Phase 4 · Build Tasks and inventory replenishment

**Implements** FR-001–FR-053, FR-055, FR-059–FR-067, FR-069–FR-085, FR-098–FR-100, FR-118, FR-129–FR-131, FR-158–FR-161, FR-175, FR-181, FR-195–FR-196, FR-202, FR-246, FR-386, FR-409, FR-413, FR-445, FR-451, NFR-001–NFR-005, NFR-013  
**Depends on** 1–3

#### Database changes

| Change | Description |
|---|---|
| §4 · P4 | Index active location and destination links. Read the actor, activity and overdue origin that Phase 3 writes (D16). Compute tab, overdue label and suggested quantity from current state. |

<a id="files-tasks"></a>

**tasks** · Select permitted groups and counts, support sorts, search and history-derived assignee. Bind navigation and tab state to workplace. Apply selected row actions through existing commands.

#### Backend changes

| File | Action | Change group |
|---|---|---|
| `api/src/Inventory/Orders/Application/HTTP/Tasks/TasksController.php` | Create | tasks |
| `api/src/Inventory/Orders/Application/Query/TaskListQueryRepository.php` | Create | tasks |
| `api/src/Inventory/Orders/Infrastructure/Persistence/Query/Dbal/DbalTaskListQueryRepository.php` | Create | tasks |
| `api/src/Inventory/Orders/Application/HTTP/Tasks/SaveTaskController.php` | Create | tasks |
| `api/src/Inventory/Orders/Application/HTTP/Drafts/DraftsController.php` | Create | tasks |
| `api/src/Inventory/Orders/Application/HTTP/Destinations/DestinationsController.php` | Create | tasks |

#### Frontend changes

| File | Action | Change group |
|---|---|---|
| `app/src/router/routes.ts` | Modify | tasks |
| `app/src/config/releaseBadges.ts` | Modify | tasks |
| `app/src/pages/Parts.vue` | Modify | tasks |
| `app/src/components/ts/parts/PartsLeftMenuNav.vue` | Modify | tasks |
| `app/src/api/parts/queries.ts` | Modify | tasks |
| `app/src/api/parts/keys.ts` | Modify | tasks |
| `app/src/api/orders/index.ts` | Modify | tasks |
| `app/src/components/ts/parts/tasks/Tasks.vue` | Create | tasks |
| `app/src/components/ts/parts/tasks/useTasks.ts` | Create | tasks |
| `app/src/components/ts/parts/tasks/TaskTable.vue` | Create | tasks |

#### Key code changes

Mount /parts/tasks under Parts › Supply Chain. Keep clock-in Tasks code separate. Build one mutually exclusive row projection from S1-R29. Exclude quoted awaiting approval and In Stock. Keep a placed part visible when approval is withdrawn. Include Parts Missing groups. Resolve ordering and picking settings independently. Apply the Q9 release and switch-off rule to existing service and part-sale needs. Hide Auth To Order while the setting is off.

Filter authorized candidates before deriving group membership, stable sort values and counts. Work order grouping is default. Inventory groups by vendor. Keep Vendor Missing as one group and page 50 groups, including the 51st-group case. Debounce search and cancel superseded reads. Scope selection to workplace, tab and stable line IDs. Apply the active filter to count and actions. Use indeterminate group and header checkboxes. A Receive selection locks to one vendor. Keep toolbar, chip, keyboard, unsaved row and moved-row behavior in S1. Keep ticks across pages within the same tab. Preserve hidden ticks across filters but exclude them from actions until visible again. Clear ticks on tab or workplace change. Precheck incomplete rows before Save Changes. If Save Changes fails on a row, remain on Tasks, acknowledge successful rows and retain the failed edits for retry before continuing (Q7). The Requested-tab bar Save is all or none: on any failure nothing is written and every ticked row keeps its typed values (S1-R21, D14). A part-number edit on a Tasks row (S14-R1) is one of the saved fields: extract the rule from `UpdatePartNumberCommandHandler` (write the PO line and the job line together, refuse after receipt) into an application service that `tasks/save`, the receipt command and the existing endpoint share, so it commits inside the save's transaction.

Page Drafts by 50 POs. Render NewPill next to Tasks only in Parts navigation. Configure one fixed UTC badgeUntil in releaseBadges.ts for the end of the five weekdays from release B. Use the shared useNavBadgeExpiry clock so open tabs in different time zones retire the pill at the same instant. Overdue clocks still follow the location calendar.

Use units for replenishment including pack conversion. Count only remaining placed and draft quantities, and floor negative stock at zero. Omit inactive, untracked, zero-Min and zero-suggestion records. An order override never writes the part master. Derive overdue milestones from local calendar dates, first on day 11, retaining the clock after partial receipts.

```ts
// useTasks.ts · preview from server-supplied stock in units
const covered = Math.max(0, totalQty) + onOrder + onDraft
const suggested = Math.max(0, Math.max(min, max ?? min) - covered)
const visible = tracked && active && min > 0 && covered <= min && suggested > 0
```

#### Unit / Integration tests

- **API** · Assert exclusive states, missing-vendor grouping, filtered counts, restricted search, release clock at midnight and limits. Test Min 4, Max 10, stock −2, placed 3 and draft 1 suggesting 6. Test `allOrNone` with one invalid row among three (nothing written) against `independent` with the same input (two written).
- **App** · Use MSW for 51 groups, a 60-line job, a slow previous filter, unsaved navigation, one stale selection, vendor-only receive and distinct loading, empty and retry states.

#### Verification (Definition of Done gates)

**API · DB · App**. At /parts/tasks as a purchasing clerk, open each tab at desktop and narrow widths. Expand and sort, edit a row and order across jobs. Verify no horizontal loss, no unauthorized link and the moved line highlight.

<a id="phase-5"></a>

### Phase 5 · Receive physical quantities through one command

**Implements** FR-012, FR-028, FR-034, FR-036, FR-087, FR-095, FR-126, FR-144–FR-146, FR-148, FR-174–FR-224, FR-229, FR-234, FR-239–FR-254, FR-271, FR-282–FR-299, FR-320–FR-321, FR-324–FR-329, FR-336–FR-338, FR-365–FR-366, FR-375–FR-376, FR-380–FR-381, FR-386–FR-390, FR-427, FR-440–FR-442, FR-444, FR-448–FR-450, FR-481, NFR-007–NFR-009, NFR-012  
**Depends on** 1–4

#### Database changes

| Change | Description |
|---|---|
| §4 · P5 | Add receipt, submission and allocation records. Store original item number and source, quantity, actor, note and `origin`. Add the nullable `inventory_delivery.posted_at`, written by Phases 6, 10 and 11. Create the Receipt under Delivery and attach its DeliveryItems in the same transaction. Apply stock effects only for the new receipt. |

<a id="files-receive"></a>

**receive** · Replace per-PO submissions with one scoped receipt command. Reuse sorted locks, batch reference resolution, reconcile stock and job progress.

<a id="files-completion"></a>

**completion** · Keep line progress independent of physical receipt. Guard service completion and existing exceptions by job type and settings.

#### Backend changes

| File | Action | Change group |
|---|---|---|
| `api/src/Inventory/Orders/Application/Handler/ReceiveRequestedParts/ReceiveRequestedPartsCommandHandler.php` | Modify | receive |
| `api/src/Inventory/Orders/Application/Handler/AcceptDelivery/AcceptDeliveryCommandHandler.php` | Modify | receive |
| `api/src/Inventory/Deliveries/Application/HTTP/ReceiveADelivery/ReceiveADelivery.php` | Modify | receive |
| `api/src/Inventory/Deliveries/Domain/RequestedPartsReceived.php` | Modify | receive |
| `api/src/Inventory/Orders/Application/Service/Receive/PurchaseOrderReceiveLock.php` | Modify | receive |
| `api/src/Inventory/Parts/Domain/InventoryBatch/EventSubscriber/AddInventoryBatchesOnDeliverySubscriber.php` | Modify | receive |
| `api/src/Inventory/Deliveries/Application/HTTP/ReceiveParts/ReceivePartsController.php` | Create | receive |
| `api/src/Inventory/Deliveries/Application/Service/ReceiptWriter.php` | Create | receive |
| `api/src/VehicleService/WorkOrders/Domain/PartRequest/SpecialPartsGetsReceived.php` | Modify | receive |
| `api/src/VehicleService/WorkOrders/Domain/Part/ReceiveWorkOrderPartsFromVendorSubscriber.php` | Modify | receive |
| `api/src/Inventory/Deliveries/Domain/Receipt.php` | Create | receive |
| `api/src/Inventory/Deliveries/Infrastructure/Doctrine/Receipt.orm.xml` | Create | receive |
| `api/src/Inventory/Deliveries/Domain/ReceiptAllocation.php` | Create | receive |
| `api/src/Inventory/Deliveries/Infrastructure/Doctrine/ReceiptAllocation.orm.xml` | Create | receive |
| `api/src/Inventory/Deliveries/Application/HTTP/ReceiveParts/ReceiveOptionsController.php` | Create | receive |
| `api/src/Inventory/Orders/UI/HTTP/ReceiveRequestedParts/DTO/ReceiveRequestedPartsRequestDto.php` | Modify | receive |
| `api/src/Inventory/Orders/UI/HTTP/AcceptDelivery/DTO/AcceptDeliveryRequestDto.php` | Modify | receive |
| `api/src/Inventory/Orders/Application/Handler/AcceptDelivery/StockedLineBinAllocations.php` | Modify | receive |
| `api/src/Inventory/UI/HTTP/Order/UpdatePartNumberController.php` | Modify | receive |
| `api/src/Inventory/Deliveries/Domain/PurchasingSubmissionRepositoryInterface.php` | Create | receive |
| `api/src/Inventory/Deliveries/Infrastructure/Persistence/Repository/Dbal/DbalPurchasingSubmissionRepository.php` | Create | receive |
| `api/config/packages/doctrine.yaml` | Modify | receive |
| `api/src/VehicleService/WorkOrders/Domain/PartRequest/PartRequest.php` | Modify | completion |
| `api/src/VehicleService/WorkOrders/Domain/WorkOrder.php` | Modify | completion |

#### Frontend changes

| File | Action | Change group |
|---|---|---|
| `app/src/components/ts/parts/receive/useReceiveView.ts` | Modify | receive |
| `app/src/components/ts/parts/receive/PurchaseOrderReceive.vue` | Modify | receive |
| `app/src/components/ts/parts/receive/MultiVendorReceive.vue` | Modify | receive |
| `app/src/components/ts/parts/receive/PurchaseOrderReceiveBlock.vue` | Modify | receive |
| `app/src/pages/parts/BulkReceive.vue` | Modify | receive |
| `app/src/components/ts/work-orders/receive/ReceivePartsModal.vue` | Modify | receive |
| `app/src/components/ts/parts/inventory/InventoryToolbar.vue` | Modify | receive |
| `app/src/components/ts/work-orders/displays/composables/useWorkOrderRowNavigation.ts` | Modify | receive |
| `app/src/api/orders/index.ts` | Modify | receive |
| `app/src/api/parts/index.ts` | Modify | receive |
| `app/src/constants/ts/vendorInvoice.ts` | Modify | receive |
| `app/src/components/ts/parts/receive/QuickReceive.vue` | Create | receive |
| `app/src/components/ts/parts/receive/ReceiveLineBinSelect.vue` | Create | receive |
| `app/src/constants/ts/tests/vendorInvoice.spec.ts` | Modify | receive |
| `app/src/components/ts/work-orders/complete/CompletionWizard.vue` | Modify | completion |
| `app/src/components/ts/work-orders/work-order-lines/WorkOrderLines.vue` | Modify | completion |
| `app/src/components/ts/parts/part-sale/PartSale.vue` | Modify | completion |

#### Key code changes

Build the S6-R25 modal on PurchaseOrderReceive for all single-context entry points. Keep the existing bulk page and no freight controls there. PO entries show the PO header and eligible vendors. Confirm before clearing edits on vendor change. Restore the initiating page, filters, scroll and focus. Waiting On Parts is plain text without access. Check the missing-vendor exception in S6-R2 by validating the actual authorized source, then set the vendor only on the covered lines in the transaction.

Partition bulk inputs by location, vendor and trimmed case-insensitive number. Reject a group with differing dates before any write for that invoice. Sum the submitted taxes for that group. Submit each group once even if the operator saves one PO. Keep completed groups out of retries. Under the §6 phase 6 locks, resolve each PO by ID and validate status, fiscal period, version, quantity and grant again. Apply packaged units once, couple dependent cores and fees, save one note and return IDs. The shared command is testable with a single PO before phase 6 enables multi-PO commits.

Preserve the originating request ID on received parts in both vendor receipt subscribers. Build receipt history for each actual work order and source PO, including the actor, part ID, request ID when known and Delivery ID. Do not reuse the first part’s work order or PO for a mixed receipt. Record each invoice revision once even when its lines produce several history entries.

Quick Receive starts at Vendor. Add Part focuses Part Number. Tab through fields and delete, through remaining lines and back to Add Part. Validate S6-R46, preserve source attribution and apply S6-R50 for restricted staff. Quick Receive always needs Vendor and order management › Create & Edit. For new job lines require Work orders › Order parts or Part sales › Create & Edit as appropriate. Filter destinations and refuse forged IDs. Use the New PO allocator, including alternate numbering. Existing PO lines keep S16-R20’s receiving rights (Q2). A packing slip changes no received quantity. Preserve service line completion, authorized Receive Later and the separate part-sale Finance rules.

**Bins (S6-R4).** When an Inventory part has more than one bin at the active location, Receive Parts shows a bin choice starting on the part's default bin, using `useBinLocationSearch`. Send it as `binAllocations` and reuse the existing allocation path (`AcceptDeliveryBinAllocationDto`, `StockedLineBinAllocations::assertPlaceExactly`, `CreateOrUpdateInventoryParts::applyBinAllocations`). The bulk receive page keeps no bin choice and uses the default bin. A new part with no bin goes to the location's default storage bin. Job lines never touch bins.

**More than ordered (S6-R9, S7-R10).** Today's `AcceptDeliveryCommandHandler` already accepts over-receipt and settles the PO total through `settleReceipt`. Add the warning and the confirmation per supplier line. When one supplier line matches several destinations, prefill each matched quantity and let staff change the split before saving; compare the line's total with the combined quantity still outstanding on those orders. A line above that remainder shows “More than ordered: [N] ordered originally, [M] already received.”, and saving asks “Receive more than is on the order?”. Send `confirmExcess` only after that answer. The server refuses an unconfirmed excess with 409 `excess_unconfirmed`. Keep the original ordered quantity in history.

**Part numbers on a line (S14-R1).** Use the part-number service extracted in Phase 4: on Receive Parts the changed number travels as the line's `partNumber` and commits with the receipt. Anyone who can receive the line may change its number without Part Library and Inventory › Create & Edit, as `UpdatePartNumberController` allows today. Write the new number to the PO line and the work-order or part-sale line in the same transaction. Apply the S14-R1 locks in §8 order and show the first reason that applies. A line the user can't receive is read-only with no part-number tooltip (S16-R20).

**Success measures (PRD Success measures).** The retro check counts receipts each week on the bulk receive page and on Receive Parts opened from Tasks, and Open API receipts are reported separately. Set `purchase_receipt.origin` on every save: `bulk_receive`; `receive_parts` plus the entry point (`tasks`, `work_order`, `part_sale`, `po_detail`, `po_list`, `work_orders_list`, `completion`); `quick_receive`; `open_api`; or `legacy_endpoint`. The client sends `origin` (`receive_parts`, `bulk_receive` or `quick_receive`) and, for `receive_parts`, `entryPoint`, each from an allowed list in `ReceiptInput`; the server refuses other values and sets `open_api` and `legacy_endpoint` itself. The 7-day guardrail reads `inventory_delivery.posted_at`: Phase 10 sets it when Accounting Hub accepts the vendor invoice, Phase 11 when QuickBooks accepts it, and Phase 6 when a client with no accounting connection saves it with no hold. Set it once and keep it on later revisions. The other measures read the invoice number, `kind` and the line-to-PO links already planned.

**One composable, two screens (S6-R9, S6-R25, Q17).** `useReceiveView.ts` also drives the bulk receive page (`MultiVendorReceive.vue` calls it with `previewExpandedOnly: true`). Both screens submit through `ordersApi.receiveParts` below. Under Q17, `MultiVendorReceive.vue` shows the same “More than ordered” line warning and asks “Receive more than is on the order?” before sending `confirmExcess`, so a bulk-page excess never reaches the 409 `excess_unconfirmed` without a prompt. Record `origin` `bulk_receive` for these saves.

**Invoice number length (S13-R3, D17).** Raise the 21-character limit in the two receive request DTOs above, the change DTO in Phase 6 and `VENDOR_INVOICE_NUMBER_MAX_LENGTH` to 100. No schema change.

```ts
// useReceiveView.ts · proposed submission after grouping and input validation
for (const group of unsavedInvoiceGroups) {
  const saved = await ordersApi.receiveParts(group.input)
  markCommitted(group.requestId, saved)
  updateReceiptCache(saved)
}
```

#### Unit / Integration tests

- **API** · Test one effect for two simultaneous saves, timeout and replay, failed middle group, missing vendor assignment rollback, packages, cores, partial quantities, mixed dates and an invoice received after a part sale was paid. Test a two-bin part received into its second bin, a bin total that misses the received quantity, ten filters matched six and four and changed to five and five with no confirmation and to five and six with one, a 101-character and a 100-character invoice number, an unconfirmed and a confirmed excess of 2, and a part-number change by a receiver without Part Library rights that updates the job line.
- **App** · Walk each entry adapter, vendor switch, cancel, input preservation, focus order and restricted Quick Receive. On the bulk receive page, an excess shows the S6-R9 warning and asks before saving with `confirmExcess`; cancelling keeps the entries (Q17). Verify service wizard gating independently of technician line completion.

#### Verification (Definition of Done gates)

**API · DB · App**. At /workorders, /workorders/:id, /parts/part-sale/:id, /order/:id, /parts/tasks and /parts/inventory as a receiver, verify the same modal and return context. At /bulk-receive check one grouped save per invoice (multi-PO groups once Phase 6 ships), a retained failed group, and the excess warning and question (Q17).

<a id="phase-6"></a>

### Phase 6 · Keep one payable, manage duplicate decisions and holds

**Implements** FR-178, FR-182, FR-188–FR-189, FR-191, FR-193–FR-194, FR-206–FR-208, FR-213–FR-221, FR-223–FR-238, FR-266, FR-269–FR-272, FR-277, FR-281, FR-284, FR-290, FR-292, FR-300–FR-301, FR-322–FR-385, FR-453–FR-463, FR-470, FR-474, FR-487, FR-493, NFR-008, NFR-014  
**Depends on** 1, 3, 5

#### Database changes

| Change | Description |
|---|---|
| §4 · P6 | Add invoice comparison keys, revision, group locks, confirmation records, printed totals, hold reasons, PO links and correction references. Append to the selected Delivery by ID and expected revision. Preserve existing receipt IDs and apply only the new financial delta. |

<a id="files-invoice"></a>

**invoice** · Read and append to a single logical bill under settlement and duplicate locks. Store source links and issue explicit continuation tokens.

<a id="files-hold"></a>

**hold** · Compute unresolved reasons on each change. Include cross-location decisions, hold warnings and refusal paths.

#### Backend changes

| File | Action | Change group |
|---|---|---|
| `api/src/Inventory/Deliveries/Application/Query/InvoiceNumber/InvoiceNumberUsageQueryRepositoryInterface.php` | Modify | invoice |
| `api/src/Inventory/Deliveries/Infrastructure/Persistence/Query/Dbal/DbalInvoiceNumberUsageQueryRepository.php` | Modify | invoice |
| `api/src/PartsCatalogue/Vendors/Application/Service/VendorBillSettlementLock.php` | Modify | invoice |
| `api/src/Inventory/Orders/Infrastructure/Persistence/Query/Dbal/DbalPurchaseOrderVendorInvoices.php` | Modify | invoice |
| `api/src/Inventory/Deliveries/Application/HTTP/Listing/ListingQueryHandler.php` | Modify | invoice |
| `api/src/Inventory/Deliveries/Application/Service/InvoiceIdentityLock.php` | Create | invoice |
| `api/src/Inventory/Deliveries/Domain/InvoiceIdentityRepositoryInterface.php` | Create | invoice |
| `api/src/Inventory/Deliveries/Infrastructure/Persistence/Repository/Dbal/DbalInvoiceIdentityRepository.php` | Create | invoice |
| `api/src/PartsCatalogue/Vendors/Application/Handler/VendorTransaction/ListUnpaidByVendorAccountQueryHandler.php` | Modify | hold |
| `api/src/PartsCatalogue/Vendors/Application/Handler/VendorPayment/CreatePaymentCommandHandler.php` | Modify | hold |
| `api/src/Inventory/Deliveries/Domain/ExportReview.php` | Create | hold |
| `api/src/Inventory/Deliveries/Infrastructure/Doctrine/ExportReview.orm.xml` | Create | hold |
| `api/src/Inventory/UI/HTTP/Delivery/DTO/ChangeDeliveryRequestDto.php` | Modify | invoice |
| `api/config/packages/doctrine.yaml` | Modify | invoice |
| `api/src/Inventory/Deliveries/Application/HTTP/Review/ReviewController.php` | Create | hold |

#### Frontend changes

| File | Action | Change group |
|---|---|---|
| `app/src/components/ts/parts/Deliveries.vue` | Modify | invoice |
| `app/src/components/ts/parts/vendor-invoices/Delivery.vue` | Modify | invoice |
| `app/src/api/parts/PartsModel.ts` | Modify | invoice |
| `app/src/api/parts/index.ts` | Modify | invoice |
| `app/src/components/ts/parts/Deliveries.vue` | Modify | hold |
| `app/src/components/ts/parts/vendor-invoices/Delivery.vue` | Modify | hold |
| `app/src/components/ts/parts/vendor-invoices/ExportReviewDialog.vue` | Create | hold |

#### Key code changes

Maintain the original display string up to 100 characters. Lock by comparison scope and normalized number plus vendor, then the relevant invoices and affected PO IDs in a consistent order reconciled with existing settlement and receive locks. For renames lock both keys in sorted order. Release locks in finally. Re-read current state under lock, check the idempotency record, then commit receipt, invoice, stock or job effects and outbox in one transaction. Avoid remote calls inside it.

Existing local match requires explicit Add to Vendor Invoice with current ID and revision. Keep the original date and prior receipts. Carrier, paid, closed, changed vendor/number collision and public duplicate calls have separate refusal rules. Allow Add to Vendor Invoice from a different PO for the same vendor at this location while the original parts invoice is unpaid and its period open, even if all original PO lines are fulfilled. Offer Continue Receiving from the saved invoice only for outstanding linked POs. The S6-E8 hose on a new PO uses Add to Vendor Invoice. Never append to a paid, partially paid or closed original. Apply the Q4 correction rules in P9. Cross-location matches save physical stock and hold the new record. Compare the same vendor and normalized number within the organization and the same Hub workspace or QuickBooks company. With no connection, compare across the organization. Derive those IDs on the server, never from the client. Confirm Separate Documents requires See Financial Data and Vendor and order management › Create & Edit at every affected location, including a third match (Q5). Confirm Location Share requires those rights only at the current location and permits only the minimal comparison in S13-R42. Correcting another site's printed total requires both. Count the original and confirmed shares, exclude separate documents, rerun on each delta, hold only the offending new or changed document and clear only resolved reasons.

When a client with no accounting connection saves a vendor invoice with no hold, set `inventory_delivery.posted_at` if it is still empty (PRD Success measures, D19). Represent S13-R23's six reasons as a set. Show one badge and a separate next action per reason. Keep unposted holds out of payable and aging totals, include them in Vendor Bill Export. Preserve posted balances and existing applications, refuse new payments and credits while held. A linked held change blocks the original's settlement but belongs to the change period. A QB-only queue entry never creates an export hold.

```php
// InvoiceIdentityLock.php · proposed comparison value, scoped separately
$key = mb_strtolower(trim($invoiceNumber));
$receiveLock->acquire($orderIds);
try {
    return $writer->appendCheckedReceipt($lockedInvoice, $input, $key);
} finally {
    $receiveLock->release();
}
```

#### Unit / Integration tests

- **API** · Race two physical submissions, a continuation versus a payment and competing share confirmations. Test 340 + 200 against 500, correction to 160, a second independent hold and one document on each linked PO.
- **App** · Check duplicate modal, stale continuation, location disclosure, note and Received By, status and export filters and partial hold clearance. Ensure unknown-cost input remains saveable.

#### Verification (Definition of Done gates)

**API · DB · App**. At /parts/deliveries and /parts/delivery/:id as a financial editor, inspect one multi-PO invoice. With access to only one location confirm only the permitted share action and verify payment refusal until all holds clear.

<a id="phase-7"></a>

### Phase 7 · Price receipts and preserve unknown costs

**Implements** FR-024, FR-031–FR-032, FR-040, FR-177, FR-179, FR-182, FR-192, FR-204, FR-206, FR-208–FR-211, FR-243–FR-244, FR-249, FR-252, FR-254–FR-281, FR-329, FR-365–FR-366  
**Depends on** 5, 6

#### Database changes

| Change | Description |
|---|---|
| §4 · P7 | Persist cost evidence, original ordered cost and receipt-level precision. Preserve existing invoice and payment snapshots. Backfill no financial guesses. |

<a id="files-price"></a>

**price** · Reuse pricing and decimal arithmetic in preview and commit. Track cost evidence, protect customer totals, update inventory cost and job margins.

#### Backend changes

| File | Action | Change group |
|---|---|---|
| `api/src/Sales/Pricing/Application/Handler/CalculateSellPrice/CalculateSellPriceQueryHandler.php` | Modify | price |
| `api/src/Inventory/Deliveries/Domain/LineTotal.php` | Modify | price |
| `api/src/Inventory/Application/Handler/DeliveryItem/ChangeDeliveryItemCommandHandler.php` | Modify | price |
| `api/src/VehicleService/WorkOrders/Application/Service/WorkOrder/WorkOrderTotalPriceProjection.php` | Modify | price |
| `api/src/Inventory/Parts/Domain/InventoryBatch/EventSubscriber/AddInventoryBatchesOnDeliverySubscriber.php` | Modify | price |
| `api/src/Inventory/Deliveries/Domain/ReceiptCost.php` | Create | price |
| `api/src/Inventory/Deliveries/Infrastructure/Doctrine/ReceiptCost.orm.xml` | Create | price |
| `api/src/VehicleService/WorkOrders/Domain/PartRequest/ReceiptRepricingPolicy.php` | Modify | price |
| `api/src/VehicleService/WorkOrders/Application/Service/Part/Pricing/PurchaseOrderReceiptPricer.php` | Modify | price |
| `api/src/Inventory/Deliveries/Domain/DeliveryItem.php` | Modify | price |
| `api/src/Inventory/Deliveries/Infrastructure/Doctrine/DeliveryItem.orm.xml` | Modify | price |

#### Frontend changes

| File | Action | Change group |
|---|---|---|
| `app/src/components/ts/parts/vendor-invoices/DeliveryItemEditDialog.vue` | Modify | price |
| `app/src/components/ts/parts/receive/useReceiveView.ts` | Modify | price |
| `app/src/components/ts/parts/orders/order/OrderItems.vue` | Modify | price |
| `app/src/components/ts/parts/receive/useReceiptPricing.ts` | Create | price |

#### Key code changes

Use decimal arithmetic through receipt, bulk and public writes. Round the extended amount once at the existing LineTotal boundary and round job cost half away from zero at two places. Keep five places in PO and receipt evidence. Price eligible lines at the previous margin, excluding freight. Preserve fixed sell prices, handle manual overrides and use the live tier policy only when applicable. On editable split receipts retain the actual cost per received part and apply the latest permitted unit sell price across the line. A later correction does not ordinarily trigger repricing.

**Fixed lines (S9-R20).** The receipt decision stays in `ReceiptRepricingPolicy::decide`, called by `PurchaseOrderReceiptPricer` on the PO path and by `SpecialPartsGetsReceived` on the job path; the new receipt writer calls the same pricer. A Manual price keeps its margin (S9-R1), a Fixed Sell Price keeps its price, a Fixed Labor line reprices the part and its total moves with it, $0.00 keeps the price and a blank cost never reprices. [Q13](#answer-Q13) settles the fixed line total against Tiered Pricing rather than the older app behavior S9-R20 called “as today”: the part's price and the line total both stay the same, only the cost changes, and a part with no price yet stays unpriced. Today's `decide` does that only in part, so move its fixed-line-total branch (step 4) ahead of the first-cost branch (step 2) and stop gating it on a pricing record. Two cases change: a first cost on an unpriced line carrying a fixed line total returns `PriceByOrderTier` today and must return `KeepPrice`; a line priced before tiers (no record) on a fixed line total whose cost is typed and changed returns `KeepMargin` today and must also return `KeepPrice`. `SplitRepricer` already keeps a fixed line total without consulting a record, so the guard follows that precedent. Nothing else in `decide` changes.

**Internal and No Charge (S9-R21).** This exists today: `SellPriceWritePolicyInterface` (SV-11665) suppresses the sell-price write for an internal or no-charge work order and for a no-charge line, in `PurchaseOrderReceiptPricer` and `SpecialPartsGetsReceived`, released through `InternalWorkOrdersReleaseCondition`. Keep every new receipt and correction path on that policy instead of adding a second check. Phase 8 gives a no-charge line no customer freight share.

Separate a confirmed zero, an unconfirmed default and missing cost. Restricted Quick Receive never imports a saved cost. At first cost calculate matrix pricing even if Quick Receive supplied a fallback sell price, except on a Fixed Line Total line, which keeps its price and stays unpriced when it has none (S9-R20, [Q13](#answer-Q13)). Ordinary restricted receiving keeps PO cost. Never divide by zero. When confirmed zero cost becomes positive, keep an existing positive sell price. With blank or zero sell, apply the pricing matrix price (Q8). Honor fixed prices, the missing-cost Quick Receive exception even when a fallback price exists, and the tier rule once live. Display only known contributions as a provisional total to financial viewers until cost is complete (Q8). Keep paid service costs locked except for missing/first cost and allowed replacement. Paid part sales take actual cost without changing sell or issued documents. Apply stock corrections only to units still on hand. Retain known revenue but identify incomplete margins in reports.

```php
// ReceiptCost.php · retain the existing line total rounding boundary
$total = LineTotal::ofDecimal($unitCost, $quantity);
if ($costEvidence->isMissing()) {
    $review->requireCost($lineId);
}
```

#### Unit / Integration tests

- **API** · Test 0.08333 × 1.5 = 0.12, 1.23456 to 1.23 on the job, a 60/90 line repricing to 99 at 66 and a fixed-price control. Test $200.00 Fixed Labor with a $90.00 part repricing to $99.00 totalling $299.00, S9-E2's $250.00 Fixed Line Total holding both its total and its part price, an unpriced part on such a line still unpriced after its first cost and a before-tiers line on one keeping its price when a typed cost changes (Q13), and no sell-price write through the new receipt writer on an Internal order, a No Charge order and a no-charge line on a billable order. Test first cost, blank, confirmed zero, used stock, late correction and partial receipts.
- **App** · Compare restricted PO and Quick Receive forms, amber hints, precision, override history and server recalculation after a stale edit.

#### Verification (Definition of Done gates)

**API · DB · App**. At /parts/tasks and /parts/delivery/:id as a receiver without financial visibility, save a Quick Receive line. As an authorized editor set its first cost and verify one repricing and hold clearance.

<a id="phase-8"></a>

### Phase 8 · Route supplier charges and customer freight

**Implements** FR-200, FR-206–FR-207, FR-259, FR-282–FR-319, FR-326, FR-328–FR-329  
**Depends on** 5–7

#### Database changes

| Change | Description |
|---|---|
| §4 · P8 | Add supplier charge and allocation records, customer freight contributions and taxability. Create a separate carrier Delivery without a PO, receipt or inventory movement. |

<a id="files-extras"></a>

**extras** · Record freight, carrier-only payables, named adjustments and their allocations. Project explicit customer freight separately into totals and output.

#### Backend changes

| File | Action | Change group |
|---|---|---|
| `api/src/VehicleService/WorkOrders/Application/Service/WorkOrder/WorkOrderTotalPriceProjection.php` | Modify | extras |
| `api/src/Invoicing/Invoice/Application/Service/InvoicePdfGenerator.php` | Modify | extras |
| `api/src/Invoicing/Invoice/Application/PartSaleInvoicePdf/PartSaleInvoicePdfQueryHandler.php` | Modify | extras |
| `api/src/VehicleService/WorkOrders/Application/Subscriber/WorkOrderTotalPriceRecalculateSubscriber.php` | Modify | extras |
| `api/src/VehicleService/WorkOrders/Application/Service/Classification/WorkOrderBillablePricer.php` | Modify | extras |
| `api/src/VehicleService/WorkOrders/Domain/Service/WorkOrderAdjustmentResolver.php` | Modify | extras |
| `api/src/Customer/Customers/Application/IbsBatch/BatchExport/BatchExportQueryHandler.php` | Modify | extras |
| `api/src/OpenApi/Invoice/Infrastructure/Query/OpenApiInvoiceQueryRepository.php` | Modify | extras |
| `api/src/Reporting/Export/Application/CustomerInvoiceExport/CustomerInvoiceExportQueryHandler.php` | Modify | extras |
| `api/src/Inventory/Deliveries/Domain/InvoiceCharge.php` | Create | extras |
| `api/src/Inventory/Deliveries/Infrastructure/Doctrine/InvoiceCharge.orm.xml` | Create | extras |
| `api/src/Inventory/Deliveries/Domain/FreightAllocation.php` | Create | extras |
| `api/src/Inventory/Deliveries/Infrastructure/Doctrine/FreightAllocation.orm.xml` | Create | extras |
| `api/src/Inventory/Deliveries/Application/HTTP/Carrier/CarrierController.php` | Create | extras |
| `api/src/Invoicing/Invoice/Domain/Service/InvoiceEstimateDataProvider.php` | Modify | extras |
| `api/templates/invoices/invoice.html.twig` | Modify | extras |

#### Frontend changes

| File | Action | Change group |
|---|---|---|
| `app/src/components/ts/work-orders/work-order-lines/WorkOrderLines.vue` | Modify | extras |
| `app/src/components/ts/parts/part-sale/PartSale.vue` | Modify | extras |
| `app/src/components/ts/parts/receive/PurchaseOrderReceiveBlock.vue` | Modify | extras |
| `app/src/components/ts/parts/Deliveries.vue` | Modify | extras |
| `app/src/components/ts/parts/receive/CarrierInvoiceDialog.vue` | Create | extras |

#### Key code changes

Gate supplier freight, split and charge choices and carrier entry on both financial view and vendor edit. Save a carrier independently with default vendor tax even if the parts form is later cancelled. Represent signed vendor charges separately. Refuse a vendor discount that would take the vendor invoice below $0.00, with “A discount can't take the vendor invoice below $0.00. Record the rest with Create Credit once the vendor invoice is saved.” under the discount; nothing saves, and exactly $0.00 saves (Q8, [Q16](#answer-Q16)). Preserve existing core and environmental-fee rules. Split evenly by eligible part line in insertion order. Put any rounding difference on the first eligible line. Exclude core and fee rows. Freeze the shares on first save. S10-R6 gives later lines no share of prior freight. Split only newly entered freight across eligible lines of the new receipt when Split evenly is selected. Do not redistribute earlier charges. Without a new charge the new rows get no share. Add a customer contribution only where selected and editable (Q1). Never put supplier freight into part price, average cost or margin.

Default customer recovery off. When selected, combine the eligible shares into one explicit Freight row per editable job or part sale. Skip stock, Internal, No Charge and locked destinations, and give no customer share to a no-charge line on a billable job (S9-R21). Report skipped jobs without losing the receipt. Include default taxable freight in totals, estimate, PDF, Finance, portal, invoice, IBS, exports and reversal as specified by S11-R21. Exclude it from percentage fee and shop supply bases and from the approval Price Summary (S11-R23). The one exception is the Processing Fee, the only fee that can be a percentage of the grand total (`PctGrandTotal`, resolved on `$processingFeeBaseCents` in `WorkOrderAdjustmentResolver`): its base includes Freight ([Q14](#answer-Q14)). Step 3 builds that base as `$netSubtotalCents + $taxOnNetSubtotalCents`, and the Freight line is its own line type (S11-R21), so it sits outside `$netSubtotalCents`: add the customer Freight line and the tax on it to `$processingFeeBaseCents`, keeping the same amount-plus-its-tax shape. The other whole-level fees and shop supplies resolve in step 2 on labor, parts and shop supplies, so they exclude Freight already and need no change. The Customer Portal shows HTML that core renders: the invoice through `InvoicesController` and `InvoiceHtmlGenerator`, and the estimate on the approval page through `CreateApprovalRequestCommandHandler`, `InvoiceEstimateDataProvider` and `InvoiceHtmlGenerator` (`templates/invoices/invoice.html.twig`). Add the Freight line to that data as a fee, so the portal invoice and estimate show it once. The approval page's own prices come from the approval request lines, which hold job lines only, so Freight stays out of them as fee lines do (S11-R21). The portal's JSON resources carry only the stored invoice balances, which include Freight once it's on the invoice, so they don't change. Preserve independent customer edits, audit deltas and flag issued freight for review after a supplier credit. Phase 9 raises and clears that flag (S11-R17). Map income with the existing fee fallback.

```php
// FreightAllocation.php · nonnegative freight, integer minor units, n > 0
$even = intdiv(2 * $cents + $n, 2 * $n);
$shares = array_fill(0, $n, $even);
$shares[0] += $cents - array_sum($shares);
```

#### Unit / Integration tests

- **API** · Verify exact cents across three and four mixed lines, multiple jobs, no split, untaxed customer line, fee bases, no carrier items, separate carrier tax and posted invoice preservation. Compare PDF, customer output and reversal. Test S11-R23's 5% shop supplies on $200 of lines with $15 freight giving $10.00, a percentage Processing Fee charged on a grand total that does include that $15 freight (Q14), and no customer freight share on a no-charge line.
- **App** · Show the Q16 message under a $10.01 discount on a $10.00 vendor invoice with nothing saved, and save a $10.00 discount at $0.00. Test separate carrier save, cancel and retry with the open receipt intact, numbered first line, no recovery for stock and disabled recovery when both QB items are missing.

#### Verification (Definition of Done gates)

**API · DB · App**. At /parts/deliveries and /order/:id as a financial buyer, add carrier freight and split vendor freight. At /workorders/:id inspect one taxable Freight row and compare the saved invoice total with its PDF.

<a id="phase-9"></a>

### Phase 9 · Correct, return, credit and reverse

**Implements** FR-223–FR-238, FR-268–FR-269, FR-271–FR-272, FR-280, FR-313, FR-327, FR-329, FR-340–FR-343, FR-354, FR-359–FR-364, FR-369, FR-374, FR-376–FR-378, FR-383–FR-385, FR-456, FR-483–FR-484, FR-486, FR-491–FR-492  
**Depends on** 5–8

#### Database changes

| Change | Description |
|---|---|
| §4 · P9 | Record immutable correction deltas, source line and movement links, operation ID, held effective date, before values and tombstones. |

<a id="files-correction"></a>

**correction** · Authorize changes and reverse each side effect once under the same locks. Link post-payment corrections to the original.

#### Backend changes

| File | Action | Change group |
|---|---|---|
| `api/src/Inventory/Application/Handler/Delivery/ChangeDeliveryCommandHandler.php` | Modify | correction |
| `api/src/Inventory/Deliveries/Application/Service/ReceiptQuantityCorrection.php` | Create | correction |
| `api/src/Inventory/Application/Handler/DeliveryItem/ChangeDeliveryItemCommandHandler.php` | Modify | correction |
| `api/src/Inventory/Returns/Application/Create/CreateCommandHandler.php` | Modify | correction |
| `api/src/PartsCatalogue/Vendors/Application/HTTP/VendorCredit/Create/CreateCommandHandler.php` | Modify | correction |
| `api/src/PartsCatalogue/Vendors/Application/Service/VendorBillSettlementLock.php` | Modify | correction |
| `api/src/Inventory/Deliveries/Application/Service/ReceiptReversal.php` | Create | correction |
| `api/src/Inventory/Deliveries/Application/HTTP/Correct/CorrectController.php` | Create | correction |
| `api/src/Inventory/Deliveries/Domain/InvoiceCorrection.php` | Create | correction |
| `api/src/Inventory/Deliveries/Infrastructure/Doctrine/InvoiceCorrection.orm.xml` | Create | correction |
| `api/src/Inventory/Deliveries/Domain/FreightReview.php` | Create | correction |
| `api/src/Inventory/Deliveries/Infrastructure/Doctrine/FreightReview.orm.xml` | Create | correction |
| `api/src/Inventory/Deliveries/Application/HTTP/FreightReview/MarkFreightReviewedController.php` | Create | correction |

#### Frontend changes

| File | Action | Change group |
|---|---|---|
| `app/src/components/ts/parts/vendor-invoices/DeliveryItemEditDialog.vue` | Modify | correction |
| `app/src/components/ts/parts/vendor-invoices/Delivery.vue` | Modify | correction |
| `app/src/components/ts/parts/returns/CreateCredit.vue` | Modify | correction |
| `app/src/components/ts/parts/returns/CreateReturn.vue` | Modify | correction |
| `app/src/components/ts/parts/returns/ReturnCredits.vue` | Modify | correction |

#### Key code changes

Replace the edit dialog with in-place invoice fields. Apply S13-R16's field locks and S9-R18's correction permissions. On unpaid open invoices edit in place, recomputing due date, tax and quantities. Reassign the changed invoice's vendor only. Paid or partial and closed-period total decreases yield a linked credit, increases a linked additional invoice. Suggest -C1 or -A1 with collision checks and enforce the length rule. Same-total changes keep the original identity. A vendor discount that would take the vendor invoice below $0.00 is refused with the Q16 message, reusing Phase 8's receipt validator; exactly $0.00 saves (Q8, Q16). A closed-period correction is held for confirmation in the first open period with no premature stock or cost effect. Discard restores prior state. A wrong-vendor full linked credit follows S13-R60. Preserve the issued customer snapshot.

**Late units on an existing paid or closed invoice line (Q4, D12).** Use Edit Vendor Invoice to raise Qty Received. The existing ChangeDeliveryItemCommandHandler refuses settled bills before the edit and under lock. Extract the quantity calculation used in its unpaid path (lines 393–396). Reuse that arithmetic inside the separately authorized S13-R16 correction transaction. Preserve the paid header and original financial amount. When a closed-period correction needs confirmation, stage all physical and financial effects until confirmation.

1. Resolve the originating order item from the saved line and lock the effective quantity, including prior applied corrections. Compute the delta from that quantity. Keep the original receipt facts for history. In one transaction adjust PO received quantity, dependent core, applicable stock or job cost and request status once. Recalculate the remaining quantity with cancellations and refresh Tasks and PO detail. Preserve issued customer documents.
2. For a positive financial difference create the linked additional invoice (suggest -A1, then -A2 as appropriate). The linked document records the financial difference only. Do not call the receipt writer or create an extra physical movement. Key both effects to the correction ID so a retry returns the same result.
3. If goods have their own vendor document, receive under its actual number. A different part printed on a paid original has no new workflow in this release. Do not suggest fabricated invoice suffixes such as -1 or -2. The legitimate linked correction number is reserved for S13-R16.

A split whose total exceeds the combined quantity still outstanding on the matched orders asks for the S6-R9 confirmation instead of failing (S7-R10). Lowering a work-order or part-sale line's received quantity in place keeps the job part's quantity; only the difference returns to the Receive tab (S13-R61). When a supplier credit or a deleted vendor invoice (S13-R57) leaves an issued customer Freight line above the vendor freight left on it, raise a FreightReview with the supplier charge, the credit, the customer charge and the difference. Show it on the credit in Returns › Credits and on the original vendor invoice page, or in the deletion message and the job's Audit Log when the invoice was deleted. Mark Reviewed (`POST /freight-reviews/{id}/reviewed`) clears it for staff who can edit the work order or part sale and records who and when in the job's Audit Log. The separate customer-credit decision keeps its own See Financial Data plus Invoicing & payments › Create & Edit check (S11-R17). A held linked credit from a closed-period correction stays off Returns › Credits until confirmed; its Confirm Correction and Discard Correction sit on the original vendor invoice's row (S13-R56). Reassignment needs the new destination's authority. Preserve original attribution and require allocation quantities to reconcile. Returns and credits start from the vendor invoice; starting from Returns works as today (S7-R8). A physical return changes stock once. A later credit, a price-only credit and an additional payable do not receive or remove the goods again. Keep supplier credit open until applied. Enforce core linkage and explicit authorization for retained wrong goods.

Separate duplicate cancellation from Delete. S13-N4 blocks cancellation of the whole receipt if any stock was used or a job invoiced. Delete can drive stock negative but requires the S13-R57 grant and clean eligibility. Perform remote preflight when required. Reverse each receipt effect once, restoring prices and freight contributions or recomputing from subsequent stock facts. Restore ordinary lines to Receive, remove Quick Receive-only origins and empty POs under S13-R71, carry cores with their part and retain the carrier. Apply S13-R59/65/66 for issued, Complete and closed Internal or No Charge jobs. Record tombstones and linked audit events.

```php
// CorrectController handler · after field, period and permission checks
$effect = match (true) {
    $unpaidAndOpen, $deltaCents === 0 => 'amend',
    $deltaCents < 0 => 'linkedCredit',
    default => 'additionalInvoice',
};
// Closed-period effects stay staged until authorized confirmation.
```

#### Unit / Integration tests

- **API** · Race payment, return and delete. Test partial versus full return, price-only credit, zero quantity, same-total tax change, protected fields, period reopen and discard, linked credit retries, mixed Quick Receive deletion, later stock movements and already credited customers. Test a ten-filter split above the outstanding total with and without confirmation, a job line lowered from 4 to 3 keeping the job part at 4 with 1 back on Receive, a held linked credit absent from the Credits list until confirmed, and Mark Reviewed by a job editor versus a user without that right, on a credit and on a deleted invoice.
- **App** · Test editing on the page, paid/closed tooltips, action label and number suggestions, stale conflict, all-or-nothing cancellation, restricted edit and retained corrections on refusal. In Edit Vendor Invoice, a $10.01 discount on a $10.00 vendor invoice shows the Q16 message and saves nothing; $10.00 saves at $0.00.

#### Verification (Definition of Done gates)

**API · DB · App**. At /parts/delivery/:id as an AP editor correct an unpaid invoice, then a partially paid one. Inspect the linked document, original posted amount and Returns › Credits. Compare cancellation and Delete as a user with Delete.

<a id="phase-10"></a>

### Phase 10 · Deliver Accounting Hub postings and hold changes

**Implements** FR-284–FR-285, FR-289–FR-290, FR-292, FR-294, FR-297–FR-298, FR-302, FR-304, FR-307, FR-312, FR-319, FR-340, FR-356, FR-369–FR-373, FR-411, FR-464–FR-467, FR-469–FR-470, FR-472–FR-479, NFR-015  
**Depends on** 6–9, D7 for deployment

#### Database changes

| Change | Description |
|---|---|
| §4 · P10 | Add compatible event revisions, Hub hold ledger, mapping keys and source revision receipts. Ship the consumer first. Keep historic contracts readable. |

<a id="files-outbox"></a>

**outbox** · Publish versioned contracts, upcasters and recovery status. Include holds before export and close checks.

<a id="files-hub"></a>

**hub** · Register compatible processors, route each allocation, surface hold reasons and prevent settlement races. Upgrade the contracts dependency.

#### Backend changes

| File | Action | Change group |
|---|---|---|
| `api/src/Accounting/Outbox/Application/Service/VendorBillUpdatedRecorder.php` | Modify | outbox |
| `api/src/Accounting/Outbox/Application/Service/PayloadBuilder/VendorBillCreatedPayloadBuilder.php` | Modify | outbox |
| `api/src/Accounting/Outbox/Application/Service/PayloadBuilder/VendorBillReversedPayloadBuilder.php` | Modify | outbox |
| `api/src/Accounting/Outbox/Application/Service/PayloadBuilder/VendorCreditCreatedPayloadBuilder.php` | Modify | outbox |
| `api/src/Accounting/Outbox/Application/Service/PayloadBuilder/InvoiceCreatedPayloadBuilder.php` | Modify | outbox |
| `api/src/Accounting/Outbox/Domain/Model/AccountingEventType.php` | Modify | outbox |
| `api/src/Accounting/FiscalPeriod/Application/Service/Close/CoreUnsentWorkReader.php` | Modify | outbox |
| `api/docs/integration/accounting-events/vendor_bill_created.v5.schema.json` | Create | outbox |
| `api/docs/integration/accounting-events/vendor_bill_updated.v4.schema.json` | Create | outbox |
| `api/docs/integration/accounting-events/vendor_bill_reversed.v2.schema.json` | Create | outbox |
| `api/docs/integration/accounting-events/vendor_credit_created.v6.schema.json` | Create | outbox |
| `api/docs/integration/accounting-events/vendor_bill_hold_changed.v1.schema.json` | Create | outbox |
| `api/src/Accounting/Outbox/Application/Service/PayloadBuilder/VendorBillHoldChangedPayloadBuilder.php` | Create | outbox |
| `api/src/Accounting/Outbox/Application/Service/VendorBillHoldRecorder.php` | Create | outbox |

#### Accounting Hub changes

| File | Action | Change group |
|---|---|---|
| `app/Services/AccountingEvents/Processors/BillCreatedProcessor.php` | Modify | hub |
| `app/Services/AccountingEvents/Processors/BillUpdatedProcessor.php` | Modify | hub |
| `app/Services/AccountingEvents/Processors/BillVoidedProcessor.php` | Modify | hub |
| `app/Services/AccountingEvents/Processors/VendorCreditCreatedProcessor.php` | Modify | hub |
| `app/Services/AccountingEvents/EventProcessorRegistry.php` | Modify | hub |
| `app/Enums/AccountingEventType.php` | Modify | hub |
| `app/Services/Workspace/PendingPeriodWork.php` | Modify | hub |
| `app/Services/VendorPayments/Runs/PaymentRunItemRefusal.php` | Modify | hub |
| `app/Services/VendorPayments/Runs/PaymentRunExecutor.php` | Modify | hub |
| `app/Services/VendorPayments/ManualVendorPaymentCreator.php` | Modify | hub |
| `app/Services/Bills/VendorBillLineSynchronizer.php` | Modify | hub |
| `app/Services/FixedAssets/Sources/FixedAssetSourceGuard.php` | Modify | hub |
| `app/Api/AccountMappingController.php` | Modify | hub |
| `app/Api/VendorBillController.php` | Modify | hub |
| `app/Services/AccountingEvents/Processors/BillHoldChangedProcessor.php` | Create | hub |
| `app/Models/VendorBillHold.php` | Create | hub |
| `composer.lock` | Modify | hub |

#### Frontend changes

| File | Action | Change group |
|---|---|---|
| `app/src/components/ts/accounting/settings/AccountingSettings.vue` | Modify | outbox |
| `app/src/components/ts/accounting/settings/useAccountingMappingDraft.ts` | Modify | outbox |
| `app/src/components/ts/accounting/settings/AccountingFiscalPeriodCloseRefusal.vue` | Modify | outbox |
| `app/src/components/ts/accounting/purchases/bills/AccountingBillDetail.vue` | Modify | hub |
| `app/src/components/ts/accounting/purchases/payments/AccountingPayBillsTable.vue` | Modify | hub |

#### Key code changes

Update the shared schemas, valid and invalid fixtures, PHP builders and Hub processors together. Retain the existing vendor_bill_created v4, updated v3, reversed v1 and vendor_credit_created v5 readers for replay. Introduce per-line destination, stable source and account references, tax differences, named charges and freight in the next versions. Maintain a separately versioned hold-state event with source ID, original ID for linked changes, revision, effective date, reasons and cleared/cancelled state, including before a bill exists. Emit the reversal using the invoice date and the contract's void_date. Add the actual producer and registration, not just the builder.

When Accounting Hub accepts a vendor bill, set `inventory_delivery.posted_at` if it is still empty (PRD Success measures, D19). Apply one bill to the workspace, route stock, job and part-sale amounts per line and use original routes for credits. A correction affecting only tax uses the original tax account. Use mapped supplier freight and Other Vendor Charges, including discounts. Customer freight income falls back to fee income. A missing required Hub mapping holds the invoice. Update an open bill by reversing and reposting only once. Preserve fixed-asset claims and surface a refused amend or flagged void. Keep ShopView documents read-only in Hub.

Update CoreUnsentWorkReader and Hub PendingPeriodWork so an unposted hold blocks the correct period and clears on resolution or cancellation. Check hold eligibility under lock at manual settlement, credit application, run selection and execution. Ensure an older event cannot clear a newer refusal. Preserve old IDs and mappings on replay. Run Hub validation in its own workspace before deploying the matching core producers.

```php
// Hub processor · proposed guard inside the workspace transaction
if ($incomingRevision <= $source->lastAppliedRevision()) {
    return;
}
$projection->applyHoldState($source, $event);
$source->markApplied($incomingRevision);
```

#### Unit / Integration tests

- **API** · Validate old and new JSON fixtures in both repositories. Replay out of order, race close and payment against a hold, test refusal after scheduling, fixed-asset source, missing mappings, linked effective dates, tax-only delta, duplicate reversal and journal totals.
- **App** · Test mapping recovery and return location, read-only source link, blocked payment rows, cross-workspace isolation and close refusal details.

#### Verification (Definition of Done gates)

**API · DB · App · Hub**. At /accounting/settings and /accounting/purchases/bills as an accounting administrator, map Freight, retry once and inspect the one bill. As a payment operator verify held exclusions in both manual payment and runs.

<a id="phase-11"></a>

### Phase 11 · Synchronize QuickBooks and recover failures

**Implements** FR-284–FR-285, FR-289–FR-290, FR-292, FR-294, FR-297–FR-298, FR-302, FR-304, FR-307, FR-312, FR-319, FR-326–FR-327, FR-340–FR-342, FR-356, FR-359, FR-368–FR-369, FR-411, FR-453–FR-463, FR-468–FR-469, FR-471, NFR-014  
**Depends on** 6–9, shared mappings in 10

#### Database changes

| Change | Description |
|---|---|
| §4 · P11 | Add the scoped external mapping, last sync revision, original document and retry action. Preserve prior sync IDs and complete invoice text. |

<a id="files-qb"></a>

**qb** · Resolve external identity and sync version. Keep the full number and PO list, gate mutations and expose retries with actionable reasons.

#### Backend changes

| File | Action | Change group |
|---|---|---|
| `api/src/Bookkeeping/Application/Service/Sync/VendorBillCreateSyncService.php` | Modify | qb |
| `api/src/Bookkeeping/Application/Service/Sync/VendorBillDeleteSyncService.php` | Create | qb |
| `api/src/Bookkeeping/Application/Service/Sync/VendorBillUpdateSyncService.php` | Modify | qb |
| `api/src/Bookkeeping/Application/Service/Sync/VendorCreditSyncService.php` | Modify | qb |
| `api/src/Bookkeeping/Domain/Service/Handler/QuickBooks/VendorBillHandler.php` | Modify | qb |
| `api/src/Bookkeeping/Domain/Service/EntityMap/QuickBooks/VendorBillEntityMap.php` | Modify | qb |
| `api/src/Bookkeeping/Application/BookkeepingVendorBill/Service/VendorBillDtoBuilder.php` | Modify | qb |
| `api/src/Bookkeeping/Infrastructure/Doctrine/Bookkeeping.orm.xml` | Modify | qb |
| `api/src/Bookkeeping/Application/Service/Sync/VendorBillPreflight.php` | Create | qb |

#### Frontend changes

| File | Action | Change group |
|---|---|---|
| `app/src/components/ts/integrations/quickbooks/QuickBooksMapping.vue` | Modify | qb |
| `app/src/components/ts/integrations/quickbooks/FeesAndDiscountsMappingPanel.vue` | Modify | qb |
| `app/src/components/ts/reporting/unexported-items/UnexportedItems.vue` | Modify | qb |

#### Key code changes

When QuickBooks accepts a bill, set `inventory_delivery.posted_at` if it is still empty (PRD Success measures, D19). Stop using a single DocNumber result as proof of identity. Match tenant, QuickBooks company, vendor, source and stored remote bill ID. Resolve ambiguous timeouts before another create. Keep full numbers locally. Use the last 21 characters only for overlength references. On same-vendor truncation collision queue the exact S17-R1 reason, allocate and persist a distinct shortened reference on retry. Preserve allowed equal printed references and distinct remote IDs. Include every related PO in the note, original invoice references on linked credits and additions, and support credits that did not originate in a return.

For a delete of an exported bill, an append to it or an in-place total change, fetch payment, closing date and remote version before committing locally. Refuse payment, closed dates and outage without local mutation. Under local locks recheck the expected revision and use the remote version for sync. Before adding to an exported bill, run the same payment and closing-date check even when the original POs are fulfilled. If a remote delete fails after preflight and local commit, keep the queued delete, company, external bill ID, version, source ID and error in QB Unexported. Retry only the remote delete with fresh authorization. Never restore stock, recreate the bill or replay the local reversal. This is the Q6 exception to S17-R4. Keep retry effects separate from stock. Render missing setup and failure in QB Unexported with the permitted retry action. A disconnected shop gets no failed export. Keep supplier freight and Other Vendor Charges separate from customer Freight Item and its Fee Item fallback.

```php
// VendorBillEntityMap.php · preserve the full supplier number on the source
$reference = mb_strlen($printed) > 21 ? mb_substr($printed, -21) : $printed;
$bill['DocNumber'] = $persistedRetryReference ?? $reference;
```

#### Unit / Integration tests

- **API** · Use a stub company with two vendors sharing a number, two authorized locations, a suffix collision, create timeout, changed sync version, closing date, payment and failed setup. Check that a retry never creates another bill or stock movement.
- **App** · Verify full and shortened references, mapped and unmapped freight, item fallback, disabled retry, reasons and connected versus disconnected UI.

#### Verification (Definition of Done gates)

**API · DB · App**. At /reports/unexported-items and /parts/delivery/:id as a financial editor retry an eligible failed bill. Confirm a single external ID, unchanged stock and continued payment eligibility for a QB-only failure.

<a id="phase-12"></a>

### Phase 12 · Expose history, reports and public changes and verify activation

**Implements** FR-006, FR-008, FR-014, FR-018, FR-041–FR-042, FR-118, FR-144–FR-152, FR-155–FR-157, FR-246, FR-264–FR-268, FR-272–FR-274, FR-277, FR-281, FR-323–FR-325, FR-335, FR-339, FR-352–FR-354, FR-359, FR-404–FR-436, FR-447, FR-480–FR-494, NFR-010–NFR-011, NFR-016  
**Depends on** 1–11

#### Database changes

| Change | Description |
|---|---|
| §4 · P12 | Complete the restartable legacy pass, query indexes and public change feed. Reconcile projections against source documents per workplace. |

<a id="files-history"></a>

**history** · Capture events at origin, expose scoped audit timelines and preserve incomplete history. Batch related references and move finished POs out of the working list.

<a id="files-reports"></a>

**reports** · Respect invoice identity, missing costs, extra charges and linked corrections in reports and exports.

<a id="files-public"></a>

**public** · Return permitted allocations, consistent singular fields and review state. Deleted and cancelled vendor invoices drop out of list and detail, and updates don't report them (Q20). `docs/api/v1/sync-guide.md` replaces “Vendor invoices are read-only through this API and are never deleted” with that, telling integrations to recheck the full list. Say the same in `VendorInvoiceDocs::UPDATED_SINCE_NOTES`, the source of the generated `openapi.yaml`, and in the Vendor Invoices section of `docs/api/v1/llm-context.md`. Accept full numbers on receive. Update API specifications and contract tests.

<a id="files-breadcrumbs"></a>

**breadcrumbs** · Replace back arrows with S15-R27's trails, reusing `app/src/components/ts/shared/Breadcrumbs.vue` from Tiered Pricing. `Order.vue` and `PurchasingHistory.vue`, listed under history, carry their trails too.

#### Backend changes

| File | Action | Change group |
|---|---|---|
| `api/src/VehicleService/WorkOrders/Infrastructure/Persistence/History/WorkOrderHistoryResolver.php` | Modify | history |
| `api/src/VehicleService/WorkOrders/Application/Service/WorkOrder/WorkOrderEventDispatcher.php` | Modify | history |
| `api/src/VehicleService/WorkOrders/Domain/Event/WorkOrder/WorkOrderHistoryEvents.php` | Modify | history |
| `api/src/Inventory/Orders/Infrastructure/Persistence/Query/Dbal/DbalOrderListQueryRepository.php` | Modify | history |
| `api/src/Search/Infrastructure/DocumentProvider/PurchaseOrderDocumentProvider.php` | Modify | history |
| `api/src/Search/Infrastructure/DocumentProvider/VendorInvoiceDocumentProvider.php` | Modify | history |
| `api/src/Inventory/Orders/Application/HTTP/History/HistoryController.php` | Create | history |
| `api/src/Inventory/Orders/UI/Cli/BackfillPurchasingCommand.php` | Create | history |
| `api/src/Inventory/Orders/Domain/PurchasingActivity.php` | Modify | history |
| `api/src/Inventory/Orders/Infrastructure/Doctrine/PurchasingActivity.orm.xml` | Modify | history |
| `api/src/Reporting/Export/Application/VendorBillExport/VendorBillExportQueryHandler.php` | Modify | reports |
| `api/src/Reporting/Export/Application/VendorCreditMemoExport/VendorCreditMemoExportQueryHandler.php` | Modify | reports |
| `api/src/Reporting/Reports/Infrastructure/Persistence/Query/Dbal/Aging/DbalApAgingQueryRepository.php` | Modify | reports |
| `api/src/Reporting/Reports/Infrastructure/Persistence/Query/Dbal/DbalSalesByCustomerFetcher.php` | Modify | reports |
| `api/src/Reporting/Reports/Infrastructure/Persistence/Query/Dbal/DbalPartsVelocityFetcher.php` | Modify | reports |
| `api/src/Reporting/Reports/Infrastructure/Persistence/Query/Dbal/DbalSalesByRepresentativeFetcher.php` | Modify | reports |
| `api/src/OpenApi/PurchaseOrder/Infrastructure/Query/OpenApiPurchaseOrderQueryRepository.php` | Modify | public |
| `api/src/OpenApi/PurchaseOrder/Application/DTO/PurchaseOrderLineOutputDto.php` | Modify | public |
| `api/src/OpenApi/VendorInvoice/Infrastructure/Query/OpenApiVendorInvoiceQueryRepository.php` | Modify | public |
| `api/src/OpenApi/VendorInvoice/Application/DTO/VendorInvoiceOutputDto.php` | Modify | public |
| `api/src/OpenApi/VendorInvoice/Application/DTO/VendorInvoiceDetailOutputDto.php` | Modify | public |
| `api/src/OpenApi/VendorInvoice/Application/DTO/VendorInvoiceLineOutputDto.php` | Modify | public |
| `api/src/OpenApi/PurchaseOrder/UI/HTTP/Receive/DTO/ReceivePurchaseOrderInput.php` | Modify | public |
| `api/src/OpenApi/PurchaseOrder/Application/PurchaseOrderMessages.php` | Modify | public |
| `api/src/OpenApi/PurchaseOrder/Application/Documentation/PurchaseOrderDocs.php` | Modify | public |
| `api/src/OpenApi/VendorInvoice/Application/Documentation/VendorInvoiceDocs.php` | Modify | public |
| `api/openapi/openapi.yaml` | Modify | public |
| `docs/api/v1/sync-guide.md` | Modify | public |
| `docs/api/v1/changelog.md` | Modify | public |
| `docs/api/v1/llm-context.md` | Modify | public |

#### Frontend changes

| File | Action | Change group |
|---|---|---|
| `app/src/components/ts/parts/orders/Orders.vue` | Modify | history |
| `app/src/components/ts/parts/orders/order/Order.vue` | Modify | history |
| `app/src/components/ts/parts/Deliveries.vue` | Modify | history |
| `app/src/components/ts/parts/orders/PurchasingHistory.vue` | Create | history |
| `app/src/components/ts/parts/vendor-invoices/Delivery.vue` | Modify | breadcrumbs |
| `app/src/components/ts/parts/returns/CreateReturn.vue` | Modify | breadcrumbs |
| `app/src/components/ts/parts/returns/CreateCredit.vue` | Modify | breadcrumbs |
| `app/src/pages/parts/BulkReceive.vue` | Modify | breadcrumbs |
| `app/src/components/ts/work-orders/WorkOrder.vue` | Modify | breadcrumbs |

#### Key code changes

Expose one open list row per PO with vendor orders, remaining quantities and multi-select. List pages have no breadcrumbs (S15-R27). Preserve detail access after fulfillment. Index each permitted vendor invoice once by durable ID even if numbers coincide. Use the history projection for task, list, PO, invoice, work-order and part-sale timelines. Retain deleted target snapshots. Apply S15's incomplete-history notice. New events record actual actor, time, old and new values, reason, source and related PO. Never synthesize staff activity. Reuse the most recent eligible legacy invoice only after a matching new submission is confirmed. Explicit continuations keep their selected invoice. An unchanged legacy duplicate does not block an unrelated edit.

**Breadcrumbs (S15-R27).** Use the shared `Breadcrumbs` component, which links every crumb but the last. PO detail (`Order.vue`): Tasks › Purchase Orders › [PO number] when opened from Tasks, otherwise Purchase Orders › [PO number]. Vendor invoice page (`Delivery.vue`): Vendor Invoices › Delivery: [number], or Receive Parts › Delivery: [number] when opened from Receive Parts, where the crumb restores the unsaved receipt (S13-R10). Create Return: Vendor Invoices › Vendor Invoice [number] › Create Return from a vendor invoice, Returns › Create Return from the Returns list; Create Credit the same with Create Credit. Bulk receive page: Purchase Orders › Receive vendor parts. History pages: Purchase Orders › History and Vendor Invoices › History. A work order opened from Tasks (`WorkOrder.vue`): Tasks › Work Order [number]; opened any other way it keeps today's header. Carry where the page was opened from in the route so a reload keeps the trail. Each trail replaces the page's back arrow. A denied action keeps the trail back (S16-R10).

Use D11 when seeding the Assignee filter. Accept both historical event shapes without rewriting the source log. Keep the existing work-order and line references. Batch-load received part links for each history page and reconcile direct, indirect and unresolved counts per location.

For reports, root totals at invoice or original line before joining allocations. Include carrier-only documents, avoid repeated tax and charges, keep held versus posted balances distinct and mark incomplete profitability where appropriate. Only rework affected report fetches through the project's query ports. Keep a held original and linked adjustment separate. Align public list, detail and change-feed behavior with §5. Resolve destinations in batches using immutable source IDs and current allocation rows, expose typed incomplete references. Deleted and cancelled vendor invoices leave list, detail and updates with no tombstone (Q20). Match the existing cursor contract.

Rehearse §8 before activation. Verify the historical cohort and per-location clocks, no legacy resync, no automatic merger, the changed part-sale setting and the launch deletion exception. The product launch target is the first 2027 release, all clients the same day after staging QA. No pilot or feature flag. Coordinate the PRD's advance Freight setup communication before activation.

```php
// OpenApiVendorInvoiceQueryRepository.php · hydrate only the scoped page
$lines = $this->findLinesByDeliveryIds($deliveryIdBytes);
$allocations = $this->findAllocationsByLineIds($permittedLineIds);
// Reduce per original line before projecting document totals or paging.
```

#### Unit / Integration tests

- **API** · Test updated_since at equal timestamps, deleted and cancelled invoices leaving list, detail and updates with no deletion record (Q20), 6+4 split of ten, I2-998 versus S2-1050, equal suffix tie, changes to hold state, hidden jobs, a carrier with no lines, balance totals, replay and two backfill passes.
- **API** · Rehearse one repeated invoice pair, a job with three POs and an open request with a quote, an order and a later partial receipt recorded only by partId. Verify that the receiver wins. Cover missing actors, removed parts, conflicting IDs, wrong-workplace references, same-time events, duplicate references, a newer live assignment and a second run with zero changes.
- **App** · Test stale history with retry, restricted links, open-list filters, direct fulfilled PO, deleted snapshots, navigation back to Tasks, and preservation of separate legacy matches.
- **App** · Confirm that an authorized receiver appears under the Assignee filter after a partial receipt. Verify the Unassigned filter for missing evidence and no change to another location.

#### Verification (Definition of Done gates)

**API · DB · App**. At /parts/orders, /parts/deliveries and /workorders/:id as a clerk and a financial viewer, compare histories and search scope. At /reports compare AP aging and export to the same held, posted and carrier fixture. Verify the scoped public responses independently.



<a id="testing"></a>

## 7. Testing Strategy

### Unit tests

Exercise invariants at the aggregate or policy boundary with the same cases at the Vue projection boundary. Share example payloads across the private API and MSW tests. Include every S*-N and S*-E case from §1 and every feedback row below. Assert its specified error, retention, retry target and absence of unauthorized side effects. Test across role, order setting, job type, status and integration, including the combination without either integration.

### Integration tests

#### Product clarification checks

| Answer | Verification and expected result |
|---|---|
| Q1 | Start with two $5 freight shares. Add one eligible line on a later receipt with $6 new freight. Verify $5, $5, $6 and $16 supplier freight. Repeat without new freight and with the customer option off. No prior allocation changes. |
| Q2 | A vendor editor without job-order rights can Quick Receive stock only. Call the API directly with a denied job and expect refusal before a PO is created. Recheck both job kinds and alternate numbering, then confirm existing PO receive permissions still apply. |
| Q3 | Save a mixed draft for stock and two jobs. Keep the stock reservation, reuse one job PO, create the other and display all three numbers. Test a different destination from Add Part and the already placed phone-order exception. |
| Q4 | On an unpaid open document with fulfilled source POs, allow an addition from a new PO but hide Continue Receiving until a linked PO has a remainder. For a paid original with 10 ordered and 6 received, correcting 6 to 8 moves two units, reduces outstanding from 4 to 2 and links only the financial delta. Retry twice and assert no further movement, no second receipt and no change to the original settled amount. For a closed period verify zero effect before confirmation and on discard. |
| Q5 | Three locations on the same books, one inaccessible. Refuse Separate Documents, allow the permitted local share, withhold foreign lines. Exclude another company and another organization. Test the unconnected organization fallback. |
| Q6 | Block a paid, closed or unreachable exported bill before local append. Simulate a remote refusal after a successful local deletion, retry via QB Unexported, then assert a single stock reversal and no restored invoice. |
| Q7 | Check 51 drafts across two pages. Page away and back, filter and change tabs. Fail one of three row saves. Two remain saved, one retains edits, navigation waits. Use two shop time zones and the same fixed badge deadline. |
| Q8 | With previous cost zero, keep an existing $15 sell, apply the applicable matrix for blank or zero sell and check the Quick Receive and tier exceptions separately. Verify restricted users receive no provisional amount. Discount a known $10 total by $10, then by $10.01. Only the latter fails with Create Credit guidance. |
| Q9 | Include already authorized, unplaced service and sale needs at release and on a later on-to-off transition. Keep quantities and start local clocks that day. Re-run with no duplicate orders, employee events or clock reset. Keep unapproved, placed and picked controls unchanged. |
| Q15 | Switch Require Ordering Parts off and read the confirmation: it shows the Q15 text. Switch it on: today's text, unchanged. |
| Q16 | Discount a known $10.00 vendor invoice by $10.01: the Q16 message shows under the discount and nothing saves. A $10.00 discount saves at $0.00. Repeat in Edit Vendor Invoice (Phase 9): the same message, nothing saves. |
| Q17 | On the bulk receive page, receive 5 against 4 outstanding: the line shows “More than ordered: 4 ordered originally, 0 already received.” and saving asks “Receive more than is on the order?”. Cancel keeps the entries; confirm saves 5 with origin `bulk_receive`. A direct API call without `confirmExcess` gets 409 `excess_unconfirmed`. |
| Q18 | After release, switch Require Ordering Parts on, authorize a part sale with an unordered vendor part, then switch it off: the part moves to Receive with its quantity, and its Overdue clock starts that day. Save the setting off again: the clock doesn't restart. |
| Q19 | At a location with one requested and one quoted work-order part, two approved unordered service parts and one authorized unordered part-sale part, switch Require Ordering Parts off: the count line reads “3 parts at this location are affected by this requirement today.” with no second sentence, and those 3 move. Switch it on: today's line, unchanged. |
| Q20 | Delete one vendor invoice and cancel another with Not A Separate Vendor Invoice: both leave list and detail, and `updated_since` returns neither. The sync guide says updates don't report deletions and tells integrations to recheck the full list. |


#### Cross-system scenarios

| Fixture | Evidence to compare before and after |
|---|---|
| One vendor, two jobs and inventory across several POs on one invoice | One payable and external ID, distinct receipts, per-line movements, one tax total, reconciled quantities and equal GL debits and credits. Compare PO, invoice, job, AP, API and export. |
| Concurrent buyers and receivers | Use two real MySQL connections synchronized at preflight. Race placement, receipt, amendment, payment, confirmation, delete, queue replay and period close. Assert each invariant at commit, including no partial placement and no stale authorization. |
| Partial receipt, second delivery, freight and carrier | Preserve the first receipt date and shares, one balance and separate carrier. Check stock price, customer freight, payment allocations and credit reversal independently. On continuation, two existing $5 shares remain exactly $5 each. A new eligible line gets $6 if $6 is newly split, or zero without new freight (Q1). |
| Missing line cost, duplicate share and missing account | Save stock once. Clear holds in different orders. No early posting or new settlement. Keep a posted balance visible. Retry after a lost acknowledgment. Compare core outbox and Hub revision. |
| Legacy dataset and API clients | Exercise unlinked references, repeated invoice numbers, newest eligible continuation, released old POs, paid or closed jobs, a record with a missing actor, existing exports and an old client payload. Verify both upgrade directions against §8. |
| Corrected line split across destinations | One original quantity and amount, authorized allocation sum, stable original source and current cursor updates. Check restricted totals, deleted marker and historic copies. |

### Manual testing checklist

1. Compare the master prototype with each §1 board reference, including narrow desktop layout, keyboard-only navigation, status, permission, loading, retry and empty-state variants. Capture discrepancies against source IDs before accepting UI work.
2. Verify vendor-only PDF and email preview using a test mailbox, and compare freight on the estimate, portal, posted invoice, reversal and printed copy. Verify the approval summary omission.
3. With staging fixtures, carry one receipt across two POs and a second location. Confirm exactly what the restricted clerk and cross-location accountant see. Reopen after a time-zone day boundary.
4. Simulate QuickBooks unavailability before a protected edit, then retry a failed export after recovering the mapping. Exercise the Hub fixed-asset refusal, period close and payment run exclusion. Compare reference, journal, outstanding amount and review state in both products.
5. Rehearse the rollback sequence below on a copy of representative data. Record previous and current image versions, migration output and reconciliation counts. Complete the phase-specific walks in §6.

<details>
<summary>Acceptance copy · PRD §8 · 122 feedback cases</summary>

| Requirement | Message | Behavior |
| --- | --- | --- |
| S1-R8 | Parts could not be loaded. | Try Again button retries it. Keep the active location and filters; Try Again reloads the parts. Leave existing visible data identified as not refreshed. |
| S1-N2 | No parts match your search. | Show with Clear Search. An empty worklist is not shown as a loading failure. |
| S1-R21 | Couldn’t save. | Try Again button retries it. Show when a row’s Save on Tasks fails. Keep the typed values on the row. |
| S1-R21 | Still needed: \[fields\]. | Tooltip on a row’s disabled Save while the row lacks a required field. It names the missing fields from Description, Qty and, on the Requested tab, Sell Price, for example “Still needed: Sell Price.” |
| S1-R21 | Still needed on \[N\] parts: \[fields\]. | Tooltip on the Requested tab bar’s disabled Save while a ticked row lacks a required field. It counts those parts and names the missing fields. |
| S1-R21 | No changes to save. | Tooltip on a row’s disabled Save while nothing on the row has changed. |
| S2-R31 | Use the bar above for the ticked parts. | Tooltip on a row’s disabled Order or Receive button while two or more parts are ticked. |
| S1-R25 | Choose a vendor for every ticked part first. | Show as the tooltip on Order while a ticked part shows Vendor Missing. |
| S1-R48 | \[part number\] already exists at this location. | Show when + Add Part with Destination Inventory gets a part number already used at this location. Nothing is added. |
| S1-R48 | Enter a part number for the Inventory part. | Show when + Add Part with Destination Inventory has no part number. Nothing is added. |
| S1-R48 | Added \[part\] to Inventory. | After + Add Part with Destination Inventory. |
| S1-R48 | Which line is this part for? | Title of the dialog when the chosen work order has more than one line. It says “\[work order\] has \[N\] lines. Choose the line this part goes on.”, lists the lines and has Cancel and Add Part. Add Part is disabled until a line is chosen. |
| S2-R20 | Choose a vendor for every ticked part first. | Show as the tooltip on the Inventory tab’s Order while a ticked part shows Vendor Missing; staff choose the vendor with Assign Vendor on its row (S2-R20). |
| S2-R20 | No inventory parts need ordering. Parts show here when on hand plus on order is at or below Min and an order quantity of at least 1 is suggested. | Show on the Inventory tab when no part is listed. |
| S6-R15 | Choose a vendor for this PO first. | Tooltip on the disabled Receive, on PO detail and the Purchase Orders list, for an inventory PO with no vendor. |
| S13-R16 | This vendor invoice is paid or in a closed period. A change to its total is saved as a linked credit or additional vendor invoice; the original vendor invoice stays as it is. | Yellow alert, full width at the top of the vendor invoice page below the title, while staff edit a paid vendor invoice, or one in a closed period. The S13-R67 alert sits below it. |
| S13-R16 | The correction could not be saved. Your entries are kept. | Try Again button retries it. Save Vendor Invoice or Save Correction fails while staff edit the vendor invoice page. |
| S13-R16 | Correction \[number\] saved. | After Save Correction saves a linked credit or additional vendor invoice. |
| S13-R16 | Vendor Invoice \[invoice number\] saved. | After Save Vendor Invoice on the vendor invoice page, which creates no linked document. |
| S13-R16 | Enter the tax. | Edit Vendor Invoice, when the tax is blank. |
| S13-R57 | Delete vendor invoice \[number\]? Its parts go back to Receive, and the stock they added comes off. Job costs come off too, except on an invoiced, paid or closed job. | Confirmation before Delete Vendor Invoice, with Cancel and Delete Vendor Invoice. |
| S13-R57 | Vendor Invoice \[number\] deleted. | After Delete Vendor Invoice succeeds. |
| S13-R57 | The vendor invoice could not be deleted. | Try Again button retries it. Delete Vendor Invoice fails. |
| S13-R57 | This vendor invoice is posted. It is deleted in QuickBooks or reversed in Accounting Hub. | Added to the Delete Vendor Invoice confirmation on a vendor invoice already sent to accounting. |
| S13-R57 | Vendor Invoice \[number\] deleted. Needs Freight Review: Work order \[number\] keeps its customer Freight of \[amount\]; the vendor freight left on it is \[amount\], a difference of \[amount\]. | After Delete Vendor Invoice when its freight was charged to an invoiced or paid job. A part sale reads “Part sale \[number\]”. The job’s Audit Log records the same. |
| S13-R64 | This vendor invoice is paid in QuickBooks. Remove the payment in QuickBooks first, then try again. | Delete, or an in-place change to the total (S13-R61), on a vendor invoice QuickBooks shows as paid. Nothing changes. |
| S13-R64 | This vendor invoice is in a period closed in QuickBooks. Ask your accountant to reopen it, then try again. | Delete, or an in-place change to the total (S13-R61), when QuickBooks’ closing date covers the vendor invoice date. Nothing changes. |
| S13-R64 | QuickBooks couldn’t be reached. Nothing was changed. | Try Again button retries it. The QuickBooks check before a delete or an in-place change to the total can’t run. Nothing changes. |
| S8-R17 | The part sale is Approved. Complete it first, then Create Invoice. | Shown when staff choose Create Invoice on an Approved part sale. A Complete button shows while the sale is Approved. |
| S8-R17 | Customer invoice created. Parts still on order can be received on the PO: stock and the vendor invoice update, and the sale’s customer prices do not change. | Show on the part sale once it is invoiced with parts still on order. |
| S9-R13 | The correction could not be confirmed. | Try Again button retries it. Confirm Correction fails. |
| S9-R13 | The correction could not be discarded. | Try Again button retries it. Discard Correction fails. |
| S9-R13 | Discard this correction? The vendor invoice goes back to how it was before the correction. | Confirmation before Discard Correction, with Cancel and Discard Correction. |
| S13-R16 | Change a quantity, a unit cost, the tax, the invoice number, the invoice date, a part number or a description first. | Save Vendor Invoice with nothing changed on the vendor invoice page. |
| S13-R16 | Enter the tax as a number. | Edit Vendor Invoice, when the tax isn’t a number. |
| S13-R16 | Enter the quantity and cost as numbers. | Edit Vendor Invoice, when a quantity or cost isn’t a number. Nothing saves. |
| S13-R16 | Tax can’t be below $0.00. | Show in Edit Vendor Invoice when staff type a tax below $0.00. Nothing saves. |
| S13-R53 | Closed period correction waiting for confirmation | Hold reason on a correction dated in the first open period (S9-R13). |
| S2-R10 | The purchase order could not be saved. Your entries are kept. | A toast with a Try Again button. Keep selection, quantities and entered costs so staff can correct or retry without creating another order. |
| S2-R15 | \[Part\] was ordered by \[name\] at \[time\]. Untick it to continue. | Show on each part ordered by someone else since the list loaded. Nothing is ordered until staff untick it; the other parts stay ticked. |
| S2-N4 | Enter an order quantity for \[part\]. | Show when Order on the Inventory tab includes a part with a blank or 0 order quantity. Nothing is ordered. |
| S2-R29 | Parts can’t be added to an invoiced or paid work order or part sale. | Tooltip on PO detail’s disabled Add Part when the PO’s work order or part sale is invoiced or paid. |
| S3-R8 | The PO number could not be reserved. | Try Again button retries it. Do not show the preview as an assigned reference or create two POs when staff retry. |
| S3-R9 | The PO could not be emailed. | Try Again button retries it. Keep the PO and its placement state; record only the actual send outcome, not a fabricated successful email. |
| S3-R14 | Save now and add the details later? PO \[PO number\] is saved as a Draft. It shows in Drafts on Tasks until it has a vendor, parts and a destination for each part. Cancel, Save as Draft. | Confirm over the New Purchase Order modal when Save & Close has no vendor, no parts or a part with no destination. Cancel returns to the modal with the entries kept; Save as Draft saves the Draft PO. |
| S3-R14 | Saved PO \[PO number\] as a Draft. | After Save as Draft in the S3-R14 confirm. On Tasks it is a toast (S1-R36). |
| S3-R14 | Saved PO \[PO number\] as ordered with \[vendor\]. | After Save & Close saves a placed PO. On Tasks it is a toast (S1-R36). |
| S3-R15 | Drafts (\[N\]) | Secondary button in the Tasks toolbar while any PO is a draft; hidden when none is. It opens the Drafts modal. |
| S4-R10 | Placement could not be confirmed. Check the PO and try again. | Retain the last confirmed state; do not show Ordered until the action succeeds. |
| S4-R12 | Choose a vendor before ordering this PO. | Show beside the disabled Order on a Draft PO with no vendor. Keep the reserved number, entries and Draft state. This validation does not prevent saving the vendorless draft. |
| S4-R13 | Parts Missing | Flag on a reserved PO marked Placed after a phone order, on PO detail and in the Tasks Drafts modal (S3-R15), until staff complete the original order’s details with Order Details Complete (S4-R14). |
| S5-R20 | This part is on PO \[number\], ordered from \[vendor\]. Deleting it removes its PO line, and the PO too if nothing else is left on it. Are you sure you want to delete this part? | Confirmation before deleting a part on a placed vendor order from a work order or part sale, with Cancel and Delete. |
| S5-R20 | This line has parts on a placed vendor order. Deleting it removes their PO lines, and any PO left with nothing on it. Are you sure you want to delete this line? This cannot be undone. | Confirmation before deleting a work-order line with such parts, in place of today’s line confirmation, with Cancel and Delete. On a line with inspections, today’s inspection sentence follows the PO sentence. |
| S5-R10 | The change could not be saved. Your entries are kept. | Try Again button retries it. Keep the last committed purchase and job records; do not report cancellation or undo as completed on failure. |
| S5-R13 | \[N\] unreceived lines will be removed. Received lines and their vendor invoices stay. For example, “2 unreceived lines will be removed. Received lines and their vendor invoices stay.” (“1 unreceived line will be removed.” for one line) | Delete PO confirmation on PO detail, with Cancel and Delete PO (red). Cancel changes nothing. A failed delete shows S5-R10 and keeps the PO. |
| S5-R25 | Removed \[part\] from this PO. It is back in Auth To Order. | After Remove Item. “It is back in Auth To Order.” shows only for a work-order or part-sale part. With Require Ordering Parts off, it reads “It is back in Receive.” On a line still awaiting approval, it reads “It is back in Requested.” when the part goes to the Requested tab, and has no second sentence when the part becomes Quoted. |
| S5-N5 | Some ticked parts can’t go back: their vendor order has received parts. Cancel them on the PO instead. | Show as the tooltip on the disabled Undo Placement while a ticked part’s vendor order has received parts. Nothing changes. Show the second sentence only to staff with Vendor and order management › Delete. |
| S5-R19 | You don’t have permission to undo some ticked parts. | Show as the tooltip on Undo Placement while staff can’t undo every ticked part. |
| S5-N6 | Parts that reached the Receive tab on approval can’t be undone. | Show as the tooltip on Undo Placement while a ticked part reached the Receive tab by approval alone. When several apply, show only the first: S5-N6, then S5-R19, then S5-N5. |
| S5-R6 | The job still needs these \[N\] | Tick box in the Cancel confirmation on a work-order or part-sale line, ticked by default. Ticked and locked on an invoiced, paid or closed job. |
| S6-R10 | Receipt saved | After a successful save from Tasks, show the message on the refreshed list. Include the vendor invoice link only for staff with access to the vendor invoice. |
| S6-E2 | This receipt no longer matches the vendor or location you started from. | Staff resolve it before saving; the parts are not reassigned silently. |
| S6-R25 | POs on invoice \[number\] have different invoice dates. Make them match. | Show on the bulk receive page when POs from one vendor with the same invoice number have different Invoice dates. Nothing saves for that invoice; other invoices still save. |
| S6-R11 | The receipt could not be saved. Your entries are kept. | A toast with a Try Again button. Preserve entered quantities, matches and invoice details. If availability changes, offer Refresh. Show the latest permitted details and keep what staff entered so they can review the changes before saving. Refresh does not save the receipt. |
| S6-R19 | Check this against the total on the vendor invoice. | Show in grey under Total on Receive Parts. It is a reminder only: nothing is held (S6-R19). |
| S6-R25 | Change vendor? What you entered for \[vendor\] will be cleared. | Confirm in Receive Parts on a PO with parts from more than one vendor (S6-R25), when staff choose another of its vendors after entering a quantity, cost, invoice number, tax, freight or total. Cancel keeps the vendor and the entries; Change Vendor clears them. |
| S10-R3 | The carrier invoice could not be saved. Your entries are kept. | Try Again button retries it. Keep the carrier entries, and the open parts receipt if there is one. No carrier payable is created. |
| S10-R3 | Vendor invoice \[number\] from \[carrier\] is already saved. Correct the number. | Show in the Record Carrier Invoice box when the S13-R4 duplicate check finds the number. Nothing saves. |
| S11-R20 | Freight not added to \[job\]: it’s invoiced. | Show after the receipt saves, once for each covered job that can’t be edited. The receipt and its freight split are saved. |
| S10-R1 | Enter the freight as a number. | Show on Receive Parts when the freight amount isn’t a number or is below $0.00. Nothing saves. |
| Q8 · Q16 | A discount can't take the vendor invoice below $0.00. Record the rest with Create Credit once the vendor invoice is saved. | Show under the discount when a vendor discount would take the vendor invoice below $0.00. Nothing saves. Exactly $0.00 saves. |
| S1-R15 · Q9 · Q15 | Approved work-order parts and authorized part-sale parts that haven't been ordered move to the Receive tab, keeping their quantities. Their Overdue clock starts today. | Confirmation when staff switch Require Ordering Parts off (`SettingChangeConfirmDialog.vue`). Switching it on keeps today's “Parts already on a work order keep the state they are in.” |
| S1-R15 · Q19 | [N] parts at this location are affected by this requirement today. | Count line when staff switch Require Ordering Parts off; [N] counts the approved work-order parts and authorized part-sale parts that will move. Switching on keeps today's “[N] parts at this location are affected by this requirement today. No record is changed by this switch.” |
| S11-R25 | Enter the freight as an amount greater than $0.00. To remove it, use Delete line. | Show in Edit Freight on the work order when the amount is blank, isn’t a number, or is $0.00 or less. Nothing saves. |
| S11-R25 | Freight changed to \[amount\]. | After Save in Edit Freight changes the amount. |
| S11-R25 | Freight is now taxable. · Freight is now not taxable. | After Save in Edit Freight changes only Taxable. |
| S11-R25 | Freight line removed. | After Delete line removes the Freight line. |
| S11-R22 | Map a Freight or Fee item in QuickBooks settings to charge freight to customers. | Tooltip on the disabled Charge freight to customers, for a QuickBooks client with neither a Freight item nor a Fee Item mapped. |
| S13-R10 | “Add to vendor invoice \[number\]?” · “Vendor invoice \[number\] from \[vendor\] already exists. These parts will be added to it.” | Confirmation when a receipt matches a saved vendor invoice under S13-R4, with Cancel and Add to Vendor Invoice. |
| S13-R10 | “Vendor invoice already exists” · “Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number.” | Show directly under Vendor Invoice # when S13-R72 blocks the save. Include the Open existing invoice link only for staff who can open that vendor invoice. From the saved invoice’s page, the breadcrumbs lead back to Receive Parts, with the unsaved receipt restored for correction (S15-R27). |
| S13-R10 | Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number. | Tooltip on the disabled Receive Parts button while an S13-R72 block stands. |
| S13-R10 | Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number. | Show on the bulk receive page when S13-R72 blocks a vendor invoice number. Nothing saves. |
| S13-R11 | This invoice changed. Refresh to see the latest details. Your entries will be kept. | Yellow alert, full width under the page title, with Refresh. Preserve unsaved entries, identify the changed record and prevent a duplicate or stale save. |
| S13-R19 | This vendor invoice number is already used at another location. | Save the receipt and stock, and hold the vendor invoice under S13-R23 until an authorized staff member confirms a separate supplier document or this location’s share (S13-R41, S13-R42), staff with the S13-R41 permissions correct a mistyped number, or the duplicate vendor invoice is deleted (S13-R57). Not A Separate Vendor Invoice cancels the held vendor invoice (S13-R44). Keep restricted vendor invoice details hidden. |
| S13-R19 | Invoice number \[number\] is already recorded for \[vendor\]. Enter a different number. | Show when Save Number in Correct Number gets a number that vendor already has. Nothing saves. |
| S13-R41 | Confirmed separate documents for invoice \[number\]. The hold from the other location is cleared. | After Confirm Separate Documents. |
| S13-R63 | Confirm Separate Documents · Correct Number | Next-step buttons on a vendor invoice held for a duplicate number at another location, for staff with the S13-R41 permissions (S13-R19). |
| S13-N4 | Some parts on this receipt are invoiced or used. Correct the invoice number, or delete the duplicate vendor invoice. | Show in place of Not A Separate Vendor Invoice when S13-N4 blocks it. A corrected number (S13-R19) clears the hold; Delete Vendor Invoice (S13-R57) removes the vendor invoice. |
| S13-R39 | $\[recorded\] of $\[printed total\] already recorded, for example “$340 of $500 already recorded” | Show on a location-share vendor invoice held because the shares exceed the printed total. Vendor invoices already recorded keep their status. |
| S13-R53 | Over the printed total | Hold reason while location shares exceed the printed total (S13-R39). |
| S13-R53 | Duplicate invoice number waiting for confirmation | Hold reason while a duplicate at another location awaits confirmation (S13-R19). |
| S13-R53 | Line cost missing | Hold reason while a line cost is missing (S13-R28). |
| S13-R70 | Cost missing | Amber hint under a blank cost box on Receive, the bulk receive page and Edit Vendor Invoice. It doesn’t block saving. |
| S13-R53 | Freight account needed | Hold reason while an Accounting Hub client has no Freight account set (S18-R5). |
| S18-R15 | Vendor Charges Account Needed | QB Unexported reason for a QuickBooks client with no Other Vendor Charges account mapped; Retry once it is mapped. |
| S13-R53 | Vendor charges account needed | Hold reason while an Accounting Hub client has a vendor charge with no Other Vendor Charges account set (S18-R14); next step Choose Vendor Charges Account (S13-R63). |
| S9-R1 | Updating the cost also updates the sell price to keep the margin. | Today’s notice after a cost edit on a work-order or part-sale line in Receive Parts and on the bulk receive page, unchanged until Tiered Pricing is released. |
| S9-R2 | Updating the cost also updates the sell price. | Replaces the notice above from Tiered Pricing’s release (Tiered Pricing TP-S11-R15). |
| S9-R32 | Updating the cost updates the part’s Avg Cost and its sell price from the pricing matrix. | Notice after a cost edit on an inventory line in Receive Parts and on the bulk receive page. |
| S9-R32 | Updating the cost updates the part’s Avg Cost. | The same notice on an inventory line whose part has a Fixed Sell Price. |
| S9-R30 | The cost of part \[part number\] can't be changed because its work order is invoiced or paid. Reload the page and try again. | Today’s message, unchanged. Shown when a receipt would change a filled cost on an invoiced or paid service work order, for example after the work order is invoiced while Receive is open. Nothing in the receipt saves. |
| S13-R32 | This can't be saved because \[month year\] is closed in Accounting. Choose a date in an open period, or ask your accounting administrator to reopen \[month year\]. | Nothing saves. Keep the entries on screen. |
| S13-R3 | Vendor invoice number can be at most 100 characters. | Keep the entries and let staff correct the number. |
| S13-R67 | Saving sends the updated vendor invoice to QuickBooks. | Blue alert in Edit Vendor Invoice when the save edits the vendor invoice in place (S13-R61), or changes only its number, date or descriptions. An Accounting Hub shop sees “to Accounting Hub”. |
| S13-R67 | Saving creates vendor credit \[number\] and sends it to QuickBooks. | Blue alert in Edit Vendor Invoice when the change lowers the total of a paid or closed-period vendor invoice (S13-R16), for example 88150-C1. An Accounting Hub shop sees “to Accounting Hub”. |
| S13-R67 | Saving creates additional vendor invoice \[number\] and sends it to QuickBooks. | Blue alert in Edit Vendor Invoice when the change raises the total of a paid or closed-period vendor invoice (S13-R16), for example 88150-A1. An Accounting Hub shop sees “to Accounting Hub”. |
| S14-R1 | The part number can’t be edited once any of it is received. | Tooltip on the read-only part number once any of the line is received, on the Tasks Receive tab, in Receive Parts and on PO detail. |
| S14-R1 | The part number can’t be edited on a cancelled line. | Tooltip on a cancelled line’s read-only part number on PO detail (a cancelled line isn’t listed on the Tasks Receive tab or in Receive Parts). |
| S14-R1 | Change an inventory line’s part on PO detail. | Tooltip on an inventory line’s filled, read-only part number on the Tasks Receive tab and in Receive Parts. |
| S14-R1 | The part number can’t be edited once the work order is invoiced or paid. | Tooltip on a filled, read-only part number while its work order or part sale is invoiced or paid, on the Tasks Requested, Auth To Order and Receive tabs, in Receive Parts and on PO detail. On a part sale it says “part sale”. |
| S14-R1 | The part number can’t be edited once the work order is closed. | Tooltip on a read-only part number, filled or empty, while its Internal or No Charge work order is closed, on the Tasks Requested, Auth To Order and Receive tabs, in Receive Parts and on PO detail. |
| S14-R1 | The description can’t be edited once the work order is invoiced or paid. | Tooltip on a read-only description while its work order or part sale is invoiced or paid, on Tasks and in Receive Parts. On a part sale it says “part sale”. On a closed Internal or No Charge work order it says “once the work order is closed”. |
| S14-R6 | Confirm that these numbers identify the same part before saving the reference. | Keep the original part and transaction intact while staff verify the identity; do not merge on a number suggestion alone. Show it every time staff save a new alternate part-number link, with Cancel and Save Link. |
| S14-R6 | \[number\] is already a number for this part. | Show when the alternate number is already on the part. Nothing saves. |
| S14-R6 | \[number\] saved as an alternate number. Both numbers find this part; quantities stay as they are. | After Save Link. |
| S14-R9 | This part number already exists. | Short text directly under the part number field, with no box. Its tooltip reads “Already used by: \[part\].”, naming the permitted conflicting part. Keep the proposed link unsaved until authorized verification/correction. Preserve receiving access and entered work under the existing matching/access rules; do not automatically merge, rename or reassign parts. |
| S15-R4 | History before release may be incomplete. | Show above the history of a PO created before release. Do not invent missing events. |
| S15-R9 | PO history could not be loaded. | Try Again button retries it. Keep the record visible and distinguish a load failure from an empty history. |
| S15-R26 | Nothing to receive on the ticked POs. | Tooltip on the disabled Receive Selected on the Purchase Orders list, when none of the ticked POs has parts to receive. |
| S16-R10 | You do not have permission to perform this action. | Keep permitted read-only context and show breadcrumbs back to the page staff came from (S15-R27); do not apply any part of the denied change. |
| S17-R7 | Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported. | Keep the receipt and unresolved export visible; show the actual actionable reason in QB Unexported. |
| S17-R4 | Vendor invoice \[number\] was sent to QuickBooks. | After a successful Retry. |
| S18-R7 | Receipt saved. Accounting completion still needs attention. | Keep the saved receipt and outstanding financial state visible; do not show the vendor invoice as successfully posted or require receiving the parts again. |
| S18-R12 | Freight Account Needed. Set the freight account in Administration › Integrations › QuickBooks, then Retry. | Show when Retry runs on a vendor invoice in QB Unexported with Freight Account Needed before the freight account is set. Nothing is sent. |
| S19-R7 | Vendor invoice information could not be loaded. | Try Again button retries it. Return the existing readable record where available without fabricating a source; detailed external error wording follows the existing API conventions. |

</details>

<a id="rollback"></a>

## 8. Rollback Plan

**Approved sequence (D7, Q10)** · Release A prepares compatibility. Release B activates the feature for all clients on the same day without a pilot or feature flag. A and B describe order. Release A changes nothing a client can see: the PRD launches the feature to every client on the same day with no feature flag, so P1's rights changes, which hide amounts, refuse edits and change delete rights and the Parts menu, ship in B. Confirm the actual release lines against the first 2027 release target and rehearse rollback before activation.

| Release | Work | Previous image guarantee to prove |
|---|---|---|
| A · compatibility | P1's compat group (legacy reads and fallbacks; not its rights group), additive storage from P2–P12, safe reads and legacy adapters from P3–P12, compatible Hub event consumers and accounting contracts from P10. No new customer writes. | The pre-A image can ignore additive tables, nullable metadata, wider columns and new indexes while A still writes its existing shapes. Do not expose unknown enum values, new queue schemas or PO-less invoices to that image. |
| B · activation | P1's rights group (effective permissions, hidden amounts, refused financial edits, delete rights, the Parts menu and PO line actions), P2–P9 feature writes, P10 producers, P11 sync and P12 launch cohort, public projection and UI. Final catch-up before accepting writes. | A must hydrate 100-character numbers, empty drafts, alternate references, mixed PO invoices, carrier-only rows, missing costs, split sources, deleted IDs, freight and holds. A must honor locks, allocation and hold semantics and preserve fields on legacy writes or refuse unsafe changes. Hub must keep accepting both schema generations. |

**Rehearsal.** Install A on a populated pre-A schema and exercise the old image, then install B and write each B shape. Redeploy A without changing the database. Open, search and export each document. Try payment, close, receipt continuation, correction and queued replay. Verify that neither stale legacy writes nor a duplicate dispatch can bypass a hold or erase B metadata. Reconcile counts and amounts. A header-only fallback cannot safely settle a mixed bill. If A cannot protect the new facts, revise A before enabling B writes.

**Incident response.** Pause the affected producer and consumers at a recorded checkpoint. Drain or quarantine in-flight revisions. Redeploy the previous compatible image with the expanded schema intact. Keep accounting consumers that understand already-enqueued messages. Resume by tenant and revision after comparing document IDs, stock, outstanding balances, hold ledger and remote acknowledgments. Use confirmed business reversals for economic effects already posted. A code rollback does not reverse a payment or journal. Never run a down migration to undo financial data.

**Invoice number length after a rollback (D17).** Release B accepts invoice numbers up to 100 characters. If B is rolled back to A, those invoices still open, list and export, because the column is already 255 characters, but A's 21-character validators refuse edits to them until B is redeployed. This is the “refuse unsafe changes” case above, not data loss.

No physical removal or rename is planned. Retiring the Accept Delivery UI leaves its compatible server adapter available to older callers. Keep legacy fields and event versions. Any eventual removal requires the repository's separate unmap and drop releases.

<a id="performance"></a>

## 9. Performance & Security Considerations

### Performance

D5 keeps current and command-coupled reads on the writer. D6 uses the reader for independent, lag-tolerant DBAL reads. Use `#[ReadReplica]` or a dedicated `app.report_reader.*` service only for the reader path. Keep one connection across a page and all related hydration. Never split a command and its result across databases. Use current list bounds where the public contract already defines them. The table gives query bounds. The Q12 results below are limited production samples.

| Phase · path | Shape, index and growth | Connection and refresh behavior |
|---|---|---|
| P1–3 · authorization, job, vendor, alias and number lookup | Resolve principal and grants once. Use scoped PKs, company alias key, location reference index and job ID plus created time. Typeahead uses 25-row cursor pages and batched destination validation. | Writer D5 for newly created vendors, aliases, current job status and collisions. Return saved IDs to the picker cache. |
| P3–5 · drafts, Tasks, inventory, group children, assignees, receive options | Select permitted group IDs before aggregates, use workplace/status and workplace/actor indexes and order-item links. Sum only open unit balances. 50 groups, chunk expanded matches by 100. Resolve sorted fields from the filtered set with a stable ID tie-break. Drafts page by 50 POs. | Writer D5. Reordering or receiving stale remaining quantities is consequential. Replace changed rows and invalidate affected tabs once after a multi-row action. |
| P3, P6, P12 · PO and invoice lists, invoice review filters | Filter by workplace, status and date, page IDs before joining vendor orders, holds and actors. Use workplace, updated time and ID or existing list sort index. Avoid line fan-out in counts. | Reader D6 for independent existing list queries. On save, use setQueryData for returned records and an authoritative writer refresh for changed membership. Do not let an older revision overwrite the cache. |
| P3–9 · details, previews, duplicate checks, share totals, PDF, vendor copy and receipt links | Scope to a document or locked group via §4 keys. Batch large ID sets, stream large documents, filter to a single vendor order for its copy. Compute totals under lock from current facts. | Writer D5 for immediate reads, first-party commands, issued copies and post-save reloadPreservingEdits. Current share amounts, period and settlement state decide eligibility. |
| P6–11 · balances, application eligibility, mapping status, unexported queue, Hub close and payment runs | Use original document, workspace and effective-date indexes. Bound queue and period scans by ID pages. Join active reasons and linked changes once per batch. | Writer D5 in each owning service. Recheck eligibility at execution, after a retry and before external dispatch. A list row cannot authorize payment. |
| P12 · history and search | Page 50 events by workplace, target, time and ID. Index one document per source ID with authorized references. Bound search with existing result pages and hydrate IDs in one batch. | Writer D5 for just-written activity, post-commit index hydration and final access checks. Search can lag. Use returned IDs for direct navigation. |
| P12 · public PO and vendor invoice feeds | Existing page bounds and (workplace_id, updated_at, id) cursor, batched PO/item/line allocations. No deletion events (Q20). Advance the cursor from returned rows. | Reader D6 for paged lists and updates as currently wired. Writer D5 for getById, create/receive responses and direct follow-up. No Vue refetch. |
| P7, P8, P12 · AP aging, unpaid, sales by customer or representative, velocity, margins | Preaggregate by invoice or sale before joining lines, filter organization and date or as-of scope, page or stream output. Index workplace, accounting date and source ID. Separate unpaid eligibility from historical reporting. | Reader D6 for existing independent report queries. Writer D5 for interactive unpaid settlement. No mutation-driven report refetch. Preserve the report reader wiring tests. |
| P8, P12 · bill, credit and customer exports, IBS and invoice output | Page source IDs in existing scoped date range. Include carrier headers with no item. Batch tax, charges and links per chunk. Use current location calendar rules. | Writer D5 for current customer documents, existing export handlers and their financial snapshots. VendorBillExportQueryHandler is explicitly writer-pinned by ReportFetchersReadReplicaTest. No replica migration outside this scope. |

**Growth and maintenance.** Measure candidate counts and EXPLAIN plans at small and large locations before accepting indexes. Keep a bounded number of queries per page or chunk. Match search against indexed scoped candidates without changing the required text semantics. Avoid requests per group, per keypress or per line. Verify the largest expanded group without dropping children or changing its page count. Preserve input on navigation errors. The existing short writer pin helps but cannot guarantee correctness after a delayed refetch.

Store only facts that cannot safely be reconstructed per read or are needed to find candidates. Update the comparison key on create and vendor/number edits, assignee on the actions in S1-R22, clock origin on the S1-R7 events, freight shares at the original save, holds on every cause or resolution, and public revision on every visible change. Use §4's tenant-scoped CLI for legacy seeding and catch-up. Compute current quantities, days overdue and filtered counts from these facts. Avoid a second independently maintained payable balance.

### Production evidence · Q12

Engineering supplied these aggregate production results on 2026-12-22. The exact queries follow. Each one limits its source to 10,000 recent rows before the final grouping or filtering. A group can cross a sample boundary. None of the observed maxima is an application limit.

| Sample | Result | Implication for implementation |
|---|---|---|
| Numbered deliveries over the last 90 days | 10,000 rows, one repeated workplace/vendor/normalized-number group of two, zero UUID-shaped PO numbers and zero missing order links | Preserve both IDs and test continuation on the most recent eligible match. Keep the fallback for unlinked historical records. No evidence warrants rewriting numbers or merging invoices. |
| Open jobs represented in recent PO rows over the last 90 days | 4 of 2,970 jobs had multiple POs (0.13%). The largest had 3. | Use the indexed newest-created lookup in S15-R22. Test three POs plus a larger group. Keep every historic PO accessible. |
| Ordered events | 318 of 318 had a direct partRequestId (`entity_event.user_id` is NOT NULL, so the actor half of the predicate always held) | Validate the direct key against the scoped request. |
| Quoted events | 90 of 90 had a direct partRequestId | Use the same direct lookup. |
| Received events | 16 of 282 (5.67%) had a direct partRequestId. The other 266 lack it; every event has an actor because `entity_event.user_id` is NOT NULL. | Check the second event shape under D11. The query did not count partId or test whether the ID resolves. |

**How to interpret history.** The third query filters event types after sampling up to 10,000 events from the last seven days. It measures field presence on events. It cannot estimate the fraction of open parts with an identifiable assignee. In `WorkOrderEventDispatcher.php`, `recordPartRequestStatusChanged` supplies the request, while `recordPartsReceived` supplies the received Part. The payload builder writes these IDs independently. `Part/PartRequestId.orm.xml` maps the latter part's nullable `work_order_part.part_request_id`. Count direct matches, verified part links, unresolved or conflicting links and missing actors separately when rehearsing the backfill. Report coverage per open request after deduplication. Measure actual execution time and lock impact in staging before choosing a production batch size.

```sql
SELECT COUNT(*) AS sampled_receipts,
       SUM(x.group_size > 1 AND x.seq = 1) AS repeated_groups,
       MAX(x.group_size) AS largest_group,
       SUM(x.uuid_like) AS id_shaped_po_numbers,
       SUM(x.link_ok = 0) AS missing_order_links
FROM (
  SELECT COUNT(*) OVER w AS group_size,
         ROW_NUMBER() OVER w AS seq,
         d.order_number REGEXP '^[0-9a-fA-F]{8}-[0-9a-fA-F-]{27}$' AS uuid_like,
         o.id IS NOT NULL AS link_ok
  FROM (
    SELECT id, workplace_id, vendor_id, invoice_number, order_id, order_number
    FROM inventory_delivery
    WHERE date_received >= UTC_DATE() - INTERVAL 90 DAY
      AND NULLIF(TRIM(invoice_number), '') IS NOT NULL
    ORDER BY date_received DESC, id DESC LIMIT 10000
  ) d
  LEFT JOIN inventory_order o ON o.id = d.order_id AND o.workplace_id = d.workplace_id
  WINDOW w AS (PARTITION BY d.workplace_id, d.vendor_id, LOWER(TRIM(d.invoice_number)))
) x;

SELECT COUNT(*) AS sampled_open_jobs, SUM(po_count > 1) AS multi_po_jobs,
       MAX(po_count) AS max_pos
FROM (
  SELECT r.workplace_id, r.work_order_id, COUNT(*) AS po_count
  FROM (
    SELECT workplace_id, work_order_id FROM inventory_order
    WHERE created_on >= UTC_DATE() - INTERVAL 90 DAY AND work_order_id IS NOT NULL
    ORDER BY created_on DESC, id DESC LIMIT 10000
  ) r
  JOIN work_order j ON j.id = r.work_order_id AND j.workplace_id = r.workplace_id
  WHERE j.status IN ('estimate','approved','in_progress','ready_for_review')
  GROUP BY r.workplace_id, r.work_order_id
) jobs;

SELECT e.event_type, COUNT(*) AS sampled_events,
       SUM(e.user_id IS NOT NULL AND
           NULLIF(JSON_UNQUOTE(JSON_EXTRACT(IF(JSON_VALID(e.payload),e.payload,'{}'),
             '$.partRequestId')), 'null') IS NOT NULL) AS with_actor_and_part_key
FROM (
  SELECT event_type, user_id, payload FROM entity_event
  WHERE occurred_at >= UTC_TIMESTAMP() - INTERVAL 7 DAY
  ORDER BY occurred_at DESC, id DESC LIMIT 10000
) e
WHERE e.event_type IN ('work_order.part.quoted','work_order.part.ordered','work_order.part.received')
GROUP BY e.event_type;
```

### Security

- **P1–P6, P12 · NFR-004, NFR-007, NFR-012, NFR-013, NFR-016.** Apply the authenticated organization, legal entity, active workplace, record permission, principal and destination to every query, join, count, continuation, direct link, PDF, lookup and mutation. Deny server-side attempts to override financial fields, substitute a source or bypass page-specific rights. Omit unauthorized search matches, totals, cost hints, error details and history values. Preserve only the stated vendor copy and cross-location summary exceptions.
- **P5–P11 · NFR-008, NFR-014, NFR-015.** Recheck under locks, including revoked roles and changed period or payment state. Bind replay records to tenant, actor and input, and reauthorize result reads. Keep after-commit events scoped by workspace and source. Protect retries, deletion, mapping updates, refunds, assignment and cancellation with their distinct grants. Use server-known IDs for remote calls.
- **P2–P12 · provenance.** Preserve reversible actions with actor and time and trace corrections to original lines. Redact sensitive payloads from diagnostics, scope histories after deletion, escape notes in UI and document rendering, and preserve existing export sanitization. Cache keys include scope and privilege-sensitive views. Clear cached values when switching location or role.


<a id="trace"></a>

## 10. Requirement Traceability

File links point to the named change groups in §6, where the tables give the exact files and actions. Planned means mapped and audited against page version 146 on 2026-12-23. Q references link to Product’s confirmed rules in §1. They qualify the original text on those rows. The design boards were verified on 2026-12-23 (B1 closed). D11 records the historical lookup supported by Q12. D7 governs release sequencing in §8 and D8 governs invoice ownership in §4.

| Requirement | Source | Phase | Layer | Files | Status |
|---|---|---|---|---|---|
| FR-001 | [S1-R1](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-002 | [S1-R45](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-003 | [S1-R46](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-004 | [S1-R47](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-005 | [S1-R41](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned · [Q7](#answer-Q7) |
| FR-006 | [S1-R42](#story-1) · SV-13715 | [P4](#phase-4), [P12](#phase-12) | api, app | [tasks](#files-tasks), [history](#files-history) | Planned |
| FR-007 | [S1-R2](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-008 | [S1-R29](#story-1) · SV-13715 | [P3](#phase-3), [P4](#phase-4), [P12](#phase-12) | api, app | [tasks](#files-tasks), [commitment](#files-commitment), [history](#files-history) | Planned · [Q9](#answer-Q9) |
| FR-009 | [S1-R3](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-010 | [S1-R4](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-011 | [S1-R5](#story-1) · SV-13715 | [P1](#phase-1), [P3](#phase-3), [P4](#phase-4) | api, app | [tasks](#files-tasks), [commitment](#files-commitment), [rights](#files-rights) | Planned |
| FR-012 | [S1-R6](#story-1) · SV-13715 | [P4](#phase-4), [P5](#phase-5) | api, app | [tasks](#files-tasks), [receive](#files-receive) | Planned |
| FR-013 | [S1-R49](#story-1) · SV-13715 | [P3](#phase-3), [P4](#phase-4) | api, app | [tasks](#files-tasks), [commitment](#files-commitment) | Planned |
| FR-014 | [S1-R7](#story-1) · SV-13715 | [P3](#phase-3), [P4](#phase-4), [P12](#phase-12) | api, app | [tasks](#files-tasks), [commitment](#files-commitment), [history](#files-history) | Planned · [Q9](#answer-Q9) |
| NFR-001 | [S1-R9](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned · [Q7](#answer-Q7) |
| FR-015 | [S1-R10](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-016 | [S1-R24](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-017 | [S1-R12](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-018 | [S1-R15](#story-1) · SV-13715 | [P1](#phase-1), [P3](#phase-3), [P4](#phase-4), [P12](#phase-12) | api, app | [tasks](#files-tasks), [commitment](#files-commitment), [history](#files-history), [reservation](#files-reservation), [compat](#files-compat) | Planned · [Q9](#answer-Q9), [Q15](#answer-Q15), [Q18](#answer-Q18), [Q19](#answer-Q19) |
| FR-019 | [S1-R50](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-020 | [S1-R16](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-021 | [S1-R17](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-022 | [S1-R18](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-023 | [S1-R40](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-024 | [S1-R19](#story-1) · SV-13715 | [P4](#phase-4), [P7](#phase-7) | api, app | [tasks](#files-tasks), [price](#files-price) | Planned |
| FR-025 | [S1-R20](#story-1) · SV-13715 | [P3](#phase-3), [P4](#phase-4) | api, app | [tasks](#files-tasks), [commitment](#files-commitment) | Planned |
| FR-026 | [S1-R21](#story-1) · SV-13715 | [P1](#phase-1), [P4](#phase-4) | api, app | [tasks](#files-tasks), [rights](#files-rights) | Planned |
| FR-027 | [S1-R51](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned · [Q7](#answer-Q7) |
| FR-028 | [S1-R52](#story-1) · SV-13715 | [P4](#phase-4), [P5](#phase-5) | api, app | [tasks](#files-tasks), [receive](#files-receive) | Planned · [Q7](#answer-Q7) |
| FR-029 | [S1-R53](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned · [Q7](#answer-Q7) |
| FR-030 | [S1-R30](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-031 | [S1-R31](#story-1) · SV-13715 | [P4](#phase-4), [P7](#phase-7) | api, app | [tasks](#files-tasks), [price](#files-price) | Planned |
| FR-032 | [S1-R35](#story-1) · SV-13715 | [P1](#phase-1), [P4](#phase-4), [P7](#phase-7) | api, app | [tasks](#files-tasks), [price](#files-price), [rights](#files-rights) | Planned |
| FR-033 | [S1-R25](#story-1) · SV-13715 | [P3](#phase-3), [P4](#phase-4) | api, app | [tasks](#files-tasks), [commitment](#files-commitment) | Planned |
| FR-034 | [S1-R43](#story-1) · SV-13715 | [P4](#phase-4), [P5](#phase-5) | api, app | [tasks](#files-tasks), [receive](#files-receive) | Planned |
| FR-035 | [S1-R54](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-036 | [S1-R55](#story-1) · SV-13715 | [P4](#phase-4), [P5](#phase-5) | api, app | [tasks](#files-tasks), [receive](#files-receive) | Planned |
| FR-037 | [S1-R44](#story-1) · SV-13715 | [P3](#phase-3), [P4](#phase-4) | api, app | [tasks](#files-tasks), [commitment](#files-commitment) | Planned |
| FR-038 | [S1-R48](#story-1) · SV-13715 | [P3](#phase-3), [P4](#phase-4) | api, app | [tasks](#files-tasks), [commitment](#files-commitment) | Planned |
| FR-039 | [S1-R32](#story-1) · SV-13715 | [P3](#phase-3), [P4](#phase-4) | api, app | [tasks](#files-tasks), [commitment](#files-commitment) | Planned |
| FR-040 | [S1-R28](#story-1) · SV-13715 | [P3](#phase-3), [P4](#phase-4), [P7](#phase-7) | api, app | [tasks](#files-tasks), [commitment](#files-commitment), [price](#files-price) | Planned |
| FR-041 | [S1-R22](#story-1) · SV-13715 | [P4](#phase-4), [P12](#phase-12) | api, app | [tasks](#files-tasks), [history](#files-history) | Planned |
| FR-042 | [S1-R33](#story-1) · SV-13715 | [P4](#phase-4), [P12](#phase-12) | api, app | [tasks](#files-tasks), [history](#files-history) | Planned |
| FR-043 | [S1-R57](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-044 | [S1-R36](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| NFR-002 | [S1-R37](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-045 | [S1-R56](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| NFR-003 | [S1-R38](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-046 | [S1-R39](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| NFR-004 | [S1-N1](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-047 | [S1-N2](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-048 | [S1-E1](#story-1) · SV-13715 | [P1](#phase-1), [P4](#phase-4) | api, app | [tasks](#files-tasks), [rights](#files-rights) | Planned |
| FR-049 | [S1-E2](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-050 | [S1-E3](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-051 | [S1-E4](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-052 | [S1-E5](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-053 | [S1-R8](#story-1) · SV-13715 | [P4](#phase-4) | api, app | [tasks](#files-tasks) | Planned |
| FR-054 | [S2-R1](#story-2) · SV-13716 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-055 | [S2-R2](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-056 | [S2-R3](#story-2) · SV-13716 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-057 | [S2-R4](#story-2) · SV-13716 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-058 | [S2-R29](#story-2) · SV-13716 | [P1](#phase-1), [P3](#phase-3) | api, app | [commitment](#files-commitment), [reservation](#files-reservation), [rights](#files-rights) | Planned · [Q3](#answer-Q3) |
| FR-059 | [S2-R9](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-060 | [S2-R11](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks), [reservation](#files-reservation) | Planned · [Q3](#answer-Q3) |
| FR-061 | [S2-R13](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned · [Q7](#answer-Q7) |
| FR-062 | [S2-R18](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-063 | [S2-R14](#story-2) · SV-13716 | [P1](#phase-1), [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks), [rights](#files-rights) | Planned |
| FR-064 | [S2-R23](#story-2) · SV-13716 | [P1](#phase-1), [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks), [reservation](#files-reservation), [rights](#files-rights) | Planned |
| NFR-005 | [S2-R15](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-065 | [S2-R16](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-066 | [S2-R30](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-067 | [S2-R31](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-068 | [S2-R32](#story-2) · SV-13716 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-069 | [S2-R19](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-070 | [S2-R25](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned · [Q7](#answer-Q7) |
| FR-071 | [S2-R20](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-072 | [S2-R27](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-073 | [S2-R21](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks), [reservation](#files-reservation) | Planned |
| FR-074 | [S2-R28](#story-2) · SV-13716 | [P1](#phase-1), [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks), [rights](#files-rights) | Planned |
| FR-075 | [S2-R22](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-076 | [S2-R24](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-077 | [S2-N1](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-078 | [S2-N2](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-079 | [S2-N3](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-080 | [S2-N4](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-081 | [S2-E1](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-082 | [S2-E3](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-083 | [S2-E4](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-084 | [S2-E5](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-085 | [S2-R10](#story-2) · SV-13716 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-086 | [S3-R1](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation) | Planned |
| FR-087 | [S3-R2](#story-3) · SV-6941 | [P3](#phase-3), [P5](#phase-5) | api, app | [reservation](#files-reservation), [commitment](#files-commitment), [receive](#files-receive) | Planned · [Q2](#answer-Q2) |
| FR-088 | [S3-R3](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation) | Planned |
| FR-089 | [S3-R4](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation) | Planned |
| FR-090 | [S3-R5](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation) | Planned |
| FR-091 | [S3-R6](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [copy](#files-copy), [commitment](#files-commitment) | Planned |
| FR-092 | [S3-R7](#story-3) · SV-6941 | [P1](#phase-1), [P3](#phase-3) | api, app | [reservation](#files-reservation), [copy](#files-copy), [commitment](#files-commitment), [rights](#files-rights) | Planned |
| FR-093 | [S3-R10](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [copy](#files-copy), [commitment](#files-commitment) | Planned |
| FR-094 | [S3-R11](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned |
| FR-095 | [S3-R12](#story-3) · SV-6941 | [P3](#phase-3), [P5](#phase-5) | api, app | [reservation](#files-reservation), [receive](#files-receive) | Planned · [Q2](#answer-Q2) |
| FR-096 | [S3-R13](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned |
| FR-097 | [S3-R14](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned · [Q3](#answer-Q3) |
| FR-098 | [S3-R15](#story-3) · SV-6941 | [P3](#phase-3), [P4](#phase-4) | api, app | [reservation](#files-reservation), [commitment](#files-commitment), [tasks](#files-tasks) | Planned · [Q7](#answer-Q7) |
| FR-099 | [S3-R20](#story-3) · SV-6941 | [P3](#phase-3), [P4](#phase-4) | api, app | [reservation](#files-reservation), [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-100 | [S3-R21](#story-3) · SV-6941 | [P3](#phase-3), [P4](#phase-4) | api, app | [reservation](#files-reservation), [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-101 | [S3-R22](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned |
| FR-102 | [S3-R23](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned · [Q3](#answer-Q3) |
| FR-103 | [S3-R24](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned |
| FR-104 | [S3-R25](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned |
| FR-105 | [S3-R26](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned · [Q3](#answer-Q3) |
| FR-106 | [S3-R27](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned |
| FR-107 | [S3-R16](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [copy](#files-copy), [commitment](#files-commitment) | Planned |
| FR-108 | [S3-R17](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned · [Q3](#answer-Q3) |
| FR-109 | [S3-R18](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned |
| FR-110 | [S3-R19](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation) | Planned |
| FR-111 | [S3-N1](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [copy](#files-copy), [commitment](#files-commitment) | Planned |
| NFR-006 | [S3-N2](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned |
| FR-112 | [S3-E1](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned |
| FR-113 | [S3-E2](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned |
| FR-114 | [S3-E3](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [copy](#files-copy), [commitment](#files-commitment) | Planned |
| FR-115 | [S3-E4](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [commitment](#files-commitment) | Planned |
| FR-116 | [S3-R8](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation) | Planned |
| FR-117 | [S3-R9](#story-3) · SV-6941 | [P3](#phase-3) | api, app | [reservation](#files-reservation), [copy](#files-copy), [commitment](#files-commitment) | Planned |
| FR-118 | [S4-R1](#story-4) · SV-13717 | [P1](#phase-1), [P3](#phase-3), [P4](#phase-4), [P12](#phase-12) | api, app | [commitment](#files-commitment), [tasks](#files-tasks), [history](#files-history), [reservation](#files-reservation), [compat](#files-compat) | Planned · [Q9](#answer-Q9) |
| FR-119 | [S4-R2](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-120 | [S4-R3](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-121 | [S4-R15](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-122 | [S4-R19](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-123 | [S4-R4](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-124 | [S4-R5](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-125 | [S4-R6](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-126 | [S4-R9](#story-4) · SV-13717 | [P1](#phase-1), [P3](#phase-3), [P5](#phase-5) | api, app | [commitment](#files-commitment), [receive](#files-receive), [rights](#files-rights) | Planned · [Q2](#answer-Q2) |
| FR-127 | [S4-R13](#story-4) · SV-13717 | [P1](#phase-1), [P3](#phase-3) | api, app | [commitment](#files-commitment), [rights](#files-rights), [reservation](#files-reservation) | Planned · [Q3](#answer-Q3) |
| FR-128 | [S4-R14](#story-4) · SV-13717 | [P1](#phase-1), [P3](#phase-3) | api, app | [commitment](#files-commitment), [rights](#files-rights) | Planned |
| FR-129 | [S4-R16](#story-4) · SV-13717 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-130 | [S4-R17](#story-4) · SV-13717 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-131 | [S4-R18](#story-4) · SV-13717 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-132 | [S4-N1](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-133 | [S4-N2](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-134 | [S4-N3](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-135 | [S4-N4](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-136 | [S4-E1](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-137 | [S4-E4](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-138 | [S4-R10](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-139 | [S4-R12](#story-4) · SV-13717 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-140 | [S5-R1](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-141 | [S5-R2](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-142 | [S5-R3](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-143 | [S5-R4](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-144 | [S5-R5](#story-5) · SV-13718 | [P3](#phase-3), [P5](#phase-5), [P12](#phase-12) | api, app | [commitment](#files-commitment), [history](#files-history), [receive](#files-receive) | Planned |
| FR-145 | [S5-R6](#story-5) · SV-13718 | [P3](#phase-3), [P5](#phase-5), [P12](#phase-12) | api, app | [commitment](#files-commitment), [history](#files-history), [receive](#files-receive) | Planned |
| FR-146 | [S5-R23](#story-5) · SV-13718 | [P3](#phase-3), [P5](#phase-5), [P12](#phase-12) | api, app | [commitment](#files-commitment), [history](#files-history), [receive](#files-receive) | Planned |
| FR-147 | [S5-R25](#story-5) · SV-13718 | [P3](#phase-3), [P12](#phase-12) | api, app | [commitment](#files-commitment), [history](#files-history) | Planned |
| FR-148 | [S5-R24](#story-5) · SV-13718 | [P3](#phase-3), [P5](#phase-5), [P12](#phase-12) | api, app | [commitment](#files-commitment), [history](#files-history), [receive](#files-receive) | Planned |
| FR-149 | [S5-R7](#story-5) · SV-13718 | [P3](#phase-3), [P12](#phase-12) | api, app | [commitment](#files-commitment), [history](#files-history) | Planned |
| FR-150 | [S5-R20](#story-5) · SV-13718 | [P3](#phase-3), [P12](#phase-12) | api, app | [commitment](#files-commitment), [history](#files-history) | Planned |
| FR-151 | [S5-R21](#story-5) · SV-13718 | [P3](#phase-3), [P12](#phase-12) | api, app | [commitment](#files-commitment), [history](#files-history) | Planned |
| FR-152 | [S5-R22](#story-5) · SV-13718 | [P3](#phase-3), [P12](#phase-12) | api, app | [commitment](#files-commitment), [history](#files-history) | Planned |
| FR-153 | [S5-R11](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-154 | [S5-R12](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-155 | [S5-R13](#story-5) · SV-13718 | [P3](#phase-3), [P12](#phase-12) | api, app | [commitment](#files-commitment), [history](#files-history) | Planned |
| FR-156 | [S5-R14](#story-5) · SV-13718 | [P3](#phase-3), [P12](#phase-12) | api, app | [commitment](#files-commitment), [history](#files-history) | Planned |
| FR-157 | [S5-R15](#story-5) · SV-13718 | [P3](#phase-3), [P12](#phase-12) | api, app | [commitment](#files-commitment), [history](#files-history) | Planned |
| FR-158 | [S5-R16](#story-5) · SV-13718 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-159 | [S5-R17](#story-5) · SV-13718 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-160 | [S5-R18](#story-5) · SV-13718 | [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks) | Planned |
| FR-161 | [S5-R19](#story-5) · SV-13718 | [P1](#phase-1), [P3](#phase-3), [P4](#phase-4) | api, app | [commitment](#files-commitment), [tasks](#files-tasks), [rights](#files-rights) | Planned |
| FR-162 | [S5-N1](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-163 | [S5-N2](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-164 | [S5-N3](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-165 | [S5-N4](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-166 | [S5-N5](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-167 | [S5-N6](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-168 | [S5-N7](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-169 | [S5-E1](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-170 | [S5-E2](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-171 | [S5-E3](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-172 | [S5-E4](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-173 | [S5-R10](#story-5) · SV-13718 | [P3](#phase-3) | api, app | [commitment](#files-commitment) | Planned |
| FR-174 | [S6-R1](#story-6) · SV-13719 | [P5](#phase-5) | api, app | [receive](#files-receive) | Planned |
| FR-175 | [S6-R25](#story-6) · SV-13719 | [P4](#phase-4), [P5](#phase-5) | api, app | [receive](#files-receive), [tasks](#files-tasks) | Planned |
| FR-176 | [S6-R26](#story-6) · SV-13719 | [P5](#phase-5) | api, app | [receive](#files-receive) | Planned |
| FR-177 | [S6-R37](#story-6) · SV-13719 | [P5](#phase-5), [P7](#phase-7) | api, app | [receive](#files-receive), [price](#files-price) | Planned |
| FR-178 | [S6-R38](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned · [Q4](#answer-Q4) |
| FR-179 | [S6-R39](#story-6) · SV-13719 | [P5](#phase-5), [P7](#phase-7) | api, app | [receive](#files-receive), [price](#files-price) | Planned |
| FR-180 | [S6-R40](#story-6) · SV-13719 | [P5](#phase-5) | api, app | [receive](#files-receive) | Planned |
| FR-181 | [S6-R42](#story-6) · SV-13719 | [P1](#phase-1), [P3](#phase-3), [P4](#phase-4), [P5](#phase-5) | api, app | [receive](#files-receive), [commitment](#files-commitment), [tasks](#files-tasks), [rights](#files-rights) | Planned · [Q2](#answer-Q2) |
| FR-182 | [S6-R50](#story-6) · SV-13719 | [P1](#phase-1), [P3](#phase-3), [P5](#phase-5), [P6](#phase-6), [P7](#phase-7) | api, app | [receive](#files-receive), [commitment](#files-commitment), [price](#files-price), [invoice](#files-invoice), [hold](#files-hold), [rights](#files-rights) | Planned · [Q2](#answer-Q2), [Q8](#answer-Q8) |
| FR-183 | [S6-R43](#story-6) · SV-13719 | [P3](#phase-3), [P5](#phase-5) | api, app | [receive](#files-receive), [commitment](#files-commitment) | Planned |
| FR-184 | [S6-R44](#story-6) · SV-13719 | [P3](#phase-3), [P5](#phase-5) | api, app | [receive](#files-receive), [commitment](#files-commitment) | Planned |
| FR-185 | [S6-R45](#story-6) · SV-13719 | [P1](#phase-1), [P3](#phase-3), [P5](#phase-5) | api, app | [receive](#files-receive), [commitment](#files-commitment), [rights](#files-rights) | Planned · [Q2](#answer-Q2) |
| FR-186 | [S6-R46](#story-6) · SV-13719 | [P1](#phase-1), [P3](#phase-3), [P5](#phase-5) | api, app | [receive](#files-receive), [commitment](#files-commitment), [rights](#files-rights) | Planned · [Q2](#answer-Q2) |
| FR-187 | [S6-R47](#story-6) · SV-13719 | [P1](#phase-1), [P3](#phase-3), [P5](#phase-5) | api, app | [receive](#files-receive), [commitment](#files-commitment), [rights](#files-rights), [reservation](#files-reservation) | Planned · [Q2](#answer-Q2), [Q3](#answer-Q3) |
| FR-188 | [S6-R48](#story-6) · SV-13719 | [P3](#phase-3), [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [commitment](#files-commitment), [invoice](#files-invoice) | Planned |
| FR-189 | [S6-R41](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned |
| FR-190 | [S6-R27](#story-6) · SV-13719 | [P5](#phase-5) | api, app | [receive](#files-receive) | Planned |
| FR-191 | [S6-R28](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned |
| FR-192 | [S6-R29](#story-6) · SV-13719 | [P1](#phase-1), [P5](#phase-5), [P7](#phase-7) | api, app | [receive](#files-receive), [price](#files-price), [rights](#files-rights) | Planned |
| FR-193 | [S6-R32](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned |
| FR-194 | [S6-R33](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned |
| FR-195 | [S6-R2](#story-6) · SV-13719 | [P1](#phase-1), [P4](#phase-4), [P5](#phase-5) | api, app | [receive](#files-receive), [tasks](#files-tasks), [rights](#files-rights) | Planned |
| FR-196 | [S6-R3](#story-6) · SV-13719 | [P4](#phase-4), [P5](#phase-5) | api, app | [receive](#files-receive), [tasks](#files-tasks) | Planned |
| FR-197 | [S6-R4](#story-6) · SV-13719 | [P5](#phase-5) | api, app | [receive](#files-receive) | Planned |
| FR-198 | [S6-R5](#story-6) · SV-13719 | [P5](#phase-5) | api, app | [receive](#files-receive) | Planned |
| FR-199 | [S6-R6](#story-6) · SV-13719 | [P5](#phase-5) | api, app | [receive](#files-receive) | Planned |
| FR-200 | [S6-R7](#story-6) · SV-13719 | [P5](#phase-5), [P8](#phase-8) | api, app | [receive](#files-receive), [extras](#files-extras) | Planned |
| FR-201 | [S6-R9](#story-6) · SV-13719 | [P5](#phase-5) | api, app | [receive](#files-receive) | Planned · [Q17](#answer-Q17) |
| FR-202 | [S6-R10](#story-6) · SV-13719 | [P4](#phase-4), [P5](#phase-5) | api, app | [receive](#files-receive), [tasks](#files-tasks) | Planned |
| FR-203 | [S6-R12](#story-6) · SV-13719 | [P3](#phase-3), [P5](#phase-5) | api, app | [receive](#files-receive), [commitment](#files-commitment) | Planned |
| FR-204 | [S6-R13](#story-6) · SV-13719 | [P1](#phase-1), [P5](#phase-5), [P7](#phase-7) | api, app | [receive](#files-receive), [price](#files-price), [rights](#files-rights) | Planned |
| FR-205 | [S6-R15](#story-6) · SV-13719 | [P3](#phase-3), [P5](#phase-5) | api, app | [receive](#files-receive), [commitment](#files-commitment) | Planned |
| FR-206 | [S6-R19](#story-6) · SV-13719 | [P1](#phase-1), [P5](#phase-5), [P6](#phase-6), [P7](#phase-7), [P8](#phase-8) | api, app | [receive](#files-receive), [extras](#files-extras), [invoice](#files-invoice), [rights](#files-rights), [price](#files-price) | Planned · [Q8](#answer-Q8), [Q16](#answer-Q16) |
| FR-207 | [S6-R49](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6), [P8](#phase-8) | api, app | [receive](#files-receive), [extras](#files-extras), [invoice](#files-invoice) | Planned |
| FR-208 | [S6-R20](#story-6) · SV-13719 | [P1](#phase-1), [P5](#phase-5), [P6](#phase-6), [P7](#phase-7) | api, app | [receive](#files-receive), [invoice](#files-invoice), [rights](#files-rights), [price](#files-price) | Planned · [Q8](#answer-Q8) |
| FR-209 | [S6-R21](#story-6) · SV-13719 | [P5](#phase-5), [P7](#phase-7) | api, app | [receive](#files-receive), [price](#files-price) | Planned |
| FR-210 | [S6-R22](#story-6) · SV-13719 | [P5](#phase-5), [P7](#phase-7) | api, app | [receive](#files-receive), [price](#files-price) | Planned |
| FR-211 | [S6-R36](#story-6) · SV-13719 | [P5](#phase-5), [P7](#phase-7) | api, app | [receive](#files-receive), [price](#files-price) | Planned |
| FR-212 | [S6-N1](#story-6) · SV-13719 | [P5](#phase-5) | api, app | [receive](#files-receive) | Planned |
| NFR-007 | [S6-N2](#story-6) · SV-13719 | [P5](#phase-5) | api, app | [receive](#files-receive) | Planned |
| FR-213 | [S6-E1](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned |
| FR-214 | [S6-E2](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned |
| FR-215 | [S6-E3](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned |
| FR-216 | [S6-E4](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned |
| FR-217 | [S6-E5](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned |
| FR-218 | [S6-E6](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned |
| FR-219 | [S6-E7](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned |
| FR-220 | [S6-E8](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned · [Q4](#answer-Q4) |
| FR-221 | [S6-E11](#story-6) · SV-13719 | [P5](#phase-5), [P6](#phase-6) | api, app | [receive](#files-receive), [invoice](#files-invoice) | Planned |
| FR-222 | [S6-R11](#story-6) · SV-13719 | [P5](#phase-5) | api, app | [receive](#files-receive) | Planned |
| FR-223 | [S7-R4](#story-7) · SV-13720 | [P5](#phase-5), [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice), [receive](#files-receive) | Planned |
| FR-224 | [S7-R5](#story-7) · SV-13720 | [P5](#phase-5), [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice), [receive](#files-receive) | Planned |
| FR-225 | [S7-R8](#story-7) · SV-13720 | [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice) | Planned |
| FR-226 | [S7-R19](#story-7) · SV-13720 | [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice) | Planned |
| FR-227 | [S7-R9](#story-7) · SV-13720 | [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice) | Planned |
| FR-228 | [S7-R17](#story-7) · SV-13720 | [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice) | Planned |
| FR-229 | [S7-R10](#story-7) · SV-13720 | [P1](#phase-1), [P5](#phase-5), [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [receive](#files-receive), [invoice](#files-invoice), [rights](#files-rights) | Planned |
| FR-230 | [S7-R18](#story-7) · SV-13720 | [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice) | Planned |
| FR-231 | [S7-R12](#story-7) · SV-13720 | [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice) | Planned |
| FR-232 | [S7-R13](#story-7) · SV-13720 | [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice) | Planned |
| FR-233 | [S7-R14](#story-7) · SV-13720 | [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice) | Planned |
| FR-234 | [S7-R16](#story-7) · SV-13720 | [P5](#phase-5), [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice), [receive](#files-receive) | Planned |
| FR-235 | [S7-N4](#story-7) · SV-13720 | [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice) | Planned |
| FR-236 | [S7-N5](#story-7) · SV-13720 | [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice) | Planned |
| FR-237 | [S7-E1](#story-7) · SV-13720 | [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice) | Planned |
| FR-238 | [S7-E3](#story-7) · SV-13720 | [P6](#phase-6), [P9](#phase-9) | api, app | [correction](#files-correction), [invoice](#files-invoice) | Planned |
| FR-239 | [S8-R1](#story-8) · SV-13721 | [P5](#phase-5) | api, app | [completion](#files-completion), [receive](#files-receive) | Planned |
| FR-240 | [S8-R2](#story-8) · SV-13721 | [P5](#phase-5) | api, app | [completion](#files-completion), [receive](#files-receive) | Planned |
| FR-241 | [S8-R3](#story-8) · SV-13721 | [P5](#phase-5) | api, app | [completion](#files-completion), [receive](#files-receive) | Planned |
| FR-242 | [S8-R4](#story-8) · SV-13721 | [P5](#phase-5) | api, app | [completion](#files-completion), [receive](#files-receive) | Planned |
| FR-243 | [S8-R6](#story-8) · SV-13721 | [P5](#phase-5), [P7](#phase-7) | api, app | [completion](#files-completion), [receive](#files-receive), [price](#files-price) | Planned |
| FR-244 | [S8-R7](#story-8) · SV-13721 | [P1](#phase-1), [P5](#phase-5), [P7](#phase-7) | api, app | [completion](#files-completion), [receive](#files-receive), [price](#files-price), [rights](#files-rights) | Planned |
| FR-245 | [S8-R16](#story-8) · SV-13721 | [P5](#phase-5) | api, app | [completion](#files-completion), [receive](#files-receive) | Planned |
| FR-246 | [S8-R17](#story-8) · SV-13721 | [P3](#phase-3), [P4](#phase-4), [P5](#phase-5), [P12](#phase-12) | api, app | [completion](#files-completion), [receive](#files-receive), [commitment](#files-commitment), [tasks](#files-tasks), [history](#files-history) | Planned · [Q9](#answer-Q9) |
| FR-247 | [S8-N1](#story-8) · SV-13721 | [P5](#phase-5) | api, app | [completion](#files-completion), [receive](#files-receive) | Planned |
| FR-248 | [S8-N2](#story-8) · SV-13721 | [P1](#phase-1), [P5](#phase-5) | api, app | [completion](#files-completion), [receive](#files-receive), [rights](#files-rights) | Planned |
| FR-249 | [S8-N3](#story-8) · SV-13721 | [P5](#phase-5), [P7](#phase-7) | api, app | [completion](#files-completion), [receive](#files-receive), [price](#files-price) | Planned |
| FR-250 | [S8-N4](#story-8) · SV-13721 | [P5](#phase-5) | api, app | [completion](#files-completion), [receive](#files-receive) | Planned |
| FR-251 | [S8-E1](#story-8) · SV-13721 | [P1](#phase-1), [P5](#phase-5) | api, app | [completion](#files-completion), [receive](#files-receive), [rights](#files-rights) | Planned |
| FR-252 | [S8-E2](#story-8) · SV-13721 | [P5](#phase-5), [P7](#phase-7) | api, app | [completion](#files-completion), [receive](#files-receive), [price](#files-price) | Planned |
| FR-253 | [S8-E4](#story-8) · SV-13721 | [P5](#phase-5) | api, app | [completion](#files-completion), [receive](#files-receive) | Planned |
| FR-254 | [S9-R1](#story-9) · SV-13722 | [P1](#phase-1), [P5](#phase-5), [P7](#phase-7) | api, app | [price](#files-price), [rights](#files-rights), [receive](#files-receive) | Planned · [Q8](#answer-Q8) |
| FR-255 | [S9-R29](#story-9) · SV-13722 | [P7](#phase-7) | api, app | [price](#files-price) | Planned |
| FR-256 | [S9-R20](#story-9) · SV-13722 | [P7](#phase-7) | api, app | [price](#files-price) | Planned · [Q8](#answer-Q8), [Q13](#answer-Q13) |
| FR-257 | [S9-R30](#story-9) · SV-13722 | [P7](#phase-7) | api, app | [price](#files-price) | Planned |
| FR-258 | [S9-R36](#story-9) · SV-13722 | [P7](#phase-7) | api, app | [price](#files-price) | Planned |
| FR-259 | [S9-R21](#story-9) · SV-13722 | [P7](#phase-7), [P8](#phase-8) | api, app | [price](#files-price), [extras](#files-extras) | Planned |
| FR-260 | [S9-R32](#story-9) · SV-13722 | [P1](#phase-1), [P7](#phase-7) | api, app | [price](#files-price), [rights](#files-rights) | Planned |
| FR-261 | [S9-R33](#story-9) · SV-13722 | [P1](#phase-1), [P7](#phase-7) | api, app | [price](#files-price), [rights](#files-rights) | Planned |
| FR-262 | [S9-R34](#story-9) · SV-13722 | [P7](#phase-7) | api, app | [price](#files-price) | Planned |
| FR-263 | [S9-R2](#story-9) · SV-13722 | [P1](#phase-1), [P7](#phase-7) | api, app | [price](#files-price), [rights](#files-rights) | Planned · [Q8](#answer-Q8) |
| FR-264 | [S9-R3](#story-9) · SV-13722 | [P7](#phase-7), [P12](#phase-12) | api, app | [price](#files-price), [reports](#files-reports) | Planned |
| FR-265 | [S9-R4](#story-9) · SV-13722 | [P7](#phase-7), [P12](#phase-12) | api, app | [price](#files-price), [reports](#files-reports) | Planned |
| FR-266 | [S9-R8](#story-9) · SV-13722 | [P6](#phase-6), [P7](#phase-7), [P12](#phase-12) | api, app | [price](#files-price), [hold](#files-hold), [reports](#files-reports) | Planned |
| FR-267 | [S9-R9](#story-9) · SV-13722 | [P7](#phase-7), [P12](#phase-12) | api, app | [price](#files-price), [reports](#files-reports) | Planned |
| FR-268 | [S9-R12](#story-9) · SV-13722 | [P1](#phase-1), [P7](#phase-7), [P9](#phase-9), [P12](#phase-12) | api, app | [price](#files-price), [correction](#files-correction), [reports](#files-reports), [rights](#files-rights) | Planned |
| FR-269 | [S9-R18](#story-9) · SV-13722 | [P1](#phase-1), [P3](#phase-3), [P6](#phase-6), [P7](#phase-7), [P9](#phase-9) | api, app | [price](#files-price), [hold](#files-hold), [correction](#files-correction), [rights](#files-rights), [commitment](#files-commitment), [invoice](#files-invoice) | Planned · [Q4](#answer-Q4) |
| FR-270 | [S9-R25](#story-9) · SV-13722 | [P6](#phase-6), [P7](#phase-7) | api, app | [price](#files-price), [hold](#files-hold) | Planned |
| FR-271 | [S9-R24](#story-9) · SV-13722 | [P5](#phase-5), [P6](#phase-6), [P7](#phase-7), [P9](#phase-9) | api, app | [price](#files-price), [hold](#files-hold), [correction](#files-correction), [receive](#files-receive) | Planned · [Q8](#answer-Q8) |
| FR-272 | [S9-R13](#story-9) · SV-13722 | [P1](#phase-1), [P3](#phase-3), [P6](#phase-6), [P7](#phase-7), [P9](#phase-9), [P12](#phase-12) | api, app | [price](#files-price), [correction](#files-correction), [reports](#files-reports), [rights](#files-rights), [commitment](#files-commitment), [invoice](#files-invoice) | Planned · [Q4](#answer-Q4) |
| FR-273 | [S9-R14](#story-9) · SV-13722 | [P7](#phase-7), [P12](#phase-12) | api, app | [price](#files-price), [reports](#files-reports) | Planned |
| FR-274 | [S9-R15](#story-9) · SV-13722 | [P7](#phase-7), [P12](#phase-12) | api, app | [price](#files-price), [history](#files-history) | Planned |
| FR-275 | [S9-N1](#story-9) · SV-13722 | [P7](#phase-7) | api, app | [price](#files-price) | Planned |
| FR-276 | [S9-N2](#story-9) · SV-13722 | [P1](#phase-1), [P7](#phase-7) | api, app | [price](#files-price), [rights](#files-rights) | Planned |
| FR-277 | [S9-N3](#story-9) · SV-13722 | [P1](#phase-1), [P6](#phase-6), [P7](#phase-7), [P12](#phase-12) | api, app | [price](#files-price), [hold](#files-hold), [reports](#files-reports), [rights](#files-rights) | Planned |
| FR-278 | [S9-E1](#story-9) · SV-13722 | [P7](#phase-7) | api, app | [price](#files-price) | Planned |
| FR-279 | [S9-E2](#story-9) · SV-13722 | [P7](#phase-7) | api, app | [price](#files-price) | Planned · [Q13](#answer-Q13) |
| FR-280 | [S9-E3](#story-9) · SV-13722 | [P7](#phase-7), [P9](#phase-9) | api, app | [price](#files-price), [correction](#files-correction) | Planned |
| FR-281 | [S9-E4](#story-9) · SV-13722 | [P6](#phase-6), [P7](#phase-7), [P12](#phase-12) | api, app | [price](#files-price), [hold](#files-hold), [reports](#files-reports) | Planned |
| FR-282 | [S10-R1](#story-10) · SV-13723 | [P5](#phase-5), [P8](#phase-8) | api, app | [extras](#files-extras), [receive](#files-receive) | Planned |
| FR-283 | [S10-R17](#story-10) · SV-13723 | [P1](#phase-1), [P5](#phase-5), [P8](#phase-8) | api, app | [extras](#files-extras), [receive](#files-receive), [rights](#files-rights) | Planned |
| FR-284 | [S10-R2](#story-10) · SV-13723 | [P5](#phase-5), [P6](#phase-6), [P8](#phase-8), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [extras](#files-extras), [receive](#files-receive), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub), [invoice](#files-invoice) | Planned · [Q1](#answer-Q1) |
| FR-285 | [S10-R3](#story-10) · SV-13723 | [P1](#phase-1), [P5](#phase-5), [P8](#phase-8), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [extras](#files-extras), [receive](#files-receive), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub), [rights](#files-rights) | Planned |
| FR-286 | [S10-R25](#story-10) · SV-13723 | [P5](#phase-5), [P8](#phase-8) | api, app | [extras](#files-extras), [receive](#files-receive) | Planned |
| FR-287 | [S10-R26](#story-10) · SV-13723 | [P5](#phase-5), [P8](#phase-8) | api, app | [extras](#files-extras), [receive](#files-receive) | Planned |
| FR-288 | [S10-R18](#story-10) · SV-13723 | [P1](#phase-1), [P5](#phase-5), [P8](#phase-8) | api, app | [extras](#files-extras), [receive](#files-receive), [rights](#files-rights) | Planned |
| FR-289 | [S10-R4](#story-10) · SV-13723 | [P5](#phase-5), [P8](#phase-8), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [extras](#files-extras), [receive](#files-receive), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-290 | [S10-R6](#story-10) · SV-13723 | [P5](#phase-5), [P6](#phase-6), [P8](#phase-8), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [extras](#files-extras), [receive](#files-receive), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub), [invoice](#files-invoice) | Planned · [Q1](#answer-Q1) |
| FR-291 | [S10-R19](#story-10) · SV-13723 | [P5](#phase-5), [P8](#phase-8) | api, app | [extras](#files-extras), [receive](#files-receive) | Planned |
| FR-292 | [S10-R7](#story-10) · SV-13723 | [P5](#phase-5), [P6](#phase-6), [P8](#phase-8), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [extras](#files-extras), [receive](#files-receive), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub), [invoice](#files-invoice) | Planned · [Q1](#answer-Q1) |
| FR-293 | [S10-R10](#story-10) · SV-13723 | [P5](#phase-5), [P8](#phase-8) | api, app | [extras](#files-extras), [receive](#files-receive) | Planned |
| FR-294 | [S10-R16](#story-10) · SV-13723 | [P5](#phase-5), [P8](#phase-8), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [extras](#files-extras), [receive](#files-receive), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-295 | [S10-N1](#story-10) · SV-13723 | [P5](#phase-5), [P8](#phase-8) | api, app | [extras](#files-extras), [receive](#files-receive) | Planned |
| FR-296 | [S10-N2](#story-10) · SV-13723 | [P5](#phase-5), [P8](#phase-8) | api, app | [extras](#files-extras), [receive](#files-receive) | Planned |
| FR-297 | [S10-N3](#story-10) · SV-13723 | [P5](#phase-5), [P8](#phase-8), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [extras](#files-extras), [receive](#files-receive), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-298 | [S10-E1](#story-10) · SV-13723 | [P5](#phase-5), [P8](#phase-8), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [extras](#files-extras), [receive](#files-receive), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-299 | [S10-E2](#story-10) · SV-13723 | [P5](#phase-5), [P8](#phase-8) | api, app | [extras](#files-extras), [receive](#files-receive) | Planned |
| FR-300 | [S11-R1](#story-11) · SV-13724 | [P1](#phase-1), [P6](#phase-6), [P8](#phase-8) | api, app | [extras](#files-extras), [rights](#files-rights), [invoice](#files-invoice) | Planned · [Q1](#answer-Q1) |
| FR-301 | [S11-R20](#story-11) · SV-13724 | [P6](#phase-6), [P8](#phase-8) | api, app | [extras](#files-extras), [invoice](#files-invoice) | Planned · [Q1](#answer-Q1) |
| FR-302 | [S11-R21](#story-11) · SV-13724 | [P8](#phase-8), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [extras](#files-extras), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-303 | [S11-R25](#story-11) · SV-13724 | [P8](#phase-8) | api, app | [extras](#files-extras) | Planned |
| FR-304 | [S11-R22](#story-11) · SV-13724 | [P8](#phase-8), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [extras](#files-extras), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-305 | [S11-R23](#story-11) · SV-13724 | [P8](#phase-8) | api, app | [extras](#files-extras) | Planned · [Q14](#answer-Q14) |
| FR-306 | [S11-R24](#story-11) · SV-13724 | [P8](#phase-8) | api, app | [extras](#files-extras) | Planned |
| FR-307 | [S11-R3](#story-11) · SV-13724 | [P8](#phase-8), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [extras](#files-extras), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-308 | [S11-R7](#story-11) · SV-13724 | [P8](#phase-8) | api, app | [extras](#files-extras) | Planned |
| FR-309 | [S11-R8](#story-11) · SV-13724 | [P8](#phase-8) | api, app | [extras](#files-extras) | Planned |
| FR-310 | [S11-R11](#story-11) · SV-13724 | [P8](#phase-8) | api, app | [extras](#files-extras) | Planned |
| FR-311 | [S11-R12](#story-11) · SV-13724 | [P8](#phase-8) | api, app | [extras](#files-extras) | Planned |
| FR-312 | [S11-R16](#story-11) · SV-13724 | [P8](#phase-8), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [extras](#files-extras), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-313 | [S11-R17](#story-11) · SV-13724 | [P1](#phase-1), [P8](#phase-8), [P9](#phase-9) | api, app | [extras](#files-extras), [correction](#files-correction), [rights](#files-rights) | Planned |
| FR-314 | [S11-N1](#story-11) · SV-13724 | [P8](#phase-8) | api, app | [extras](#files-extras) | Planned |
| FR-315 | [S11-N2](#story-11) · SV-13724 | [P8](#phase-8) | api, app | [extras](#files-extras) | Planned |
| FR-316 | [S11-E1](#story-11) · SV-13724 | [P8](#phase-8) | api, app | [extras](#files-extras) | Planned |
| FR-317 | [S11-E2](#story-11) · SV-13724 | [P8](#phase-8) | api, app | [extras](#files-extras) | Planned |
| FR-318 | [S11-E3](#story-11) · SV-13724 | [P8](#phase-8) | api, app | [extras](#files-extras) | Planned |
| FR-319 | [S11-E4](#story-11) · SV-13724 | [P8](#phase-8), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [extras](#files-extras), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-320 | [S12-R9](#story-12) · SV-13725 | [P5](#phase-5) | api, app | [receive](#files-receive) | Planned |
| FR-321 | [S12-R10](#story-12) · SV-13725 | [P5](#phase-5) | api, app | [receive](#files-receive) | Planned |
| FR-322 | [S13-R1](#story-13) · SV-13726 | [P6](#phase-6) | api, app | [invoice](#files-invoice) | Planned |
| FR-323 | [S13-R2](#story-13) · SV-13726 | [P6](#phase-6), [P12](#phase-12) | api, app | [invoice](#files-invoice), [history](#files-history) | Planned |
| FR-324 | [S13-R3](#story-13) · SV-13726 | [P5](#phase-5), [P6](#phase-6), [P12](#phase-12) | api, app | [invoice](#files-invoice), [receive](#files-receive), [public](#files-public) | Planned |
| FR-325 | [S13-R51](#story-13) · SV-13726 | [P5](#phase-5), [P6](#phase-6), [P12](#phase-12) | api, app | [invoice](#files-invoice), [receive](#files-receive), [public](#files-public) | Planned |
| FR-326 | [S13-R4](#story-13) · SV-13726 | [P1](#phase-1), [P5](#phase-5), [P6](#phase-6), [P8](#phase-8), [P11](#phase-11) | api, app | [invoice](#files-invoice), [receive](#files-receive), [rights](#files-rights), [extras](#files-extras), [qb](#files-qb) | Planned · [Q1](#answer-Q1), [Q4](#answer-Q4), [Q6](#answer-Q6) |
| FR-327 | [S13-R72](#story-13) · SV-13726 | [P3](#phase-3), [P5](#phase-5), [P6](#phase-6), [P9](#phase-9), [P11](#phase-11) | api, app | [invoice](#files-invoice), [receive](#files-receive), [correction](#files-correction), [commitment](#files-commitment), [qb](#files-qb) | Planned · [Q4](#answer-Q4), [Q6](#answer-Q6) |
| FR-328 | [S13-R5](#story-13) · SV-13726 | [P5](#phase-5), [P6](#phase-6), [P8](#phase-8) | api, app | [invoice](#files-invoice), [receive](#files-receive), [extras](#files-extras) | Planned · [Q1](#answer-Q1), [Q4](#answer-Q4) |
| FR-329 | [S13-R6](#story-13) · SV-13726 | [P1](#phase-1), [P5](#phase-5), [P6](#phase-6), [P7](#phase-7), [P8](#phase-8), [P9](#phase-9) | api, app | [invoice](#files-invoice), [rights](#files-rights), [price](#files-price), [receive](#files-receive), [extras](#files-extras), [correction](#files-correction) | Planned · [Q8](#answer-Q8) |
| FR-330 | [S13-R37](#story-13) · SV-13726 | [P1](#phase-1), [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold), [rights](#files-rights) | Planned · [Q5](#answer-Q5) |
| FR-331 | [S13-R39](#story-13) · SV-13726 | [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold) | Planned |
| FR-332 | [S13-R45](#story-13) · SV-13726 | [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold) | Planned |
| FR-333 | [S13-R40](#story-13) · SV-13726 | [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold) | Planned |
| FR-334 | [S13-R7](#story-13) · SV-13726 | [P6](#phase-6) | api, app | [invoice](#files-invoice) | Planned |
| FR-335 | [S13-R8](#story-13) · SV-13726 | [P6](#phase-6), [P12](#phase-12) | api, app | [invoice](#files-invoice), [history](#files-history) | Planned |
| FR-336 | [S13-R9](#story-13) · SV-13726 | [P5](#phase-5), [P6](#phase-6) | api, app | [invoice](#files-invoice), [receive](#files-receive) | Planned |
| FR-337 | [S13-R12](#story-13) · SV-13726 | [P5](#phase-5), [P6](#phase-6) | api, app | [invoice](#files-invoice), [receive](#files-receive) | Planned |
| FR-338 | [S13-R14](#story-13) · SV-13726 | [P5](#phase-5), [P6](#phase-6) | api, app | [invoice](#files-invoice), [receive](#files-receive) | Planned |
| FR-339 | [S13-R15](#story-13) · SV-13726 | [P6](#phase-6), [P12](#phase-12) | api, app | [invoice](#files-invoice), [history](#files-history) | Planned |
| FR-340 | [S13-R16](#story-13) · SV-13726 | [P1](#phase-1), [P3](#phase-3), [P6](#phase-6), [P9](#phase-9), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [invoice](#files-invoice), [correction](#files-correction), [rights](#files-rights), [commitment](#files-commitment), [outbox](#files-outbox), [hub](#files-hub), [qb](#files-qb) | Planned · [Q4](#answer-Q4) |
| FR-341 | [S13-R61](#story-13) · SV-13726 | [P3](#phase-3), [P6](#phase-6), [P9](#phase-9), [P11](#phase-11) | api, app | [invoice](#files-invoice), [correction](#files-correction), [commitment](#files-commitment), [qb](#files-qb) | Planned · [Q4](#answer-Q4), [Q6](#answer-Q6) |
| FR-342 | [S13-R64](#story-13) · SV-13726 | [P6](#phase-6), [P9](#phase-9), [P11](#phase-11) | api, app | [invoice](#files-invoice), [correction](#files-correction), [qb](#files-qb) | Planned · [Q6](#answer-Q6) |
| FR-343 | [S13-R60](#story-13) · SV-13726 | [P6](#phase-6), [P9](#phase-9) | api, app | [invoice](#files-invoice), [correction](#files-correction) | Planned |
| FR-344 | [S13-R17](#story-13) · SV-13726 | [P6](#phase-6) | api, app | [invoice](#files-invoice) | Planned |
| FR-345 | [S13-R18](#story-13) · SV-13726 | [P1](#phase-1), [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold), [rights](#files-rights) | Planned · [Q5](#answer-Q5) |
| FR-346 | [S13-R41](#story-13) · SV-13726 | [P1](#phase-1), [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold), [rights](#files-rights) | Planned · [Q5](#answer-Q5) |
| FR-347 | [S13-R42](#story-13) · SV-13726 | [P1](#phase-1), [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold), [rights](#files-rights) | Planned · [Q5](#answer-Q5) |
| FR-348 | [S13-R47](#story-13) · SV-13726 | [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold) | Planned |
| FR-349 | [S13-R48](#story-13) · SV-13726 | [P1](#phase-1), [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold), [rights](#files-rights) | Planned · [Q5](#answer-Q5) |
| FR-350 | [S13-R23](#story-13) · SV-13726 | [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold) | Planned |
| FR-351 | [S13-R53](#story-13) · SV-13726 | [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold) | Planned |
| FR-352 | [S13-R55](#story-13) · SV-13726 | [P6](#phase-6), [P12](#phase-12) | api, app | [invoice](#files-invoice), [history](#files-history) | Planned |
| FR-353 | [S13-R58](#story-13) · SV-13726 | [P6](#phase-6), [P12](#phase-12) | api, app | [invoice](#files-invoice), [history](#files-history) | Planned |
| FR-354 | [S13-R56](#story-13) · SV-13726 | [P1](#phase-1), [P6](#phase-6), [P9](#phase-9), [P12](#phase-12) | api, app | [invoice](#files-invoice), [correction](#files-correction), [history](#files-history), [rights](#files-rights) | Planned |
| FR-355 | [S13-R62](#story-13) · SV-13726 | [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold) | Planned |
| FR-356 | [S13-R67](#story-13) · SV-13726 | [P6](#phase-6), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [invoice](#files-invoice), [hold](#files-hold), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-357 | [S13-R63](#story-13) · SV-13726 | [P1](#phase-1), [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold), [rights](#files-rights) | Planned |
| FR-358 | [S13-R68](#story-13) · SV-13726 | [P6](#phase-6) | api, app | [invoice](#files-invoice) | Planned |
| FR-359 | [S13-R57](#story-13) · SV-13726 | [P6](#phase-6), [P9](#phase-9), [P11](#phase-11), [P12](#phase-12) | api, app | [invoice](#files-invoice), [correction](#files-correction), [public](#files-public), [qb](#files-qb) | Planned · [Q6](#answer-Q6) |
| FR-360 | [S13-R71](#story-13) · SV-13726 | [P6](#phase-6), [P9](#phase-9) | api, app | [invoice](#files-invoice), [correction](#files-correction) | Planned |
| FR-361 | [S13-R69](#story-13) · SV-13726 | [P6](#phase-6), [P9](#phase-9) | api, app | [invoice](#files-invoice), [correction](#files-correction) | Planned |
| FR-362 | [S13-R59](#story-13) · SV-13726 | [P1](#phase-1), [P6](#phase-6), [P9](#phase-9) | api, app | [invoice](#files-invoice), [correction](#files-correction), [rights](#files-rights) | Planned |
| FR-363 | [S13-R65](#story-13) · SV-13726 | [P6](#phase-6), [P9](#phase-9) | api, app | [invoice](#files-invoice), [correction](#files-correction) | Planned |
| FR-364 | [S13-R66](#story-13) · SV-13726 | [P6](#phase-6), [P9](#phase-9) | api, app | [invoice](#files-invoice), [correction](#files-correction) | Planned |
| FR-365 | [S13-R28](#story-13) · SV-13726 | [P1](#phase-1), [P5](#phase-5), [P6](#phase-6), [P7](#phase-7) | api, app | [invoice](#files-invoice), [hold](#files-hold), [price](#files-price), [rights](#files-rights), [receive](#files-receive) | Planned · [Q8](#answer-Q8) |
| FR-366 | [S13-R70](#story-13) · SV-13726 | [P1](#phase-1), [P5](#phase-5), [P6](#phase-6), [P7](#phase-7) | api, app | [invoice](#files-invoice), [hold](#files-hold), [price](#files-price), [rights](#files-rights), [receive](#files-receive) | Planned · [Q8](#answer-Q8) |
| FR-367 | [S13-R31](#story-13) · SV-13726 | [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold) | Planned |
| FR-368 | [S13-R54](#story-13) · SV-13726 | [P6](#phase-6), [P11](#phase-11) | api, app | [invoice](#files-invoice), [hold](#files-hold), [qb](#files-qb) | Planned |
| FR-369 | [S13-R52](#story-13) · SV-13726 | [P6](#phase-6), [P9](#phase-9), [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [invoice](#files-invoice), [hold](#files-hold), [correction](#files-correction), [qb](#files-qb), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-370 | [S13-R32](#story-13) · SV-13726 | [P6](#phase-6), [P10](#phase-10) | api, app, Hub | [invoice](#files-invoice), [hold](#files-hold), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-371 | [S13-R33](#story-13) · SV-13726 | [P6](#phase-6), [P10](#phase-10) | api, app, Hub | [invoice](#files-invoice), [hold](#files-hold), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-372 | [S13-R34](#story-13) · SV-13726 | [P6](#phase-6), [P10](#phase-10) | api, app, Hub | [invoice](#files-invoice), [hold](#files-hold), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-373 | [S13-R35](#story-13) · SV-13726 | [P6](#phase-6), [P10](#phase-10) | api, app, Hub | [invoice](#files-invoice), [hold](#files-hold), [outbox](#files-outbox), [hub](#files-hub) | Planned |
| NFR-008 | [S13-N1](#story-13) · SV-13726 | [P5](#phase-5), [P6](#phase-6) | api, app | [invoice](#files-invoice), [receive](#files-receive), [hold](#files-hold) | Planned |
| FR-374 | [S13-N2](#story-13) · SV-13726 | [P6](#phase-6), [P9](#phase-9) | api, app | [invoice](#files-invoice), [correction](#files-correction) | Planned |
| FR-375 | [S13-N3](#story-13) · SV-13726 | [P5](#phase-5), [P6](#phase-6) | api, app | [invoice](#files-invoice), [receive](#files-receive) | Planned · [Q4](#answer-Q4) |
| FR-376 | [S13-N5](#story-13) · SV-13726 | [P3](#phase-3), [P5](#phase-5), [P6](#phase-6), [P9](#phase-9) | api, app | [invoice](#files-invoice), [receive](#files-receive), [correction](#files-correction), [commitment](#files-commitment) | Planned · [Q4](#answer-Q4) |
| FR-377 | [S13-N4](#story-13) · SV-13726 | [P6](#phase-6), [P9](#phase-9) | api, app | [invoice](#files-invoice), [hold](#files-hold), [correction](#files-correction) | Planned |
| FR-378 | [S13-E2](#story-13) · SV-13726 | [P6](#phase-6), [P9](#phase-9) | api, app | [invoice](#files-invoice), [correction](#files-correction) | Planned |
| FR-379 | [S13-E4](#story-13) · SV-13726 | [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold) | Planned |
| FR-380 | [S13-R10](#story-13) · SV-13726 | [P1](#phase-1), [P5](#phase-5), [P6](#phase-6) | api, app | [invoice](#files-invoice), [receive](#files-receive), [rights](#files-rights) | Planned · [Q4](#answer-Q4) |
| FR-381 | [S13-R11](#story-13) · SV-13726 | [P5](#phase-5), [P6](#phase-6) | api, app | [invoice](#files-invoice), [receive](#files-receive) | Planned |
| FR-382 | [S13-R19](#story-13) · SV-13726 | [P1](#phase-1), [P6](#phase-6) | api, app | [invoice](#files-invoice), [hold](#files-hold), [rights](#files-rights) | Planned · [Q5](#answer-Q5) |
| FR-383 | [S13-R44](#story-13) · SV-13726 | [P1](#phase-1), [P6](#phase-6), [P9](#phase-9) | api, app | [invoice](#files-invoice), [hold](#files-hold), [correction](#files-correction), [rights](#files-rights) | Planned |
| FR-384 | [S13-R49](#story-13) · SV-13726 | [P6](#phase-6), [P9](#phase-9) | api, app | [invoice](#files-invoice), [hold](#files-hold), [correction](#files-correction) | Planned |
| FR-385 | [S13-R50](#story-13) · SV-13726 | [P6](#phase-6), [P9](#phase-9) | api, app | [invoice](#files-invoice), [hold](#files-hold), [correction](#files-correction) | Planned |
| FR-386 | [S14-R1](#story-14) · SV-13727 | [P2](#phase-2), [P3](#phase-3), [P4](#phase-4), [P5](#phase-5) | api, app | [numbers](#files-numbers), [commitment](#files-commitment), [tasks](#files-tasks), [receive](#files-receive) | Planned |
| FR-387 | [S14-R2](#story-14) · SV-13727 | [P2](#phase-2), [P5](#phase-5) | api, app | [numbers](#files-numbers), [receive](#files-receive) | Planned |
| FR-388 | [S14-R3](#story-14) · SV-13727 | [P2](#phase-2), [P5](#phase-5) | api, app | [numbers](#files-numbers), [receive](#files-receive) | Planned |
| FR-389 | [S14-R4](#story-14) · SV-13727 | [P2](#phase-2), [P5](#phase-5) | api, app | [numbers](#files-numbers), [receive](#files-receive) | Planned |
| NFR-009 | [S14-R5](#story-14) · SV-13727 | [P2](#phase-2), [P5](#phase-5) | api, app | [numbers](#files-numbers), [receive](#files-receive) | Planned |
| FR-390 | [S14-R7](#story-14) · SV-13727 | [P2](#phase-2), [P5](#phase-5) | api, app | [numbers](#files-numbers), [receive](#files-receive) | Planned |
| FR-391 | [S14-R8](#story-14) · SV-13727 | [P1](#phase-1), [P2](#phase-2) | api, app | [numbers](#files-numbers), [rights](#files-rights) | Planned |
| FR-392 | [S14-R10](#story-14) · SV-13727 | [P1](#phase-1), [P2](#phase-2) | api, app | [numbers](#files-numbers), [rights](#files-rights) | Planned |
| FR-393 | [S14-R11](#story-14) · SV-13727 | [P2](#phase-2) | api, app | [numbers](#files-numbers) | Planned |
| FR-394 | [S14-R12](#story-14) · SV-13727 | [P2](#phase-2) | api, app | [numbers](#files-numbers) | Planned |
| FR-395 | [S14-N1](#story-14) · SV-13727 | [P2](#phase-2) | api, app | [numbers](#files-numbers) | Planned |
| FR-396 | [S14-N2](#story-14) · SV-13727 | [P2](#phase-2) | api, app | [numbers](#files-numbers) | Planned |
| FR-397 | [S14-N3](#story-14) · SV-13727 | [P2](#phase-2) | api, app | [numbers](#files-numbers) | Planned |
| FR-398 | [S14-E1](#story-14) · SV-13727 | [P2](#phase-2) | api, app | [numbers](#files-numbers) | Planned |
| FR-399 | [S14-E2](#story-14) · SV-13727 | [P2](#phase-2) | api, app | [numbers](#files-numbers) | Planned |
| FR-400 | [S14-E3](#story-14) · SV-13727 | [P2](#phase-2) | api, app | [numbers](#files-numbers) | Planned |
| FR-401 | [S14-E4](#story-14) · SV-13727 | [P2](#phase-2) | api, app | [numbers](#files-numbers) | Planned |
| FR-402 | [S14-R6](#story-14) · SV-13727 | [P2](#phase-2) | api, app | [numbers](#files-numbers) | Planned |
| FR-403 | [S14-R9](#story-14) · SV-13727 | [P2](#phase-2) | api, app | [numbers](#files-numbers) | Planned |
| FR-404 | [S15-R1](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-405 | [S15-R2](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-406 | [S15-R3](#story-15) · SV-13728 | [P1](#phase-1), [P12](#phase-12) | api, app | [history](#files-history), [rights](#files-rights) | Planned |
| FR-407 | [S15-R4](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-408 | [S15-R5](#story-15) · SV-13728 | [P1](#phase-1), [P12](#phase-12) | api, app | [history](#files-history), [compat](#files-compat) | Planned |
| FR-409 | [S15-R32](#story-15) · SV-13728 | [P1](#phase-1), [P3](#phase-3), [P4](#phase-4), [P12](#phase-12) | api, app | [history](#files-history), [compat](#files-compat), [commitment](#files-commitment), [tasks](#files-tasks), [reservation](#files-reservation) | Planned · [Q9](#answer-Q9), [Q18](#answer-Q18) |
| FR-410 | [S15-R6](#story-15) · SV-13728 | [P1](#phase-1), [P12](#phase-12) | api, app | [history](#files-history), [compat](#files-compat) | Planned |
| FR-411 | [S15-R7](#story-15) · SV-13728 | [P1](#phase-1), [P10](#phase-10), [P11](#phase-11), [P12](#phase-12) | api, app | [history](#files-history), [compat](#files-compat), [outbox](#files-outbox), [qb](#files-qb) | Planned |
| FR-412 | [S15-R8](#story-15) · SV-13728 | [P1](#phase-1), [P12](#phase-12) | api, app | [history](#files-history), [compat](#files-compat) | Planned |
| FR-413 | [S15-R10](#story-15) · SV-13728 | [P1](#phase-1), [P3](#phase-3), [P4](#phase-4), [P12](#phase-12) | api, app | [history](#files-history), [compat](#files-compat), [commitment](#files-commitment), [tasks](#files-tasks) | Planned · [Q9](#answer-Q9) |
| FR-414 | [S15-R31](#story-15) · SV-13728 | [P1](#phase-1), [P3](#phase-3), [P12](#phase-12) | api, app | [history](#files-history), [compat](#files-compat), [commitment](#files-commitment) | Planned |
| FR-415 | [S15-R11](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-416 | [S15-R12](#story-15) · SV-13728 | [P3](#phase-3), [P12](#phase-12) | api, app | [history](#files-history), [commitment](#files-commitment) | Planned |
| FR-417 | [S15-R13](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-418 | [S15-R14](#story-15) · SV-13728 | [P1](#phase-1), [P12](#phase-12) | api, app | [history](#files-history), [rights](#files-rights) | Planned |
| NFR-010 | [S15-R15](#story-15) · SV-13728 | [P1](#phase-1), [P12](#phase-12) | api, app | [history](#files-history), [compat](#files-compat) | Planned |
| FR-419 | [S15-R18](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-420 | [S15-R19](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-421 | [S15-R20](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-422 | [S15-R21](#story-15) · SV-13728 | [P3](#phase-3), [P12](#phase-12) | api, app | [history](#files-history), [commitment](#files-commitment) | Planned |
| FR-423 | [S15-R22](#story-15) · SV-13728 | [P1](#phase-1), [P3](#phase-3), [P12](#phase-12) | api, app | [history](#files-history), [compat](#files-compat), [commitment](#files-commitment), [reservation](#files-reservation) | Planned |
| FR-424 | [S15-R23](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-425 | [S15-R27](#story-15) · SV-13728 | [P12](#phase-12) | app | [history](#files-history), [breadcrumbs](#files-breadcrumbs) | Planned |
| FR-426 | [S15-R28](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-427 | [S15-R29](#story-15) · SV-13728 | [P5](#phase-5), [P12](#phase-12) | api, app | [history](#files-history), [receive](#files-receive) | Planned |
| FR-428 | [S15-R24](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-429 | [S15-R25](#story-15) · SV-13728 | [P1](#phase-1), [P12](#phase-12) | api, app | [history](#files-history), [rights](#files-rights) | Planned |
| FR-430 | [S15-R26](#story-15) · SV-13728 | [P3](#phase-3), [P12](#phase-12) | api, app | [history](#files-history), [commitment](#files-commitment) | Planned |
| FR-431 | [S15-N1](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| NFR-011 | [S15-N2](#story-15) · SV-13728 | [P1](#phase-1), [P12](#phase-12) | api, app | [history](#files-history), [compat](#files-compat) | Planned |
| FR-432 | [S15-N3](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-433 | [S15-E1](#story-15) · SV-13728 | [P1](#phase-1), [P12](#phase-12) | api, app | [history](#files-history), [compat](#files-compat) | Planned |
| FR-434 | [S15-E2](#story-15) · SV-13728 | [P1](#phase-1), [P12](#phase-12) | api, app | [history](#files-history), [compat](#files-compat) | Planned |
| FR-435 | [S15-E4](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-436 | [S15-R9](#story-15) · SV-13728 | [P12](#phase-12) | api, app | [history](#files-history) | Planned |
| FR-437 | [S16-R1](#story-16) · SV-13729 | [P1](#phase-1), [P3](#phase-3) | api, app | [rights](#files-rights), [commitment](#files-commitment) | Planned |
| FR-438 | [S16-R2](#story-16) · SV-13729 | [P1](#phase-1), [P3](#phase-3) | api, app | [rights](#files-rights), [commitment](#files-commitment) | Planned |
| FR-439 | [S16-R19](#story-16) · SV-13729 | [P1](#phase-1), [P3](#phase-3) | api, app | [rights](#files-rights), [commitment](#files-commitment) | Planned |
| FR-440 | [S16-R20](#story-16) · SV-13729 | [P1](#phase-1), [P5](#phase-5) | api, app | [rights](#files-rights), [receive](#files-receive) | Planned · [Q2](#answer-Q2) |
| FR-441 | [S16-R4](#story-16) · SV-13729 | [P1](#phase-1), [P3](#phase-3), [P5](#phase-5) | api, app | [rights](#files-rights), [commitment](#files-commitment), [receive](#files-receive) | Planned · [Q2](#answer-Q2) |
| FR-442 | [S16-R5](#story-16) · SV-13729 | [P1](#phase-1), [P5](#phase-5) | api, app | [rights](#files-rights), [receive](#files-receive) | Planned |
| NFR-012 | [S16-R6](#story-16) · SV-13729 | [P1](#phase-1), [P5](#phase-5) | api, app | [rights](#files-rights), [receive](#files-receive) | Planned |
| FR-443 | [S16-R7](#story-16) · SV-13729 | [P1](#phase-1) | api, app | [rights](#files-rights) | Planned |
| NFR-013 | [S16-R8](#story-16) · SV-13729 | [P1](#phase-1), [P4](#phase-4) | api, app | [rights](#files-rights), [tasks](#files-tasks) | Planned |
| FR-444 | [S16-R9](#story-16) · SV-13729 | [P1](#phase-1), [P5](#phase-5) | api, app | [rights](#files-rights), [receive](#files-receive) | Planned |
| FR-445 | [S16-R11](#story-16) · SV-13729 | [P1](#phase-1), [P4](#phase-4) | api, app | [rights](#files-rights), [tasks](#files-tasks) | Planned |
| FR-446 | [S16-R12](#story-16) · SV-13729 | [P1](#phase-1), [P2](#phase-2) | api, app | [rights](#files-rights), [numbers](#files-numbers) | Planned |
| FR-447 | [S16-R13](#story-16) · SV-13729 | [P1](#phase-1), [P12](#phase-12) | api, app | [rights](#files-rights), [history](#files-history) | Planned |
| FR-448 | [S16-R14](#story-16) · SV-13729 | [P1](#phase-1), [P5](#phase-5) | api, app | [rights](#files-rights), [completion](#files-completion) | Planned |
| FR-449 | [S16-N1](#story-16) · SV-13729 | [P1](#phase-1), [P5](#phase-5) | api, app | [rights](#files-rights), [completion](#files-completion) | Planned |
| FR-450 | [S16-N2](#story-16) · SV-13729 | [P1](#phase-1), [P5](#phase-5) | api, app | [rights](#files-rights), [completion](#files-completion) | Planned |
| FR-451 | [S16-E2](#story-16) · SV-13729 | [P1](#phase-1), [P4](#phase-4) | api, app | [rights](#files-rights), [tasks](#files-tasks) | Planned |
| FR-452 | [S16-R10](#story-16) · SV-13729 | [P1](#phase-1) | api, app | [rights](#files-rights) | Planned |
| FR-453 | [S17-R1](#story-17) · SV-13730 | [P6](#phase-6), [P11](#phase-11) | api, app | [qb](#files-qb), [invoice](#files-invoice) | Planned |
| FR-454 | [S17-R2](#story-17) · SV-13730 | [P6](#phase-6), [P11](#phase-11) | api, app | [qb](#files-qb), [invoice](#files-invoice) | Planned |
| FR-455 | [S17-R3](#story-17) · SV-13730 | [P1](#phase-1), [P6](#phase-6), [P11](#phase-11) | api, app | [qb](#files-qb), [invoice](#files-invoice), [rights](#files-rights) | Planned |
| FR-456 | [S17-R4](#story-17) · SV-13730 | [P1](#phase-1), [P6](#phase-6), [P9](#phase-9), [P11](#phase-11) | api, app | [qb](#files-qb), [invoice](#files-invoice), [rights](#files-rights), [correction](#files-correction) | Planned · [Q6](#answer-Q6) |
| NFR-014 | [S17-R5](#story-17) · SV-13730 | [P6](#phase-6), [P11](#phase-11) | api, app | [qb](#files-qb), [invoice](#files-invoice) | Planned · [Q6](#answer-Q6) |
| FR-457 | [S17-R6](#story-17) · SV-13730 | [P6](#phase-6), [P11](#phase-11) | api, app | [qb](#files-qb), [invoice](#files-invoice) | Planned |
| FR-458 | [S17-R10](#story-17) · SV-13730 | [P6](#phase-6), [P11](#phase-11) | api, app | [qb](#files-qb), [invoice](#files-invoice) | Planned |
| FR-459 | [S17-R11](#story-17) · SV-13730 | [P6](#phase-6), [P11](#phase-11) | api, app | [qb](#files-qb), [invoice](#files-invoice) | Planned |
| FR-460 | [S17-N1](#story-17) · SV-13730 | [P6](#phase-6), [P11](#phase-11) | api, app | [qb](#files-qb), [invoice](#files-invoice) | Planned |
| FR-461 | [S17-N2](#story-17) · SV-13730 | [P6](#phase-6), [P11](#phase-11) | api, app | [qb](#files-qb), [invoice](#files-invoice) | Planned |
| FR-462 | [S17-E1](#story-17) · SV-13730 | [P6](#phase-6), [P11](#phase-11) | api, app | [qb](#files-qb), [invoice](#files-invoice) | Planned |
| FR-463 | [S17-R7](#story-17) · SV-13730 | [P6](#phase-6), [P11](#phase-11) | api, app | [qb](#files-qb), [invoice](#files-invoice) | Planned |
| FR-464 | [S18-R1](#story-18) · SV-13731 | [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-465 | [S18-R2](#story-18) · SV-13731 | [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub) | Planned |
| NFR-015 | [S18-R3](#story-18) · SV-13731 | [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-466 | [S18-R4](#story-18) · SV-13731 | [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-467 | [S18-R5](#story-18) · SV-13731 | [P1](#phase-1), [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub), [rights](#files-rights) | Planned |
| FR-468 | [S18-R12](#story-18) · SV-13731 | [P11](#phase-11) | api, app | [qb](#files-qb) | Planned |
| FR-469 | [S18-R13](#story-18) · SV-13731 | [P10](#phase-10), [P11](#phase-11) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub), [qb](#files-qb) | Planned |
| FR-470 | [S18-R14](#story-18) · SV-13731 | [P6](#phase-6), [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub), [hold](#files-hold) | Planned |
| FR-471 | [S18-R15](#story-18) · SV-13731 | [P11](#phase-11) | api, app | [qb](#files-qb) | Planned |
| FR-472 | [S18-R6](#story-18) · SV-13731 | [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-473 | [S18-R9](#story-18) · SV-13731 | [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-474 | [S18-R11](#story-18) · SV-13731 | [P6](#phase-6), [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub), [hold](#files-hold) | Planned |
| FR-475 | [S18-R10](#story-18) · SV-13731 | [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-476 | [S18-N1](#story-18) · SV-13731 | [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-477 | [S18-N2](#story-18) · SV-13731 | [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-478 | [S18-E1](#story-18) · SV-13731 | [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-479 | [S18-R7](#story-18) · SV-13731 | [P10](#phase-10) | api, app, Hub | [outbox](#files-outbox), [hub](#files-hub) | Planned |
| FR-480 | [S19-R1](#story-19) · SV-13732 | [P12](#phase-12) | api | [public](#files-public) | Planned |
| FR-481 | [S19-R2](#story-19) · SV-13732 | [P3](#phase-3), [P5](#phase-5), [P12](#phase-12) | api, app | [public](#files-public), [commitment](#files-commitment), [receive](#files-receive) | Planned |
| FR-482 | [S19-R3](#story-19) · SV-13732 | [P12](#phase-12) | api | [public](#files-public) | Planned |
| FR-483 | [S19-R4](#story-19) · SV-13732 | [P9](#phase-9), [P12](#phase-12) | api, app | [public](#files-public), [correction](#files-correction) | Planned |
| FR-484 | [S19-R5](#story-19) · SV-13732 | [P9](#phase-9), [P12](#phase-12) | api, app | [public](#files-public), [correction](#files-correction) | Planned |
| FR-485 | [S19-R6](#story-19) · SV-13732 | [P12](#phase-12) | api | [public](#files-public) | Planned |
| FR-486 | [S19-R8](#story-19) · SV-13732 | [P9](#phase-9), [P12](#phase-12) | api, app | [public](#files-public), [correction](#files-correction) | Planned |
| FR-487 | [S19-R9](#story-19) · SV-13732 | [P6](#phase-6), [P12](#phase-12) | api, app | [public](#files-public), [hold](#files-hold) | Planned · [Q20](#answer-Q20) |
| FR-488 | [S19-R10](#story-19) · SV-13732 | [P12](#phase-12) | api | [public](#files-public) | Planned |
| FR-489 | [S19-N1](#story-19) · SV-13732 | [P12](#phase-12) | api | [public](#files-public) | Planned |
| NFR-016 | [S19-N2](#story-19) · SV-13732 | [P12](#phase-12) | api | [public](#files-public) | Planned |
| FR-490 | [S19-E1](#story-19) · SV-13732 | [P12](#phase-12) | api | [public](#files-public) | Planned |
| FR-491 | [S19-E2](#story-19) · SV-13732 | [P9](#phase-9), [P12](#phase-12) | api, app | [public](#files-public), [correction](#files-correction) | Planned |
| FR-492 | [S19-E3](#story-19) · SV-13732 | [P9](#phase-9), [P12](#phase-12) | api, app | [public](#files-public), [correction](#files-correction) | Planned |
| FR-493 | [S19-E4](#story-19) · SV-13732 | [P6](#phase-6), [P12](#phase-12) | api, app | [public](#files-public), [hold](#files-hold) | Planned |
| FR-494 | [S19-R7](#story-19) · SV-13732 | [P12](#phase-12) | api | [public](#files-public) | Planned |

<a id="tickets"></a>

## 11. Verification Tickets

Created 2026-12-23 under epic [SV-13714](https://shopview.atlassian.net/browse/SV-13714), one per implementation phase, each linked (Relates) to the stories it covers: 102 links in all. They are unassigned by engineering's choice. Walk each one after its phase is implemented, fix any bug found, then mark it Done. The Phase 7 and Phase 8 checklists carry Product's answers to Q13 and Q14, which landed after the tickets were created.

| Ticket | Title | Covers | Linked stories | Assignee |
|---|---|---|---|---|
| [SV-14759](https://shopview.atlassian.net/browse/SV-14759) | Fast POs · Verify Phase 1: Preserve access and legacy reads | Phase 1 / FR-011, FR-018, FR-026, FR-032, FR-048, FR-058, FR-063–FR-064, FR-074, FR-092, FR-118, FR-126–FR-128, FR-161, FR-181–FR-182, FR-185–FR-187, FR-192, FR-195, FR-204, FR-206, FR-208, FR-229, FR-244, FR-248, FR-251, FR-254, FR-260–FR-261, FR-263, FR-268–FR-269, FR-272, FR-276–FR-277, FR-283, FR-285, FR-288, FR-300, FR-313, FR-326, FR-329–FR-330, FR-340, FR-345–FR-347, FR-349, FR-354, FR-357, FR-362, FR-365–FR-366, FR-380, FR-382–FR-383, FR-391–FR-392, FR-406, FR-408–FR-414, FR-418, FR-423, FR-429, FR-433–FR-434, FR-437–FR-452, FR-455–FR-456, FR-467, NFR-010–NFR-013 | [SV-13715](https://shopview.atlassian.net/browse/SV-13715), [SV-13716](https://shopview.atlassian.net/browse/SV-13716), [SV-6941](https://shopview.atlassian.net/browse/SV-6941), [SV-13717](https://shopview.atlassian.net/browse/SV-13717), [SV-13718](https://shopview.atlassian.net/browse/SV-13718), [SV-13719](https://shopview.atlassian.net/browse/SV-13719), [SV-13720](https://shopview.atlassian.net/browse/SV-13720), [SV-13721](https://shopview.atlassian.net/browse/SV-13721), [SV-13722](https://shopview.atlassian.net/browse/SV-13722), [SV-13723](https://shopview.atlassian.net/browse/SV-13723), [SV-13724](https://shopview.atlassian.net/browse/SV-13724), [SV-13726](https://shopview.atlassian.net/browse/SV-13726), [SV-13727](https://shopview.atlassian.net/browse/SV-13727), [SV-13728](https://shopview.atlassian.net/browse/SV-13728), [SV-13729](https://shopview.atlassian.net/browse/SV-13729), [SV-13730](https://shopview.atlassian.net/browse/SV-13730), [SV-13731](https://shopview.atlassian.net/browse/SV-13731) | Unassigned |
| [SV-14760](https://shopview.atlassian.net/browse/SV-14760) | Fast POs · Verify Phase 2: Confirm alternate numbers and correct matching | Phase 2 / FR-386–FR-403, FR-446, NFR-009 | [SV-13727](https://shopview.atlassian.net/browse/SV-13727), [SV-13729](https://shopview.atlassian.net/browse/SV-13729) | Unassigned |
| [SV-14761](https://shopview.atlassian.net/browse/SV-14761) | Fast POs · Verify Phase 3: Reserve, place and correct purchases | Phase 3 / FR-008, FR-011, FR-013–FR-014, FR-018, FR-025, FR-033, FR-037–FR-040, FR-054–FR-173, FR-181–FR-188, FR-203, FR-205, FR-246, FR-269, FR-272, FR-327, FR-340–FR-341, FR-376, FR-386, FR-409, FR-413–FR-414, FR-416, FR-422–FR-423, FR-430, FR-437–FR-439, FR-441, FR-481, NFR-005–NFR-006 | [SV-13715](https://shopview.atlassian.net/browse/SV-13715), [SV-13716](https://shopview.atlassian.net/browse/SV-13716), [SV-6941](https://shopview.atlassian.net/browse/SV-6941), [SV-13717](https://shopview.atlassian.net/browse/SV-13717), [SV-13718](https://shopview.atlassian.net/browse/SV-13718), [SV-13719](https://shopview.atlassian.net/browse/SV-13719), [SV-13721](https://shopview.atlassian.net/browse/SV-13721), [SV-13722](https://shopview.atlassian.net/browse/SV-13722), [SV-13726](https://shopview.atlassian.net/browse/SV-13726), [SV-13727](https://shopview.atlassian.net/browse/SV-13727), [SV-13728](https://shopview.atlassian.net/browse/SV-13728), [SV-13729](https://shopview.atlassian.net/browse/SV-13729), [SV-13732](https://shopview.atlassian.net/browse/SV-13732) | Unassigned |
| [SV-14762](https://shopview.atlassian.net/browse/SV-14762) | Fast POs · Verify Phase 4: Build Tasks and inventory replenishment | Phase 4 / FR-001–FR-053, FR-055, FR-059–FR-067, FR-069–FR-085, FR-098–FR-100, FR-118, FR-129–FR-131, FR-158–FR-161, FR-175, FR-181, FR-195–FR-196, FR-202, FR-246, FR-386, FR-409, FR-413, FR-445, FR-451, NFR-001–NFR-005, NFR-013 | [SV-13715](https://shopview.atlassian.net/browse/SV-13715), [SV-13716](https://shopview.atlassian.net/browse/SV-13716), [SV-6941](https://shopview.atlassian.net/browse/SV-6941), [SV-13717](https://shopview.atlassian.net/browse/SV-13717), [SV-13718](https://shopview.atlassian.net/browse/SV-13718), [SV-13719](https://shopview.atlassian.net/browse/SV-13719), [SV-13721](https://shopview.atlassian.net/browse/SV-13721), [SV-13727](https://shopview.atlassian.net/browse/SV-13727), [SV-13728](https://shopview.atlassian.net/browse/SV-13728), [SV-13729](https://shopview.atlassian.net/browse/SV-13729) | Unassigned |
| [SV-14763](https://shopview.atlassian.net/browse/SV-14763) | Fast POs · Verify Phase 5: Receive physical quantities through one command | Phase 5 / FR-012, FR-028, FR-034, FR-036, FR-087, FR-095, FR-126, FR-144–FR-146, FR-148, FR-174–FR-224, FR-229, FR-234, FR-239–FR-254, FR-271, FR-282–FR-299, FR-320–FR-321, FR-324–FR-329, FR-336–FR-338, FR-365–FR-366, FR-375–FR-376, FR-380–FR-381, FR-386–FR-390, FR-427, FR-440–FR-442, FR-444, FR-448–FR-450, FR-481, NFR-007–NFR-009, NFR-012 | [SV-13715](https://shopview.atlassian.net/browse/SV-13715), [SV-6941](https://shopview.atlassian.net/browse/SV-6941), [SV-13717](https://shopview.atlassian.net/browse/SV-13717), [SV-13718](https://shopview.atlassian.net/browse/SV-13718), [SV-13719](https://shopview.atlassian.net/browse/SV-13719), [SV-13720](https://shopview.atlassian.net/browse/SV-13720), [SV-13721](https://shopview.atlassian.net/browse/SV-13721), [SV-13722](https://shopview.atlassian.net/browse/SV-13722), [SV-13723](https://shopview.atlassian.net/browse/SV-13723), [SV-13725](https://shopview.atlassian.net/browse/SV-13725), [SV-13726](https://shopview.atlassian.net/browse/SV-13726), [SV-13727](https://shopview.atlassian.net/browse/SV-13727), [SV-13728](https://shopview.atlassian.net/browse/SV-13728), [SV-13729](https://shopview.atlassian.net/browse/SV-13729), [SV-13732](https://shopview.atlassian.net/browse/SV-13732) | Unassigned |
| [SV-14764](https://shopview.atlassian.net/browse/SV-14764) | Fast POs · Verify Phase 6: Keep one payable, manage duplicate decisions and holds | Phase 6 / FR-178, FR-182, FR-188–FR-189, FR-191, FR-193–FR-194, FR-206–FR-208, FR-213–FR-221, FR-223–FR-238, FR-266, FR-269–FR-272, FR-277, FR-281, FR-284, FR-290, FR-292, FR-300–FR-301, FR-322–FR-385, FR-453–FR-463, FR-470, FR-474, FR-487, FR-493, NFR-008, NFR-014 | [SV-13719](https://shopview.atlassian.net/browse/SV-13719), [SV-13720](https://shopview.atlassian.net/browse/SV-13720), [SV-13722](https://shopview.atlassian.net/browse/SV-13722), [SV-13723](https://shopview.atlassian.net/browse/SV-13723), [SV-13724](https://shopview.atlassian.net/browse/SV-13724), [SV-13726](https://shopview.atlassian.net/browse/SV-13726), [SV-13730](https://shopview.atlassian.net/browse/SV-13730), [SV-13731](https://shopview.atlassian.net/browse/SV-13731), [SV-13732](https://shopview.atlassian.net/browse/SV-13732) | Unassigned |
| [SV-14765](https://shopview.atlassian.net/browse/SV-14765) | Fast POs · Verify Phase 7: Price receipts and preserve unknown costs | Phase 7 / FR-024, FR-031–FR-032, FR-040, FR-177, FR-179, FR-182, FR-192, FR-204, FR-206, FR-208–FR-211, FR-243–FR-244, FR-249, FR-252, FR-254–FR-281, FR-329, FR-365–FR-366 | [SV-13715](https://shopview.atlassian.net/browse/SV-13715), [SV-13719](https://shopview.atlassian.net/browse/SV-13719), [SV-13721](https://shopview.atlassian.net/browse/SV-13721), [SV-13722](https://shopview.atlassian.net/browse/SV-13722), [SV-13726](https://shopview.atlassian.net/browse/SV-13726) | Unassigned |
| [SV-14766](https://shopview.atlassian.net/browse/SV-14766) | Fast POs · Verify Phase 8: Route supplier charges and customer freight | Phase 8 / FR-200, FR-206–FR-207, FR-259, FR-282–FR-319, FR-326, FR-328–FR-329 | [SV-13719](https://shopview.atlassian.net/browse/SV-13719), [SV-13722](https://shopview.atlassian.net/browse/SV-13722), [SV-13723](https://shopview.atlassian.net/browse/SV-13723), [SV-13724](https://shopview.atlassian.net/browse/SV-13724), [SV-13726](https://shopview.atlassian.net/browse/SV-13726) | Unassigned |
| [SV-14767](https://shopview.atlassian.net/browse/SV-14767) | Fast POs · Verify Phase 9: Correct, return, credit and reverse | Phase 9 / FR-223–FR-238, FR-268–FR-269, FR-271–FR-272, FR-280, FR-313, FR-327, FR-329, FR-340–FR-343, FR-354, FR-359–FR-364, FR-369, FR-374, FR-376–FR-378, FR-383–FR-385, FR-456, FR-483–FR-484, FR-486, FR-491–FR-492 | [SV-13720](https://shopview.atlassian.net/browse/SV-13720), [SV-13722](https://shopview.atlassian.net/browse/SV-13722), [SV-13724](https://shopview.atlassian.net/browse/SV-13724), [SV-13726](https://shopview.atlassian.net/browse/SV-13726), [SV-13730](https://shopview.atlassian.net/browse/SV-13730), [SV-13732](https://shopview.atlassian.net/browse/SV-13732) | Unassigned |
| [SV-14768](https://shopview.atlassian.net/browse/SV-14768) | Fast POs · Verify Phase 10: Deliver Accounting Hub postings and hold changes | Phase 10 / FR-284–FR-285, FR-289–FR-290, FR-292, FR-294, FR-297–FR-298, FR-302, FR-304, FR-307, FR-312, FR-319, FR-340, FR-356, FR-369–FR-373, FR-411, FR-464–FR-467, FR-469–FR-470, FR-472–FR-479, NFR-015 | [SV-13723](https://shopview.atlassian.net/browse/SV-13723), [SV-13724](https://shopview.atlassian.net/browse/SV-13724), [SV-13726](https://shopview.atlassian.net/browse/SV-13726), [SV-13728](https://shopview.atlassian.net/browse/SV-13728), [SV-13731](https://shopview.atlassian.net/browse/SV-13731) | Unassigned |
| [SV-14769](https://shopview.atlassian.net/browse/SV-14769) | Fast POs · Verify Phase 11: Synchronize QuickBooks and recover failures | Phase 11 / FR-284–FR-285, FR-289–FR-290, FR-292, FR-294, FR-297–FR-298, FR-302, FR-304, FR-307, FR-312, FR-319, FR-326–FR-327, FR-340–FR-342, FR-356, FR-359, FR-368–FR-369, FR-411, FR-453–FR-463, FR-468–FR-469, FR-471, NFR-014 | [SV-13723](https://shopview.atlassian.net/browse/SV-13723), [SV-13724](https://shopview.atlassian.net/browse/SV-13724), [SV-13726](https://shopview.atlassian.net/browse/SV-13726), [SV-13728](https://shopview.atlassian.net/browse/SV-13728), [SV-13730](https://shopview.atlassian.net/browse/SV-13730), [SV-13731](https://shopview.atlassian.net/browse/SV-13731) | Unassigned |
| [SV-14770](https://shopview.atlassian.net/browse/SV-14770) | Fast POs · Verify Phase 12: Expose history, reports and public changes and verify activation | Phase 12 / FR-006, FR-008, FR-014, FR-018, FR-041–FR-042, FR-118, FR-144–FR-152, FR-155–FR-157, FR-246, FR-264–FR-268, FR-272–FR-274, FR-277, FR-281, FR-323–FR-325, FR-335, FR-339, FR-352–FR-354, FR-359, FR-404–FR-436, FR-447, FR-480–FR-494, NFR-010–NFR-011, NFR-016 | [SV-13715](https://shopview.atlassian.net/browse/SV-13715), [SV-13717](https://shopview.atlassian.net/browse/SV-13717), [SV-13718](https://shopview.atlassian.net/browse/SV-13718), [SV-13721](https://shopview.atlassian.net/browse/SV-13721), [SV-13722](https://shopview.atlassian.net/browse/SV-13722), [SV-13726](https://shopview.atlassian.net/browse/SV-13726), [SV-13728](https://shopview.atlassian.net/browse/SV-13728), [SV-13729](https://shopview.atlassian.net/browse/SV-13729), [SV-13732](https://shopview.atlassian.net/browse/SV-13732) | Unassigned |

When all these tickets are marked Done, the feature is ready for QA.
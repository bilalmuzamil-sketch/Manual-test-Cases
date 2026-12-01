# Bill To — Technical Implementation Plan

<!-- tech-plan-readiness:start -->
> ⛔ **NOT READY FOR IMPLEMENTATION.** Sign-off review on 2026-11-27 (rev 4, by hand against PRD page version 18; the /tech-plan readiness tool was not re-run because the reviewing machine has no wizard state for this PRD) found 2 open item(s) (Product 1 · You 1). Don't implement from this file until they close.
> - [Product] Q11 — QuickBooks: a payment for a bill-to invoice held on Unexported with msg Q1 posts unapplied to the same-name QuickBooks customer (S17-R4a "as today" vs D17); PRD comment to post
> - [You] D22 — approve the Phase 0 prep PR (whole-row readers vs the new BINARY(16) columns, released one release before Bill To), or accept the rollback gap in §8
<!-- tech-plan-readiness:end -->

**Date:** 2026-11-24
**PRD:** [Bill To v18](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1003585538/Bill+To) (Confluence page version 18)
**Shared copy:** [Bill To (Tech Plan) on PowerTools](https://powertools.shopview.com/md-viewer/3a093aac-9213-4b97-ab37-a2048172f44f) — linked from the epic and the verification tickets; re-upload it there after any change to this file
**Jira epic:** [SV-12289](https://shopview.atlassian.net/browse/SV-12289) — stories SV-12303 … SV-12321 (Story n = SV-(12302+n))
**Design:** [Bill To design file](https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd) (7 pages, before/after boards)
_(🎨 Design access note in Section 0 applies)_
**Tech stack:** Symfony 7.4 / PHP 8.5 / Doctrine 3 (api/), Vue 3.5 + Quasar 2 + TS (app/), Twig PDF templates, AccountingHub contracts package
**Estimated complexity:** High (≈ 250 files across 9 bounded contexts; one release)

---

## 0. Execution State

_Keep this block current so any agent (or person) can resume mid-flight — this plan may be executed by someone who did not write it._

- **Status:** Planned — rev 4 (sign-off review 2026-11-27). **Not ready** until Q11 (Product) and the D22 prep-PR decision close; then re-stamp the readiness block. Tickets SV-13228 … SV-13236.
- **Current phase:** —
- **Last completed:** —
- **Branch:** — _(one branch and one PR for the whole plan — decision D11; the feature ships whole in one release)_
- **Phase commits:** — _(`Phase N: done @ <sha>`, one commit per phase; the last SHA is where the next phase starts)_
- **Open questions / blockers:**
  - Q11 (Product): QuickBooks payment for a bill-to invoice held on Unexported. PRD comment to post.
  - D22 (you): ship the whole-row-reader prep PR one release ahead (Phase 0), or accept the rollback gap.
  - Q12 is carried as an assumption (D23) and goes to Product as an FYI in the same comment.
  - Phase 9 (Story 15) stays conditional on Internal Work Orders (SV-11665) being on develop (Q8). It was not on develop as of 2026-11-27.
  - Release items:
    - The portal app ships its share of Story 16 (D10): invoice visibility for the Bill To's contacts (S16-R1, S16-R5), S16-R2..R4, S16-R6 and the pre-charge check call. Confirm the widened scope with the portal owner.
    - QuickBooks Intuit sandbox run (Story 17).

### PRD baseline

| | |
|---|---|
| **PRD version this plan is built on** | v18 — Confluence page version **18** (published 2026-11-25 by Chris Ward: S8-R6, the legacy middle block is centered), read in full 2026-11-27; earlier baselines v17, v15 |
| **Exact baseline text** | [page version 18](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=1003585538&pageVersion=18) (Confluence keeps every version; diff it against the current one in the page history → Compare) |
| **Last audited against** | page version **18** — 2026-11-27 sign-off review: all 191 requirement texts re-verified verbatim against v18 (only S8-R6 changed since v17); plan claims re-checked against `origin/develop` `fe90adf99e`, the `shopview-portal` repo and the `shopview-accounting` repo |
| **Design baseline** | Bill To design file, published version as of 2026-11-27 (7 pages; the page 4 legacy boards were reshot on 2026-11-25 for the centered middle block; the "after" boards are a demo build — the boards are the UI spec, the demo code is not used) |

**When the PRD changes:** compare the current page version with the baseline above. If it moved, diff baseline → current, re-check every changed requirement against Sections 1, 3, 6, 10 and the appendices, re-run the fresh-eyes audit, then add a row to the revision history below and move the baseline. A comment reply or the PRD's change-log line is never a substitute for the diff — other people edit the page without notice.

### Plan revision history

| Rev | Date | PRD (page version) | Audited | What changed in the plan |
|---|---|---|---|---|
| 1 | 2026-11-24 | v15 (15) | — | First plan |
| 2 | 2026-11-24 | v15 (15) | 15 | Product answers Q2–Q6, Q8, Q9 folded in; S17-R4 narrowed to invoices billed to someone else (Q2, D17); audit fixes: invoiced documents read the invoice's receivable (D18), New Work Order prompts check the default Bill To (Q3), portal pre-charge deposit check (D19), no invented "reload" message (D20), PRD message IDs written `msg …`, traceability aligned |
| 3 | 2026-11-24 | v17 (17) | 17 | PRD v16/v17 wrote the Product answers in (S6-N1, S7-R1a, S7-R5/R5a, S9-R2, S9-N2, S16-E1, S17-R4/R4a, S19-R1a, S19-R5/R6, Story 15 and Story 16 dependencies, fifth release-day item); Section 1 re-synced verbatim, 6 traceability rows added, Q10 answered; verification tickets SV-13228 … SV-13236 created |
| 4 | 2026-11-27 | v18 (18) | 18 | Sign-off review. PRD v18: S8-R6 middle block centered on legacy documents and the batch invoice (Phase 4 templates). Code-verified fixes: D10 portal scope widened (the portal reads `invoice.company_id` directly, so S16-R1/R5 need the portal app too); D20 re-locks the current Bill To's account after the refresh; new D21 (auto-apply draws only the invoice account's deposits), D22 + Phase 0 (whole-row `t.*` readers vs the new BINARY(16) columns, rollback prep PR), D23 (locked field shows the invoice's Bill To; Q12 FYI); Section 8 rollback notes corrected; Q11 opened (QuickBooks payment sync by name); CSV "Customer" join, asset Invoices tab column, M2 toast flag, contracts version 1.24.x and line references refreshed |

> 🛑 **About to implement this plan? Run it as `/loop /implement <this-file>`.** This plan is meant to be executed by the `/implement` orchestrator inside a `/loop` — that combination is what adds the code-review loop, the Phase 5 runtime gates (migration / compile / smoke / browser-walk), and phase-by-phase hands-off execution. Free-hand implementation skips all of it.
>
> - **However you were handed this** — "implement it", "here's the path, do it", or a single phase — do **not** start editing code directly. Route through `/loop /implement <this-file>` (or `/loop /implement Phase N from <this-file>` for one phase). That *is* "doing the implementation" — just with the gates. Announce that you're routing through `/loop /implement` and proceed; no need to ask.
> - **If you are ALREADY running under `/loop /implement`**, ignore the routing part of this note and continue — you're in the right place. But the `/loop` session is **orchestrator-only**: every code edit, including a one-line review or runtime-gate fix, goes through `be-implementer` / `fe-implementer` (or the matching test-writer). You dispatch, run the runtime gates, and keep this Execution State current, but you never edit code yourself.
> - **If you are a sub-agent** (`be-implementer`, `fe-implementer`, …) without orchestration tools, do **not** invoke `/loop` or `/implement` — that's the orchestrator's job. Execute only the scope you were handed and report back.
> - **Precedence:** only a *live, explicit* user instruction to the contrary wins — if the user in this session says to implement directly or skip the loop, honor that. Being handed just the plan path is **not** such an instruction; absent one, default to `/loop /implement` without asking.

> 🎨 **Design access.** Design files are never copied into the repo or shipped with this plan; open them from the link. Use the **DesignSync** tool (load it with `ToolSearch` `select:DesignSync`), with `get_project` / `list_files` / `get_file` and the project id from a `claude.ai/design/p/<projectId>` link. `get_file` is capped at 256 KiB, so check `.truncated`. A `claude.ai/artifact/<id>` canvas opens with the **Artifact** tool (`action: "read"`), and a `figma.com` link with the Figma MCP. WebFetch and curl return 403. Project sub-agents (`be-*`, `fe-*`) don't have these tools, so the orchestrator opens the link and passes what a phase needs (the boards it cites) into the agent's prompt. This design is an Artifact: read `project/<Page>.dc.html` files (`DefaultBillTo`, `BillJob`, `Blocked`, `ServiceFor`, `GettingPaid`, `DeletePayer`, `AssetTab`) with `action: "read"` + `paths` — the captions carry the copy and states; screenshots are under `project/shots/`.

> ⚡🔒 **Performance and security are top priorities for every phase.** Before writing code, read §9. Every new read path must be paginated or bounded, tenant-scoped, and backed by an index, with no N+1 or per-row fan-out. Every new endpoint must enforce authorization. Where §9 says data is derived or backfilled, keep it up to date on the write paths it lists. When a phase is dispatched, the orchestrator includes the §9 items that phase touches in the implementer's prompt.

> 🚫 **Do not read or reuse `origin/SV-12289-bill-to` (or `project/bill-to`).** It is a throwaway demo build used for the design screenshots (decision D1). Its migrations use hand-rounded versions and it is ~480 commits behind develop. Build from develop.

---

## 1. Requirements (extracted from PRD)

The PRD's own stable IDs are used as requirement IDs (`S<story>-R<n>` functional, `-N<n>` negative, `-E<n>` edge). Each is tagged with its story's Jira key. Text is verbatim from PRD v18. Messages M1–M6, D3, D8, G3, Q1 and the help/tooltip copy are in PRD §8 and are part of the requirements by reference. **Naming:** in this plan a PRD message is written `msg D3`, `msg D8`, `msg Q1`, `msg G3`; a bare `D<n>` is a plan decision (Section 3) and a bare `Q<n>` a clarification question (table below). NFRs come after.

**Story 1 — Saved default Bill To on the customer page (SV-12303)**

- `S1-R1` (SV-12303): When a default other than the customer itself is saved, the customer page left card shows "Bill Invoices To" with the payer's name.
- `S1-R2` (SV-12303): Users who may set the default see "Change" beside the name; it opens the "Bill Invoices To" window.
- `S1-R3` (SV-12303): The window shows the help line "New work orders and part sales for [customer] will be billed to this customer. Existing ones don't change."
- `S1-R4` (SV-12303): The window has a searchable "Bill Invoices To" field and a "Save" button.
- `S1-R5` (SV-12303): The field's first option is "[customer] (this customer)"; picking it and saving clears the default.
- `S1-R6` (SV-12303): Saving applies only to work orders and part sales created afterwards.
- `S1-R7` (SV-12303): When at least one customer has this customer as its default, the card shows a "Pays for" counter beside Contacts and Assets, with the count.
- `S1-R8` (SV-12303): The counter's tooltip reads "Customers billed to this customer by default".
- `S1-R9` (SV-12303): Clicking the counter opens a window titled "[customer] pays for", listing each customer A to Z as a link to its page; a long list scrolls inside the window.
- `S1-R10` (SV-12303): The window shows the line "These customers bill new work orders and part sales to [customer] by default." and a "Close" button.
- `S1-N1` (SV-12303): A customer that bills itself shows no "Bill Invoices To" line and no way to set one on the card; the default is set in New Customer or Edit Customer (Story 2).
- `S1-N2` (SV-12303): Without 'Customers → Create & Edit' or 'View and Manage AP/AR Data', "Change" is hidden; the line still shows.
- `S1-N3` (SV-12303): On Counter Sale, "Change" is hidden.
- `S1-N4` (SV-12303): The "Pays for" counter is hidden when the count is 0.
- `S1-N5` (SV-12303): Counter Sale never appears in the field's options.
- `S1-E1` (SV-12303): One hop only: if the payer has its own default, new work orders still bill the payer, not the payer's default.

**Story 2 — Bill Invoices To in New Customer and Edit Customer (SV-12304)**

- `S2-R1` (SV-12304): New Customer and Edit Customer show a searchable "Bill Invoices To" field, reading "This customer" until another customer is picked.
- `S2-R2` (SV-12304): The field sits after Credit Limit and before Sales Representative, when those fields are present (context: SV-11638 and SV-10890 ship separately from Bill To).
- `S2-R3` (SV-12304): Edit Customer shows the help line "New work orders and part sales bill to this customer. Existing ones don't change." under the field.
- `S2-R4` (SV-12304): In New Customer, the first option reads "[name typed so far] (this customer)", or "New customer (this customer)" before a name is typed.
- `S2-R5` (SV-12304): The pick saves together with the window's Save; if any part fails, nothing is saved and no customer is created.
- `S2-R6` (SV-12304): An empty Address 2 is hidden; a + button beside Address 1 (tooltip "Add Address 2") shows it.
- `S2-R7` (SV-12304): A shown Address 2 has an x button (tooltip "Remove Address 2") that clears and hides it; nothing is saved until Save.
- `S2-R8` (SV-12304): A customer whose Address 2 holds a value opens with Address 2 showing, even when Address 1 is empty.
- `S2-N1` (SV-12304): Without 'View and Manage AP/AR Data', the field is hidden and the window closes up around it.
- `S2-N2` (SV-12304): New Customer shows no help line under the field.
- `S2-N3` (SV-12304): On Counter Sale, Edit Customer shows no "Bill Invoices To" field.

**Story 3 — Bill To on the work order and part sale Customer card (SV-12305)**

- `S3-R1` (SV-12305): The card's expanded section shows a "Bill To" field under Authorizer.
- `S3-R2` (SV-12305): The field reads "This customer" when the customer pays for itself, otherwise the Bill To's name.
- `S3-R3` (SV-12305): Typing searches every customer in the organization except Counter Sale, A to Z, showing the first 50 matches; the first option is always "[customer] (this customer)".
- `S3-R4` (SV-12305): With no match, the list shows only the "(this customer)" option.
- `S3-R5` (SV-12305): Picking a customer saves the Bill To immediately; picking "(this customer)" makes the customer pay for itself.
- `S3-R6` (SV-12305): A new work order or part sale starts billed to the customer's saved default, if any, else the customer itself.
- `S3-R7` (SV-12305): Splitting a work order or part sale, or reopening a paid work order onto a new one, copies its Bill To to the new one.
- `S3-R8` (SV-12305): New Work Order and New Part Sale show no Bill To.
- `S3-R9` (SV-12305): On a Counter Sale work order or part sale, any customer except Counter Sale can be picked as Bill To.
- `S3-N1` (SV-12305): Users without the permission see the field only when someone else pays, read-only.
- `S3-N2` (SV-12305): In history mode the field is read-only, shown only when someone else pays, with no lock message.
- `S3-N3` (SV-12305): Invoiced or holding deposits: see Story 5.

**Story 4 — Authorizer list when someone else pays (SV-12306)**

- `S4-R1` (SV-12306): The Authorizer list shows "No authorizer", then the customer's authorizer contacts, then the Bill To's.
- `S4-R2` (SV-12306): Each contact shows its customer's name on a second line.
- `S4-R3` (SV-12306): A contact of the current Bill To can be saved as Authorizer and prints as the authorizer on documents.
- `S4-R4` (SV-12306): Changing the Bill To clears an Authorizer who is a contact of the previous Bill To, with no message.
- `S4-R5` (SV-12306): Change Customer clears the Authorizer, as today, including a contact of a Bill To that stays.
- `S4-N1` (SV-12306): When the customer pays for itself, the list is exactly today's, with no second line.
- `S4-N2` (SV-12306): An Authorizer from the customer stays when the Bill To changes.
- `S4-N3` (SV-12306): A contact of any other customer is refused, as today.

**Story 5 — Locked Bill To: invoiced and deposits (SV-12307)**

- `S5-R1` (SV-12307): When Invoiced, the Bill To field is read-only with M4 as its tooltip.
- `S5-R2` (SV-12307): Clicking or tapping the Invoiced field shows M4 as an error toast with a "Go To Invoice" button.
- `S5-R3` (SV-12307): "Go To Invoice" opens the work order's or part sale's Finance tab; it never reverses anything.
- `S5-R4` (SV-12307): While deposits are held on an Open document, the field is read-only with M1 as its tooltip.
- `S5-R5` (SV-12307): Clicking or tapping that field shows M1 as an error toast with an "Open Deposits" button.
- `S5-R6` (SV-12307): "Open Deposits" opens the Deposits tab of the customer holding the largest share of the deposits.
- `S5-R7` (SV-12307): M1 names the total not reversed and the customer it was taken from, or "[N] customers" when there are several.
- `S5-R8` (SV-12307): After the invoice is reversed, or all deposits are reversed, the field unlocks.
- `S5-N1` (SV-12307): Without 'Invoicing & payments → View' and 'See Financial Data', the M4 toast shows with no button.
- `S5-N2` (SV-12307): Without 'View and Manage AP/AR Data' and 'Customers → View', the M1 toast shows with no button.
- `S5-N3` (SV-12307): Users who cannot change the Bill To get M1 or M4 as an error toast on click or tap, with no button.
- `S5-E1` (SV-12307): If the document is invoiced while the page is open, a change is refused with M4 and the field refreshes to its locked state.
- `S5-E2` (SV-12307): If a deposit is taken while the page is open, a change is refused with M1 and its button, and the field refreshes.
- `S5-E3` (SV-12307): When the document is both Invoiced and holds deposits, M4 shows.

**Story 6 — Change Customer with a Bill To (SV-12308)**

- `S6-R1` (SV-12308): If the Bill To was the old customer or the old customer's saved default, it follows to the new customer's saved default, else the new customer. _(Q9: applies in every status; the invoice itself never changes.)_
- `S6-R2` (SV-12308): A Bill To picked on purpose stays after Change Customer.
- `S6-R3` (SV-12308): The existing deposit block on Change Customer applies only when the change would change the Bill To.
- `S6-N1` (SV-12308): Story 6's rules apply in every status, Invoiced included, but an issued invoice never changes: it keeps its Bill To. Invoicing again after Reverse bills the work order's Bill To. A self-billed document stays self-billed, so invoicing again after Reverse bills the new customer, as today.
- `S6-E1` (SV-12308): If the picked Bill To is the new customer, the document becomes self-billed.

**Story 7 — Invoicing to the Bill To (SV-12309)**

- `S7-R1` (SV-12309): The invoice's Bill To block prints the Bill To's name, address and phone, saved on the invoice when it is created.
- `S7-R1a` (SV-12309): Every invoice created after release saves its Bill To phone, including an invoice a customer pays for itself. Invoices created before release keep printing the customer's current phone.
- `S7-R2` (SV-12309): The Bill To's credit term, saved on the invoice, sets the due date.
- `S7-R3` (SV-12309): Pricing, tax, discounts, fees and shop supplies are the customer's; changing the Bill To never changes the total.
- `S7-R4` (SV-12309): The Bill To's "PO is required" applies to Customer PO: with it set and Customer PO empty, the invoice is refused with "Customer PO is required.", as today for the customer.
- `S7-R5` (SV-12309): The work order's "Over limit" badge (S7-R11) measures the Bill To's limit against everything the Bill To owes; it never blocks. No new warning appears at invoice creation.
- `S7-R5a` (SV-12309): New Work Order's over-limit and Credit Hold prompts check the customer's saved default Bill To when one is set, else the customer.
- `S7-R6` (SV-12309): If the Bill To is on Credit Hold, the Credit Hold banner reads M2 with a "Change Bill To" button (work orders: page header; part sales: Finance tab).
- `S7-R7` (SV-12309): "Change Bill To" opens and focuses the Customer card's Bill To field; on a phone it first opens the work order details.
- `S7-R8` (SV-12309): The Create Invoice action is disabled with M2 as its tooltip.
- `S7-R9` (SV-12309): If Create Invoice is reached anyway or the server refuses it, M2 shows as an error toast with a "Change Bill To" button, and no invoice is created.
- `S7-R10` (SV-12309): The server refuses an invoice for a Bill To on Credit Hold with M2, however the Credit Hold term is capitalized.
- `S7-R11` (SV-12309): The work order's Credit Hold and Over Limit badges describe the Bill To.
- `S7-N1` (SV-12309): The customer's own Credit Hold does not block when someone else is billed.
- `S7-N2` (SV-12309): When the customer pays for itself, Credit Hold reads and blocks exactly as today ("This customer is on Credit Hold!", "Cannot invoice this customer. Customer is on Credit Hold").
- `S7-N3` (SV-12309): Without permission to change the Bill To, M2 shows with no button.
- `S7-N4` (SV-12309): Once invoiced, the banner reads as today.
- `S7-E1` (SV-12309): Later changes to the Bill To's name, address or terms never change an existing invoice.

**Story 8 — Customer, Bill To and Remit Payment To on invoices and estimates (SV-12310)**

- `S8-R1` (SV-12310): The address row prints at most three blocks, in this order: Customer, Bill To, Ship To, Remit Payment To. Remit Payment To is always the rightmost block and never moves.
- `S8-R2` (SV-12310): When the Bill To differs from the customer, the first block is headed "Customer" and prints the customer's name and own address. The next block is headed "Bill To" and prints the Bill To (S7-R1).
- `S8-R3` (SV-12310): The Customer block prints the address line by line in the same format as the Bill To block: street, Address 2 when filled, then city, province or state and the postal or ZIP code. Missing parts drop out. With no address on file, it prints the name alone.
- `S8-R4` (SV-12310): The Customer block prints no phone and never repeats the unit, year, make or model; the asset table below prints them.
- `S8-R5` (SV-12310): Modern design: each block is its own white box with rounded corners and a thin gray border, side by side in one row. Remit Payment To prints only when the location has a Remit To set, as today.
- `S8-R6` (SV-12310): Legacy design: the Customer block prints top left, the Bill To in the middle and Remit Payment To on the right. Remit Payment To always prints, filled with the shop's own details when no Remit To is set, as today. On legacy documents and the batch invoice, when the row has three blocks, the middle block's text is centered; the left block stays left aligned and Remit Payment To stays right aligned.
- `S8-R7` (SV-12310): On every legacy document and batch invoice, the heading "Remit payment to" reads "Remit Payment To", whether or not a Bill To is used.
- `S8-R8` (SV-12310): The layout applies to the modern and legacy invoice and estimate, the part sale invoice and the batch invoice. The batch invoice shows Remit Payment To only when a Remit To is set.
- `S8-R9` (SV-12310): Ship To (a later release): when a document would need all four blocks, Ship To prints as a full-width banner under the row, on both designs, and Remit Payment To stays in the row. A Ship To whose address is the same as the Customer's or the Bill To's prints no block. In this release no document prints a Ship To.
- `S8-R10` (SV-12310): An invoice prints the customer name and address it was created with. A later change to that customer's name or address, or to the work order's customer, never changes an existing invoice (S7-E1). An estimate prints them as they are now.
- `S8-N1` (SV-12310): When the customer pays for itself, the address row is unchanged: a single "Bill To" block, and on the modern design the Bill To and Remit Payment To stay joined in one box with a divider, exactly as today.
- `S8-N2` (SV-12310): Invoices created before this release never print a Customer block.
- `S8-N3` (SV-12310): On the legacy design no existing block is moved, hidden or relabeled, apart from the heading in S8-R7.

**Story 9 — Invoice email to the Bill To (SV-12311)**

- `S9-R1` (SV-12311): The send window lists the Bill To's contacts.
- `S9-R2` (SV-12311): It pre-ticks the Bill To's contact whose Department is Billing that has an email address, else its first contact A to Z by name that has one. If no contact has an email address, nothing is pre-ticked.
- `S9-R3` (SV-12311): Staff can tick other contacts and type addresses, as today.
- `S9-R4` (SV-12311): "For Customer" attachments behave as today: sent only when staff tick the box, which starts unticked.
- `S9-R5` (SV-12311): While the Bill To's contacts load, the window shows a loading state, never the customer's contacts.
- `S9-N1` (SV-12311): When the customer pays for itself, the list and the pre-ticked contact are exactly today's.
- `S9-N2` (SV-12311): This release adds no control for setting a contact's Department; only contacts that already carry Billing are found by the first rule.

**Story 10 — Receivables follow the Bill To (SV-12312)**

- `S10-R1` (SV-12312): The invoice's receivable posts to the Bill To's account, on its Invoices tab, AR Aging and statements.
- `S10-R2` (SV-12312): A deposit is taken on the account of whoever is the Bill To when it is recorded.
- `S10-R3` (SV-12312): A credit for returned parts on a part sale goes to the Bill To.
- `S10-R4` (SV-12312): A payment settles only invoices owed by the paying customer; one payment can cover several of its invoices across customers.
- `S10-R5` (SV-12312): The server refuses a payment applied to another customer's invoice with M3.
- `S10-R6` (SV-12312): The Bill To's Invoices tab shows a "Customer" column naming the customer the work was for, as saved on the invoice when it was created.
- `S10-R7` (SV-12312): The column is blank on rows billed to this customer for its own work.
- `S10-R8` (SV-12312): A credit issued from an invoice created after release reduces the revenue of that invoice's customer.
- `S10-R9` (SV-12312): A payment can use only deposits and credits held by the paying customer; otherwise it is refused with M5. Payments recorded in AccountingHub and sent to ShopView are checked the same way, as today; a refused one goes back to AccountingHub as unavailable.
- `S10-N1` (SV-12312): The "Customer" column is hidden when no row on the tab, before any search, is billed for someone else.
- `S10-N2` (SV-12312): The customer's own Invoices tab does not list invoices billed to someone else, so they cannot be paid from its side.
- `S10-N3` (SV-12312): Payments and credits applied before this release are not re-checked.

**Story 11 — Reverse and invoice again (SV-12313)**

- `S11-R1` (SV-12313): Reverse works exactly as today: the invoice is removed and the work order goes back to Complete.
- `S11-R2` (SV-12313): After Reverse, the Bill To field unlocks and can be changed.
- `S11-R3` (SV-12313): Invoicing again bills the current Bill To with its current terms and PO rules.
- `S11-R4` (SV-12313): The re-issued invoice keeps the same invoice number.
- `S11-R5` (SV-12313): Reverse on a paid or partly paid invoice opens the "Warning" window. When the invoice is billed to someone else it reads M6; otherwise it reads, as today, "This invoice has been paid, please delete payment before reversing."
- `S11-R6` (SV-12313): The window has an "Open Payments" button beside "Close". It opens the Payments tab of the invoice's Bill To, which is the customer itself when it pays for itself. The window shows its buttons in capitals, as it does today.
- `S11-R7` (SV-12313): Users without View and Manage AP/AR Data, or without Customers view, see the message and "Close" only.
- `S11-N1` (SV-12313): With anything applied, Reverse is refused as today; staff reverse payments or deposits first.
- `S11-E1` (SV-12313): A deposit taken under the wrong Bill To must be reversed and taken again under the new Bill To (M1 says so).

**Story 12 — Deleting a customer that pays for others (SV-12314)**

- `S12-R1` (SV-12314): Deleting a customer that is another customer's saved default is refused, opening a "Delete Customer" window.
- `S12-R2` (SV-12314): The window shows the refusal message and each dependent customer as a link to its page.
- `S12-R3` (SV-12314): The window has "Cancel" and "Remove As Default Bill To" buttons.
- `S12-R4` (SV-12314): "Remove As Default Bill To" asks to confirm, in a window titled "Remove as default Bill To" with "Remove" and "Cancel".
- `S12-R5` (SV-12314): Confirming clears the saved default on every dependent customer; open work orders keep their Bill To.
- `S12-R6` (SV-12314): The user then deletes the customer again.
- `S12-R7` (SV-12314): A customer that is the Bill To on any work order or part sale cannot be deleted, with today's message "Company with a work order cannot be deleted."
- `S12-R8` (SV-12314): Today's delete refusals come first; the "Delete Customer" window shows only when being another customer's default is the only reason.
- `S12-N1` (SV-12314): Without 'Customers → Create & Edit' and 'View and Manage AP/AR Data', "Remove As Default Bill To" is hidden.

**Story 13 — Work Order Log (SV-12315)**

- `S13-R1` (SV-12315): Each Bill To change adds a "Bill To changed" entry on the work order or part sale log.
- `S13-R2` (SV-12315): The entry shows "Bill To" with the old and new customer, each as a link.
- `S13-R3` (SV-12315): A Change Customer that moves the Bill To other than simply with the customer adds the same entry.
- `S13-N1` (SV-12315): A plain Change Customer on a self-billed document adds only today's customer change entry.
- `S13-N2` (SV-12315): Without 'Customers → View', the names show without links.

**Story 14 — Asset Work Orders tab: whole history and Customer filter (SV-12316)**

- `S14-R1` (SV-12316): The tab lists every service work order on the asset at the current location, for every customer, in today's sort.
- `S14-R2` (SV-12316): A "Customer" filter chip sits beside Status, defaulting to "All customers".
- `S14-R3` (SV-12316): Its options are every customer on the asset's work orders, as customer or Bill To, A to Z.
- `S14-R4` (SV-12316): The filter is multi-select; a work order matches when a picked customer is its customer or its Bill To.
- `S14-R5` (SV-12316): With more than 8 options, the chip offers search ("Search customers").
- `S14-R6` (SV-12316): A "Bill To" column shows when any work order in the list, not only those loaded so far, bills someone else; it is blank on self-billed rows.
- `S14-R7` (SV-12316): The Customer filter resets when another asset is opened.
- `S14-N1` (SV-12316): When the Status filter includes Imported, the Customer filter is disabled and cleared.

**Story 15 — Internal and No Charge work orders (SV-12317)**

- `S15-R1` (SV-12317): Internal and No Charge work orders have no Bill To; the field is hidden.
- `S15-R2` (SV-12317): Converting to No Charge, or changing to an internal customer, resets the Bill To to the customer.
- `S15-R3` (SV-12317): Converting back to billable starts from the customer's saved default, else the customer.
- `S15-R4` (SV-12317): An internal customer is never offered or accepted as a Bill To.
- `S15-R5` (SV-12317): The customer alone decides whether a work order is internal; the Bill To never does.
- `S15-N1` (SV-12317): Until SV-11665 ships, every work order is billable and these rules have nothing to act on. _(Q8; written into the PRD's Story 15 dependency in v16 — Phase 9.)_

**Story 16 — Customer portal (SV-12318)**

- `S16-R1` (SV-12318): The Bill To's portal contacts see the invoice and can pay it.
- `S16-R2` (SV-12318): The customer's portal contacts see the invoice read-only, with "Billed to [Bill To]" where Pay would be.
- `S16-R3` (SV-12318): The "invoice created" email goes to the Bill To's portal contacts only.
- `S16-R4` (SV-12318): Paying several invoices at once includes only invoices the viewer's customer owes.
- `S16-R5` (SV-12318): The Bill To's contacts see only invoices that name their customer, not the customer's other jobs or assets.
- `S16-R6` (SV-12318): A deposit link remembers the Bill To the work order had when staff created it.
- `S16-R7` (SV-12318): If the work order's Bill To has changed since, paying the link is refused with G3 before any card is charged; no deposit is recorded.
- `S16-N1` (SV-12318): When the customer pays for itself, the portal is unchanged.
- `S16-E1` (SV-12318): If the Bill To changes in the few seconds between that check and the charge, the card is charged, ShopView refuses to record the deposit with G3, and the portal refunds the charge automatically. This window is accepted for this release.

**Story 17 — QuickBooks sync (SV-12319)**

- `S17-R1` (SV-12319): The invoice is sent to QuickBooks with the Bill To as its customer.
- `S17-R2` (SV-12319): A customer already linked to a QuickBooks customer always syncs to that one, whatever either is named.
- `S17-R3` (SV-12319): A customer with no link is matched to the QuickBooks customer with exactly the same name, and linked to it.
- `S17-R4` (SV-12319): If that QuickBooks customer is already linked to another ShopView customer, an invoice billed to someone else is not sent and appears on the Unexported report with Q1.
- `S17-R4a` (SV-12319): Every other document sent to QuickBooks for that customer (an invoice billed to its own customer, payments, deposits, credits, refunds) syncs exactly as today. Changing that for every document is a separate change (SV-13226).
- `S17-R5` (SV-12319): Reverse deletes the QuickBooks invoice, and the re-issued invoice is sent as new, as today.
- `S17-N1` (SV-12319): If QuickBooks is not connected, nothing is sent and invoicing works as without the integration.
- `S17-N2` (SV-12319): Invoices created before this release are not re-sent.

**Story 18 — AccountingHub (SV-12320)**

- `S18-R1` (SV-12320): The invoice reaches AccountingHub with the Bill To as its customer.
- `S18-R2` (SV-12320): What AccountingHub receives keeps its current format; on an invoice billed to someone else, the customer it names is the Bill To. The tech plan confirms AccountingHub creates or finds the Bill To from that customer.
- `S18-R3` (SV-12320): AccountingHub AR, aging and balances therefore group by the Bill To.
- `S18-R4` (SV-12320): Reverse keeps the reversal record in AccountingHub and the re-issued invoice arrives as a new event, as today.
- `S18-R5` (SV-12320): Payments, deposits and credits arrive under the Bill To's account.
- `S18-N1` (SV-12320): When the customer pays for itself, AccountingHub receives what it receives today.

**Story 19 — IBS, invoice export and Public API (SV-12321)**

- `S19-R1` (SV-12321): IBS uses the Bill To's IBS account: its remit-to, approval and batch.
- `S19-R1a` (SV-12321): An estimate prints the current Bill To's IBS remit-to, matching the invoice it will become.
- `S19-R2` (SV-12321): The Bill To's IBS number is saved on the invoice when it is created, blank when the Bill To has none.
- `S19-R3` (SV-12321): The remit-to, the "(IBS#: [number])" after the Bill To's name and the IBS batch read the saved number.
- `S19-R4` (SV-12321): If the Bill To has no IBS account, the invoice does not go through IBS, even if the customer has one.
- `S19-R5` (SV-12321): In the invoice CSV export, "Customer" is the Bill To's current name and "Terms" is the term saved on the invoice.
- `S19-R6` (SV-12321): The export's last column, "Service Customer", names the customer the work was for when someone else is billed, using the name saved on the invoice, as the Invoices tab does (S10-R6).
- `S19-R7` (SV-12321): The Public API adds the Bill To to work orders and invoices. The customer fields keep identifying the customer the work was for; the invoice's existing "bill_to" block names the Bill To, as the printed invoice does. The per-customer invoice list stays by the customer the work was for; a payer's invoices are listed with the Bill To filter (S19-R8).
- `S19-R8` (SV-12321): The Public API work order and invoice lists accept an optional Bill To filter; a malformed id returns an error.
- `S19-R9` (SV-12321): The Public API changelog announces the addition.
- `S19-R10` (SV-12321): Creating an invoice through the Public API for a Bill To on Credit Hold is refused.
- `S19-N1` (SV-12321): "Service Customer" is blank when the invoice bills its own customer.
- `S19-N2` (SV-12321): Invoices created before this release export exactly as before.
- `S19-N3` (SV-12321): The Public API cannot set a Bill To or read a saved default.
- `S19-N4` (SV-12321): A later change to the Bill To's IBS account never changes an existing invoice; invoices created before this release read the current account.

### Non-functional requirements

| ID | Requirement | Origin |
|---|---|---|
| NFR-001 | Every new read and write is tenant-scoped: organization for customers/defaults/options, workplace for work orders; every id from a request (Bill To, default, filter ids) is resolved scoped (`MapEntity IN_CURRENT_*` / `MapId` + scoped lookup) — a foreign id is a 404, never a cross-tenant read | analysis |
| NFR-002 | Every new list is bounded and indexed: Bill To options ≤ 50 A–Z on `c__organization_id_name_idx`; Pays-for on new `c__organization_id_default_bill_to_company_id_idx`; asset customer options and `has_bill_to_rows` scoped by `vehicle_id` + workplace; OR filter refused without `vehicle_id` (D16). **Exception:** the Pays-for list and the msg D8 names are full lists (the PRD wants all of them, scrolling), bounded by one organization's customers and served by the index | analysis |
| NFR-003 | Schema changes are additive, nullable, no backfill, no FK, `ALGORITHM=INSTANT`; the previous release keeps working on the migrated schema and on rows the new code writes (§8), including the three whole-row (`t.*`) readers that would 500 on a raw BINARY(16) value (D22, Phase 0) | AGENTS.md rollback rule |
| NFR-004 | Bill To change, invoice creation, deposit creation and Change Customer serialize on the work-order row lock (WO → account order) so S5-E1/E2 and invoice-vs-change races resolve deterministically | analysis |
| NFR-005 | Authorization is enforced on the server for every new endpoint: default Bill To needs Customers Create & Edit **and** View and Manage AP/AR (new voter, D6); WO Bill To change needs WO Create & Edit (WO) or Part sales / WO Create & Edit (part sale); options/reads need the matching view permission | PRD §4 Permissions + analysis |
| NFR-006 | Every user-facing refusal is HTTP 400 or 409 (the SPA never toasts 422); coded errors use the existing `CodedError` envelope (D12). **Exception:** msg G3 on the portal deposit endpoints is 422, because the caller is the portal app, not the SPA | analysis (FE interceptor) |
| NFR-007 | `bill_to_company_id == company_id` (possible after a rollback) is always read as "self" (`NULLIF`) | analysis (rollback) |
| NFR-008 | AccountingHub contract: `invoice_created` stays v3; schema prose documents that `customer` is the Bill To; contracts package PATCH bump | AGENTS.md contracts rule + D5 |

### Clarifications & PRD comment outcomes

| Question | Asked via | Answer |
|---|---|---|
| Intake: anything the PRD won't say? | intake | "Nothing to add — plan as written." Product questions go to the PRD, engineering questions to the developer. |
| Q1 Plan basis: finish the existing `SV-12289-bill-to` branch or plan from scratch? | user | From scratch on develop; the branch is a demo build (D1). |
| Q7 Delivery shape | user | One branch, one commit per phase, one PR; ships whole (D11). |
| Q2 QuickBooks msg Q1 scope (S17-R4) — today a same-name QB customer linked to another SV customer is posted to with warning EQB094 | Confluence comment (round 1) | **Answered 2026-11-24 (Chris Ward): the alternative.** Refuse only invoices billed to someone else; everything else as today. General fix split out to SV-13226 (D17). |
| Q3 "Over Credit warning" (S7-R5) + New Work Order prompts | Confluence comment | Answered 2026-11-24: OK as proposed — "Over limit" badge measures the Bill To, no new invoice-time warning; New WO prompts check the saved default Bill To when set, else the customer. |
| Q4 Billing contact (S9-R2) | Confluence comment | Answered 2026-11-24: OK — Department = Billing; no new control. |
| Q5 Saved phone on every new invoice (S7-R1) | Confluence comment | Answered 2026-11-24: OK — every post-release invoice saves the phone, self-billed included; older invoices print the current phone. |
| Q6 Estimate IBS remit-to + CSV names (S19) | Confluence comment | Answered 2026-11-24: OK to both — estimate uses the current Bill To's IBS; CSV "Customer" = Bill To current name, "Service Customer" = saved name. |
| Q8 Story 15 sequencing (Internal WOs SV-11665 not on develop) | Confluence comment (rerouted to Product by the developer) | Answered 2026-11-24: OK — ships with Bill To if SV-11665 is on develop by then; else deferred to ship with or right after it, and Bill To ships without it. |
| Q9 Change Customer on an invoiced WO billed to the old customer's default (S6-R1 vs S6-N1) | Confluence comment (added as point 7 by edit, 2026-11-24) | Answered 2026-11-24: OK — Story 6 rules apply in every status; the invoice itself never changes. |
| Q10 Portal deposit link: Bill To changed in the seconds between the pre-charge check and the charge (S16-R7, msg G3) | Confluence reply (follow-up) | Answered 2026-11-24 (Chris Ward): OK, window accepted; written into the PRD as S16-E1 (v17); Story 16 release dependency now lists S16-R6. Authorize-then-capture is a portal follow-up. |
| Q11 QuickBooks payment for a bill-to invoice held on Unexported (S17-R4 vs S17-R4a). Payment sync finds the QuickBooks customer by name (`Phase2PaymentBuilder` / `LegacyPaymentBuilder` `getOneByName`) and skips invoices missing from QuickBooks. So the payment posts **unapplied to the same-name QuickBooks customer that is linked to another ShopView customer**: the money lands exactly where msg Q1 refused the invoice | Confluence comment (to post, rev 4) | **Open.** Options: (a) accept, as S17-R4a reads ("payments … sync exactly as today"), and document it beside msg Q1; (b) also hold the payment on the Unexported report while its invoice is held for msg Q1, and send it once the invoice goes. Engineering leans (b): QuickBooks would otherwise carry cash on the wrong customer. Phase 6's QuickBooks rows wait for the answer |
| Q12 Locked Bill To field on an Invoiced work order whose Bill To moved after Change Customer (S5-R1 vs S6-N1 + Q9): which name does the field show? | Confluence comment (FYI, posted with Q11) | **Carried as assumption (D23):** while Invoiced, the field shows the invoice's Bill To, which is who msg M4 ("Reverse the invoice to change who's billed") describes. After Reverse it shows the work order's Bill To, which invoicing again bills (S6-N1). Product can overrule in its reply |
| FYI (no answer needed): Public API invoice create is disabled today; Reverse auto-voids open credits; Change Customer contact-only change becomes allowed; New Customer has no Credit Terms/Limit/Sales Rep; AccountingHub `firstOrCreate` confirmed | Confluence comment | Confirmed 2026-11-24: "FYIs all fine as stated." |
| PRD review Accepted 1 — AccountingHub keeps format; customer = Bill To | prd-review | Accepted by Product 2026-11-19; confirmed in code (hub `firstOrCreate` by `shopview_id`) |
| Accepted 2 — Bill To ships alone; Credit Terms (SV-11638) / Split Reps (SV-10890) separate | prd-review | Accepted |
| Accepted 3 — Public API `bill_to` names the Bill To; per-customer list stays by customer | prd-review | Accepted |
| Accepted 4 — Customer block shows whenever Bill To is a different customer, even same name | prd-review | Accepted (by id, not name) |
| Accepted 5 — Invoices tab "Customer" column uses saved name | prd-review | Accepted |
| Accepted 6 — "PO is required" checked on Create Invoice as today | prd-review | Accepted |
| Accepted 7 — reversed old-style deposits never lock or count in M1 | prd-review | Accepted (non-reversed legacy deposits DO count — D15) |
| Accepted 8 — asset "Bill To" column decided on whole list | prd-review | Accepted |
| Accepted 9 — error states (standard toast; field keeps list; chip "All customers"; Pays for closes) | prd-review | Accepted |
| Accepted 10 — email pre-tick order | prd-review | Accepted ("Billing" = Department = Billing, Q4) |
| Accepted 11 — AccountingHub payments checked for M5 as today | prd-review | Accepted (subclassed errors keep `RefusalMapper`) |
| Accepted 12 — "Remove As Default Bill To" label; Reverse Warning capitals | prd-review | Accepted |

### Additions (not in the PRD)

None. The plan covers the PRD plus Product's recorded answers only. Checked against the scope rule on 2026-11-24: D6 (server-side AP/AR check) is authorization on the new paths; D18's self-billed side effect is how S10-R4/S10-R5 are built (a payment on an invoice lands on the account that owes it, otherwise M3 would refuse it); the SV-12051 follow-up tickets are the repo's legacy-code rule. None of these is an addition. Rev 4 additions were checked the same way on 2026-11-27, and none is an addition:
- D21 is how S10-R9 ("a payment can use only deposits and credits held by the paying customer") applies to auto-applied deposits.
- D22 keeps NFR-003 (the rollback rule).
- D23 reads S5-R1 through msg M4's own text (Q12 FYI).

## 2. Architecture Overview

```
                 ┌──────────── customer (company) ─────────────┐
                 │ default_bill_to_company_id ──► payer company │   (Story 1/2, one hop, applied at create)
                 └──────────────────────────────────────────────┘
work_order ── company_id (customer: asset, history, pricing, tax, revenue)
   │       └─ bill_to_company_id  (NULL = customer pays)  ──► receivable company
   │                                                        (terms, credit limit/hold, PO rule, deposits,
   │                                                         payments, credits, QB, IBS, portal Pay, email)
   ▼ create invoice (under WO row lock)
invoice ── company_id (service customer, unchanged)
        ├─ customer_company_* snapshot = Bill To (name/address/terms)  ← printed "Bill To", Public API bill_to
        ├─ bill_to_company_id (NULL = self) + service_customer_* snapshot (only when someone else pays)
        ├─ bill_to_telephone, bill_to_ibs (saved; NULL on pre-release invoices → live)
        └─ customer_transaction on the Bill To's customer_account
               ├─ AccountingHub invoice_created.customer = Bill To (v3, unchanged format)
               ├─ QuickBooks invoice customer = Bill To
               ├─ IBS account = saved Bill To IBS
               └─ portal: Bill To contacts pay, customer contacts read-only
```

The one concept every path uses: `WorkOrder::getReceivableCompanyId()` / `Invoice::getReceivableCompanyId()` = Bill To if set, else the customer. Every receivable path switches from `company_id` to it; every revenue/pricing/history path keeps `company_id`. Other bounded contexts reach Bill To data only through published query ports.

## 3. Technical Decisions

- **D1 (user):** Plan from scratch on develop. The `SV-12289-bill-to` branch is a demo build, not used even as reference.
- **D2 (agent):** `work_order.bill_to_company_id` nullable, **NULL = the customer pays for itself**. No backfill (PRD "Nothing is migrated"). Self-billed documents stay self-billed across Change Customer for free (S6-N1). Setting it equal to the customer stores NULL.
- **D3 (agent):** The invoice's existing `customer_company_*` snapshot holds the **Bill To**, so the printed Bill To block, Public API `bill_to`, and the previous release on rollback are all correct without changes. `invoice.company_id` stays the service customer. New nullable `bill_to_company_id` + `service_customer_company_*` snapshot (only when billed to someone else → S8-N2 for free). Side effect handled: Sales by Customer / Sales by Representative read `customer_company_name` as the customer's label and switch to `COALESCE(service_customer_company_name, customer_company_name)`. Rev 4 (verified 2026-11-27): these two are the only SQL readers that use it as the customer; revenue, tax, technician and service-advisor reports key on `i.company_id`. There is one more UI reader. The asset Invoices tab "Customer" column (`app/src/components/ts/customers/VehicleInvoices.vue` `customerName`) falls back to `customer_company_name`. It reads `service_customer_company_name` first (Phase 4), so the column keeps naming the customer the work was for.
- **D4 (agent):** `company.default_bill_to_company_id` nullable + `(organization_id, default_bill_to_company_id)` index.
- **D5 (agent):** AccountingHub needs no change: hub `ReadsCorePayload::upsertCustomerSnapshot()` does `Customer::firstOrCreate(['shopview_id' => customer.id])` for invoice, payment, deposit, credit, refund events. `invoice_created` stays v3; README prose + `tools/accounting-contracts.sh manifest` + a PATCH bump from develop's version at merge time (1.24.0 → 1.24.1 as of 2026-11-27). The hub's `firstOrCreate` was re-verified on hub `main` on 2026-11-27.
- **D6 (agent):** New voter attribute `CustomerPermission::MANAGE_DEFAULT_BILL_TO` (Customers Create & Edit AND View and Manage AP/AR) enforced on the server; today AP/AR gating is FE-only.
- **D7 (agent):** New reads are small, bounded, indexed and often read right after a write → **writer**. Existing reader classes (Public API repositories, Sales by Customer/Rep) stay reader.
- **D8 (agent):** A credit memo issued from an invoice must sit on the account of that invoice's receivable customer (compared by customer, so cross-location credit still works); revenue of such credits on post-release invoices goes to the origin invoice's service customer (S10-R8).
- **D9 (agent):** Asset tab reuses shared `GET /api/work-orders` with a new `customer_or_bill_to_company_id[]` filter; `has_bill_to_rows` computed over the whole filtered list server-side; the Customer chip is local state (not saved to the account) so it resets per asset.
- **D10 (agent):** Portal: core adds `billTo {id,name}` to portal invoice and work-order resources, `billToCompanyId` to the `invoice.created` webhook, OR-visibility in `forCompaniesIds()`, and msg G3 on portal deposit create via an optional `bill_to_company_id` (backstop) plus a pre-charge check endpoint (D19). **Rev 4: the portal app (`shopview-portal`) reads core MySQL directly, and it finds a user's invoices by `invoice.company_id`.** The queries are `app/Services/Core/InvoicesService.php` `applyFilters`, `userCanSeeTheInvoice`, `getDistinctCustomers` and `getCustomerEmailForFetchingInvoice`, plus `OverdueInvoiceLookupService`. So core's `forCompaniesIds()` alone does not deliver S16-R1/R5: without portal changes, the Bill To's contacts would not see the invoice.

The portal app therefore ships:
- Bill To visibility in those queries: `invoice.company_id IN (:ids) OR invoice.bill_to_company_id IN (:ids)` (S16-R1, S16-R5).
- Read-only view for the customer's contacts (S16-R2).
- The `invoice.created` email sent from `billToCompanyId` (S16-R3, `app/Jobs/Webhook/HandleInvoiceCreated.php`).
- Pay-several limited to what the viewer's customer owes (S16-R4).
- The deposit-link memory (S16-R6).
- The pre-charge check call (S16-R7).

Portal payments already post by the invoice's `customerAccountId`, so they land on the Bill To's account with no change.

The PRD's Story 16 release-dependency line lists only S16-R2..R4 and S16-R6. Confirm the widened list with the portal owner before release, and mention it to Product as an FYI.

The new BINARY(16) columns are also a portal exposure of the SV-9682 kind: its `CoreBaseModel` converts only named uuid columns. The portal owner confirms that nothing serializes whole `invoice` / `work_order` / `company` rows. It survived SV-9682's `updated_by`, so this is expected to hold.
- **D11 (user):** One branch, one commit per phase, one PR; ships whole in one feature release; no feature flag (PRD).
- **D12 (agent):** Coded errors use the existing `Shared/Domain/Error/CodedError` envelope `{"errors":[{"<code>":"<message>"}]}`, lowerCamelCase: `billToLockedInvoiced`, `billToLockedDeposits`, `billToCreditHold`, `customerIsDefaultBillTo`. FE branches on the key.
- **D13 (agent):** The msg D8 409 carries the message only (`ApiErrorHandler` has no extra-data slot); the FE loads dependent links from `GET customers/{id}/pays-for`.
- **D14 (agent):** New endpoint responses are camelCase (api-standards); fields added to existing snake_case payloads follow those payloads.
- **D15 (agent):** Non-reversed legacy (`customer_deposit`) deposits lock the Bill To and are counted in M1 **with amount and payer** (PRD S5-R7 + accepted item 7). Achieved by one read-only fragment added to `DoomedTableWriteSurfaceTest::ALLOWLIST` with a justification comment. Rejected: a generic M1 without amount (needs new Product copy). Rev 4 note: the `ALLOWLIST` docblock says not to add entries to silence a new reference. The read-only precedent is SV-9866. Cite it in the justification comment and expect reviewer questions.
- **D16 (agent):** The OR filter on the shared listing is refused (400) without `vehicle_id` — it can't use `wo__workplace_type_company_id_idx` and is only meant for the asset tab.
- **D17 (Product, Q2):** The QuickBooks msg Q1 refusal applies **only to invoices billed to someone else** (`invoice.bill_to_company_id` set). `ExternalCustomerResolver` gets an opt-in flag `refuseForeignNameMatch`, passed only by `InvoiceCreateSyncService` for such invoices. Every other caller — self-billed invoices, payments, deposits, credits, refunds — keeps today's post-with-EQB094-warning path unchanged. The general same-name problem is SV-13226, a separate release.

**Payments (rev 4, Q11 open):** payment sync never goes through the resolver.
- It finds the QuickBooks customer by name (`Phase2PaymentBuilder:151`, `LegacyPaymentBuilder:129`).
- It skips statements whose invoice is not in QuickBooks (`generateLines` ~:480).

So a payment on a held bill-to invoice posts unapplied to the same-name customer. Phase 6 implements whatever Product answers in Q11.
- **D18 (agent, from the audit):** Once a document is invoiced, every receivable read uses the **invoice's** receivable, `COALESCE(i.bill_to_company_id, i.company_id)` / `Invoice::getReceivableCompanyId()`, never the work order's current Bill To. Change Customer on an invoiced service work order is allowed (only part sales are locked, `assertPartSaleCustomerAndAssetUnlocked`) and under Q9 can move `wo.bill_to_company_id`, so the work order no longer names who owes the invoice. Applies to: WO details `customer_account_id` / `balance` / `credit_limit` / `is_over_limit` / `company_ibs` and `bill_to_deposit_lock` when an active invoice exists; deposit create and the deposit check (gateway deposits are accepted on `INVOICED` work orders, `CreateCommandHandler::VALID_STATUSES_FOR_GATEWAY_DEPOSIT`); `Invoice.vue` payment `accountId` (from `invoice.customer_transaction.customer_account_id`) / `companyId` (from the new never-null `receivable_company_id` in the invoice payload) and IBS lookup; QuickBooks invoice sync; AccountingHub `invoice_created`. Side effect: the same path today sends a self-billed invoice's payment to the *new* customer's account after Change Customer; this fixes that too (no new behavior beyond paying the account the invoice sits on).
- **D19 (agent, from the audit):** S16-R7 "refused before any card is charged": core adds `POST /api/external/customer-portal/deposits/check {work_order_id, bill_to_company_id}` → 200, or 422 msg G3 when the work order's current receivable differs. Same validator as deposit create, no lock, no write. The portal calls it right before charging; deposit create keeps the same check under the row lock as the backstop, as the PRD's Story 16 release dependency also asks ("ShopView also refuses to record such a deposit with G3"). Residual window accepted by Product as PRD S16-E1 (Q10): the card is charged, the record is refused with msg G3 and the portal refunds automatically; authorize-then-capture is a portal follow-up. Both endpoints answer every refusal, including an unknown or foreign work order, with 422, like `CreateDepositController` does today (`DomainError` → 422).
- **D20 (agent, from the audit):** No new "Bill To changed, reload" refusal at invoice creation. The PRD has no copy for it, and none is needed: under the work-order row lock the guard re-runs on the **current** Bill To (Credit Hold → msg M2, PO rule), and the invoice is built for that Bill To. A stale page simply invoices the current Bill To, which the refreshed page then shows.

**Rev 4 (lock):** today, `CreateInvoiceCommandHandler` reads the account to lock *before* the work-order lock (`findExistingAccountIdForInvoice`, :131-143). For exactly that reason it refuses a customer change after the refresh (:147-149). With the Bill To:
- After `refresh()` under the work-order lock, the handler re-reads the receivable.
- If the receivable moved, it locks the **current** receivable's account before reading or writing it. The lock order stays work order → account (NFR-004).
- The customer-changed refusal stays as today.
- **D21 (agent, rev 4):** Deposit auto-apply draws only deposits on the invoice's own account.
  - **Today:** `AutoApplyDepositsService` (~:125) takes every active deposit on the work order. `DepositRepository::findActiveByWorkOrderId` filters by work order, location and status only. Each `DepositApplication` is written with the deposit's own account.
  - **Risk:** a deposit held by one payer could settle another payer's invoice. That happens after a rollback, and in this release via Invoiced → Change Customer (Q9) → gateway deposit on the invoice's receivable (D18) → Reverse → invoice again to the new Bill To.
  - **Fix:** filter by the invoice's `customer_account_id`. Deposits on any other account stay HELD, and the msg M1 lock already shows them (S5-R4, S10-R9).
  - **Effect today:** none for a work order whose deposits all sit on one account.
- **D22 (agent, rev 4 — needs your OK because it adds a PR to D11):** the new BINARY(16) columns break the three handlers that `SELECT t.*` on their tables and hand-convert a fixed list of uuid columns:
  - the Customers list: `api/src/Customer/Customers/Application/Listing/ListingQueryHandler.php:63`, `c.*` picks up `company.default_bill_to_company_id`
  - the asset Invoices tab: `api/src/VehicleService/Vehicles/Application/HTTP/ListVehicleInvoices/ListingQueryHandler.php:70`, `i.*` picks up `invoice.bill_to_company_id`
  - the contact view: `api/src/Customer/Contacts/Application/View/ViewQueryHandler.php:164`, `inv.*`

  A raw 16-byte value makes `JsonResponse::setData()` throw (500), only on rows where the value is set. This is the SV-9682 class documented in `api/src/Shared/Domain/Aggregate/AuditStampColumns.php`. The feature release can strip them itself, but **the previous release cannot**: after a rollback, any customers page, asset invoice list or contact invoice list holding a Bill To row returns 500 (NFR-003).

  Fix (Phase 0): a separate small PR, released **one release before** Bill To, adds the two column names to those `AuditStampColumns::strip(...)` calls. Stripping a column that doesn't exist yet is a no-op. The alternative is to fold it into the feature PR and accept the rollback gap in §8. The rollback rule makes the prep release the default.
- **D23 (agent, rev 4; Q12 FYI):** while a work order or part sale is Invoiced, the details' `bill_to_company_id` / `bill_to_company_name` describe the **active invoice's** Bill To, like the receivable fields in D18 (NULL = self). The locked field then names who the invoice bills, which is what msg M4 says. Once the invoice is reversed, the field shows the work order's Bill To again (S6-N1). The audit log and Change Customer keep using the work order's own value.
- **No new dependencies.**

## 4. Database Changes

### New / modified tables

Three migrations, one per table, each created with `bin/console doctrine:migrations:generate` (real timestamp — never hand-pick a version). All columns nullable, appended, `ALGORITHM=INSTANT`; indexes `ALGORITHM=INPLACE, LOCK=NONE`. **No foreign keys** (a RESTRICT FK would make the previous release's customer delete 500 on rollback; `work_order.company_id` has no FK either) → nothing in `MANUALLY_MANAGED_FOREIGN_KEYS`.

```sql
-- Illustrative shape only, NOT the migration to copy-paste
ALTER TABLE work_order
  ADD COLUMN bill_to_company_id BINARY(16) NULL, ALGORITHM=INSTANT;
CREATE INDEX wo__organization_id_bill_to_company_id_idx ON work_order (organization_id, bill_to_company_id);

ALTER TABLE company
  ADD COLUMN default_bill_to_company_id BINARY(16) NULL, ALGORITHM=INSTANT;
CREATE INDEX c__organization_id_default_bill_to_company_id_idx ON company (organization_id, default_bill_to_company_id);

ALTER TABLE invoice
  ADD COLUMN bill_to_company_id BINARY(16) NULL,
  ADD COLUMN service_customer_company_name VARCHAR(255) NULL,
  ADD COLUMN service_customer_company_address_1 VARCHAR(255) NULL,
  ADD COLUMN service_customer_company_address_2 VARCHAR(255) NULL,
  ADD COLUMN service_customer_company_city VARCHAR(255) NULL,
  ADD COLUMN service_customer_company_state_or_province VARCHAR(255) NULL,
  ADD COLUMN service_customer_company_postal_code VARCHAR(255) NULL,
  ADD COLUMN bill_to_telephone VARCHAR(50) NULL,
  ADD COLUMN bill_to_ibs VARCHAR(255) NULL, ALGORITHM=INSTANT;
CREATE INDEX inv__organization_id_bill_to_company_id_idx ON invoice (organization_id, bill_to_company_id);
```

Doctrine mappings:
- `api/src/VehicleService/WorkOrders/Infrastructure/Doctrine/WorkOrder.orm.xml` — `<field name="billToCompanyId" column="bill_to_company_id" type="binary_uuid" nullable="true"/>` (plain `?Uuid`, same pattern as `authorizerContactId`) + index.
- `api/src/Customer/Customers/Infrastructure/Doctrine/Company.orm.xml` — `defaultBillToCompanyId` + index.
- `api/src/Invoicing/Invoice/Infrastructure/Doctrine/Invoice.orm.xml` — plain fields on `Invoice` (no nullable embeddable exists in the codebase); new VO `api/src/Invoicing/Invoice/Domain/ServiceCustomerSnapshot.php` built from the six columns (`Invoice::getServiceCustomer(): ?ServiceCustomerSnapshot`, null when name is NULL). Add a mapping comment on `api/src/Invoicing/Invoice/Infrastructure/Doctrine/Customer.orm.xml` that `customer_company_*` is the Bill To.

> ⚠️ Migrations are written **by hand** and verified as a no-op with `bin/console doctrine:migrations:diff --allow-empty-diff` ("No changes detected"). DBAL's schema tools choke on functional/expression indexes in this repo, so the real migration is produced by the implementer against the live schema. Hand-authored FKs must be registered in `MANUALLY_MANAGED_FOREIGN_KEYS` (none here). The plan never picks a migration version: the implementer creates the file with `bin/console doctrine:migrations:generate`, which stamps the real time — a hand-picked round version like `…120000` collides with other branches. See `api/.claude/reference/database.md`.

### Data migrations

None. Existing work orders/part sales/invoices have NULL Bill To = the customer pays (PRD "Release day"). `bill_to_telephone`/`bill_to_ibs` are NULL on pre-release invoices and those keep reading the live values (S19-N4). Nothing is derived/denormalized beyond the invoice-time snapshots, which are written once at invoice creation and never maintained afterwards (S7-E1, S8-R10).

## 5. API Changes

### New endpoints

| Method & path | Request | Response | Auth | Bounds / errors |
|---|---|---|---|---|
| `POST /api/customers/{id}/default-bill-to` | `{default_bill_to_company_id: uuid\|null}` | 200 `{data:[]}` | `MANAGE_DEFAULT_BILL_TO` | 404 foreign id; 400 msg D3 / "Counter Sale always bills itself." |
| `GET /api/customers/{id}/pays-for` | — | `{collection:[{id,name}]}` A–Z | Customers View | org-scoped, index `c__organization_id_default_bill_to_company_id_idx` |
| `POST /api/customers/{id}/remove-as-default-bill-to` | — | `{clearedCount}` | `MANAGE_DEFAULT_BILL_TO` | one org-scoped UPDATE |
| `GET /api/customers/bill-to-options?search=&exclude_company_id=` | — | `{collection:[{id,name}]}` | WO / Part sales / Customers Create & Edit | org, `is_system_default = 0`, `LIMIT 50`, `ORDER BY name`; (internal customers excluded once SV-11665 lands) |
| `POST /api/work-orders/change-bill-to` | `{work_order_id, bill_to_company_id: uuid\|null}` | 200 `{data:[]}` | WO: EDIT_WORK_ORDER; part sale: EDIT_PART_SALE or EDIT_WORK_ORDER | 409 `billToLockedInvoiced` (M4) / `billToLockedDeposits` (M1); 400 msg D3; 404 foreign id |
| `GET /api/work-orders/{id}/authorizer-options` | — | `[{id,firstName,lastName,companyId,companyName}]` customer's then Bill To's | WO/part sale view | ≤ 2 companies' authorizer contacts |
| `GET /api/vehicles/{id}/work-order-customer-options` | — | `[{value,label}]` A–Z | WO view | `vehicle_id` + workplace, UNION customer / Bill To |
| `POST /api/external/customer-portal/deposits/check` | `{work_order_id, bill_to_company_id}` | 200 `{data:[]}` | same portal auth as deposit create | 422 msg G3 on mismatch; 422 for unknown/foreign work order (as deposit create); no lock, no write (D19) |

### Modified endpoints

- `GET /api/work-orders/view/{id}` (WO + part sale details): add `bill_to_company_id`, `bill_to_company_name` (null = self), `bill_to_deposit_lock {total_cents, deposit_count, holder_count, holder_company_name|null, largest_holder_company_id}|null` (open docs only), `authorizer_company_name`; **`customer_account_id`, `balance`, `credit_limit`, `credit_term`, `customer_require_po`, `company_ibs`, `is_over_limit` now describe the Bill To** — the invoice's receivable once an active invoice exists (D18), else the work order's Bill To. History snapshot carries the new fields. While Invoiced, `bill_to_company_id` / `bill_to_company_name` also describe the invoice's Bill To (D23).
- `GET /api/work-orders` (shared listing): filter `customer_or_bill_to_company_id: uuid[]` (requires `vehicle_id`, D16; malformed → 400); rows `billToCompanyName`; response `has_bill_to_rows` (only with `vehicle_id`).
- `GET /api/customers/view/{id}`: add `default_bill_to_company_id`, `default_bill_to_company_name`, `pays_for_count`, `is_system_default`.
- Customer create / change: optional `default_bill_to_company_id` (missing key = unchanged; `null` = clear; present without `MANAGE_DEFAULT_BILL_TO` → 403). Same transaction as the customer save (S2-R5).
- Customer delete: new refusals — Bill To on any WO → today's 400 "Company with a work order cannot be deleted."; another customer's default (only remaining reason) → 409 `customerIsDefaultBillTo` (msg D8 text).
- Invoice payload (`invoiceQueryOptions`): add `bill_to_company_id`, `bill_to_company_name` (null = self / pre-release) and `receivable_company_id` (never null: `COALESCE(i.bill_to_company_id, i.company_id)`, D18).
- Unpaid transactions (customer Invoices tab): rows `service_customer_name|null`; response `has_service_customer_rows` (ignores search, follows Open only).
- Create invoice: Bill To on Credit Hold → 400 `billToCreditHold` (M2); self-billed refusals unchanged; the guard re-runs under the row lock on the current Bill To (D20, no new message). If the receivable moved between the pre-lock read and the lock, the current receivable's account is locked before use (D20 rev 4). Auto-apply draws only the invoice account's deposits (D21).
- Change Customer: deposit block only when the effective Bill To changes (today's message).
- Create customer payment: M3 / M5 messages (400) replacing the generic texts when the cause is another customer's document.
- Portal (`/api/external/customer-portal/*`): invoice + work-order resources gain `billTo {id,name}`; `invoice.created` webhook gains `billToCompanyId`; new `POST /api/external/customer-portal/deposits/check` (pre-charge, D19); deposit create accepts optional `bill_to_company_id` → 422 msg G3 to the portal app on mismatch (backstop).
- Public API v1: `WorkOrderOutputDto`, `InvoiceOutputDto` gain `bill_to_company_id` (effective, never null); work-order and invoice lists accept `bill_to_company_id` filter (malformed → 400); changelog entry; `bill_to` block now names the Bill To (D3); per-customer invoice list unchanged.
- Whole-row readers (D22): `GET /api/customers` (listing), `GET /api/vehicle/invoices/{vehicleId}` and the contact view strip `default_bill_to_company_id` / `bill_to_company_id` (Phase 0 prep PR). Their response shape is unchanged. The vehicle invoices rows also carry `service_customer_company_name` (text, already in `i.*`), which the asset Invoices tab reads (D3).

## 6. Implementation Phases

Execution rule: one branch, one commit per phase (D11). BE and FE of a phase are dispatched together (`be-implementer` + `fe-implementer` in parallel) and verified together. Error copy is taken verbatim from PRD §8.

---

### Phase 0: Rollback prep — separate PR, released one release before Bill To (D22, needs your OK)
**Implements:** NFR-003 (the previous release keeps working on rows the new code writes)
**Depends on:** Nothing. Merge it and let it reach production in an earlier release than the feature PR. D11 stays one PR for the feature itself.

| File | Action | Description |
|---|---|---|
| `api/src/Customer/Customers/Application/Listing/ListingQueryHandler.php` (~:110) | Modify | `AuditStampColumns::strip($element)` → pass the full list explicitly: `created_by`, `updated_by`, `default_bill_to_company_id` |
| `api/src/VehicleService/Vehicles/Application/HTTP/ListVehicleInvoices/ListingQueryHandler.php` (~:113) | Modify | strip `updated_by`, `bill_to_company_id` |
| `api/src/Customer/Contacts/Application/View/ViewQueryHandler.php` (~:180) | Modify | strip `updated_by`, `bill_to_company_id` |

At each call, a comment names Bill To (SV-12289) and says the column arrives in the next release. Responses are unchanged until then, so the existing tests cover it. The functional tests with real Bill To rows land in the feature PR (Phase 8).

**Verification:** static gates on the three files; smoke test: Customers list, asset Invoices tab and contact view load.

---

### Phase 1: Schema and domain core
**Implements:** NFR-003, NFR-007; foundations for every story
**Depends on:** Nothing (starting point)

#### Database changes:
| Migration/Change | Description |
|---|---|
| New migration — `work_order` | `bill_to_company_id` + `wo__organization_id_bill_to_company_id_idx` |
| New migration — `company` | `default_bill_to_company_id` + `c__organization_id_default_bill_to_company_id_idx` |
| New migration — `invoice` | `bill_to_company_id`, `service_customer_company_*` ×6, `bill_to_telephone`, `bill_to_ibs` + `inv__organization_id_bill_to_company_id_idx` |

#### Backend changes (`api/`):
| File | Action | Description |
|---|---|---|
| `api/src/VehicleService/WorkOrders/Infrastructure/Doctrine/WorkOrder.orm.xml` | Modify | map `billToCompanyId` + index |
| `api/src/VehicleService/WorkOrders/Domain/WorkOrder.php` | Modify | `getBillToCompanyId()` (null when equal to company), `getReceivableCompanyId()`, `startBilledTo(?Uuid)`, `copyBillToFrom(WorkOrder)`, `changeBillTo(...)`, `moveToCustomer(...)` |
| `api/src/VehicleService/WorkOrders/Domain/Model/BillToCandidate.php`, `BillToDepositHold.php`, `BillToChange.php`, `BillToMove.php` | Create | value objects (hold builds M1 text: one/several deposits, "[N] customers", "work order"/"part sale", `$` formatting) |
| `api/src/VehicleService/WorkOrders/Domain/Error/BillToLockedError.php`, `BillToHeldByDepositsError.php`, `CounterSaleCannotBeBillToError.php` | Create | 409 `ConflictError`+`CodedError` (M4, M1); 400 msg D3 |
| `api/src/Customer/Customers/Infrastructure/Doctrine/Company.orm.xml`, `api/src/Customer/Customers/Domain/Company.php` | Modify | `defaultBillToCompanyId`, `changeDefaultBillTo(?BillToCandidate)`, `getDefaultBillToCompanyId()` |
| `api/src/Customer/Customers/Domain/Model/BillToCandidate.php` | Create | Customer-context copy (no cross-context import) |
| `api/src/Customer/Customers/Domain/Error/CounterSaleAlwaysBillsItselfError.php`, `CounterSaleCannotBeDefaultBillToError.php` | Create | 400 msg D3 messages |
| `api/src/Invoicing/Invoice/Infrastructure/Doctrine/Invoice.orm.xml`, `Customer.orm.xml` | Modify | new fields; comment that `customer_company_*` is the Bill To |
| `api/src/Invoicing/Invoice/Domain/Invoice.php` | Modify | fields, `billTo(?Uuid, ?ServiceCustomerSnapshot, string $telephone, string $ibs)`, `getServiceCustomer()`, `getReceivableCompanyId()`, `getBillToTelephone()`, `getBillToIbs()` |
| `api/src/Invoicing/Invoice/Domain/ServiceCustomerSnapshot.php` | Create | VO |

#### Frontend changes (`app/`):
None in this phase.

#### Key code changes:

```php
// api/src/VehicleService/WorkOrders/Domain/WorkOrder.php
public function getBillToCompanyId(): ?Uuid
{
    // NFR-007: a previous release's Change Customer can leave bill_to == company → read as self
    if (null === $this->billToCompanyId || $this->billToCompanyId->equals($this->companyId->toUuid())) {
        return null;
    }
    return $this->billToCompanyId;
}

public function changeBillTo(?BillToCandidate $billTo, BillToDepositHold $hold, ?Uuid $authorizerCompanyId): ?BillToChange
{
    if ($this->status?->isInvoicedOrPaid()) { throw new BillToLockedError(); }       // M4 first (S5-E3); status/type are nullable
    $new = (null === $billTo || $billTo->id->equals($this->companyId->toUuid())) ? null : $billTo->id;
    if (self::sameNullableUuid($new, $this->getBillToCompanyId())) { return null; }   // no-op (private helper: there is no Uuid::equalsNullable)
    if ($hold->isHeld()) { throw new BillToHeldByDepositsError($hold->message($this->type?->isPartSale() ?? false), $hold->largestHolderCompanyId()); }
    if (null !== $billTo && $billTo->isCounterSale) { throw new CounterSaleCannotBeBillToError(); }
    $old = $this->getBillToCompanyId();
    $this->billToCompanyId = $new;
    if (null !== $old && null !== $authorizerCompanyId && $authorizerCompanyId->equals($old)) {
        $this->authorizerContactId = null;                                             // S4-R4, silent
    }
    return new BillToChange($old ?? $this->companyId->toUuid(), $new ?? $this->companyId->toUuid());
}
```
_(Exact method names on `status`/`type`/`Uuid` follow the existing domain API; the shape is what matters.)_

#### Unit / Integration tests:
- `api/tests/Unit/VehicleService/WorkOrders/Domain/WorkOrderBillToTest.php` — every `changeBillTo` invariant and its order; normalization; M1 text variants (1 deposit / several / N customers / part sale); `moveToCustomer` matrix (self, old default, picked, picked == new customer, invoiced — same rules in every status, Q9).
- `api/tests/Unit/Customer/Customers/Domain/CompanyDefaultBillToTest.php`; `api/tests/Unit/Invoicing/Invoice/Domain/InvoiceReceivableTest.php`.

#### Verification (Definition of Done gates):
- **Static (scoped):** BE `composer cs-fix` + `phpstan` + `pest` on the new/changed files.
- **Migration gate:** `doctrine:migrations:migrate`, then `doctrine:migrations:diff --allow-empty-diff` → "No changes detected".
- **Smoke:** `bin/smoke-test.sh` — no 500s.

---

### Phase 2: Customer default Bill To, Address 2, deleting a payer (Stories 1, 2, 12)
**Implements:** S1-*, S2-*, S12-*, NFR-001, NFR-002, NFR-005, NFR-006
**Depends on:** Phase 1

#### Backend changes (`api/`):
| File | Action | Description |
|---|---|---|
| `api/src/IAM/AccessControl/Domain/CustomerPermission.php` | Create | role-only voter attribute `MANAGE_DEFAULT_BILL_TO`, modeled on `api/src/IAM/AccessControl/Domain/InvoicingPaymentsPermission.php` |
| `api/src/Customer/Customers/Infrastructure/Security/DefaultBillToVoter.php` | Create | grants when role holds Customers Create & Edit AND View and Manage AP/AR (`Role::holdsFePermission`) |
| `api/src/Customer/Customers/UI/HTTP/DefaultBillTo/ChangeDefaultBillToController.php` + `DTO/ChangeDefaultBillToRequestDto.php` | Create | `MapEntity(IN_CURRENT_ORGANIZATION)` customer + `MapId` default; register in `MapIdScopedResolutionBaseline` |
| `api/src/Customer/Customers/Application/Command/DefaultBillTo/ChangeDefaultBillToCommand.php` + `Application/Handler/DefaultBillTo/ChangeDefaultBillToCommandHandler.php` | Create | load → resolve candidate scoped → `changeDefaultBillTo` → save |
| `api/src/Customer/Customers/Application/Create/*`, `Application/Change/*` (controllers, request DTOs, commands, handlers) | Modify | optional `default_bill_to_company_id` via `PayloadFieldResolver::resolvePresentFields` (precedent `UpdatePartRequestController`); 403 when present without permission; same transaction (S2-R5); Public API customer adapter passes "not provided" (S19-N3) |
| `api/src/Customer/Customers/Domain/Repository/CustomerDefaultBillToQueryRepositoryInterface.php` + `Infrastructure/Persistence/Query/Dbal/DbalCustomerDefaultBillToQueryRepository.php` | Create | `findDefault`, `countPaysFor`, `listPaysFor` (A–Z), `findDefaultsOf(list)` |
| `api/src/Customer/Customers/Application/View/ViewQueryHandler.php` | Modify | delegate to the port for the 4 new view fields |
| `api/src/Customer/Customers/UI/HTTP/PaysFor/ListPaysForController.php` (+ query/handler) | Create | `GET customers/{id}/pays-for` |
| `api/src/Customer/Customers/Application/Query/BillTo/BillToOptionsQueryRepositoryInterface.php` + `Infrastructure/Persistence/Query/Dbal/DbalBillToOptionsQueryRepository.php` + `UI/HTTP/BillToOptions/*` | Create | `GET customers/bill-to-options` (≤50, A–Z, no Counter Sale, `exclude_company_id`) |
| `api/src/VehicleService/WorkOrders/Domain/Repository/WorkOrderBillToQueryRepositoryInterface.php` + Dbal impl | Create | published port `isBillToOnAnyWorkOrder(companyId)` (org-scoped EXISTS) |
| `api/src/Customer/Customers/Application/Delete/DeleteCommand.php` | Modify | after the WO check: Bill To on any WO → "Company with a work order cannot be deleted." (S12-R7) |
| `api/src/Customer/Customers/Application/Delete/DeleteCommandHandler.php` | Modify | last check: `listPaysFor` non-empty → `CustomerIsDefaultBillToError` 409 `customerIsDefaultBillTo` (msg D8 text, names comma-separated, "that customer / those customers") — S12-R8 ordering |
| `api/src/Customer/Customers/UI/HTTP/RemoveAsDefaultBillTo/*` + command/handler + `CompanyRepository::clearDefaultBillToPointingAt(Uuid): int` | Create | one org-scoped UPDATE, returns `{clearedCount}`; open WOs untouched (S12-R5) |

#### Frontend changes (`app/`):
| File | Action | Description |
|---|---|---|
| `app/src/api/companies/{CompaniesModel,keys,queries,index}.ts` | Modify | `billToOptionsQueryOptions`, `paysForQueryOptions`, `useSetDefaultBillToMutation`, `useRemoveAsDefaultBillToMutation`, types, MSW handlers in `app/src/testing/handlers.ts` |
| `app/src/components/ts/shared/customer-info/BillToSelect.vue` | Create | server-searched Select (base-wrappers "Server-searched Select"; reference `components/ts/maintenance/enrolment/EnrolmentCustomerSelect.vue`): "(this customer)" sentinel first → emits null; first 50 A–Z; current pick highlighted or pinned second; keeps last list on search error |
| `app/src/components/ts/customers/CustomerLeftSection.vue` | Modify | "Bill Invoices To" line after the address `v-if` block (only when a default is set); "Change" when `canEdit('customers') && seeApArData() && !is_system_default`; "Pays for" counter (Button + tooltip) when count > 0 |
| `app/src/components/ts/customers/bill-to/BillInvoicesToDialog.vue`, `PaysForDialog.vue` | Create | per design page 1 copy; save failure keeps dialog open; list failure closes |
| `app/src/components/ts/customers/CustomerDialog.vue` | Modify | `BillToSelect` after Credit Limit (Edit) / after Country (New — no Credit Terms there today), before Sales Rep; gated edit + AP/AR + not Counter Sale; help line Edit only; payload key only when shown; Address 2 on demand (+ / x, show when filled or autofilled) |
| `app/src/components/ts/customers/Customer.vue` | Modify | reload on default change |
| `app/src/components/ts/customers/bill-to/DeleteCustomerBlockedDialog.vue`, `RemoveDefaultBillToDialog.vue` | Create | msg D8 flow; delete call with `handlesConflictLocally`; on `customerIsDefaultBillTo` load links from pays-for (D13); success reopens `DeleteDialog` (S12-R6). `deleteCompany` (`app/src/api/companies/index.ts:102-105`) and `useDeleteCompanyMutation` (`queries.ts:543`) take no axios config today: add one so the call can pass the flag |

#### Unit / Integration tests:
- BE functional: each Dbal repository (tenant isolation, Counter Sale excluded, A–Z, LIMIT 50); endpoints (403 without AP/AR, missing key vs null, msg D3 messages, malformed id 400, msg D8 409 + ordering after today's refusals, S12-R7).
- FE Vitest: `CustomerLeftSection.spec.ts`, `CustomerDialog.spec.ts` (gating, labels, help line, payload key, Address 2), new `BillToSelect.spec.ts`, `BillInvoicesToDialog.spec.ts`, `PaysForDialog.spec.ts`, `DeleteCustomerBlockedDialog.spec.ts`, `RemoveDefaultBillToDialog.spec.ts`.

#### Verification:
- Static scoped BE + FE; smoke; compile.
- **Browser-walk** (`admin`): Customers → a customer → Edit Customer → set "Bill Invoices To" → card line + payer's "Pays for 1" + tooltip + list; New Customer field position and "(this customer)" label; Address 2 +/x. As `tech` (no AP/AR): field hidden, line visible without Change. Counter Sale: no field. Delete a payer with no WOs → "Delete Customer" window → Remove → confirm → delete again.

---

### Phase 3: Bill To on the work order and part sale (Stories 3, 4, 5, 6, 13)
**Implements:** S3-*, S4-*, S5-*, S6-*, S7-R5 (badge on the Bill To), S13-*, NFR-001, NFR-002, NFR-004, NFR-005, NFR-006
**Depends on:** Phase 2 (options endpoint, `BillToSelect`, default port)

#### Backend changes (`api/`):
| File | Action | Description |
|---|---|---|
| `api/src/VehicleService/WorkOrders/UI/HTTP/ChangeBillTo/ChangeBillToController.php` + `DTO/ChangeBillToRequestDto.php` | Create | `MapEntity(IN_CURRENT_WORKPLACE)` WO + `#[MandatoryArgument] #[MapId] ?Uuid`; type-aware permission as in `ChangeCustomer/ChangeController.php` |
| `api/src/VehicleService/WorkOrders/Application/Command/ChangeBillTo/ChangeBillToCommand.php` + `Application/Handler/ChangeBillTo/ChangeBillToCommandHandler.php` | Create | tx → `WorkOrderRowLocker::lockForUpdate` + refresh → candidate via `CustomerOfOrganizationQueryRepositoryInterface::findBillToCandidate` (a new method; the port has only `isInCurrentOrganization` today) → hold → authorizer company → `changeBillTo` → save → log → commit |
| `api/src/Customer/Customers/Domain/Repository/WorkOrderDepositHoldQueryRepositoryInterface.php` + Dbal impl | Create | `summarize(workOrderId)`: non-reversed `deposit` + non-reversed legacy `customer_deposit` (D15 allowlisted read fragment), grouped by payer, workplace-scoped |
| `api/tests/Unit/Architecture/DoomedTableWriteSurfaceTest.php` | Modify | add the one read-only fragment to `ALLOWLIST` with justification (D15) |
| `api/src/VehicleService/WorkOrders/Application/Service/ServiceWorkOrderOpener.php`, `Application/PartSale/Create/CreateCommandHandler.php` | Modify | `startBilledTo(port->findDefault(companyId))` (S3-R6; covers Maintenance, inspection and Public API WO create) |
| `api/src/VehicleService/WorkOrders/Application/SplitWorkOrder/SplitWorkOrderCommandHandler.php`, `Domain/PartSale/Split/Service/PartSaleSplitter.php`, `Domain/PayedWorkOrderReopenedSubscriber.php` | Modify | `copyBillToFrom` (S3-R7) |
| `api/src/VehicleService/WorkOrders/Domain/Service/WorkOrderDetailsFetcher.php` | Modify (legacy, fix in place + SV-12051 follow-up ticket) | `LEFT JOIN company btc ON btc.id = NULLIF(wo.bill_to_company_id, wo.company_id) AND btc.organization_id = wo.organization_id`; `credit_term = COALESCE(i.credit_term, btc.credit_term, com.credit_term)`; `customer_require_po`, `company_ibs`, `ca` join → Bill To (`customer_account_id`, `balance`, `credit_limit`, `is_over_limit`), but when the active invoice joined as `i` exists the receivable is `COALESCE(i.bill_to_company_id, i.company_id)` (D18); bill_to id/name (the invoice's while an active invoice exists, D23); authorizer join `IN (company, bill_to)` + `authorizer_company_name`; `WorkOrderDetails::setBillToDepositLock()` |
| `api/src/VehicleService/WorkOrders/Application/Service/WorkOrder/WorkOrderAuthorizerChanger.php` | Modify | `assertUsableAuthorizer` accepts the Bill To's contacts (shared with Public API PATCH) |
| `api/src/VehicleService/WorkOrders/Application/Query/Authorizer/AuthorizerOptionsQueryRepositoryInterface.php` + Dbal + controller | Create | `GET work-orders/{id}/authorizer-options` |
| `api/src/VehicleService/WorkOrders/Application/ChangeCustomer/ChangeCommandHandler.php` | Modify (legacy, delegate) | `findDefaultsOf([old,new])` → `WorkOrder::moveToCustomer`; deposit block only when the effective Bill To changes (S6-R3, today's text), re-run under the existing lock; non-follow → log (S13-R3) |
| `api/src/VehicleService/WorkOrders/Domain/Event/WorkOrder/WorkOrderHistoryEvents.php`, `Application/DTO/WorkOrderHistoryPayloadDto.php`, `Application/Service/WorkOrder/WorkOrderEventDispatcher.php` | Modify | `BILL_TO_CHANGED = 'work_order.bill_to.changed'` ("Bill To changed"), `originalBillToCompanyId/Name`, `newBillToCompanyId/Name`, `recordBillToChanged()` |

#### Frontend changes (`app/`):
| File | Action | Description |
|---|---|---|
| `app/src/api/work-orders/*` | Modify | `useChangeBillToMutation`, `authorizerOptionsQueryOptions`, types in `WorkOrdersModel.ts` (WO + audit fields) |
| `app/src/components/ts/shared/customer-info/billTo.ts` | Create | `canChangeBillTo(cardType)` (same rule as `canEditAuthorizer`, a local computed in `CustomerCard.vue:416-423`: copy the rule, it isn't exported), M4 constant, `showBillToActionToast` (`showErrorNotification`, timeout 10000) |
| `app/src/components/ts/shared/customer-info/useBillToFocus.ts` | Create | InjectionKey + `provideBillToFocus()` (used in Phase 4) |
| `app/src/components/ts/shared/customer-info/CustomerCard.vue` | Modify | Bill To block after Authorizer phone, before IBS#: editable `BillToSelect` / read-only / locked (`role="button"`, tooltip M4 or M1, click/tap toast with "Go To Invoice" / "Open Deposits" gated per S5-N1/N2/N3); immediate save + `fetchWorkOrder()`; 409 → refetch → lock toast; history mode read-only, no toast; Authorizer options from new endpoint when someone else pays, caption = company name; remove `:disable="hasDeposits"` on Change Customer and its tooltip (`CustomerCard.vue:519-523`) (S6-R3); `focusBillTo()` |
| `app/src/components/work-orders/history/AuditLogDialog.vue` | Modify | "Bill To" change detail with old/new links when `canView('customers')` (S13-N2) |

#### Unit / Integration tests:
- BE functional: hold repository (new + legacy, reversed excluded, tenant isolation); change-bill-to endpoint (permission by type, 409 codes, foreign id 404, Counter Sale 400, authorizer clearing, invoiced-while-open S5-E1, deposit-while-open S5-E2); details contract incl. `customer_account_id` = Bill To account, and = the invoice's receivable account after Change Customer on an invoiced bill-to work order (D18); Change Customer deposit block only when Bill To changes; split/reopen copy; log entries.
- FE Vitest: `CustomerCard.spec.ts` (visibility matrix; save + refetch; 409 → toast; button gating; Change Customer enabled with deposits — invert the existing `:185` test; authorizer captions; `focusBillTo`), new `billTo.spec.ts`, `AuditLogDialog.spec.ts`.

#### Verification:
- Static, smoke, compile.
- **Browser-walk** (`admin`): open WO → Customer card → Bill To "This customer" → search, pick, no-match → saved; Authorizer list shows payer contacts with second line; take a deposit → field locked, tooltip M1, click → toast + "Open Deposits"; invoice → M4 + "Go To Invoice"; Change Customer with a default Bill To → follows; Work Order Log "Bill To changed". Part sale card same. As `tech`: read-only when someone else pays, toast without button. Phone width 390: card in Details.

---

### Phase 4: Invoicing to the Bill To and the documents (Stories 7, 8)
**Implements:** S7-*, S8-*, S19-R2 (saved IBS), S19-R10, NFR-001, NFR-004, NFR-006
**Depends on:** Phase 3

#### Backend changes (`api/`):
| File | Action | Description |
|---|---|---|
| `api/src/Invoicing/Invoice/Domain/Service/InvoiceCreationGuard.php` | Modify | check 4 on `getReceivableCompanyId()`; Bill To variant → M2 coded `billToCreditHold`; self-billed keeps today's text (S7-N2); check 9 uses the Bill To's `require_po` |
| `api/src/Invoicing/Invoice/Domain/InvoiceCustomerOnCreditHoldError.php` | Modify | non-final, named constructors (`forCustomer()`, `forBillTo($name)`); `CodedError` only on the Bill To variant |
| `CustomerInvoicingTerms` (the Customer context's published read model used by the guard) | Modify | add `name` |
| `api/src/Invoicing/Invoice/Application/Handler/CreateInvoice/CreateInvoiceCommandHandler.php` | Modify | receivable id for `findExistingAccountIdForInvoice`, account lock and `handle()` (S10-R1); after `refresh()` under the lock, re-read the receivable; if it moved, lock the current receivable's account; then the guard and the builder use it (D20 rev 4, no extra refusal) |
| `api/src/Invoicing/Invoice/Application/HTTP/Builder/InvoiceBuilder.php` | Modify | `createInvoiceCustomer()` name/address/credit term from the Bill To, shop supplies from the customer (S7-R3); `getDueDate($billTo)` (S7-R2); `Invoice::billTo(...)` with service snapshot, saved phone (always, Q5) and IBS (S19-R2) |
| `api/src/Invoicing/Invoice/Domain/InvoiceCreatedEvent.php` (+ `Invoice::recordInvoiceCreatedEvent`) | Modify | trailing nullable `billToCompanyId` |
| `api/src/OpenApi/Invoice/UI/HTTP/Create/CreateController.php` | Modify | echo the guard message (S19-R10; route still disabled) |
| `api/src/Invoicing/Invoice/Application/Preview/Dto/InvoicePreviewDto.php`, `Estimate/View/Dto/InvoiceEstimateDto.php`, `InvoiceDtoInterface`, `Snapshot/Dto/InvoiceSnapshotDto.php` | Modify | `getServiceCustomer()`; IBS saved else live Bill To; phone saved ?? live receivable (`InvoicePreviewDataProvider` ~:180, `InvoiceEstimateDataProvider` ~:172) |
| `api/templates/invoices/invoice.html.twig`, `legacy/invoice.html.twig`, `part-sale-invoice.html.twig`, `legacy/part-sale-invoice.html.twig`, `batch-invoice.html.twig` | Modify | Customer block (name + address line by line, no phone/unit) only when `serviceCustomer`; modern = separate boxes, unchanged joined box when self (S8-N1); legacy add-only, heading "Remit Payment To" (S8-R7); batch Remit only when set (S8-R8); **legacy documents (invoice, estimate, part sale invoice) and the batch invoice with three blocks: the middle block's text is centered, the left block stays left aligned and Remit Payment To stays right aligned (S8-R6, PRD v18; design page 4 legacy boards reshot 2026-11-25)** |
| `api/src/Reporting/Reports/Infrastructure/Persistence/Query/Dbal/DbalSalesByCustomerFetcher.php` (:253, :260, :262, :311, :318, :825), `DbalSalesByRepresentativeFetcher.php` (:274, :753) | Modify | `COALESCE(i.service_customer_company_name, i.customer_company_name)` (D3 side effect) |

#### Frontend changes (`app/`):
| File | Action | Description |
|---|---|---|
| `app/src/components/ts/work-orders/useCreateInvoiceGate.ts` | Modify | M2 helper; `createInvoiceBlockedReason(creditTerm, lines, billToCompanyName = null)`; fix the stale "FE-ONLY guard" comment |
| `WorkOrderNavBar.vue` (:415), `BulkActionBar.vue` (:360), `InvoiceActionBar.vue` (:601, :764) | Modify | pass `bill_to_company_name`; tooltip via the helper |
| `app/src/components/ts/work-orders/CreditHoldBanner.vue` | Modify | M2 when Bill To on hold and not invoiced, else today's text; "Change Bill To" button (permission + injected focus channel); `isHistoryMode` prop |
| `app/src/components/ts/billing/Invoice.vue` | Modify | pre-check (in `runPendingInvoiceCreation` :2444, the check at :2464-2477): M2 toast with "Change Bill To". The create request (`initCreateInvoiceImpl` :1352-1380, which has no catch today) sets `handlesBadRequestLocally`, so the global 400 toast does not fire as well. It branches on the `billToCreditHold` key and shows other refusals unchanged via the new `showStandardRefusalToasts` in `app/src/utils/axiosHelpers.ts` |
| `app/src/components/ts/work-orders/WorkOrder.vue` (provide block :2901-3045, beside `changeCustomerAction` :3022), `app/src/components/ts/parts/part-sale/PartSale.vue` (:357) | Modify | `provideBillToFocus()` (one line each) |
| `app/src/components/work-orders/ts/WorkOrderDialog.vue` (`submitWorkOrder` :585-600) | Modify | S7-R5 / Q3: the Credit Hold prompt (`isCreditHold`) and the over-limit prompt (`isCustomerOverCreditLimit`) in create mode check the selected customer's saved default Bill To when one is set (`default_bill_to_company_id` from the customer view; the default's credit term via `queryClient.fetchQuery(companyQueryOptions(defaultBillToId))` from `app/src/api/companies/queries.ts`; `creditLimitStatusQueryOptions(defaultBillToId)`), else the customer. In edit mode the Credit Hold prompt (it has no `!isEditMode` check today) uses the work order's receivable (`credit_term` from the details, which already describes the Bill To); the over-limit prompt stays create-only as today; prompt copy in `CustomerWarningDialog.vue` unchanged. The part sale create dialog has no such prompts (checked) — no change |
| `app/src/components/ts/work-orders/WorkOrderLeftSection.vue`, `app/src/components/ts/parts/part-sale/PartSaleLeftSection.vue` | Modify | on focus request: work order on a phone → expand Details (`mobileDetailsExpanded`), `nextTick`, `focusBillTo()` (precedent `focusMeterInput` :174-182). Desktop, and every part sale → scroll + `focusBillTo()`: `PartSaleLeftSection` always renders the card and has no Details collapse |
| `app/src/components/ts/customers/VehicleInvoices.vue` (`customerName` ~:482) | Modify | person, else `service_customer_company_name`, else `customer_company_name`, so the asset Invoices tab "Customer" stays the customer the work was for (D3) |

Badges (`OrderStatusCard.vue`, `OrderStatusCardMobile.vue`) need no change: `credit_term`/`is_over_limit` now describe the Bill To (S7-R11).

#### Unit / Integration tests:
- BE unit: guard (Bill To on hold blocks though customer isn't; customer on hold doesn't block when billed to someone else; any capitalization; PO from the Bill To); builder snapshot + due date + saved phone/IBS.
- BE functional: `CreateInvoiceCommandHandler` posts to the Bill To account; re-check under lock; render tests of the 5 templates with and without Bill To, with and without Remit To, and the legacy + batch three-block alignment (S8-R6 v18); Sales by Customer / Sales by Rep labels for bill-to invoices.
- FE Vitest: `WorkOrderDialog.spec.ts` (customer with a default Bill To on Credit Hold / over limit → prompt; customer itself on hold but default payer fine → no prompt; no default → today's behavior), `useCreateInvoiceGate.spec.ts`, new `CreditHoldBanner.spec.ts`, `WorkOrderLeftSection.spec.ts`, `InvoiceActionBar.spec.ts`, `WorkOrderNavBar.spec.ts`, `Invoice.spec.ts`.

#### Verification:
- Static, smoke, compile.
- **Browser-walk** (`admin`): put the Bill To on Credit Hold → banner M2 + pill + "Change Bill To" focuses the field (desktop and 390px phone); Create Invoice disabled with M2 tooltip; customer itself on hold but billed elsewhere → invoices; PO required on the Bill To → "Customer PO is required."; New Work Order for a customer whose default Bill To is on Credit Hold → Credit Hold prompt; invoice → modern + legacy PDF show Customer / Bill To / Remit Payment To (legacy: the middle Bill To block's text centered); asset Invoices tab "Customer" still names the customer; self-billed invoice pixel-unchanged; estimate and part sale invoice.

---

### Phase 5: Getting paid — receivables, invoice email, Reverse (Stories 9, 10, 11)
**Implements:** S9-*, S10-*, S11-*, S18-R5 (money on the Bill To account), NFR-001, NFR-004 (deposit create lock), NFR-006
**Depends on:** Phase 4

#### Backend changes (`api/`):
| File | Action | Description |
|---|---|---|
| `api/src/Customer/Customers/Application/Handler/Deposit/Create/CreateCommandHandler.php`, `WorkOrderForDepositFetcher` port + `Infrastructure/Persistence/Query/Dbal/DbalWorkOrderForDepositFetcher.php` | Modify | `findByWorkOrderIdForUpdate()` (FOR UPDATE; skip on SQLite) as the first statement in the tx. Today the work-order read, the status check and `findOrCreateCustomerAccount` run before `begin()` (:123-138): move all of them under the lock; receivable `COALESCE(NULLIF(wo.bill_to_company_id, wo.company_id), wo.company_id)` (S10-R2); `CreateCommand::expectedBillToCompanyId` (msg G3, Phase 6); when the work order has an active invoice the receivable is that invoice's, `COALESCE(i.bill_to_company_id, i.company_id)` (D18) |
| `api/src/Customer/Customers/Application/Handler/CustomerPayment/Create/PaymentDocumentsLoader.php` + new `PaymentDocumentOwnershipQueryRepositoryInterface` | Modify/Create | when a count check fails, decide M3 (`TransactionsBilledToAnotherCustomerError extends TransactionsNotFoundError`) or M5 (`AppliedCreditHeldByAnotherCustomerError extends AppliedCreditNotAvailableError`); subclasses keep `Accounting/Inbox/Application/Applier/RefusalMapper` mapping (S10-R9); already-applied not re-checked (S10-N3). Note: `RefusalMapper` maps `TransactionsNotFoundError` by `instanceof`. `AppliedCreditNotAvailableError` is not mapped today and falls to `InternalInconsistency`. S10-R9 for hub payments still holds, because `HubPaymentApplier` pre-checks by account (:390-455) |
| `api/src/Customer/Customers/Application/Handler/Deposit/AutoApply/AutoApplyDepositsService.php` (~:125) + `DepositRepository::findActiveByWorkOrderId` | Modify | draw only deposits on the invoice's `customer_account_id` (D21); deposits on other accounts stay HELD |
| `api/src/Customer/Customers/Application/Handler/CreditMemo/Create/CreateCommandHandler.php` + `CreditMemoOriginOwnershipVerifier` | Modify | `isInvoiceReceivableOfAccountCustomer(invoiceId, accountId)` (D8; 404 like today) — covers S10-R3 returns |
| `api/src/Reporting/Shared/Infrastructure/Persistence/SalesRevenuePopulation.php` (`creditQb()`) | Modify | LEFT JOIN origin invoice with `bill_to_company_id IS NOT NULL` + its service company → `COALESCE(sc.name, c.name)` / service company id (S10-R8; pre-release untouched) |
| `api/src/Customer/Customers/Application/CustomerTransaction/ListUnpaidTransactions/ListUnpaidTransactionsQueryHandler.php` (legacy, fix in place + SV-12051 ticket) + new `CustomerInvoicesBilledForOthersQueryRepositoryInterface` | Modify/Create | `service_customer_name`; `has_service_customer_rows` (ignores search, follows Open only) |
| Invoice payload builder used by `invoiceQueryOptions` (+ `InvoiceCollection` type in `app/src/api/billing/BillingModel.ts`) | Modify | `bill_to_company_id`, `bill_to_company_name`, `receivable_company_id` (D18) |

#### Frontend changes (`app/`):
| File | Action | Description |
|---|---|---|
| `app/src/components/ts/billing/Invoice.vue` | Modify | send dialog: load the Bill To company (enabled while open), pass as `:company`, loading state, default contact via pure `pickBillToEmailContact` (Department Billing with email → first A–Z with email → none; Q4). The stored value is lowercase `'billing'` (`Customer/Contacts/Domain/Department.php`). Pass the pick through `SendEmailDialog`'s existing `:default-contact-id`. Payment `accountId`/`companyId`/`payee` (:1818-1820, :1857-1859) and IBS lookup (:1019) use the **invoice's** receivable, not the work order (D18): `accountId` = `invoice.customer_transaction.customer_account_id`, `companyId` = `invoice.receivable_company_id`; reverse warning (:1949) passes Bill To |
| `app/src/components/shared/transactions/UnpaidTransactionsTable.vue`, `app/src/components/ts/shared/transactions/TransactionsModel.ts`, `Customer.vue` (:506-510) | Modify | `columns` computed; "Customer" column after No. when `scenario === 'customer' && has_service_customer_rows`; recompute `amountIndex` (:900) / colspan (:429) |
| `app/src/components/ts/billing/InvoiceWarningDialog.vue`, `InvoiceModel.ts` (:41) | Modify | `openInvoiceCreatedPaid(target?)`: M6 when billed to someone else, else today's text; "Open Payments" (uppercase) when `seeApArData() && canView('customers')` → `CustomerPaymentsTab` of the Bill To (self → customer) |

`SendEmailDialog.vue` is not changed (shared with POs, statements, reminders).

#### Unit / Integration tests:
- BE functional: deposit lands on the Bill To at record time; deposit vs Bill To change race; auto-apply draws only the invoice account's deposits, and a deposit held by another payer stays HELD (D21); M3/M5 vs legacy messages; `RefusalMapper` unchanged; credit memo account check; revenue attribution pre/post release; tab flag ignores search.
- BE functional (D18): Change Customer on an invoiced bill-to work order, then (a) take a payment on that invoice → lands on the invoice's Bill To account, no M3; (b) record a gateway deposit → lands on the invoice's Bill To account.
- FE Vitest: `Invoice.spec.ts` (email contacts + loading + pick; payment accountId/companyId from the invoice; IBS id), `UnpaidTransactionsTable.spec.ts` (column on flag only; vendor never; totals colspan), `InvoiceWarningDialog.spec.ts`.

#### Verification:
- Static, smoke, compile.
- **Browser-walk** (`admin`): payer's Invoices tab shows "Customer" column; service customer's tab doesn't list the invoice; New Payment covers several of the payer's invoices; Send invoice → payer's contacts, Billing/first pre-ticked; Reverse a paid bill-to invoice → M6 + Open Payments → payer's Payments tab; self-billed → today's text + Open Payments.

---

### Phase 6: Integrations — portal, QuickBooks, AccountingHub, IBS (Stories 16, 17, 18, 19 IBS part)
**Implements:** S16-*, S17-*, S18-*, S19-R1..R4, S19-N4, NFR-001, NFR-008
**Depends on:** Phase 5

#### Backend changes (`api/`):
| File | Action | Description |
|---|---|---|
| `api/src/External/CustomerPortal/Http/Controllers/InvoicesQueryBuilder.php`, `InvoiceResource` | Modify | `billToId` = `COALESCE(i.bill_to_company_id, i.company_id)`, `billToName`; `forCompaniesIds()` → `(i.company_id IN (:ids) OR i.bill_to_company_id IN (:ids))` |
| `api/src/External/CustomerPortal/Http/Controllers/WorkOrders/FindByIdsController.php`, `WorkOrderResource` | Modify | accept Bill To company; `billTo {id,name}` |
| `api/src/External/CustomerPortal/CustomerPortalInvoiceCreatedNotifier.php` (:39) | Modify | payload `billToCompanyId` (S16-R3) |
| `api/src/External/Payment/Application/CreateDeposit/DTO/CreateDepositRequestDto.php` + controller | Modify | optional `bill_to_company_id` → `expectedBillToCompanyId`; mismatch under the WO lock → `DepositBillToChangedError` (msg G3) → 422 to the portal app; gateway replay stays first (backstop, D19) |
| `api/src/External/Payment/Application/CheckDeposit/CheckDepositController.php` + `DTO/CheckDepositRequestDto.php` | Create | `POST /api/external/customer-portal/deposits/check` — same auth and work-order resolution as `CreateDepositController`; compares `bill_to_company_id` with the work order's current receivable; 200 or 422 msg G3; no lock, no write (S16-R7, D19) |
| `api/src/Bookkeeping/Application/Service/Sync/InvoiceCreateSyncService.php` (~:163) | Modify | customer = `Invoice::getReceivableCompanyId()` (S17-R1, D18 — the invoice's, not the work order's); address/contact follow |
| `api/src/Bookkeeping/Application/Service/ExternalCustomerResolver.php` (:94-104) | Modify | opt-in flag `refuseForeignNameMatch` → refusal + Unexported report with msg Q1 text and a new `ErrorCode`; passed **only** by `InvoiceCreateSyncService` when the invoice has a Bill To (D17, Q2). All other callers unchanged. Payment sync for a held invoice was checked on 2026-11-27: it posts unapplied to the name twin (D17). Implement Product's Q11 answer here (`Phase2PaymentBuilder` / `LegacyPaymentBuilder`); option (b) holds the payment on the Unexported report until its invoice is sent |
| `api/src/Bookkeeping/Infrastructure/Doctrine/UnexportedItemCustomerNameFetcher.php` (:118) | Modify | join on `COALESCE(i.bill_to_company_id, i.company_id)` |
| `api/src/Accounting/Outbox/Application/Service/PayloadBuilder/InvoiceCreatedPayloadBuilder.php` (`resolveCompany()` ~:543) | Modify | `Invoice::getReceivableCompanyId()` instead of `$invoice->getWorkOrder()->getCompanyId()` (S18-R1/R2, D18) |
| `api/src/Accounting/Outbox/Infrastructure/Doctrine/HistoricalReplayEvidenceFetcher.php` (~:248), `IbsCatchUpSourceFetcher` (~:94) | Modify | `COALESCE(i.bill_to_company_id, i.company_id)` |
| `api/docs/integration/accounting-events/README.md`, `api/docs/integration/composer.json` | Modify | prose: on a bill-to invoice `customer` is the Bill To; `tools/accounting-contracts.sh manifest`; PATCH bump from develop's version at merge time (1.24.0 → 1.24.1 as of 2026-11-27); `emitted-versions.json` unchanged |
| `api/src/Invoicing/Invoice/Domain/Service/RemitToResolver.php` (~:48) | Modify | receivable company (estimates too — current Bill To, Q6) |
| `api/src/Customer/Customers/Application/IbsBatch/CreateBatch/PrepareIbsCustomerInvoicesService.php` (:69), `ListIbsTransactions/ListIbsTransactionsQueryHandler.php` (:110), `ListIbsBatches/ListIbsBatchesQueryHandler.php` (:84), `BatchExport/BatchExportQueryHandler.php` (:86), `IbsBatch/Shared/IbsCreditReadFragment.php` | Modify | IBS number = `CASE WHEN i.bill_to_ibs IS NULL THEN co.ibs ELSE NULLIF(i.bill_to_ibs,'') END`, `co` on the receivable company (S19-R1..R4, N4) |

#### Frontend changes (`app/`):
None in this repo; the accounting UI shows the hub's customer. The portal-app work (separate repo, release dependency) is listed in D10.

#### Unit / Integration tests:
- BE functional: `invoice_created` payload customer = Bill To and validates against v3 schema; replay evidence; IBS saved vs live (NULL / `''` / value) and "Bill To has no IBS → no IBS even if customer has one"; portal visibility for customer contacts vs Bill To contacts; webhook payload; deposit check endpoint 200 / 422 msg G3 / foreign work order 422; S18-R5: `customer_deposit_created`, `payment_created`, `credit_memo_created` payloads name the Bill To when the money sits on the Bill To's account; msg G3 (pre-charge check + create backstop); QB sync customer = Bill To; msg Q1 refusal for an invoice with a Bill To whose name twin is linked to another customer; the same case on a self-billed invoice, payment, deposit, credit and refund still posts with EQB094 (unchanged); a payment on a held bill-to invoice behaves as Q11 decides; Unexported name.
- Accounting contracts gate passes locally (`tools/accounting-contracts.sh`).

#### Verification:
- Static, smoke. QuickBooks: Intuit sandbox run before release (PRD Story 17 release dependency) — owner: release checklist.
- AccountingHub: joint stack (`make dev-full`) — create a bill-to invoice, confirm the hub shows it under the Bill To, then a payment.

---

### Phase 7: Asset Work Orders tab, invoice export, Public API (Stories 14, 19)
**Implements:** S14-*, S19-R5..R9, S19-N1..N3, NFR-001, NFR-002
**Depends on:** Phase 6

#### Backend changes (`api/`):
| File | Action | Description |
|---|---|---|
| `api/src/VehicleService/WorkOrders/Application/Query/WorkOrder/WorkOrderListCriteria.php` | Modify | non-column filter `customer_or_bill_to_company_id` (UUID list; requires `vehicle_id`, D16) |
| `api/src/VehicleService/WorkOrders/Infrastructure/Persistence/Query/Dbal/WorkOrderListingCriteriaApplier.php` | Modify | `(wo.company_id IN (:ids) OR NULLIF(wo.bill_to_company_id, wo.company_id) IN (:ids))`; malformed → 400 |
| `WorkOrderListRowProjection` + `DbalWorkOrderListingFetcher` | Modify | `billToCompanyName` (LEFT JOIN by PK); `hasBillToRows(criteria)` only with `vehicle_id` |
| `api/src/VehicleService/WorkOrders/Application/Query/AssetCustomers/AssetWorkOrderCustomersQueryRepositoryInterface.php` + Dbal + controller | Create | `GET vehicles/{id}/work-order-customer-options` |
| `api/src/Reporting/Export/Service/InvoiceGenerator.php` (:146, :168), `Export/.../CustomerInvoice.php` | Modify | "Customer" = the Bill To's current name. Today it joins `company` on `i.company_id` (:146, :168), which is the service customer, so switch the join to `COALESCE(i.bill_to_company_id, i.company_id)`. Last column "Service Customer" (saved name, Q6), blank when self |
| `api/src/OpenApi/WorkOrder/Application/DTO/WorkOrderOutputDto.php`, `api/src/OpenApi/Invoice/Application/DTO/InvoiceOutputDto.php` + their query repositories | Modify | `bill_to_company_id` (effective, never null) |
| `WorkOrderListFilters`, `InvoiceListFilters` (OpenApi) | Modify | `bill_to_company_id` filter, UUID-only (pattern `LocationIdFilter`), `(t.bill_to_company_id = :bt OR (t.bill_to_company_id IS NULL AND t.company_id = :bt))` |
| OpenAPI docs classes + `docs/api/v1/changelog.md` | Modify | S19-R9 entry under Unreleased |

#### Frontend changes (`app/`):
| File | Action | Description |
|---|---|---|
| `app/src/components/ts/customers/VehicleWorkOrdersTab.vue`, `VehicleWorkOrdersModel.ts`, `app/src/api/work-orders/*` | Modify | drop `company_id` for non-imported lists (imported keep it); local `customerFilter`, merged into FilterBar's single `filterState` model (:49-54) but kept out of `useReportFilters`' account persistence (`persistFiltersToAccount: true`, :462-475) so it resets per asset (S14-R7); chip def copied from `WorkInProgressReport.vue:851-863` (searchable > 8, "Search customers", "All customers"), disabled + cleared with Imported (S14-N1); options query (error → "All customers" only); "Bill To" column after Customer when `has_bill_to_rows` |

#### Unit / Integration tests:
- BE functional: OR filter; 400 without `vehicle_id` / malformed id; whole-list flag; options UNION A–Z + tenant isolation; CSV columns pre/post release; Public API outputs, filters, 400.
- FE Vitest: `VehicleWorkOrdersTab.spec.ts` (no `company_id`; filter field; Imported disables/clears; not persisted; column on flag; options error).

#### Verification:
- Static, smoke, compile.
- **Browser-walk** (`admin`): asset with an earlier owner → whole history; Customer chip (search > 8), multi-select matching customer or Bill To; "Bill To" column; switch asset → filter reset; Imported → chip disabled. Export invoices CSV → "Service Customer" last column.

---

### Phase 8: Hardening and regression
**Implements:** NFR-001..NFR-008 (verification)
**Depends on:** Phase 7

| File | Action | Description |
|---|---|---|
| `ReportFetchersReadReplicaTest::writerClasses()` (or sibling) | Modify | record writer decisions with reasons (Bill To options, asset options, pays-for) |
| `MapIdScopedResolutionBaseline` | Modify | every new `MapId` site |
| Malformed-input tests (`MalformedRequestInputTest` pattern) | Create | every new endpoint |
| Customers list, asset Invoices tab, contact view functional tests | Create | rows with `default_bill_to_company_id` / `bill_to_company_id` set: 200, no new key in the response (D22) |
| — | Run | existing tests of every touched class; full `vue-tsc --noEmit` |

Also file the follow-up tickets: SV-12051 refactors for `WorkOrderDetailsFetcher`, `ListUnpaidTransactionsQueryHandler`, customer `ViewQueryHandler`.

#### Verification:
- Full DoD gates 1–5; E2E coverage pass (`/e2e-after-change`) before `/create-pr`.

---

### Phase 9: Internal and No Charge work orders (Story 15) — conditional (Q8)
**Implements:** S15-*
**Depends on:** Phase 3 and Internal Work Orders (SV-11665) being on develop

Only if SV-11665 is on develop when Phase 8 is done (Product confirmed this rule, Q8). Otherwise SV-12317 stays open and these hooks ship with Internal Work Orders:
- Bill To options and `changeBillTo`/`changeDefaultBillTo` refuse internal customers (S15-R4).
- No Charge / internal conversions call `startBilledTo(null)` (reset, S15-R2); back to billable → `startBilledTo(default)` (S15-R3).
- `CustomerCard.vue` hides the field for internal/No Charge (S15-R1); internal is decided by the customer only (S15-R5).

## 7. Testing Strategy

### Unit tests (`api/` and `app/`)
- Backend: `WorkOrder` Bill To invariants and S6 matrix; `Company` default rules; `Invoice` receivable; `BillToDepositHold` M1 copy; `InvoiceCreationGuard` both variants; `InvoiceBuilder` snapshots, due date, saved phone/IBS.
- Frontend: `BillToSelect`, `billTo.ts` (M1/M4), `CustomerCard` visibility/lock matrix, `useCreateInvoiceGate`, `CreditHoldBanner`, `pickBillToEmailContact`, `UnpaidTransactionsTable` column + colspan, `InvoiceWarningDialog`, `VehicleWorkOrdersTab` filter.
- Edge cases: `bill_to == company` rows (rollback), Counter Sale on both sides, deposits from several payers, legacy-only deposits, invoiced + deposits (M4 wins), pre-release invoices (no Customer block, live phone/IBS), malformed ids.

### Integration tests
- Every new Dbal query repository with tenant isolation; every new endpoint (auth, bounds, codes); invoice creation end to end (account, snapshot, AccountingHub payload against v3 schema, portal notifier); deposit/payment/credit ownership; templates render.

### Manual testing checklist
1. Release-day view of a shop that never uses Bill To: every document, total, balance and report unchanged except the six PRD release-day items.
2. Set a default, create WO and part sale → billed to the payer; split; reopen paid.
3. Locks: deposit (one / several payers / legacy), invoiced, both.
4. Credit Hold on the Bill To vs on the customer; PO required on the Bill To.
5. Documents: modern + legacy invoice, estimate, part sale invoice, batch — with/without Remit To; self-billed pixel-identical.
6. Payer's receivables: Invoices tab column, payment across customers, M3/M5 refusals, credit from a bill-to invoice (revenue to the customer).
7. Reverse paid bill-to invoice → M6 → Open Payments; reverse + change Bill To + re-invoice → same number.
8. Delete a payer (default) and a customer that is a Bill To on a WO.
9. Asset tab whole history + filter.
10. QuickBooks sandbox (Story 17), AccountingHub joint stack (Story 18), IBS batch, CSV export, Public API (Postman).
11. Portal: payloads checked via API. With the portal-app release: a Bill To contact sees and pays the invoice, and the customer's contact sees it read-only (D10).
12. Pages with Bill To data load: Customers list, asset Invoices tab ("Customer" = the customer the work was for), contact view (D22, D3).
13. Re-invoice after Reverse when the work order holds a deposit taken by another payer: the deposit stays HELD and is not applied (D21).

## 8. Rollback Plan

- **The previous release keeps working.** All three migrations only add nullable columns and indexes; the previous release neither maps nor names them. Rows written by the new code that the previous release reads:
  - Bill-to invoices: `customer_company_*` holds the Bill To, so the previous release prints it under "Bill To" (correct), and the receivable sits on the Bill To's account.
    - **Payments (rev 4 correction):** the previous release's invoice page pays from the work order's account, which is the customer's. `PaymentDocumentsLoader` refuses that payment.
    - **Runbook:** after a rollback, take payments on bill-to invoices from the Bill To's customer page (Payments tab), where the account matches.
    - Portal payments post by the invoice's account and keep working.
  - Sales by Customer / Sales by Rep show the Bill To's name for bill-to invoices until roll-forward (cosmetic).
  - Invoicing on the previous release:
    - It bills a WO that has a Bill To to the customer.
    - **(Rev 4 correction)** Its auto-apply **does** draw the deposits the new release took on the Bill To's account: it has no account filter, because D21 lands only with the new release.
    - **Runbook:** right after a rollback, list open WOs with `bill_to_company_id` set and active deposits. Reverse and retake those deposits before anyone invoices them.
  - **QuickBooks (rev 4):** the previous release would re-send bill-to invoices sitting on Unexported (msg Q1) under the work order's customer (`InvoiceCreateSyncService` ~:163). **Runbook:** don't re-sync those items until roll-forward.
  - **Whole-row readers (rev 4):** the Customers list, asset Invoices tab and contact view handle Bill To rows only if the Phase 0 prep PR shipped in the previous release (D22). Without it, they return 500 on those rows until roll-forward.
  - A previous-release Change Customer can leave `bill_to_company_id == company_id` → read as self everywhere (NFR-007).
  - New log event type: the previous release falls back to an empty label (`default => ''`).
  - Webhook/portal/Public API payloads only gain keys.
- **Removals and renames:** none in this release → no follow-up drop tickets. Release: the one feature release this PR lands in (D11), plus the Phase 0 prep PR in an earlier release (D22).

## 9. Performance & Security Considerations

### Performance
- **Hot read paths:**
  - WO details (Phase 3): one extra LEFT JOIN by primary key (`company btc`), authorizer join `IN` two ids, deposit hold `dep__work_order_id_idx` (+ legacy table by work order) — single-row, open documents only.
  - Bill To options (Phase 2): `c__organization_id_name_idx`, `LIMIT 50`, `ORDER BY name`.
  - Pays-for count/list (Phase 2): new `c__organization_id_default_bill_to_company_id_idx`; count on the customer view only.
  - Customer delete guard (Phase 2): new `wo__organization_id_bill_to_company_id_idx` EXISTS.
  - Asset tab (Phase 7): `wo__vehicle_id_idx` + workplace; OR filter refused without `vehicle_id` (D16); `has_bill_to_rows` = `LIMIT 1` probe; options UNION over one asset's work orders.
  - Portal invoice OR filter (Phase 6): `inv__organization_id_bill_to_company_id_idx` + `inv__company_id_idx` (index merge).
  - Public API filters (Phase 7): `(organization_id, bill_to_company_id)` indexes.
  - Invoices-tab flag (Phase 5): `EXISTS` per account, ignores search.
- **Reader or writer (D7):** writer for every new read (bounded; several are read right after a write: details after change-bill-to, pays-for after remove, customer view after save). Shared `GET work-orders` stays writer (`MoveWorkOrderOnBoardCommand` calls `matches()` after a write). `InvoiceGenerator` stays writer (shared with the QB sync right after commit). Public API repositories and Sales by Customer/Rep stay **reader** (already). FE refetch-after-mutation: details refetched after change-bill-to (writer) — none switched to the replica.
- **Derived data and backfills:** none; invoice snapshots are written once at creation.
- **Known risks:** no N+1 (Authorizer options one query; Pays-for one query); Bill To search debounced 300 ms; remove-as-default is one set-based UPDATE (skips `AuditStampListener` — acceptable, field not in the Public API).

### Security
- Tenant scoping on every new path (NFR-001): `MapEntity IN_CURRENT_WORKPLACE` for WOs, `IN_CURRENT_ORGANIZATION` for customers/vehicles, `MapId` + scoped repository lookup for Bill To/default ids (foreign id → 404). Delete-payer checks are organization-scoped (the PRD review flagged them as unscoped — they are scoped here).
- Authorization (NFR-005): new `DefaultBillToVoter` (server-side AP/AR + customer edit); change-bill-to type-aware WO / part sale edit; options/lists gated by view permissions; customer create/update deny the default key without permission.
- Integrity: Counter Sale never a Bill To / never has a default (msg D3 errors); a payment, deposit or credit can only touch its own account's documents (M3/M5, D8 credit check); invoice creation re-checks the Bill To under the row lock.
- No Golden Rule exemptions.

## 10. Requirement Traceability

| Requirement | Phase | Layer | Files | Status |
|---|---|---|---|---|
| S1-R1 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-R2 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-R3 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-R4 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-R5 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-R6 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-R7 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-R8 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-R9 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-R10 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-N1 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-N2 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-N3 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-N4 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-N5 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S1-E1 | Phase 2 | API+App | Customer/Customers default Bill To port, ChangeDefaultBillToController, ViewQueryHandler; app CustomerLeftSection.vue, bill-to/BillInvoicesToDialog.vue, PaysForDialog.vue, BillToSelect.vue | Planned |
| S2-R1 | Phase 2 | API+App | Customer Create/Change handlers + DTOs, DefaultBillToVoter; app CustomerDialog.vue, BillToSelect.vue | Planned |
| S2-R2 | Phase 2 | API+App | Customer Create/Change handlers + DTOs, DefaultBillToVoter; app CustomerDialog.vue, BillToSelect.vue | Planned |
| S2-R3 | Phase 2 | API+App | Customer Create/Change handlers + DTOs, DefaultBillToVoter; app CustomerDialog.vue, BillToSelect.vue | Planned |
| S2-R4 | Phase 2 | API+App | Customer Create/Change handlers + DTOs, DefaultBillToVoter; app CustomerDialog.vue, BillToSelect.vue | Planned |
| S2-R5 | Phase 2 | API+App | Customer Create/Change handlers + DTOs, DefaultBillToVoter; app CustomerDialog.vue, BillToSelect.vue | Planned |
| S2-R6 | Phase 2 | API+App | Customer Create/Change handlers + DTOs, DefaultBillToVoter; app CustomerDialog.vue, BillToSelect.vue | Planned |
| S2-R7 | Phase 2 | API+App | Customer Create/Change handlers + DTOs, DefaultBillToVoter; app CustomerDialog.vue, BillToSelect.vue | Planned |
| S2-R8 | Phase 2 | API+App | Customer Create/Change handlers + DTOs, DefaultBillToVoter; app CustomerDialog.vue, BillToSelect.vue | Planned |
| S2-N1 | Phase 2 | API+App | Customer Create/Change handlers + DTOs, DefaultBillToVoter; app CustomerDialog.vue, BillToSelect.vue | Planned |
| S2-N2 | Phase 2 | API+App | Customer Create/Change handlers + DTOs, DefaultBillToVoter; app CustomerDialog.vue, BillToSelect.vue | Planned |
| S2-N3 | Phase 2 | API+App | Customer Create/Change handlers + DTOs, DefaultBillToVoter; app CustomerDialog.vue, BillToSelect.vue | Planned |
| S3-R1 | Phase 3 | API+App | ChangeBillToCommandHandler, WorkOrder.php, ServiceWorkOrderOpener, PartSale CreateCommandHandler, split/reopen, WorkOrderDetailsFetcher; app CustomerCard.vue, BillToSelect.vue | Planned |
| S3-R2 | Phase 3 | API+App | ChangeBillToCommandHandler, WorkOrder.php, ServiceWorkOrderOpener, PartSale CreateCommandHandler, split/reopen, WorkOrderDetailsFetcher; app CustomerCard.vue, BillToSelect.vue | Planned |
| S3-R3 | Phase 3 | API+App | ChangeBillToCommandHandler, WorkOrder.php, ServiceWorkOrderOpener, PartSale CreateCommandHandler, split/reopen, WorkOrderDetailsFetcher; app CustomerCard.vue, BillToSelect.vue | Planned |
| S3-R4 | Phase 3 | API+App | ChangeBillToCommandHandler, WorkOrder.php, ServiceWorkOrderOpener, PartSale CreateCommandHandler, split/reopen, WorkOrderDetailsFetcher; app CustomerCard.vue, BillToSelect.vue | Planned |
| S3-R5 | Phase 3 | API+App | ChangeBillToCommandHandler, WorkOrder.php, ServiceWorkOrderOpener, PartSale CreateCommandHandler, split/reopen, WorkOrderDetailsFetcher; app CustomerCard.vue, BillToSelect.vue | Planned |
| S3-R6 | Phase 3 | API+App | ChangeBillToCommandHandler, WorkOrder.php, ServiceWorkOrderOpener, PartSale CreateCommandHandler, split/reopen, WorkOrderDetailsFetcher; app CustomerCard.vue, BillToSelect.vue | Planned |
| S3-R7 | Phase 3 | API+App | ChangeBillToCommandHandler, WorkOrder.php, ServiceWorkOrderOpener, PartSale CreateCommandHandler, split/reopen, WorkOrderDetailsFetcher; app CustomerCard.vue, BillToSelect.vue | Planned |
| S3-R8 | Phase 3 | API+App | ChangeBillToCommandHandler, WorkOrder.php, ServiceWorkOrderOpener, PartSale CreateCommandHandler, split/reopen, WorkOrderDetailsFetcher; app CustomerCard.vue, BillToSelect.vue | Planned |
| S3-R9 | Phase 3 | API+App | ChangeBillToCommandHandler, WorkOrder.php, ServiceWorkOrderOpener, PartSale CreateCommandHandler, split/reopen, WorkOrderDetailsFetcher; app CustomerCard.vue, BillToSelect.vue | Planned |
| S3-N1 | Phase 3 | API+App | ChangeBillToCommandHandler, WorkOrder.php, ServiceWorkOrderOpener, PartSale CreateCommandHandler, split/reopen, WorkOrderDetailsFetcher; app CustomerCard.vue, BillToSelect.vue | Planned |
| S3-N2 | Phase 3 | API+App | ChangeBillToCommandHandler, WorkOrder.php, ServiceWorkOrderOpener, PartSale CreateCommandHandler, split/reopen, WorkOrderDetailsFetcher; app CustomerCard.vue, BillToSelect.vue | Planned |
| S3-N3 | Phase 3 | API+App | ChangeBillToCommandHandler, WorkOrder.php, ServiceWorkOrderOpener, PartSale CreateCommandHandler, split/reopen, WorkOrderDetailsFetcher; app CustomerCard.vue, BillToSelect.vue | Planned |
| S4-R1 | Phase 3 | API+App | WorkOrderAuthorizerChanger, AuthorizerOptions query, WorkOrderDetailsFetcher; app CustomerCard.vue | Planned |
| S4-R2 | Phase 3 | API+App | WorkOrderAuthorizerChanger, AuthorizerOptions query, WorkOrderDetailsFetcher; app CustomerCard.vue | Planned |
| S4-R3 | Phase 3 | API+App | WorkOrderAuthorizerChanger, AuthorizerOptions query, WorkOrderDetailsFetcher; app CustomerCard.vue | Planned |
| S4-R4 | Phase 3 | API+App | WorkOrderAuthorizerChanger, AuthorizerOptions query, WorkOrderDetailsFetcher; app CustomerCard.vue | Planned |
| S4-R5 | Phase 3 | API+App | WorkOrderAuthorizerChanger, AuthorizerOptions query, WorkOrderDetailsFetcher; app CustomerCard.vue | Planned |
| S4-N1 | Phase 3 | API+App | WorkOrderAuthorizerChanger, AuthorizerOptions query, WorkOrderDetailsFetcher; app CustomerCard.vue | Planned |
| S4-N2 | Phase 3 | API+App | WorkOrderAuthorizerChanger, AuthorizerOptions query, WorkOrderDetailsFetcher; app CustomerCard.vue | Planned |
| S4-N3 | Phase 3 | API+App | WorkOrderAuthorizerChanger, AuthorizerOptions query, WorkOrderDetailsFetcher; app CustomerCard.vue | Planned |
| S5-R1 | Phase 3 | API+App | WorkOrderDetailsFetcher (invoice's Bill To while Invoiced, D23), WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S5-R2 | Phase 3 | API+App | WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S5-R3 | Phase 3 | API+App | WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S5-R4 | Phase 3 | API+App | WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S5-R5 | Phase 3 | API+App | WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S5-R6 | Phase 3 | API+App | WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S5-R7 | Phase 3 | API+App | WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S5-R8 | Phase 3 | API+App | WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S5-N1 | Phase 3 | API+App | WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S5-N2 | Phase 3 | API+App | WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S5-N3 | Phase 3 | API+App | WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S5-E1 | Phase 3 | API+App | WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S5-E2 | Phase 3 | API+App | WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S5-E3 | Phase 3 | API+App | WorkOrder::changeBillTo, WorkOrderDepositHoldQueryRepository, BillToLockedError, BillToHeldByDepositsError; app CustomerCard.vue, billTo.ts | Planned |
| S6-R1 | Phase 3 | API+App | ChangeCustomer/ChangeCommandHandler, WorkOrder::moveToCustomer; app CustomerCard.vue | Planned |
| S6-R2 | Phase 3 | API+App | ChangeCustomer/ChangeCommandHandler, WorkOrder::moveToCustomer; app CustomerCard.vue | Planned |
| S6-R3 | Phase 3 | API+App | ChangeCustomer/ChangeCommandHandler, WorkOrder::moveToCustomer; app CustomerCard.vue | Planned |
| S6-N1 | Phase 3 | API+App | ChangeCustomer/ChangeCommandHandler, WorkOrder::moveToCustomer; app CustomerCard.vue | Planned |
| S6-E1 | Phase 3 | API+App | ChangeCustomer/ChangeCommandHandler, WorkOrder::moveToCustomer; app CustomerCard.vue | Planned |
| S7-R1 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-R1a | Phase 4 | API | InvoiceBuilder (saved phone on every new invoice), preview/estimate data providers (saved ?? live) | Planned |
| S7-R2 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-R3 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-R4 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-R5 | Phase 3 | API+App | WorkOrderDetailsFetcher (is_over_limit on the Bill To); app OrderStatusCard badges (unchanged) | Planned |
| S7-R5a | Phase 4 | App | WorkOrderDialog.vue New Work Order prompts | Planned |
| S7-R6 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-R7 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-R8 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-R9 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-R10 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-R11 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-N1 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-N2 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-N3 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-N4 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S7-E1 | Phase 4 | API+App | InvoiceCreationGuard, CreateInvoiceCommandHandler, InvoiceBuilder, Invoice.php; app useCreateInvoiceGate.ts, CreditHoldBanner.vue, Invoice.vue, WorkOrderLeftSection.vue | Planned |
| S8-R1 | Phase 4 | API | templates/invoices/*.twig, InvoicePreviewDto, InvoiceEstimateDto, data providers, Sales by Customer/Rep fetchers | Planned |
| S8-R2 | Phase 4 | API | templates/invoices/*.twig, InvoicePreviewDto, InvoiceEstimateDto, data providers, Sales by Customer/Rep fetchers | Planned |
| S8-R3 | Phase 4 | API | templates/invoices/*.twig, InvoicePreviewDto, InvoiceEstimateDto, data providers, Sales by Customer/Rep fetchers | Planned |
| S8-R4 | Phase 4 | API | templates/invoices/*.twig, InvoicePreviewDto, InvoiceEstimateDto, data providers, Sales by Customer/Rep fetchers | Planned |
| S8-R5 | Phase 4 | API | templates/invoices/*.twig, InvoicePreviewDto, InvoiceEstimateDto, data providers, Sales by Customer/Rep fetchers | Planned |
| S8-R6 | Phase 4 | API | templates/invoices/*.twig, InvoicePreviewDto, InvoiceEstimateDto, data providers, Sales by Customer/Rep fetchers | Planned |
| S8-R7 | Phase 4 | API | templates/invoices/*.twig, InvoicePreviewDto, InvoiceEstimateDto, data providers, Sales by Customer/Rep fetchers | Planned |
| S8-R8 | Phase 4 | API | templates/invoices/*.twig, InvoicePreviewDto, InvoiceEstimateDto, data providers, Sales by Customer/Rep fetchers | Planned |
| S8-R9 | Phase 4 | API | templates/invoices/*.twig, InvoicePreviewDto, InvoiceEstimateDto, data providers, Sales by Customer/Rep fetchers | Planned |
| S8-R10 | Phase 4 | API | templates/invoices/*.twig, InvoicePreviewDto, InvoiceEstimateDto, data providers, Sales by Customer/Rep fetchers | Planned |
| S8-N1 | Phase 4 | API | templates/invoices/*.twig, InvoicePreviewDto, InvoiceEstimateDto, data providers, Sales by Customer/Rep fetchers | Planned |
| S8-N2 | Phase 4 | API | templates/invoices/*.twig, InvoicePreviewDto, InvoiceEstimateDto, data providers, Sales by Customer/Rep fetchers | Planned |
| S8-N3 | Phase 4 | API | templates/invoices/*.twig, InvoicePreviewDto, InvoiceEstimateDto, data providers, Sales by Customer/Rep fetchers | Planned |
| S9-R1 | Phase 5 | App | app Invoice.vue (pickBillToEmailContact); SendEmailDialog unchanged | Planned |
| S9-R2 | Phase 5 | App | app Invoice.vue (pickBillToEmailContact); SendEmailDialog unchanged | Planned |
| S9-R3 | Phase 5 | App | app Invoice.vue (pickBillToEmailContact); SendEmailDialog unchanged | Planned |
| S9-R4 | Phase 5 | App | app Invoice.vue (pickBillToEmailContact); SendEmailDialog unchanged | Planned |
| S9-R5 | Phase 5 | App | app Invoice.vue (pickBillToEmailContact); SendEmailDialog unchanged | Planned |
| S9-N1 | Phase 5 | App | app Invoice.vue (pickBillToEmailContact); SendEmailDialog unchanged | Planned |
| S9-N2 | Phase 5 | App | none — no Department control added (pickBillToEmailContact reads the existing field) | Planned |
| S10-R1 | Phase 5 | API+App | Deposit CreateCommandHandler, PaymentDocumentsLoader, CreditMemo CreateCommandHandler, SalesRevenuePopulation, ListUnpaidTransactionsQueryHandler; app UnpaidTransactionsTable.vue, Invoice.vue | Planned |
| S10-R2 | Phase 5 | API+App | Deposit CreateCommandHandler, PaymentDocumentsLoader, CreditMemo CreateCommandHandler, SalesRevenuePopulation, ListUnpaidTransactionsQueryHandler; app UnpaidTransactionsTable.vue, Invoice.vue | Planned |
| S10-R3 | Phase 5 | API+App | Deposit CreateCommandHandler, PaymentDocumentsLoader, CreditMemo CreateCommandHandler, SalesRevenuePopulation, ListUnpaidTransactionsQueryHandler; app UnpaidTransactionsTable.vue, Invoice.vue | Planned |
| S10-R4 | Phase 5 | API+App | Deposit CreateCommandHandler, PaymentDocumentsLoader, CreditMemo CreateCommandHandler, SalesRevenuePopulation, ListUnpaidTransactionsQueryHandler; app UnpaidTransactionsTable.vue, Invoice.vue | Planned |
| S10-R5 | Phase 5 | API+App | Deposit CreateCommandHandler, PaymentDocumentsLoader, CreditMemo CreateCommandHandler, SalesRevenuePopulation, ListUnpaidTransactionsQueryHandler; app UnpaidTransactionsTable.vue, Invoice.vue | Planned |
| S10-R6 | Phase 5 | API+App | Deposit CreateCommandHandler, PaymentDocumentsLoader, CreditMemo CreateCommandHandler, SalesRevenuePopulation, ListUnpaidTransactionsQueryHandler; app UnpaidTransactionsTable.vue, Invoice.vue | Planned |
| S10-R7 | Phase 5 | API+App | Deposit CreateCommandHandler, PaymentDocumentsLoader, CreditMemo CreateCommandHandler, SalesRevenuePopulation, ListUnpaidTransactionsQueryHandler; app UnpaidTransactionsTable.vue, Invoice.vue | Planned |
| S10-R8 | Phase 5 | API+App | Deposit CreateCommandHandler, PaymentDocumentsLoader, CreditMemo CreateCommandHandler, SalesRevenuePopulation, ListUnpaidTransactionsQueryHandler; app UnpaidTransactionsTable.vue, Invoice.vue | Planned |
| S10-R9 | Phase 5 | API+App | AutoApplyDepositsService (D21), Deposit CreateCommandHandler, PaymentDocumentsLoader, CreditMemo CreateCommandHandler, SalesRevenuePopulation, ListUnpaidTransactionsQueryHandler; app UnpaidTransactionsTable.vue, Invoice.vue | Planned |
| S10-N1 | Phase 5 | API+App | Deposit CreateCommandHandler, PaymentDocumentsLoader, CreditMemo CreateCommandHandler, SalesRevenuePopulation, ListUnpaidTransactionsQueryHandler; app UnpaidTransactionsTable.vue, Invoice.vue | Planned |
| S10-N2 | Phase 5 | API+App | Deposit CreateCommandHandler, PaymentDocumentsLoader, CreditMemo CreateCommandHandler, SalesRevenuePopulation, ListUnpaidTransactionsQueryHandler; app UnpaidTransactionsTable.vue, Invoice.vue | Planned |
| S10-N3 | Phase 5 | API+App | Deposit CreateCommandHandler, PaymentDocumentsLoader, CreditMemo CreateCommandHandler, SalesRevenuePopulation, ListUnpaidTransactionsQueryHandler; app UnpaidTransactionsTable.vue, Invoice.vue | Planned |
| S11-R1 | Phase 5 | App | app InvoiceWarningDialog.vue, Invoice.vue (BE: invoice payload `bill_to_company_id` / `bill_to_company_name`, Phase 5) | Planned |
| S11-R2 | Phase 5 | App | app InvoiceWarningDialog.vue, Invoice.vue (BE: invoice payload `bill_to_company_id` / `bill_to_company_name`, Phase 5) | Planned |
| S11-R3 | Phase 5 | App | app InvoiceWarningDialog.vue, Invoice.vue (BE: invoice payload `bill_to_company_id` / `bill_to_company_name`, Phase 5) | Planned |
| S11-R4 | Phase 5 | App | app InvoiceWarningDialog.vue, Invoice.vue (BE: invoice payload `bill_to_company_id` / `bill_to_company_name`, Phase 5) | Planned |
| S11-R5 | Phase 5 | App | app InvoiceWarningDialog.vue, Invoice.vue (BE: invoice payload `bill_to_company_id` / `bill_to_company_name`, Phase 5) | Planned |
| S11-R6 | Phase 5 | App | app InvoiceWarningDialog.vue, Invoice.vue (BE: invoice payload `bill_to_company_id` / `bill_to_company_name`, Phase 5) | Planned |
| S11-R7 | Phase 5 | App | app InvoiceWarningDialog.vue, Invoice.vue (BE: invoice payload `bill_to_company_id` / `bill_to_company_name`, Phase 5) | Planned |
| S11-N1 | Phase 5 | App | app InvoiceWarningDialog.vue, Invoice.vue (BE: invoice payload `bill_to_company_id` / `bill_to_company_name`, Phase 5) | Planned |
| S11-E1 | Phase 5 | App | app InvoiceWarningDialog.vue, Invoice.vue (BE: invoice payload `bill_to_company_id` / `bill_to_company_name`, Phase 5) | Planned |
| S12-R1 | Phase 2 | API+App | DeleteCommand, DeleteCommandHandler, WorkOrderBillToQueryRepository, RemoveAsDefaultBillTo; app DeleteCustomerBlockedDialog.vue, RemoveDefaultBillToDialog.vue, CustomerDialog.vue | Planned |
| S12-R2 | Phase 2 | API+App | DeleteCommand, DeleteCommandHandler, WorkOrderBillToQueryRepository, RemoveAsDefaultBillTo; app DeleteCustomerBlockedDialog.vue, RemoveDefaultBillToDialog.vue, CustomerDialog.vue | Planned |
| S12-R3 | Phase 2 | API+App | DeleteCommand, DeleteCommandHandler, WorkOrderBillToQueryRepository, RemoveAsDefaultBillTo; app DeleteCustomerBlockedDialog.vue, RemoveDefaultBillToDialog.vue, CustomerDialog.vue | Planned |
| S12-R4 | Phase 2 | API+App | DeleteCommand, DeleteCommandHandler, WorkOrderBillToQueryRepository, RemoveAsDefaultBillTo; app DeleteCustomerBlockedDialog.vue, RemoveDefaultBillToDialog.vue, CustomerDialog.vue | Planned |
| S12-R5 | Phase 2 | API+App | DeleteCommand, DeleteCommandHandler, WorkOrderBillToQueryRepository, RemoveAsDefaultBillTo; app DeleteCustomerBlockedDialog.vue, RemoveDefaultBillToDialog.vue, CustomerDialog.vue | Planned |
| S12-R6 | Phase 2 | API+App | DeleteCommand, DeleteCommandHandler, WorkOrderBillToQueryRepository, RemoveAsDefaultBillTo; app DeleteCustomerBlockedDialog.vue, RemoveDefaultBillToDialog.vue, CustomerDialog.vue | Planned |
| S12-R7 | Phase 2 | API+App | DeleteCommand, DeleteCommandHandler, WorkOrderBillToQueryRepository, RemoveAsDefaultBillTo; app DeleteCustomerBlockedDialog.vue, RemoveDefaultBillToDialog.vue, CustomerDialog.vue | Planned |
| S12-R8 | Phase 2 | API+App | DeleteCommand, DeleteCommandHandler, WorkOrderBillToQueryRepository, RemoveAsDefaultBillTo; app DeleteCustomerBlockedDialog.vue, RemoveDefaultBillToDialog.vue, CustomerDialog.vue | Planned |
| S12-N1 | Phase 2 | API+App | DeleteCommand, DeleteCommandHandler, WorkOrderBillToQueryRepository, RemoveAsDefaultBillTo; app DeleteCustomerBlockedDialog.vue, RemoveDefaultBillToDialog.vue, CustomerDialog.vue | Planned |
| S13-R1 | Phase 3 | API+App | WorkOrderHistoryEvents, WorkOrderEventDispatcher::recordBillToChanged; app AuditLogDialog.vue | Planned |
| S13-R2 | Phase 3 | API+App | WorkOrderHistoryEvents, WorkOrderEventDispatcher::recordBillToChanged; app AuditLogDialog.vue | Planned |
| S13-R3 | Phase 3 | API+App | WorkOrderHistoryEvents, WorkOrderEventDispatcher::recordBillToChanged; app AuditLogDialog.vue | Planned |
| S13-N1 | Phase 3 | API+App | WorkOrderHistoryEvents, WorkOrderEventDispatcher::recordBillToChanged; app AuditLogDialog.vue | Planned |
| S13-N2 | Phase 3 | API+App | WorkOrderHistoryEvents, WorkOrderEventDispatcher::recordBillToChanged; app AuditLogDialog.vue | Planned |
| S14-R1 | Phase 7 | API+App | WorkOrderListingCriteriaApplier, WorkOrderListCriteria, DbalWorkOrderListingFetcher, AssetWorkOrderCustomers query; app VehicleWorkOrdersTab.vue | Planned |
| S14-R2 | Phase 7 | API+App | WorkOrderListingCriteriaApplier, WorkOrderListCriteria, DbalWorkOrderListingFetcher, AssetWorkOrderCustomers query; app VehicleWorkOrdersTab.vue | Planned |
| S14-R3 | Phase 7 | API+App | WorkOrderListingCriteriaApplier, WorkOrderListCriteria, DbalWorkOrderListingFetcher, AssetWorkOrderCustomers query; app VehicleWorkOrdersTab.vue | Planned |
| S14-R4 | Phase 7 | API+App | WorkOrderListingCriteriaApplier, WorkOrderListCriteria, DbalWorkOrderListingFetcher, AssetWorkOrderCustomers query; app VehicleWorkOrdersTab.vue | Planned |
| S14-R5 | Phase 7 | API+App | WorkOrderListingCriteriaApplier, WorkOrderListCriteria, DbalWorkOrderListingFetcher, AssetWorkOrderCustomers query; app VehicleWorkOrdersTab.vue | Planned |
| S14-R6 | Phase 7 | API+App | WorkOrderListingCriteriaApplier, WorkOrderListCriteria, DbalWorkOrderListingFetcher, AssetWorkOrderCustomers query; app VehicleWorkOrdersTab.vue | Planned |
| S14-R7 | Phase 7 | API+App | WorkOrderListingCriteriaApplier, WorkOrderListCriteria, DbalWorkOrderListingFetcher, AssetWorkOrderCustomers query; app VehicleWorkOrdersTab.vue | Planned |
| S14-N1 | Phase 7 | API+App | WorkOrderListingCriteriaApplier, WorkOrderListCriteria, DbalWorkOrderListingFetcher, AssetWorkOrderCustomers query; app VehicleWorkOrdersTab.vue | Planned |
| S15-R1 | Phase 9 | API+App | Bill To options + WorkOrder/Company guards, conversion hooks; app CustomerCard.vue (after SV-11665) | Planned |
| S15-R2 | Phase 9 | API+App | Bill To options + WorkOrder/Company guards, conversion hooks; app CustomerCard.vue (after SV-11665) | Planned |
| S15-R3 | Phase 9 | API+App | Bill To options + WorkOrder/Company guards, conversion hooks; app CustomerCard.vue (after SV-11665) | Planned |
| S15-R4 | Phase 9 | API+App | Bill To options + WorkOrder/Company guards, conversion hooks; app CustomerCard.vue (after SV-11665) | Planned |
| S15-R5 | Phase 9 | API+App | Bill To options + WorkOrder/Company guards, conversion hooks; app CustomerCard.vue (after SV-11665) | Planned |
| S15-N1 | Phase 9 | API+App | Bill To options + WorkOrder/Company guards, conversion hooks; app CustomerCard.vue (after SV-11665) | Planned |
| S16-R1 | Phase 6 | API + portal app | portal app: Bill To visibility in `InvoicesService` (D10); core: CustomerPortal InvoicesQueryBuilder, InvoiceResource, FindByIdsController, WorkOrderResource, CustomerPortalInvoiceCreatedNotifier, CreateDepositRequestDto (portal app = release dependency) | Planned |
| S16-R2 | Phase 6 | API | CustomerPortal InvoicesQueryBuilder, InvoiceResource, FindByIdsController, WorkOrderResource, CustomerPortalInvoiceCreatedNotifier, CreateDepositRequestDto (portal app = release dependency) | Planned |
| S16-R3 | Phase 6 | API | CustomerPortal InvoicesQueryBuilder, InvoiceResource, FindByIdsController, WorkOrderResource, CustomerPortalInvoiceCreatedNotifier, CreateDepositRequestDto (portal app = release dependency) | Planned |
| S16-R4 | Phase 6 | API | CustomerPortal InvoicesQueryBuilder, InvoiceResource, FindByIdsController, WorkOrderResource, CustomerPortalInvoiceCreatedNotifier, CreateDepositRequestDto (portal app = release dependency) | Planned |
| S16-R5 | Phase 6 | API + portal app | portal app: Bill To visibility in `InvoicesService` (D10); core: CustomerPortal InvoicesQueryBuilder, InvoiceResource, FindByIdsController, WorkOrderResource, CustomerPortalInvoiceCreatedNotifier, CreateDepositRequestDto (portal app = release dependency) | Planned |
| S16-R6 | Phase 6 | API | CustomerPortal InvoicesQueryBuilder, InvoiceResource, FindByIdsController, WorkOrderResource, CustomerPortalInvoiceCreatedNotifier, CreateDepositRequestDto (portal app = release dependency) | Planned |
| S16-R7 | Phase 6 | API | CheckDepositController (pre-charge, D19), CreateDepositRequestDto + DepositBillToChangedError (backstop) (portal app calls the check = release dependency) | Planned |
| S16-N1 | Phase 6 | API | CustomerPortal InvoicesQueryBuilder, InvoiceResource, FindByIdsController, WorkOrderResource, CustomerPortalInvoiceCreatedNotifier, CreateDepositRequestDto (portal app = release dependency) | Planned |
| S16-E1 | Phase 6 | API | DepositBillToChangedError backstop on deposit create (D19); refund = portal app | Planned |
| S17-R1 | Phase 6 | API | InvoiceCreateSyncService, ExternalCustomerResolver, UnexportedItemCustomerNameFetcher | Planned |
| S17-R2 | Phase 6 | API | InvoiceCreateSyncService, ExternalCustomerResolver, UnexportedItemCustomerNameFetcher | Planned |
| S17-R3 | Phase 6 | API | InvoiceCreateSyncService, ExternalCustomerResolver, UnexportedItemCustomerNameFetcher | Planned |
| S17-R4 | Phase 6 | API | InvoiceCreateSyncService, ExternalCustomerResolver, UnexportedItemCustomerNameFetcher | Planned |
| S17-R4a | Phase 6 | API | ExternalCustomerResolver flag off for every other caller (D17); tests assert today's EQB094 path; payment on a held bill-to invoice per Q11 (open) | Planned |
| S17-R5 | Phase 6 | API | InvoiceCreateSyncService, ExternalCustomerResolver, UnexportedItemCustomerNameFetcher | Planned |
| S17-N1 | Phase 6 | API | InvoiceCreateSyncService, ExternalCustomerResolver, UnexportedItemCustomerNameFetcher | Planned |
| S17-N2 | Phase 6 | API | InvoiceCreateSyncService, ExternalCustomerResolver, UnexportedItemCustomerNameFetcher | Planned |
| S18-R1 | Phase 6 | API | InvoiceCreatedPayloadBuilder, HistoricalReplayEvidenceFetcher, IbsCatchUpSourceFetcher, docs/integration (PATCH bump) | Planned |
| S18-R2 | Phase 6 | API | InvoiceCreatedPayloadBuilder, HistoricalReplayEvidenceFetcher, IbsCatchUpSourceFetcher, docs/integration (PATCH bump) | Planned |
| S18-R3 | Phase 6 | API | InvoiceCreatedPayloadBuilder, HistoricalReplayEvidenceFetcher, IbsCatchUpSourceFetcher, docs/integration (PATCH bump) | Planned |
| S18-R4 | Phase 6 | API | InvoiceCreatedPayloadBuilder, HistoricalReplayEvidenceFetcher, IbsCatchUpSourceFetcher, docs/integration (PATCH bump) | Planned |
| S18-R5 | Phase 5, 6 | API | deposit/payment/credit land on the Bill To account (Phase 5); outbox deposit/payment/credit payloads already take the account's company — functional tests assert it (Phase 6) | Planned |
| S18-N1 | Phase 6 | API | InvoiceCreatedPayloadBuilder, HistoricalReplayEvidenceFetcher, IbsCatchUpSourceFetcher, docs/integration (PATCH bump) | Planned |
| S19-R1 | Phase 6 | API | RemitToResolver, PrepareIbsCustomerInvoicesService, ListIbsTransactions/ListIbsBatches/BatchExport handlers, IbsCreditReadFragment, InvoiceBuilder (saved IBS) | Planned |
| S19-R1a | Phase 6 | API | RemitToResolver on the estimate path (current Bill To) | Planned |
| S19-R2 | Phase 4, 6 | API | RemitToResolver, PrepareIbsCustomerInvoicesService, ListIbsTransactions/ListIbsBatches/BatchExport handlers, IbsCreditReadFragment, InvoiceBuilder (saved IBS) | Planned |
| S19-R3 | Phase 6 | API | RemitToResolver, PrepareIbsCustomerInvoicesService, ListIbsTransactions/ListIbsBatches/BatchExport handlers, IbsCreditReadFragment, InvoiceBuilder (saved IBS) | Planned |
| S19-R4 | Phase 6 | API | RemitToResolver, PrepareIbsCustomerInvoicesService, ListIbsTransactions/ListIbsBatches/BatchExport handlers, IbsCreditReadFragment, InvoiceBuilder (saved IBS) | Planned |
| S19-R5 | Phase 7 | API | Reporting/Export/Service/InvoiceGenerator, CustomerInvoice | Planned |
| S19-R6 | Phase 7 | API | Reporting/Export/Service/InvoiceGenerator, CustomerInvoice | Planned |
| S19-R7 | Phase 7 | API | OpenApi WorkOrderOutputDto/InvoiceOutputDto, query repositories, list filters, docs/api/v1/changelog.md | Planned |
| S19-R8 | Phase 7 | API | OpenApi WorkOrderOutputDto/InvoiceOutputDto, query repositories, list filters, docs/api/v1/changelog.md | Planned |
| S19-R9 | Phase 7 | API | OpenApi WorkOrderOutputDto/InvoiceOutputDto, query repositories, list filters, docs/api/v1/changelog.md | Planned |
| S19-R10 | Phase 4 | API | InvoiceCreationGuard, OpenApi Invoice CreateController | Planned |
| S19-N1 | Phase 7 | API | Reporting/Export/Service/InvoiceGenerator, CustomerInvoice | Planned |
| S19-N2 | Phase 7 | API | Reporting/Export/Service/InvoiceGenerator, CustomerInvoice | Planned |
| S19-N3 | Phase 7 | API | OpenApi WorkOrderOutputDto/InvoiceOutputDto, query repositories, list filters, docs/api/v1/changelog.md | Planned |
| S19-N4 | Phase 6 | API | RemitToResolver, PrepareIbsCustomerInvoicesService, ListIbsTransactions/ListIbsBatches/BatchExport handlers, IbsCreditReadFragment, InvoiceBuilder (saved IBS) | Planned |
| NFR-001 | Phase 2–8 | API | scoped resolution on every new endpoint (MapEntity/MapId), Dbal repos org/workplace scoped | Planned |
| NFR-002 | Phase 2, 3, 7 | API | bounded/indexed reads: BillToOptions, CustomerDefaultBillTo, AssetWorkOrderCustomers, WorkOrderListingCriteriaApplier (D16) | Planned |
| NFR-003 | Phase 0, 1, 8 | API | 3 migrations (nullable, INSTANT, no FK); whole-row reader prep PR (D22) | Planned |
| NFR-004 | Phase 3, 4, 5 | API | ChangeBillToCommandHandler, CreateInvoiceCommandHandler, Deposit CreateCommandHandler, ChangeCustomer handler (WO row lock) | Planned |
| NFR-005 | Phase 2, 3 | API | DefaultBillToVoter, ChangeBillToController, options controllers | Planned |
| NFR-006 | Phase 2, 3, 4, 5 | API+App | CodedError errors (D12); app toasts via 400/409 | Planned |
| NFR-007 | Phase 1 | API | WorkOrder::getBillToCompanyId(), NULLIF in every SQL | Planned |
| NFR-008 | Phase 6 | API | docs/integration README + composer.json PATCH bump | Planned |

Every requirement from Section 1 appears above (191 PRD requirement IDs + 8 NFRs, PRD v18). Phase 1 (schema/domain core) and Phase 8 (hardening) underlie every row.

## 11. Verification Tickets

All are Tasks under epic SV-12289, Product Area Customers, linked "relates to" their stories, created 2026-11-24.

| Ticket | Title | Covers | Linked stories | Assignee |
|--------|-------|--------|----------------|----------|
| [SV-13228](https://shopview.atlassian.net/browse/SV-13228) | Phase 1: database and core rules | NFR-003, NFR-007 | SV-12303, SV-12305, SV-12309 | unassigned |
| [SV-13229](https://shopview.atlassian.net/browse/SV-13229) | Phase 2: customer default Bill To, Address 2, deleting a payer | S1-*, S2-*, S12-*, NFR-001/002/005/006 | SV-12303, SV-12304, SV-12314 | unassigned |
| [SV-13230](https://shopview.atlassian.net/browse/SV-13230) | Phase 3: Bill To on the work order and part sale | S3-*, S4-*, S5-*, S6-*, S7-R5, S13-*, NFR-001/002/004/005/006 | SV-12305, SV-12306, SV-12307, SV-12308, SV-12315 | unassigned |
| [SV-13231](https://shopview.atlassian.net/browse/SV-13231) | Phase 4: invoicing and printed documents | S7-*, S8-*, S19-R2, S19-R10, NFR-001/004/006 | SV-12309, SV-12310, SV-12321 | unassigned |
| [SV-13232](https://shopview.atlassian.net/browse/SV-13232) | Phase 5: getting paid | S9-*, S10-*, S11-*, S18-R5, NFR-001/004/006 | SV-12311, SV-12312, SV-12313, SV-12320 | unassigned |
| [SV-13233](https://shopview.atlassian.net/browse/SV-13233) | Phase 6: portal, QuickBooks, AccountingHub, IBS | S16-*, S17-*, S18-*, S19-R1..R4, S19-R1a, S19-N4, NFR-001/008 | SV-12318, SV-12319, SV-12320, SV-12321 | unassigned |
| [SV-13234](https://shopview.atlassian.net/browse/SV-13234) | Phase 7: asset tab, invoice export, Public API | S14-*, S19-R5..R9, S19-N1..N3, NFR-001/002 | SV-12316, SV-12321 | unassigned |
| [SV-13235](https://shopview.atlassian.net/browse/SV-13235) | Phase 8: hardening and regression | NFR-001 … NFR-008 | all stories except SV-12317 | unassigned |
| [SV-13236](https://shopview.atlassian.net/browse/SV-13236) | Story 15 (Phase 9, conditional on SV-11665) | S15-* | SV-12317 | unassigned |

When all these tickets are marked Done, the feature is ready for QA.
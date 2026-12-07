# Ship To — Technical Implementation Plan

<!-- tech-plan-readiness:start -->
> ✅ **READY FOR IMPLEMENTATION.** The /tech-plan readiness check passed on 2026-12-04 (52/52 checks) against PRD page version 21. Verification tickets: SV-13851, SV-13852, SV-13853, SV-13854, SV-13855, SV-13856, SV-13857, SV-13858. Implementation gates carried in the plan: Bill To branch pushed.
<!-- tech-plan-readiness:end -->

**Date:** 2026-12-04
**PRD:** [Ship To — "Ready for tech plan 2026-12-01"](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1044676610/Ship+To) (Confluence page version 21)
**Jira epic:** [SV-13430](https://shopview.atlassian.net/browse/SV-13430) — stories SV-13627 to SV-13641
**Design:** [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL) — design authority Nenad Vasic
_(see the 🎨 Design access note in Section 0)_
**Depends on:** Bill To — [SV-12289](https://shopview.atlassian.net/browse/SV-12289), [Bill To PRD](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1003585538/Bill+To) (the contract for every shared piece; see Section 2.3)
**Tech stack:** Symfony 7.4 / PHP 8.5 / Doctrine (api), Vue 3 + Quasar + TanStack Query (app), Twig + WeasyPrint (printed documents)
**Estimated complexity:** High — 179 requirements across 15 stories; touches tax resolution, invoicing, QuickBooks, printed documents and five existing windows

---

## 0. Execution State

_Keep this block current so any agent (or person) can resume mid-flight — this plan may be executed by someone who did not write it._

- **Status:** Not started. Gate met on 2026-12-07: Nikola Milosevic's Bill To (SV-12289) branch is on origin as `origin/SV-12289-bill-to-feature`, draft PR https://github.com/ShopView/shopview/pull/4807 (Phases 0–9, head `467c932989`, level with develop). The Ship To branch is cut from it (decision D24).
- **Current phase:** —
- **Last completed:** —
- **Branch:** — _(one branch and one PR for Phases 1–8, cut from `origin/SV-12289-bill-to-feature`; Phase 0 is its own small PR off `develop` (D32) — never from `origin/SV-13430-ship-to` or `origin/SV-12289-bill-to` (one word shorter), which are Chris's prototypes. While #4807 is open, the Ship To PR's base is `SV-12289-bill-to-feature`, so its diff shows only Ship To; retarget it to `develop` once #4807 merges. Bill To is still moving, so merge the latest `origin/SV-12289-bill-to-feature` in before each phase. The branch's first commit adds this plan file under `docs/tech-plans/`; it is untracked in the main checkout.)_
- **Read Bill To's code, not develop's.** The plan's paths and code claims were checked on develop @ `7c23f9f3b1` (2026-12-04) and re-checked on the Bill To branch on 2026-12-07: every file the plan modifies exists there. Bill To rewrote several of them heavily: `CustomerCard.vue`, `CustomerDialog.vue`, `ChangeCustomer/ChangeCommandHandler.php` (a new deposit rule), `InvoiceBuilder.php` and the invoice templates. Implementer agents read the branch's version of a file before planning an edit to it.
- **Phase commits:** — _(`Phase N: done @ <sha>`, one commit per phase; the last SHA is where the next phase starts)_
- **Release line:** decided at branch cut; Ship To ships in the release after Bill To (epic SV-13430).
- **Open questions / blockers:** None for starting. Q1 (Public API creation path) was answered on the PRD, comment 1056538632, and the PRD now states it in S8-R9 (page version 21). Before Phase 1, the Ship To implementer opens the Phase 0 prep PR off develop (D32). It must be released before Ship To, so a rollback from Ship To doesn't break the Customers list (Section 8).

### PRD baseline

| | |
|---|---|
| **PRD version this plan is built on** | "Ready for tech plan 2026-12-01" — Confluence page version **21** (S8-R9 rewritten 2026-12-04), read in full 2026-12-04 |
| **Exact baseline text** | [page version 21](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=1044676610&pageVersion=21) (Confluence keeps every version; diff it against the current one in the page history → Compare) |
| **Last audited against** | page version 21 (2026-12-04) |
| **Design baseline** | Ship To design canvas, version `1796614122-dde8` (boards address-\*, customer-\*, asset-\*, wo-\*, ps-\*, doc-\*, tax-\*, report-sales-tax, rd-\*, dark-\*). The plan was written against the canvas of 2026-12-04, and the version id was recorded on 2026-12-07; the canvas shows no edit dates. If the live version differs, diff the boards a phase cites before building that phase. |

**When the PRD changes:** compare the current page version with the baseline above. If it moved, diff baseline → current, re-check every changed requirement against Sections 1, 3, 6, 10 and the appendices, re-run the fresh-eyes audit, then add a row to the revision history below and move the baseline. A comment reply or the PRD's change-log line is never a substitute for the diff — other people edit the page without notice.

### Plan revision history

| Rev | Date | PRD (page version) | Audited | What changed in the plan |
|---|---|---|---|---|
| 1 | 2026-12-04 | Ready for tech plan 2026-12-01 (20) | — | First plan |
| 2 | 2026-12-04 | Ready for tech plan 2026-12-01 (21) | page 21 | Q1 answered: a Public API work order takes the S8-R1 to S8-R3 default (S8-R9 rewritten). D10 decided. Fresh-eyes audit fixes: Sales Tax export stack and mapper named (S12-R4), picker typing filter (S5-R11), autocomplete wiring (S3-R13), country default source (S3-R19), S3-E1/S3-E2 behavior, word-start search shape (S6-R6), every creation path named through `ServiceWorkOrderOpener` (S8-R7), deposits (S9-R7), S1-R5 credited to Phase 2, M2 sentence rules, invoice reversal, M3 not M1 on "Update All", asset-editor access to the picker, phone mask per country (D22), pointer and tax FKs settled, unused address-book index dropped, wrong code claims corrected. Second audit: Customers-edit gate on customer saves and `save_to_customer` (D27), Public API asset update leaves the Ship To alone (D6), no log entry for a creation default (D21), legacy no-charge template (D29), M2 `kind`, word-start search in SQL, Phase 1 no longer needs Phase 2's columns. A proposed decision to make the export follow the list's sort was withdrawn as outside the PRD. Third audit: cross-context writes moved to events and published ports (D31), permission atoms stated (D30), credit and snapshot documents carry the Ship To, Sales Tax sort reuses the existing pagination sort, split/reopen copy the pointer, Change Customer's three exit paths, State/Province stored as the full name, explicit pointer clearing, FK index and online FK add, rollback-window list completed. Fourth audit: Ship To tax gated on the work-order edit bundle check, not the broad atom (D30 rewritten); "Update All" and the M2 list use Change Customer's type-aware edit check; Sales Tax sort matches the snake_cased key; cross-context events are integration events and held ops publish them; Invoicing resolver in Application; online index syntax. |
| 3 | 2026-12-07 | Ready for tech plan 2026-12-01 (21) | page 21 | Pre-implementation review against the PRD and Nikola's Bill To branch (PR #4807). No requirement changed. Gate met; the branch named exactly, with PR base and code-reading rules. New Phase 0 (D32): a one-line prep PR off develop strips `company.default_ship_to_address_id` from the Customers list's `c.*`, released before Ship To. Section 8 is corrected: the previous release does read that column. Counter Sale flag: reuse Bill To's `is_system_default` (D18 rewritten). Address 2: Bill To built the control inline in `CustomerDialog.vue`, so Phase 6 extracts it for both windows. Credit templates have no Bill To address row to build on. Phone-width browser-walk added for the mobile-optimized Stories 3–6, 8 and 9 (Phase 7). Design version id recorded. |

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

**Requirement IDs.** The PRD already gives every requirement a stable, story-scoped ID (`S<story>-R<n>`, `-N<n>` for negative cases, `-E<n>` for edge cases). This plan uses those 179 IDs as its requirement set instead of inventing a parallel `FR-xxx` numbering (decision D1). Story *n* maps one-to-one to its Jira story, shown in each heading. The text below is the PRD's, verbatim, without the Design lines (see the 🎨 note).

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
- **S1-R7:** Cancel or the close X discards every held change; nothing is saved.
- **S1-R8:** Editing an address that Open documents use still asks M2 (Story 10) in Edit Address; the answer is applied at the window's Save.
- **S1-R9:** If the customer's own save fails, the held addresses it created are removed again; nothing is half saved.
- **S1-R10:** A new saved address is never the default until it is picked.
- **S1-R11:** The close X, "Cancel" or Escape closes New Customer, Edit Customer, New Work Order and Edit Work Order at once when nothing changed, held Ship To changes included; with a change, it asks "Are you sure you want to close this dialog?" first.

**Negative Cases:**

- **S1-N1:** Without 'Customers → Create & Edit', the window does not open, as today.
- **S1-N2:** On Counter Sale, Edit Customer shows the field disabled, reading "This customer"; Counter Sale keeps no saved addresses.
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

- **S2-R1:** When the customer has a default Ship To, the customer page left card shows "Ship To" with the address on one line: name · street \[Address 2\] · city, State/Province ZIP/Postal (Address 2 only when filled).
- **S2-R2:** Users who may change it see "Change" beside the address; it opens a window titled "Ship To".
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
- **S3-R11:** Contact Phone is optional and uses the app's phone format for the country.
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

**Edge Cases:**

- **S3-E1:** An address saved before these checks with a State/Province outside its country's list opens with State/Province empty and must be picked again before saving.
- **S3-E2:** An address saved without a country opens in Canada or the United States when its State/Province or ZIP/Postal shape says so.

**Error Handling:**

- The server refuses the same rules with "Enter the Ship To name, Address 1, City, State/Province and ZIP/Postal.", "Choose a country.", "Choose a State/Province in the chosen country.", "Enter a valid ZIP code", "Enter a valid postal code" and "Already saved as \[name\]"; the message shows in the window in red and the window stays open.

#### Story 4 (SV-13630): Tax on a Ship To address
As an owner, I want each Ship To address to carry the tax that applies there, so that the right tax comes with the address.

**Form factor:** Mobile-optimized: the same window as Story 3.

**Prerequisites:**

- The Add Address or Edit Address window is open (Story 3).
- To set or change the tax: 'Work orders → Create & Edit'.

**Requirements:**

- **S4-R1:** "Taxes" lists "Default Tax Settings" first, then the organization's taxes as "\[tax name\] (\[total rate\]%)". "Default Tax Settings" means no Ship To tax.
- **S4-R2:** When the same street, city and ZIP/Postal (ignoring capitals and extra spaces, and every space in ZIP/Postal) is the Ship To of a work order, estimate or part sale in the organization with a Ship To tax that still exists, the most recently updated one's tax is pre-selected, only if no tax is picked yet.
- **S4-R3:** When the same ZIP/Postal was the Ship To ZIP/Postal of a document with a Ship To tax on another street, a gray hint "Used before in \[ZIP/Postal\]: \[tax\]" shows under Taxes; nothing is selected. The hint never shows when its tax is the one S4-R2 pre-selected.

**Negative Cases:**

- **S4-N1:** Without 'Work orders → Create & Edit', Taxes is disabled.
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
- **S5-N2:** In history mode the field is read-only and shown only when it differs from the customer's own address.
- **S5-N3:** When Invoiced, the field is read-only; M1 shows as its tooltip on hover and as an error toast on click or tap.
- **S5-N4:** Without 'Customers → Create & Edit', "Add Address" makes a one-off only and saved addresses show no edit icon; the document's one-off row keeps its edit icon (S5-R7).
- **S5-N5:** On Counter Sale, "Add Address" makes a one-off only.
- **S5-N6:** A Ship To whose street, Address 2, city, State/Province and ZIP/Postal match the customer's own (ignoring capitals, commas and extra spaces, and every space in ZIP/Postal) counts as not different (S5-N1); the printout uses the same rule (S11-N2).

**Edge Cases:**

- **S5-E1:** A document whose saved address was later deleted keeps its copy, listed as its one-off row (S5-R6).
- **S5-E2:** If the document is invoiced while the page is open, a change is refused with M1.

**Error Handling:**

- If a save fails, the app's standard error toast shows and the field keeps its previous value.

#### Story 6 (SV-13632): The Ship To picker and copying another customer's address
As a service writer, I want one list with this customer's addresses, and another customer's address suggested as I type a name, so that I rarely type an address.

**Form factor:** Mobile-optimized: a standard dropdown; tap does what click does.

**Prerequisites:**

- The Ship To field is editable in Stories 1, 2, 5 or 7.

**Requirements:**

- **S6-R1:** The list shows the customer's name with "This customer" under it, the document's one-off address when it has one (S5-R6), then the saved addresses, then a divider and "Add Address" last.
- **S6-R2:** Each saved address shows its name, and under it "\[City\], \[State/Province\] · \[tax\]", e.g. "Kelowna, BC · HST BC (12%)". Canada and the United States use the two-letter code. On the work order and part sale card the list is 320px wide; a long name ends in "…" and the line under it wraps, so the tax always shows.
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

- **S6-N1:** An address this customer already has (same street, city and ZIP/Postal, matched as S3-N4 says) is never suggested.
- **S6-N2:** A main address with no ZIP/Postal, or with a State/Province outside its country's list, is not listed.
- **S6-N3:** Without 'Work orders → Create & Edit', the copy brings no tax.
- **S6-N4:** "Add Address" is hidden where the user may not add an address (the asset window without 'Customers → Create & Edit').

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
- **S7-R10:** Merging two assets of one customer keeps the destination's Ship To; it takes the merged asset's only when it has none.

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
- **S8-R5:** Splitting a work order, splitting a part sale, or reopening a paid work order onto a new one copies the parent's Ship To and its tax; no default applies.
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
- **S9-R3:** The document's tax is, in order: a manual tax change on the document, the customer's Exempt tax, the Ship To's tax, the customer's tax, the location's tax.
- **S9-R4:** When a Ship To change moves the document's tax, a success toast reads "Tax changed to \[tax name\] (\[rate\]%)." and fades on its own.
- **S9-R5:** If the change leaves the document with no tax, the toast reads "Tax changed back to your usual tax."
- **S9-R6:** "This customer" removes the Ship To's tax; the tax falls back as in S9-R3.
- **S9-R7:** Deposits are not touched; only the balance moves.

**Negative Cases:**

- **S9-N1:** A document whose tax was changed by hand keeps that tax whatever the Ship To.
- **S9-N2:** A customer whose tax is Exempt stays exempt whatever the Ship To.
- **S9-N3:** A Ship To with no tax ("Default Tax Settings") never changes the tax.

**Edge Cases:**

- **S9-E1:** A tax used by an Open document's Ship To counts as in use and cannot be deleted in Settings, as for any tax in use.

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

**Negative Cases:**

- **S10-N1:** A document the user may not edit, or at a location the user cannot access, is listed with "(you can't edit it, so it keeps the old address)" and is skipped.
- **S10-N2:** When no listed document can be edited, "Update All" is hidden.
- **S10-N3:** With no Open document using the address, the edit saves without asking.

#### Story 11 (SV-13637): Ship To on printed documents
As a customer's accounts clerk, I want the document to say where the work was done or the parts went, so that I can match it to the site.

**Form factor:** Desktop only by rule: printed and PDF documents.

**Prerequisites:**

- The document has a Ship To whose address differs from the Customer block's and the Bill To's address.

**Requirements:**

- **S11-R1:** The address row prints at most three blocks, ordered Customer, Bill To, Ship To, Remit Payment To; when all four are needed, S11-R5 applies (Bill To S8-R1).
- **S11-R2:** The Ship To block is headed "Ship To" and prints its name, street, Address 2 when filled, "City, State/Province ZIP/Postal" and the phone when filled, one per line.
- **S11-R3:** Modern design: Ship To is its own white box with rounded corners and a thin gray border, like the Bill To block.
- **S11-R4:** Modern design: when a Ship To prints, Bill To and Remit Payment To print as separate boxes instead of today's joined box.
- **S11-R5:** When a fourth block would be needed (Customer, Bill To, Ship To and Remit Payment To), Ship To prints as a full-width banner under the row: name · street · city line · phone, on both designs, on one line unless it is too long, then wrapping onto a second.
- **S11-R6:** Legacy design and batch invoice: Ship To is added to the row; with three blocks the middle block's text is centered (Bill To S8-R6).
- **S11-R7:** Applies to the modern and legacy invoice and estimate, the part sale invoice, the batch invoice, the credit memo and the part sale credit.
- **S11-R8:** A credit prints its original invoice's Ship To.
- **S11-R9:** The Print Work Order printout shows a "Ship To" row after Company, only when a Ship To is set: the address as one line, which wraps beside the label when long.
- **S11-R10:** An invoice prints the Ship To it was created with; an estimate prints the current one.

**Negative Cases:**

- **S11-N1:** A document with "This customer" prints exactly as without Ship To.
- **S11-N2:** A Ship To whose street, Address 2, city, State/Province and ZIP/Postal match the Customer block's or the Bill To's (ignoring capitals, commas and extra spaces, and every space in ZIP/Postal) prints no block.
- **S11-N3:** On the legacy design no existing block is moved, hidden or relabeled.
- **S11-N4:** Statements, purchase orders and invoices created before release never print a Ship To.

#### Story 12 (SV-13638): Work Order Log and Sales Tax report
As an owner, I want to see when a Ship To changed and which invoices were for jobs where, so that I can explain the tax.

**Form factor:** Desktop only by rule: a log and a detailed report.

**Prerequisites:**

- None beyond today's access to the Work Order Log and the Sales Tax report.

**Requirements:**

- **S12-R1:** Every Ship To change writes one Work Order Log entry "Ship To changed" showing "\[old\] → \[new\]", where each side is "\[name\] · \[street\] \[Address 2\] · \[City\], \[State/Province\] \[ZIP/Postal\]" or "This customer".
- **S12-R2:** A Ship To change that moves the tax also writes the tax change entry a manual tax change writes.
- **S12-R3:** Change Customer resetting the Ship To writes the same entries.
- **S12-R4:** The Sales Tax report's invoice list and its export gain a "Ship To" column right after Customer: "\[City\], \[State/Province full name\]" of the invoice's Ship To (e.g. "Kelowna, British Columbia"), blank when it has none, sortable.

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
- **S13-R3:** The tax code and tax amount sent are exactly what ShopView sends without a Ship To; the shipping address never changes ShopView's tax.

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

- **S15-R1:** The invoice data the customer portal reads includes the invoice's Ship To, read-only. Showing it in the portal is out of scope (portal follow-up).
- **S15-R2:** The Public API is unchanged: it neither returns nor sets a Ship To.
- **S15-R3:** Updating an asset through the Public API never changes the asset's Ship To.

**Negative Cases:**

- **S15-N1:** Portal users can never set or change a Ship To.

### Release day (PRD §2, verbatim)

Nothing is migrated. No customer has a saved Ship To address and every existing document is "This customer", so every document, total, tax, report and QuickBooks invoice matches the day before. Ship To has no feature flag. These are the only changes a shop can see on release day:

- Users who can change a work order's or part sale's customer see a "Ship To" field reading "This customer" on every work order and part sale Customer card, under Bill To (Story 5).
- Users with 'Customers → Create & Edit' see a "Ship To" field in New Customer and Edit Customer, after "Bill Invoices To" (Story 1).
- Users with 'Customers → Create & Edit' see a "Ship To" field in New Asset and Edit Asset (Story 7).
- The Sales Tax report's invoice list and its export gain a "Ship To" column after Customer, blank on every invoice (Story 12).
- In every window that uses the shared country picker (Customer, Vendor, Location, Remit To address, Organization, IBS Remit To), typing after a country is picked starts a new search instead of adding to the picked name (S3-R12).
- New Customer, Edit Customer, New Work Order and Edit Work Order no longer ask "Are you sure you want to close this dialog?" when nothing changed; the close X, "Cancel" or Escape closes them at once. With a change they still ask (S1-R11).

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

### Clarifications & PRD comment outcomes

| Question | Asked via | Answer |
|----------|-----------|--------|
| Intake directive 1 — "Bill To (SV-12289) is not in develop yet. Nikola Milosevic is building it now, and Ship To will be built on top of his Bill To branch/PR. Treat the Bill To PRD and the SV-12289 ticket as the contract for every shared piece: the Customer card field under Bill To, the Add/Edit Address window, the address row on printed documents, and the customer/asset default patterns. Do not plan Bill To work; plan only Ship To, and list each Bill To piece Ship To depends on as a dependency." | intake | Applied. Section 2.3 lists every Bill To dependency by Bill To requirement ID. Note: the Bill To PRD defines no Add/Edit Address window — only the Address 2 on-demand pattern in New/Edit Customer (Bill To S2-R6 to S2-R8). The window itself is Ship To scope (Story 3); only that pattern is a dependency. |
| Intake directive 2 — "Chris built prototypes on origin/SV-12289-bill-to and origin/SV-13430-ship-to (based on develop from 2026-11-19, now far behind). They are not production-ready. Read them only to understand intent and UI behavior (use git show / git diff on those refs; don't check them out). Don't plan to reuse or fix their code, and don't treat anything in them as existing code. The plan must be written against develop." | intake | Applied. Every path in this plan was verified on `origin/develop` @ `7c23f9f3b1` (2026-12-04). |
| Intake directive 3 — "Implementation will happen on a new branch on top of Nikola's Bill To branch, not on Chris's SV-13430-ship-to branch." | intake | Applied as the implementation gate (D24). |
| Product's `🔎 PRD Review · v19 · READY · PRD + codebase` — Accepted by Product: S5-N4 one-off row keeps its edit icon; S3-R17 uses the five-field S5-N6 rule; Title Case button labels; S11-R9 / S15-R2 / S2-R1 / "ignoring spaces" wording; S8-N3 deleted-tax check stays a plain lookup; stories SV-13627 to SV-13641 match. | prd-review | Settled; not re-asked. Its "For engineering" notes are folded in: M2 index + batch load (Phase 3, §9), filter before capping to 5 (Phase 1), Sales Tax State/Province full name server-side (D15 — the stored value is already the full name), printout uses the card's per-field rule (D8), "remove the unused tax override on a saved-address pick" (D4: a pick writes `ship_to_tax_id`, never `tax_id`), QA retests QuickBooks automated sales tax before release (Phase 4 verification), AccountingHub no change (Phase 4). |
| Q1 — S8-R9 says no Public API path creates a work order, but `POST /api/v1/work-orders` (SV-12731) reached develop after the review's 2026-11-19 code snapshot. Does a work order created through the Public API take the S8-R1 to S8-R3 default? We suggested yes. | Confluence comment 1056538632 | **Yes** (Chris Ward, 2026-12-04): "A work order created through the Public API starts on the same Ship To and tax as New Work Order." S8-R9 was rewritten in PRD page version 21 and SV-13634 updated to match. Planned as D10. |

### Additions (not in the PRD)

None. The plan covers PRD scope only. Two problems in existing windows were found and surfaced, not planned (your no-blast-radius rule): `StateSelect` doesn't refresh its region list on a country change in the six existing address forms, and the Customer and Vendor windows apply the Canadian phone mask to countries other than CA/US/NZ/AU. The new Ship To window avoids both locally (D13, D22) without touching the shared code.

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
                                                              └─ WorkOrderTaxCalculator before/after → recordTaxOverridden + toast data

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

Ship To builds none of these; every phase that needs one names it. The Bill To PRD is the contract. All of them sit behind ⏸ GATE Bill To branch pushed.

| Ship To needs | Bill To requirement | Where |
|---|---|---|
| The "Bill To" field under Authorizer on the Customer card; Ship To sits under it (S5-R1) | Bill To S3-R1 | `CustomerCard.vue` |
| Bill To field typing behavior Ship To copies (S5-R11) | Bill To S3-R3 | the Bill To select |
| Immediate save on pick (S5-R3) | Bill To S3-R5 | `CustomerCard.vue` |
| New Work Order / New Part Sale show no field (S8-R6) | Bill To S3-R8 | — |
| Split / reopen copy sites (S8-R5) | Bill To S3-R7 | `SplitWorkOrderCommandHandler`, `SplitPartSaleCommandHandler`, `PayedWorkOrderReopenedSubscriber` |
| Invoiced read-only field + message tooltip + error toast on click (S5-N3, M1) | Bill To S5-R1, S5-R2 | `CustomerCard.vue` |
| Change Customer re-default pattern (S8-R4, S8-R10, S8-N2) | Bill To S6-R1, S6-N1 | `ChangeCustomer/ChangeCommandHandler` |
| "Bill Invoices To" field in New/Edit Customer; Ship To sits after it (S1-R1) | Bill To S2-R1, S2-R2 | `CustomerDialog.vue` |
| Address 2 on-demand `+` / `×` (S3-R3, S3-R4) | Bill To S2-R6, S2-R7, S2-R8 | Inline in Bill To's `CustomerDialog.vue`, not a component. Phase 6 extracts it so both windows share one control. |
| Customer page card line + "Change" + window (S2-R1 to S2-R5, S2-N2) | Bill To S1-R1 to S1-R4, S1-N2 | `CustomerLeftSection.vue` |
| Address row: at most three blocks, order Customer, Bill To, Ship To, Remit Payment To (S11-R1) | Bill To S8-R1 | Twig templates |
| Modern boxes; Bill To and Remit Payment To split out of the joined box (S11-R3, S11-R4) | Bill To S8-R5, S8-N1 | Twig templates |
| Legacy/batch three-block centering (S11-R6) | Bill To S8-R6 | Twig templates |
| Block line format, State + ZIP kept together (S11-R2) | Bill To S8-R3, S8-R3a | Twig templates |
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
| D1 | Use the PRD's 179 IDs as the requirement set; Story n ↔ SV-136(26+n). | The PRD's IDs are stable and cited by Product's review. | agent |
| D2 | New `company_ship_to_address` aggregate in `Customer/Customers`, modelled on `Organization/RemitToAddress`; `company.default_ship_to_address_id`. | Closest named-saved-address aggregate; one book per customer. | agent |
| D3 | The document keeps a frozen `ship_to_*` copy on `work_order` plus `ship_to_address_id` (source pointer, nulled on delete) and `ship_to_tax_id`. | Documents keep their own copy (Key Decisions, S5-E1); the pointer drives M2 and the one-off row. | agent |
| D4 | Tax precedence lives in `WorkOrderTaxCalculator::initializeTax()`: invoice frozen tax → `tax_id` (manual) → customer tax if `Exempt` → `ship_to_tax_id` → customer tax → location tax → organization default. Only the non-manual branch changes; the rounding-mode and the load-bearing `setRates()` → `resetRateAmounts()` tail (SV-8815, SV-8859) stay as they are. The customer tax is looked up once, and only for a document that has a Ship To tax. `TaxService::getActiveTax()` and its six other callers are unchanged. A pick or default writes `ship_to_tax_id`, never `tax_id`. | `work_order.tax_id` *is* today's manual-change flag, so the Ship To tax needs its own column or S9-N1 can't hold. Extending `getActiveTax()` would change the tax shown on the Delivery, Returns, Parts Requests, Invoice view, Vendor import and Location tax-info paths. | agent |
| D5 | `invoice` gets a frozen Ship To embeddable (incl. `country_code`, phone), written only in `InvoiceBuilder::createInvoice()`. | That create-only funnel already freezes the `customer`, `organization`, `workplace` and `remitTo` embeddables (`Invoice.orm.xml`); the customer snapshot has no country column, and QuickBooks needs one. | agent |
| D6 | Asset Ship To on `vehicle_company.ship_to_address_id` (per customer link). Both merge paths implement S7-R10. Don't copy `MergeCommand`'s combined RequestDto/Command shape. The asset `ChangeCommand` carries the Ship To with a "sent" flag, like `internalCategoryKey` / `internalCategoryKeySent`: not sent means unchanged. The Public API asset update builds the same command and never sends it (S15-R3); the asset window doesn't send it while the field is hidden (S7-N1). A Ship To sent in a save that also splits or merges the asset by VIN lands on the link that save leaves for that customer. | An asset links to many customers; S7-R4, S8-R1 and S7-N3 are per customer. | agent |
| D7 | Backend country/region reference data: a JSON copy of `app/src/utils/countryRegion.ts`, regenerated by a script, guarded by a parity test. The stored State/Province is the full name (as `StateSelect` stores it); QuickBooks `ShipAddr` sends the stored value, exactly as `BillAddr` does today. | The backend has no region list; `CountryCode` is a CA/US enum; `symfony/intl` has no subdivisions. S13-R1 already matches today's BillAddr (verified: `StateSelect` `optionValue: 'name'`). | agent |
| D8 | Two address-match rules, each implemented once per side with mirrored test vectors: *same location* (street, city, ZIP — S3-N3/N4, S4-R2, S6-N1, S5-R10) and *same address* (five fields — S5-N6, S3-R17, S11-N2). `work_order` stores `ship_to_match_key` and `ship_to_postal_normalized`; only `(organization_id, ship_to_postal_normalized)` is indexed, and the match key is compared on the rows that index finds (S4-R2/S4-R3). | S4-R2/S4-R3 scan the largest table; normalized matching can't use a plain index. | agent |
| D9 | Held changes (customer windows, the "Ship To" window, the asset window) travel in the window's own save request and commit in one server transaction, including S1-R8's "Update All" answers. No FE compensation. | The only way to guarantee "nothing is half saved" (S1-R9, S7-R7). | agent |
| D10 | `POST /api/v1/work-orders` needs no Ship To code of its own: it reuses `CreateWorkOrderCommandHandler`, so the defaulter called there covers it. No "no default" flag, and the Public API request and response stay unchanged (S15-R2). | Q1 answered yes; S8-R9 (page version 21) makes the API path identical to New Work Order. | agent |
| D11 | Close guard: a new opt-in `useCloseGuard` composable (dirty baseline taken after the window settles); `BaseFormDialog` untouched; wired into `CustomerDialog`, `WorkOrderDialog` and the new Ship To windows. `VehicleDialog` unchanged. | Additive; one implementation of the settle-then-snapshot logic. | agent |
| D12 | Google autocomplete: an additive per-session API in `utils/autocomplete.ts` (address-only init, independent handle); `initializeGoogleMapsAutocomplete` and its callers unchanged. | Module-global state would kill New/Edit Customer's autocomplete when Add Address opens over it; Add Address needs Google on Address 1 only. | agent |
| D13 | The Ship To window remounts its `StateSelect` on country change (`:key`); the shared component is untouched. | Local fix, zero blast radius. | agent |
| D14 | Ship To renders the four-block banner; Bill To S8-R9 is the layout contract only. | Bill To ships with no document printing a Ship To. If Nikola's branch already renders it, Phase 4 shrinks. | agent |
| D15 | Sales Tax report: select the invoice's frozen Ship To (no join); server-side sort on one key, read from the `pagination.sortBy` / `descending` the list request already carries (`PaginationData::getSortBy()`). The FE column is `shipTo`, but `#[Pagination]` converts the key to snake_case (`Paginator::fromRequest()`), so the server matches `ship_to`; any other key keeps the default order; FE `sortable` on that column only, no new request parameter. The column goes through `SalesTaxReportMapper` into both the screen rows and the CSV. Stays on the reader. | The report pages and sorts server-side (`useTableQuery`); the fetcher is already `#[ReadReplica]`. | agent |
| D16 | Reader: Sales Tax report (already), other-customer suggestions. Writer: Ship To picker list, M2 lookup, S4-R2/R3 lookup, customer page profile, work-order view, portal invoice list. | See §9. | agent |
| D17 | A credit with no origin invoice has no Ship To; prints and syncs as today. | Plain reading of S11-R8 / S13-R2 (`CreditMemo::getOriginInvoiceId()` is nullable). | agent |
| D18 | Reuse Bill To's Counter Sale flag, `is_system_default`, which its branch returns on the customer view (`ViewQueryHandler`) and the customer page profile (`DbalCustomerPageQueryRepository`). Ship To adds it under the same name only to the work-order / part sale view payload, the one payload Ship To reads that lacks it. | One name for one fact across payloads. The backend keys on `company.is_system_default` (`Company::isSystemDefault()` on Bill To's branch); Bill To added the flag to the FE in its Phase 2 (`d6ca1e153d`). | agent |
| D19 | New `WorkOrder::assertShipToUnlocked()` on `Status::isInvoicedOrPaid()` for every document type, with Change Customer's row-lock → refresh → re-assert race check. Reversing the invoice returns the document to Open, so the lock lifts on its own (PRD State by action); re-invoicing runs `buildInvoice()` → `createInvoice()` again, which writes a fresh frozen copy (`updateInvoice()` never touches it). Tax on an invoiced *service* work order stays editable as today. | M1 applies to every invoiced document; the existing tax/customer locks cover part sales only. The divergence is pre-existing and out of scope. | agent |
| D20 | `TaxService::isDeletable()` also blocks on `work_order.ship_to_tax_id` of Open documents; a tax held only by a saved address never blocks and resolves as "no tax". | S9-E1 names Open documents; S4-N2 says an address holding a deleted tax shows "Default Tax Settings". | agent |
| D21 | Work Order Log: `WorkOrderHistoryEvents::SHIP_TO_CHANGED` + `recordShipToChanged()`; a tax move reuses `recordTaxOverridden()`; `AuditLogDialog` gets a Ship To block; an unchanged save writes nothing. Only changes are logged: a card change, a Change Customer reset (S12-R3) and "Update All" (S10-R6). A new document's starting Ship To and a split or reopen copy write no entry, since the document had no earlier Ship To to change from. | `AuditLogDialog` reads the same `entity_event` payload. | agent |
| D22 | S3-R11: the Ship To window applies `phoneNumberFormatByCode()`'s mask only for the countries that helper knows (CA, US, NZ, AU); any other country gets a plain, unmasked phone field. The shared helper is untouched. | The PRD asks for "the app's phone format for the country" and says "Any country; Canada and the United States keep strict checks". The app has no format for other countries, and the helper's Canadian fallback would put a Canadian mask on them. | agent |
| D23 | S3-R8 (free-text State/Province), S3-E1 and S3-E2 are built as written but are defensive. Every country in `countryRegion.ts` has a region list (S3-R8), and no saved Ship To address exists before release (S3-E1). S3-E2 can still meet a customer's main address with no country, copied in through Story 6. No QA scenario for S3-R8 or S3-E1. | Verified on develop. | agent |
| D24 | Every phase carries ⏸ GATE Bill To branch pushed. The Ship To branch is cut from Nikola's Bill To branch. Rejected: starting backend phases on develop and rebasing. | Intake directive 3. | user |
| D25 | Record a sixth sanctioned Escape exception in `app/docs/patterns/dialogs.md` in the same PR. Rejected: a code comment only. | S1-R11, S2-R7, S3-R16 require Escape. The repo's pattern doc lists every sanctioned deviation and says Escape isn't supported otherwise, so building these requirements includes recording them there (part of how they are built, not extra scope). | user |
| D26 | Change the shared `CountrySelect` for all six consumers (S3-R12), with a regression pass on each consumer's spec; S3-R5's CA/US pinning is an opt-in prop. Rejected: Ship To window only. | PRD-mandated release-day change; explicit breadth sign-off. | user |
| D27 | The Ship To keys in `POST /api/customers/create`, and `save_to_customer` on a document's Ship To, need 'Customers → Create & Edit' (`/change` already requires it on the route). New/Edit Customer shows the Ship To field only to users who have it. | Release day ("Users with 'Customers → Create & Edit' see a 'Ship To' field in New Customer and Edit Customer") and Key Decisions (saved addresses need that permission). On develop, New Customer also opens from New Work Order and New Part Sale for Work-orders editors, and the create route admits `ROLE_WORK_ORDER_CREATE_AND_EDIT`, so S1-N1's "the window does not open" doesn't hold there; hiding the field gives the outcome the PRD describes. | agent |
| D28 | The pointers to a saved address on `company` and `vehicle_company` are foreign keys with `ON DELETE SET NULL`. The delete still clears both itself (Customer its own default, S10-R8; a VehicleService subscriber the asset pointers, S7-R9, D31), because the SQLite test schema doesn't enforce hand-written foreign keys; the keys are the safety net, for example when the previous release deletes a customer and its addresses cascade away. `work_order.ship_to_address_id` has no foreign key: the same subscriber nulls it in one set-based `UPDATE` on `wo__ship_to_address_id_idx` (S10-R7), and every reader treats a pointer that matches no saved address as a one-off (S5-E1). The tax columns (`company_ship_to_address.tax_id`, `work_order.ship_to_tax_id`) have no foreign key, like `tax_company.tax_id`: taxes are hard-deleted (`TaxService::deleteTax()`), and every reader treats a tax id that no longer resolves as no tax (S4-N2, S8-N3). | A foreign key on `work_order`, the largest table, is a heavier migration for no gain; the one-off reading also covers a pointer left behind during a rollback window. A tax key that restricted deletes would block the previous release's tax delete. | agent |
| D29 | `invoices/legacy/no-charge-work-order.html.twig` gets the same add-only Ship To block as `legacy/invoice.html.twig`. | It is the Legacy design of an internal or no-charge work order's invoice and estimate (`InvoiceTemplateResolver::LEGACY_NON_BILLABLE_TEMPLATE`); the Modern design prints those through `invoice.html.twig`, which S11-R7 already changes. Without it the same document would print a Ship To in one design and not the other. | agent |
| D30 | A Ship To tax (on a saved address, a one-off, a copied suggestion, and the tax suggestion itself) needs `is_granted(EDIT_WORK_ORDER)`: `WorkOrderEditVoter` reads the role's bundles and grants exactly 'Work orders → Create & Edit' (or the Delete bundle that implies it), the same rule as the app's `canEdit('workOrders')`. Not the `ROLE_WORK_ORDER_CREATE_AND_EDIT` atom, which about fourteen bundles carry, view-only ones included. Saved addresses need `ROLE_CUSTOMER_CREATE_AND_EDIT`, as the customer create and change routes do; only 'Customers → Create & Edit' and 'Schedule → Create & Edit' carry it, so a Schedule editor, who can already create and edit customers, can also manage saved addresses through the API (the app shows them only with `canEdit('customers')`). | The PRD names bundles. A bundle check exists for work orders and is what Change Customer already uses; there is none for Customers, and the atom is carried by only one other bundle. | agent |
| D31 | Cross-context shape (Section 2.2): Customer owns saved addresses and publishes `ShipToAddressQueryRepositoryInterface`, `CreateShipToAddressCommand` and the `ShipToAddressDeletedEvent` / `ShipToAddressChangedEvent` integration events; VehicleService owns every write to `work_order` and `vehicle_company` and does them in subscribers inside the publisher's transaction; VehicleService and Invoicing publish read ports for the document's and the invoice's copies. VehicleService calls Customer's create handler directly (injected), never through `CommandBus`. | The architecture rules forbid one context loading, saving or writing another's model; a command handler that injects `CommandBus` recurses at boot. | agent |
| D32 | Phase 0: the Ship To implementer opens a one-line prep PR off `develop` that adds `'default_ship_to_address_id'` to the Customers list's `AuditStampColumns::strip(...)` call, released before Ship To. Rejected: the line only in the Ship To PR (it would ship with Ship To, so the release Ship To rolls back to wouldn't have it); a commit pushed into Bill To's PR #4807 (another developer's PR, and it ties Ship To's safety to Bill To's review). | The previous release must keep working (`api/.claude/reference/database.md` → Rollback-safe schema changes); the Customers list selects `c.*` and `json_encode` fails on the new BINARY(16). `unset` of a key that doesn't exist yet does nothing, so the line is safe to ship ahead. Same shape as Bill To's D22 / Phase 0. | agent |

**New dependencies:** none. No Composer or npm package is added.

---

## 4. Database Changes

### New tables / Modified tables

All changes are additive and nullable. The previous release ignores every new column and the new table, with one exception: the Customers list reads `company` with `c.*`, so it returns `default_ship_to_address_id` too (Phase 1, Section 8).

| Table | Change | Doctrine mapping |
|---|---|---|
| `company_ship_to_address` **(new)** | `id BINARY(16)`, `organization_id`, `company_id` (FK → `company`, ON DELETE CASCADE), `name`, `address_1`, `address_2`, `city`, `state_or_province`, `postal_code`, `country_code VARCHAR(4)`, `phone`, `tax_id` (nullable, no FK — D28), `match_key` (the same-location key for S3-N3 and S5-R10), audit stamps. Index `(company_id)`. | New `ShipToAddress` entity, `Infrastructure/Doctrine/ShipToAddress.orm.xml`; address columns mapped through a `ShipToAddressLines` embeddable with `use-column-prefix="false"` (the `CompanyAddress` shape plus nothing else). |
| `company` | `default_ship_to_address_id BINARY(16) NULL` (FK → `company_ship_to_address`, ON DELETE SET NULL) + index `(default_ship_to_address_id)`. | `Company.orm.xml` field and index (the schema manager needs every FK-backing index declared in the mapping) + `Company::setDefaultShipToAddress()` / `clearDefaultShipToAddress()`. |
| `vehicle_company` | `ship_to_address_id BINARY(16) NULL` (FK, ON DELETE SET NULL) + index `(ship_to_address_id)`. | `VehicleCompany.orm.xml` field and index; `VehicleCompany::pointShipToAt()` / `clearShipTo()`. |
| `work_order` | `ship_to_address_id`, `ship_to_name`, `ship_to_address_1`, `ship_to_address_2`, `ship_to_city`, `ship_to_state_or_province`, `ship_to_postal_code`, `ship_to_country_code`, `ship_to_phone`, `ship_to_tax_id`, `ship_to_match_key`, `ship_to_postal_normalized` — all NULL. No foreign key on `ship_to_address_id` (D28). Index `wo__ship_to_address_id_idx (ship_to_address_id)`; index `(organization_id, ship_to_postal_normalized)`. | `WorkOrder.orm.xml`: a `WorkOrderShipTo` embeddable (Domain) for the copy; scalar fields for the pointer, tax and keys. |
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
| `GET /api/customers/{company}/ship-to-addresses` | `ShipToAddressListController` (`Customer/Customers/UI/HTTP/ShipToAddress/`) | Anyone who can open a Ship To picker: `is_granted(EDIT_WORK_ORDER) or is_granted(EDIT_PART_SALE)` (the documents, as Change Customer's route gate) `or ROLE_CUSTOMER_CREATE_AND_EDIT` (customer windows) `or ROLE_VEHICLE_CREATE_AND_EDIT or ROLE_WORK_ORDER_CREATE_AND_EDIT` (the asset window, S7-R1a, as the asset create route allows) | → `[{id, name, address_1, address_2, city, state_or_province, postal_code, country_code, phone, tax_id, tax_name, tax_rate, is_default}]`, sorted by name; bounded by the customer's book (≤ tens; no pagination, PRD S6-R1 lists all) | 404 company outside organization |
| `POST /api/customers/{company}/ship-to-addresses` | `CreateShipToAddressController` | `ROLE_CUSTOMER_CREATE_AND_EDIT`; `tax_id` additionally needs `is_granted(EDIT_WORK_ORDER)` (D30) | address fields + `tax_id` → the row | S3 server messages; Counter Sale; tax permission; deleted tax; "Already saved as [name]" |
| `POST /api/customers/{company}/ship-to-addresses/{shipToAddress}/change` | `ChangeShipToAddressController` | `ROLE_CUSTOMER_CREATE_AND_EDIT`; the tax permission applies only when `tax_id` changes, so a Customers-only user can still edit an address that carries a tax | address fields + `tax_id` + `update_open_document_ids[]` (S10-R4) → the row | as above; the ids are re-filtered on the server (this address, Open, this organization) and each is checked with Change Customer's type-aware check (`is_granted(EDIT_WORK_ORDER)` with no subject, or `is_granted(EDIT_PART_SALE, $document)`; `WorkOrderEditVoter` abstains when given a subject, and the organization voter would then grant it to everyone in the organization); a document the user can't edit is skipped and keeps the old address (M3, S10-N1); an Invoiced one never changes |
| `POST /api/customers/{company}/ship-to-addresses/{shipToAddress}/delete` | `DeleteShipToAddressController` | `ROLE_CUSTOMER_CREATE_AND_EDIT` | → 204; clears the default (S10-R8) and asset pointers (S7-R9); nulls document pointers, copies kept (S10-R7) | — |
| `GET /api/customers/{company}/ship-to-addresses/{shipToAddress}/open-documents` | `ShipToAddressOpenDocumentListController` (`VehicleService/WorkOrders/UI/HTTP/ShipToAddressOpenDocuments/`: it lists documents and needs their edit voters) | `ROLE_CUSTOMER_CREATE_AND_EDIT` | → `[{work_order_id, kind: "work_order"\|"estimate"\|"part_sale", number, can_edit}]`; `kind` is `part_sale` for a part sale, `estimate` for a work order in Estimate status, else `work_order` (S10-R1, M2, S10-N1) | — |
| `POST /api/customers/{company}/default-ship-to` | `ChangeDefaultShipToAddressController` (the "Ship To" window, S2) | `ROLE_CUSTOMER_CREATE_AND_EDIT` | `default_ship_to_address_id` (or `null`) + held `ship_to_address_changes` → 204 | Counter Sale |
| `GET /api/ship-to-addresses/suggestions?query=&company_id=` | `ShipToAddressSuggestionListController` | Whoever can open Add Address: `is_granted(EDIT_WORK_ORDER) or is_granted(EDIT_PART_SALE) or ROLE_CUSTOMER_CREATE_AND_EDIT` | → ≤5 `[{company_id, company_name, ship_to_address_id\|null, name, address_1, address_2, city, state_or_province, postal_code, country_code, phone, tax_id\|null, tax_name}]` (tax omitted without `is_granted(EDIT_WORK_ORDER)`, S6-N3, D30) | `query` under 3 non-space chars → `[]` |
| `GET /api/ship-to-addresses/tax-suggestion?address_1=&city=&postal_code=` | `ViewShipToTaxSuggestionController` (`VehicleService/WorkOrders/UI/HTTP/ShipToTaxSuggestion/`) | `is_granted(EDIT_WORK_ORDER)` (D30) | → `{preselect_tax_id\|null, hint: {postal_code, tax_name, tax_rate}\|null}` (S4-R2, S4-R3) | — |
| `POST /api/work-orders/{workOrder}/ship-to` | `ChangeWorkOrderShipToController` (`VehicleService/WorkOrders/UI/HTTP/ChangeShipTo/`) | Change Customer's gate: `is_granted(EDIT_WORK_ORDER) or is_granted(EDIT_PART_SALE)` on the route, type-aware re-check in the body (copy `ChangeCustomer/ChangeController`) | one of: `{mode: "customer"}`, `{mode: "saved", ship_to_address_id}`, `{mode: "one_off", address…, tax_id, save_to_customer: bool}`, `{mode: "edit_one_off", address…, tax_id}` → `{ship_to, tax_change}`. A `tax_id` in `one_off` needs `is_granted(EDIT_WORK_ORDER)`; in `edit_one_off` only when it differs from the one-off's current tax (D30). `tax_change` is `null` when the document's tax didn't move, `{name, rate}` when it moved to a Ship To tax (S9-R4), and `"usual"` when it moved and the document no longer has a Ship To tax (S9-R5). `save_to_customer: true` also needs 'Customers → Create & Edit' and is refused on Counter Sale (S5-N4, S5-N5, D27). | M1 (409); S5-R10; S3 messages; tax permission; Customers permission for `save_to_customer` |

### Modified endpoints

| Endpoint | Change |
|---|---|
| `POST /api/customers/create`, `POST /api/customers/change` (`CreateRequestDto`, `ChangeRequestDto`) | Accept `default_ship_to_address_id` (a held id or saved id) and `ship_to_address_changes: [{op: create\|change\|delete, client_id, id?, …fields, update_open_document_ids?}]`. Applied in the customer save's transaction (D9). Counter Sale refused. On create, either key without `ROLE_CUSTOMER_CREATE_AND_EDIT` is refused: that route also admits Work-orders editors (D27); `/change` already requires it. |
| Vehicle create / change (`VehicleService/Vehicles/UI/HTTP/{Create,Change}`) | Accept `ship_to_address_id` (must belong to the customer, else the S7 message) with a sent flag (D6: not sent = unchanged), and held `ship_to_address_changes` (creates only, S7-R5). |
| Customer view (`GET /api/customers/view/{companyId}`, `Customer/Customers/Application/View/ViewController.php`) — what Edit Customer loads | Add `default_ship_to_address_id`. S1-N2 reads Bill To's `is_system_default`, already in this payload (D18). |
| Work order / part sale view payload (`WorkOrderDetailsFetcher`) | Add `ship_to: {address_id, name, address_1, address_2, city, state_or_province, postal_code, country_code, phone, tax_id, tax_name, tax_rate} \| null` and the customer's `is_system_default` (S5-N5, D18). |
| Customer page profile (`DbalCustomerPageQueryRepository::profile()`) | Add `default_ship_to` (one-line fields for S2-R1). `is_system_default` is already there (Bill To, D18). |
| Asset page payload (`VehicleService/Vehicles/Application/HTTP/ListVehicleInvoices/ListingQueryHandler.php`, `vehicle_info`) | Add `ship_to_name` from the asset's link with the page's customer (S7-R8). |
| Sales Tax report (`SalesTaxReportRequestDto`) and its export | Screen rows and CSV rows gain `ship_to` (`"[City], [State/Province full name]"` or empty), the CSV column headed "Ship To" right after Customer. The list request's existing `pagination.sortBy` / `descending` sort by Ship To (`shipTo` from the app, `ship_to` on the server, D15); no new parameter; the export keeps today's order. |
| Work Order Log payload (`WorkOrderAuditHistoryEntry` source) | `eventName` "Ship To changed" + `originalShipTo` / `newShipTo` one-line strings. |
| Customer portal `InvoiceResource` | Add a read-only `shipTo` block alongside the raw keys (S15-R1). |
| Public API | No contract change (S15-R2). The asset update (`OpenApi/Asset/UI/HTTP/Update/UpdateAssetCommandFactory.php`) builds the asset `ChangeCommand` Phase 3 extends, and leaves the Ship To unchanged because it never sends it (S15-R3, D6). |

Pagination: the suggestion list is capped at 5 (S6-R7), the M2 list is bounded by one address's Open documents, the picker by one customer's book. No new unbounded list.

---

## 6. Implementation Phases

Phases 1–8 carry ⏸ GATE Bill To branch pushed, decision D24. Phase 0 is a small prep PR off `develop` with no gate (D32). Phases 1–4 are backend, 5–8 frontend; each FE phase depends on the BE phase that serves it.

### Phase 0: Prep PR — Customers list rollback safety (off develop, D32)

**Implements:** no requirement; rollback safety for Phase 1's `company.default_ship_to_address_id` (Section 8)
**Depends on:** Nothing. This is a separate branch and PR off `develop`, not the Ship To branch. It needs its own SV ticket for the branch name, and it must be released before Ship To.

| File | Action | Description |
|------|--------|-------------|
| `api/src/Customer/Customers/Application/Listing/ListingQueryHandler.php` | Modify | `AuditStampColumns::strip($element, 'created_by', 'updated_by', 'default_ship_to_address_id')`. Passing columns replaces the default list, so the two audit stamps are named too. Update the comment above it. When develop is next merged into Bill To's branch, that line conflicts with Bill To's Phase 0 line; the resolution names all four columns (`created_by`, `updated_by`, `default_bill_to_company_id`, `default_ship_to_address_id`). |

#### Unit / Integration tests:
- The Customers list's existing functional test still passes. No new test: the column doesn't exist yet. Phase 1's test proves it once the column does.

#### Verification (Definition of Done gates):
- **Static (scoped):** `composer cs-fix`, `phpstan`, `pest` on the changed file.
- **Smoke:** the Customers list returns 200.

---

### Phase 1: Backend — address book, reference data, matching

**Implements:** S3-R7, S3-R8, S3-R9, S3-N1, S3-N2, S3-N3, S3-N4, S3-E1 (server side), S4-N1, S4-N2 (server side), S5-N6 (rule), S6-R4, S6-R5, S6-R6, S6-R7, S6-R8, S6-R9, S6-R11, S6-N1, S6-N2, S6-N3 (server side), S1-N2 / S5-N5 refusal, S10-R8, S7-R9 (delete effects)
**Depends on:** Nothing (starting point, on the Bill To branch)

#### Database changes:
| Migration/Change | Description |
|-----------------|-------------|
| New migration (version from `doctrine:migrations:generate`) | `company_ship_to_address` table; `company.default_ship_to_address_id`; `vehicle_company.ship_to_address_id`. |

#### Backend changes (`api/`):
| File | Action | Description |
|------|--------|-------------|
| `api/src/Shared/Infrastructure/Address/country-regions.json` | Create | Country list + per-country regions `{name, shortCode}`, generated from `app/src/utils/countryRegion.ts` (D7). |
| `tools/country-regions/export-country-regions.mjs` | Create | Regenerates the JSON from the TS list. |
| `api/src/Shared/Domain/Address/CountryRegionCatalog.php` (interface) + `api/src/Shared/Infrastructure/Address/JsonCountryRegionCatalog.php` | Create | `countryExists()`, `regionsOf()`, `hasRegion()`, `regionShortCode()`, `regionFullName()`. `hasRegion()` and `regionFullName()` accept the full name or the short code, so a copied address or an API value in either form is accepted and stored as the full name. |
| `api/src/Shared/Domain/Address/AddressMatchKey.php` | Create | Pure value logic for D8: `sameLocationKey(street, city, postal)`, `normalizedPostal()`, `sameAddress(a, b)` (case-insensitive; collapse spaces and commas; strip every space in ZIP/Postal). |
| `api/src/Customer/Customers/Domain/ShipToAddress/ShipToAddress.php`, `ShipToAddressLines.php`, `ShipToAddressId.php`, `ShipToAddressRepository.php` | Create | Aggregate (D2). Factory refuses Counter Sale; computes `match_key`. |
| `api/src/Customer/Customers/Domain/ShipToAddress/ShipToAddressValidator.php` | Create | Server rules and messages from Story 3's Error Handling, S4's two tax refusals, Counter Sale, "Already saved as [name]" (S3-N3 within the customer's book). Throws `DomainError` with the PRD text. Normalizes the State/Province to the full name before the address is built. Whether a tax still exists is read through the Tax context's query side, not its repository. |
| `api/src/Customer/Customers/Infrastructure/Doctrine/ShipToAddress.orm.xml`, `ShipToAddressLines.orm.xml` | Create | Mapping. |
| `api/src/Customer/Customers/Infrastructure/Persistence/DoctrineShipToAddressRepository.php` | Create | Writer repository. |
| `api/src/Customer/Customers/Application/Integration/Event/ShipToAddressDeletedEvent.php`, `ShipToAddressChangedEvent.php` | Create | Published integration events (D31). The delete handler clears `company.default_ship_to_address_id` itself (S10-R8), flushes, then publishes `ShipToAddressDeletedEvent` inside its transaction. `ShipToAddressChangedEvent` carries the address's new values, its old tax and the `update_open_document_ids` (Phase 3 subscribes). |
| `api/src/VehicleService/VehicleCompany/Application/Integration/EventSubscriber/ClearShipToOnShipToAddressDeleted.php` + a set-based method on the `vehicle_company` writer repository | Create | `IntegrationEventSubscriber`: nulls `vehicle_company.ship_to_address_id` for the deleted address in one `UPDATE` (S7-R9). |
| `api/src/Customer/Customers/Application/Query/ShipToAddress/ShipToAddressQueryRepositoryInterface.php` + `ShipToAddressView.php` | Create | Customer's published read port (D31): `listForCompany()`, `findForCompany(id, companyId)`, `defaultForCompany(companyId)`, all returning `ShipToAddressView` DTOs with the tax id. |
| `api/src/Customer/Customers/Infrastructure/Persistence/Query/Dbal/DbalShipToAddressQueryRepository.php` | Create | Implements the port on the writer. Reader (`#[ReadReplica]`): `suggestions(query, excludeCompanyId)`. SQL does the word-start match itself (S6-R6), portably: `c.name LIKE 'term%'` OR `LIKE '% term%'`, `'%-term%'`, `'%/term%'`, `'%&term%'`, `'%,term%'`, `'%.term%'`, `'%(term%'` (`%` and `_` in the term escaped; capitals ignored by the column's collation), organization-scoped, this customer excluded, `ORDER BY c.name, c.id` on `c__organization_id_name_idx`, read in keyset batches of 50 customers with each batch's saved addresses loaded in one `company_id IN (…)` query. PHP then drops S6-N1 (same location as this customer's own address or book, `AddressMatchKey`) and S6-N2 (no ZIP/Postal, or a State/Province outside its country's list, `CountryRegionCatalog`) **before** counting to 5 (Product's review note), and reads the next batch until 5 survive or the matches run out: A–Z, main address first (S6-R7). |
| `api/src/Customer/Customers/Application/{Command,Handler,Query,DTO}/ShipToAddress/*` | Create | `CreateShipToAddressCommand`/`Handler` (the command carries a caller-generated `ShipToAddressId`, so VehicleService can point at the address it creates), `ChangeShipToAddressCommand`/`Handler` (open-document update is Phase 3), `DeleteShipToAddressCommand`/`Handler`, `ShipToAddressListQuery`/`Handler`, `ShipToAddressSuggestionListQuery`/`Handler`. |
| `api/src/Customer/Customers/UI/HTTP/ShipToAddress/*` + `DTO/` | Create | The five controllers from Section 5 that this phase serves. |
| `api/src/Customer/Customers/Domain/Company.php`, `Company.orm.xml` | Modify | `default_ship_to_address_id`. |
| `api/src/VehicleService/VehicleCompany/Domain/VehicleCompany.php`, its `.orm.xml` | Modify | `ship_to_address_id`. |
| `api/src/Shared/Infrastructure/Doctrine/Schema/ExpressionIndexFilteringMySQLSchemaManager.php` (`MANUALLY_MANAGED_FOREIGN_KEYS`) | Modify | Register the hand-authored FKs. |
| `api/src/Customer/Customers/Application/Listing/ListingQueryHandler.php` | Modify | Add `'default_ship_to_address_id'` to the `AuditStampColumns::strip(...)` call (Bill To's branch names `created_by`, `updated_by`, `default_bill_to_company_id`; passing columns replaces the default list). The list selects `c.*`, and `json_encode` can't represent a raw BINARY(16), so without it the Customers list fails for an organization as soon as one of its customers has a default Ship To (the SV-9682 class). Once the Phase 0 prep PR has reached this branch (develop → Bill To's branch → here), the line is already there; otherwise add it. Before closing the phase, search the branch for any other whole-row read of `company`, `vehicle_company` or `work_order` (`c.*`, `vc.*`, `wo.*`) that reaches `json_encode`, and strip the new BINARY(16) columns there too; none existed on 2026-12-07. |

#### Key code changes:

```php
// api/src/Shared/Domain/Address/AddressMatchKey.php — one rule, used by every match in the feature
final class AddressMatchKey
{
    public static function normalizedPostal(?string $postal): string
    {
        return strtoupper(preg_replace('/\s+/', '', (string) $postal));
    }

    public static function sameLocationKey(?string $street, ?string $city, ?string $postal): string
    {
        return self::words($street).'|'.self::words($city).'|'.self::normalizedPostal($postal);
    }

    private static function words(?string $value): string
    {
        return trim(preg_replace('/[\s,]+/', ' ', mb_strtolower((string) $value)));
    }
}
```

#### Unit / Integration tests:
- Handler tests (not command/controller tests): create/change/delete, Counter Sale refusal, tax permission (a role with only 'Work orders → View' is refused) and deleted-tax refusals, duplicate refusal, out-of-list State/Province refused (S3-E1), delete clears the default and, through the subscriber, the asset pointers; a State/Province sent as a short code is stored as the full name.
- Suggestions: word-start on each of the seven delimiters and not mid-word ("son" doesn't find "Johnson"); S6-N1 and S6-N2 filtered before the cap, so 5 are returned even when the first matches are filtered out; A–Z with the main address first.
- `AddressMatchKey` and `JsonCountryRegionCatalog` unit tests; the shared vector file (`app` and `api` both run it) for D8.
- Functional: the five endpoints, incl. tenant isolation (another organization's company → 404) and suggestions honoring S6-N1/S6-N2 before the cap.
- Functional: the Customers list returns 200 when a customer has a default Ship To, and no row has a `default_ship_to_address_id` key.
- Parity: a Vitest spec in `app/src/utils/tests/` that loads the backend JSON and compares it with `getCountries()` / `getRegions()` (`fe-ci-checks.yml` checks out the whole repository, so the spec reads the JSON from `api/` directly).

#### Verification (Definition of Done gates):
- **Static (scoped):** `composer cs-fix`, `phpstan`, `pest` on the changed files.
- **Migration gate:** `doctrine:migrations:migrate`, then `migrations:diff --allow-empty-diff` reports no changes.
- **Smoke:** `bin/smoke-test.sh` — no 500s.

---

### Phase 2: Backend — the document's Ship To, tax, defaults, log

**Implements:** S1-R5, S5-R3, S5-R5, S5-R7, S5-R9, S5-R10, S5-N3, S5-E1, S5-E2 (server side), S4-R2, S4-R3 (lookup), S8-R1, S8-R2, S8-R3, S8-R4, S8-R5, S8-R7, S8-R8, S8-R10, S8-N1, S8-N2, S8-N3, S8-R9, S10-R7, S9-R1, S9-R2, S9-R3, S9-R4, S9-R5, S9-R6, S9-R7, S9-N1, S9-N2, S9-N3, S9-E1, S12-R1, S12-R2, S12-R3, S12-N1 (server side), S11-R9 / S11-R10 estimate data (view payload)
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
| `api/src/VehicleService/WorkOrders/Application/Service/WorkOrder/WorkOrderShipToChanger.php` | Create | The one rule for setting a Ship To (mirrors `WorkOrderTaxChanger`): lock check, copy, `ship_to_tax_id`, no-op on same value (S12-N1), `recordShipToChanged()`, `updateIsDeletableForAllTaxes()` when `ship_to_tax_id` changes (as `WorkOrderTaxChanger` does), then compares `initializeTax()` before/after to call `recordTaxOverridden()` (S12-R2) and returns the toast data (S9-R4, S9-R5). It writes only the document's Ship To and `ship_to_tax_id`: deposits (payments held on the document) are never read or written, so a tax move changes the total and the balance only (S9-R7). |
| `api/src/VehicleService/WorkOrders/Application/Service/WorkOrder/WorkOrderShipToDefaulter.php` | Create | S8-R1 to S8-R3, S8-N3: asset link's pointer → customer default → none; brings the address's tax unless it no longer exists. Reads the address and the default through Customer's `ShipToAddressQueryRepositoryInterface` (D31). A pointer to an address that isn't this customer's (left behind by Change Customer during a rollback window) is skipped. Returns the value; at creation it is set with no log entry (D21), while Change Customer applies it through `WorkOrderShipToChanger`, which logs (S12-R3). |
| `api/src/VehicleService/WorkOrders/Application/Integration/EventSubscriber/ClearShipToPointerOnShipToAddressDeleted.php` + a set-based method on a `work_order` writer repository | Create | `IntegrationEventSubscriber` on `ShipToAddressDeletedEvent`: nulls `work_order.ship_to_address_id` in one `UPDATE` on `wo__ship_to_address_id_idx`, in the delete's transaction: documents keep their copies and show them as one-offs (S10-R7, D28). |
| `api/src/VehicleService/WorkOrders/Domain/Service/WorkOrderTaxCalculator.php` | Modify | D4 precedence. |
| `api/src/VehicleService/WorkOrders/Infrastructure/Persistence/PartSaleListPricing/DoctrinePartSaleListPricingPreloader.php`, `PreloadedTaxService` | Modify | Preload `ship_to_tax_id` with the page's taxes (no N+1); extend `PartSaleListPricingPreloadParityTest`. |
| `api/src/Tax/Domain/Service/TaxService.php` + a new Tax query repository | Modify / Create | `isDeletable()` also asks a new Tax query repository whether an Open document's `ship_to_tax_id` holds the tax (read-side SQL on `work_order` by its `TABLE_NAME`) (D20). `workOrdersUsingTaxExists()` and `getActiveTax()` are unchanged. |
| `api/src/VehicleService/WorkOrders/UI/HTTP/ChangeShipTo/ChangeWorkOrderShipToController.php` + `DTO/ChangeWorkOrderShipToRequestDto.php` | Create | Section 5 gate and contract. |
| `api/src/VehicleService/WorkOrders/Application/Handler/ChangeShipTo/ChangeWorkOrderShipToCommandHandler.php` (+ command) | Create | Check → `WorkOrderRowLocker::lockForUpdate()` → refresh → re-assert (S5-E2) → changer. `saved` reads the address through Customer's port and refuses one that isn't this customer's. `save_to_customer` creates the saved address in the same transaction through Customer's create handler, injected directly (S5-R5, D31), and is refused without 'Customers → Create & Edit' or on Counter Sale (S5-N4, S5-N5, D27); S5-R10 refusal via `AddressMatchKey`. |
| `api/src/VehicleService/WorkOrders/UI/HTTP/ShipToTaxSuggestion/ViewShipToTaxSuggestionController.php` + query/handler + DBAL query on the writer | Create | S4-R2: most recently updated document with the same location key and a Ship To tax that still exists; S4-R3: same postal elsewhere, suppressed when equal to the pre-select. Uses `(organization_id, ship_to_postal_normalized)`. |
| `api/src/VehicleService/WorkOrders/Application/Service/ServiceWorkOrderOpener.php` (`open()`) | Modify | The single funnel every service work order is opened through, so the defaulter is called here once (S8-R7, S8-R8): New Work Order, including one opened from the schedule with an appointment (`CreateWorkOrderController` → `CreateWorkOrderCommandHandler`); Maintenance (`VehicleService/Maintenance/Application/Handler/WorkOrder/CreateWorkOrderForEnrolledServiceCommandHandler.php`); Inspections (`VehicleService/Inspections/Infrastructure/WorkOrder/WorkOrdersBuildTargetWorkOrderCreator.php`, via `CreateWorkOrderCommand`); and the Public API (`POST /api/v1/work-orders` → `CreateWorkOrderCommandFactory` → the same command), which takes the default with no change to its request or response (S8-R9, D10). The defaulter runs only at creation, so saving a customer default never reaches existing documents (S1-R5, S8-N1). |
| `api/src/VehicleService/WorkOrders/Application/PartSale/Create/CreateCommandHandler.php` | Modify | New Part Sale: same defaulter call (S8-R7). |
| `api/src/VehicleService/WorkOrders/Application/ChangeCustomer/ChangeCommandHandler.php` | Modify | On an Open document with a new customer: defaulter from the new customer only (S8-R4, S8-R10), log entries (S12-R3); contact-only change keeps it; Invoiced keeps it (S8-N2). After the customer switch the handler leaves by one of three paths (a part sale moved to Counter Sale, a document with no asset, a document with an asset); the reset runs once, before they branch, so none of them skips it. |
| `Application/SplitWorkOrder/SplitWorkOrderCommandHandler.php`, `Domain/PartSale/Split/Service/PartSaleSplitter.php` (called by `SplitPartSaleCommandHandler`), `Domain/PayedWorkOrderReopenedSubscriber.php` | Modify | Where the new document is constructed: copy the parent's Ship To copy, `ship_to_address_id` and `ship_to_tax_id`, no default (S8-R5), so the new document still counts as using the saved address (M2). None of them goes through `ServiceWorkOrderOpener`, so the defaulter never runs on a split or reopen. |
| `api/src/VehicleService/WorkOrders/Domain/Event/WorkOrder/WorkOrderHistoryEvents.php`, `Application/Service/WorkOrder/WorkOrderEventDispatcher.php`, `Application/DTO/WorkOrderHistoryPayloadDto.php`, `Infrastructure/Persistence/History/WorkOrderHistoryResolver` | Modify | `SHIP_TO_CHANGED` + label "Ship To changed"; `recordShipToChanged()` composes `"[name] · [street] [Address 2] · [City], [State] [ZIP]"` or "This customer" (S12-R1) in the dispatcher, not the DTO. `originalShipTo` / `newShipTo` join `WorkOrderHistorySearch::SEARCHED`, because the log's search box covers every value the dialog shows (SV-10981); left out, this would be the one entry the search can't find. |
| `WorkOrderDetailsFetcher` | Modify | `ship_to` block in the view payload (stays on the writer). |
| `api/src/VehicleService/WorkOrders/Application/Query/ShipTo/WorkOrderShipToQueryRepositoryInterface.php` + DBAL implementation | Create | VehicleService's published read port for a document's Ship To copy, used by Invoicing (D31). |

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

private function shipToOrActiveTax(WorkOrder $workOrder, ?Workplace $workplace): Tax
{
    $shipToTaxId = $workOrder->getShipToTaxId();
    if (null !== $shipToTaxId) {
        // Looked up only when there is a Ship To tax, and reused below, so a document
        // without one costs nothing extra.
        $customerTax = $this->taxService->getTaxForCompany($workOrder->getCompanyId());
        if (null !== $customerTax && Tax::EXEMPT_NAME === $customerTax->getName()) {
            return $customerTax;                                      // Exempt stays exempt (S9-N2)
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
- `WorkOrderTaxCalculator`: every rung of D4, incl. manual beats Ship To, Exempt beats Ship To, deleted Ship To tax falls through.
- `ChangeWorkOrderShipToCommandHandler`: each mode; Invoiced refused with M1 for a service work order and a part sale; race (invoiced between check and lock); same value writes nothing; tax move writes both entries and returns `tax_change` (`{name, rate}`, `"usual"`, `null`); one-off duplicate refused (S5-R10); `save_to_customer` refused without Customers edit and on Counter Sale; a new document's starting Ship To and a split copy write no log entry.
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

**Implements:** S1-R4, S1-R5, S1-R6, S1-R7, S1-R8, S1-R9, S1-R10, S1-N2 (server side), S2-R1, S2-R5, S2-R6 (server side), S7-R1a, S7-R4, S7-R5, S7-R7, S7-R8, S7-R9, S7-R10, S7-N2, S7-N3, S7-N4 (server side), S10-R1, S10-R3, S10-R4, S10-R5, S10-R6, S10-R7, S10-R8, S10-N1, S10-N2, S10-N3 (server side), S15-R3 (asset update leaves the Ship To)
**Depends on:** Phases 1, 2

#### Backend changes (`api/`):
| File | Action | Description |
|------|--------|-------------|
| `api/src/Customer/Customers/Application/Service/ShipToAddressBookChanges.php` | Create | Applies a list of held ops (create/change/delete + default + per-change "Update All" ids) inside the caller's transaction; maps `client_id`s of held creates to real ids so the default can point at one (S1-R4, S1-R10). Runs each held op through the Create / Change / Delete handlers (same context, injected directly), so their events are published and held deletes and "Update All" answers reach VehicleService (S1-R8, S7-R9, S10-R7). Used by customer create, customer change and the "Ship To" window; the asset save uses Customer's create handler instead (D31). Saving a default writes only `company.default_ship_to_address_id` and touches no document (S1-R5). |
| `api/src/Customer/Customers/UI/HTTP/Create/*RequestDto`, `UI/HTTP/Change/*RequestDto`, their handlers | Modify | Accept `default_ship_to_address_id` + `ship_to_address_changes`; one transaction: if the customer save fails nothing persists (S1-R9). Either key without `ROLE_CUSTOMER_CREATE_AND_EDIT` is refused, because the create route also admits Work-orders editors (D27). |
| `ChangeDefaultShipToAddressController` + command/handler | Create | The S2 window (S2-R5, S2-R6). |
| `DbalCustomerPageQueryRepository::profile()` | Modify | `default_ship_to` one-line fields (writer). `is_system_default` is already returned (Bill To, D18). |
| `api/src/Customer/Customers/Application/Handler/ShipToAddress/ChangeShipToAddressCommandHandler.php` | Modify | Builds `ShipToAddressChangedEvent` with the new values, the old tax and the "Update All" ids; flushes, then publishes it inside its transaction (D31). |
| `api/src/VehicleService/WorkOrders/Application/Integration/EventSubscriber/UpdateOpenDocumentsOnShipToAddressChanged.php` | Create | `IntegrationEventSubscriber`, "Update All" (S10-R4): re-filters the ids to documents whose `ship_to_address_id` is this address, Open, in this organization; loads them in one `WorkOrderRepository::findOrgScopedByIds()`; skips any the user can't edit, using Change Customer's type-aware check (`is_granted(EDIT_WORK_ORDER)` with no subject, or `is_granted(EDIT_PART_SALE, $document)`; `WorkOrderEditVoter` abstains when given a subject, and the organization voter would then grant it to everyone in the organization) plus location access (S10-N1); applies each through `WorkOrderShipToChanger` (log, S10-R6) with S10-R5's tax rule. |
| `ShipToAddressOpenDocumentListController` + query on the writer | Create | M2 list: `work_order` where `ship_to_address_id = :id` and status Open, organization-scoped; `kind` from type and status (part sale / Estimate / work order, S10-R1); `can_edit` per row from the same voters and location access the subscriber uses (S10-N1). Uses `wo__ship_to_address_id_idx`. Lives in VehicleService (Section 5). |
| `VehicleService/Vehicles/Application/Handler/Create`, `…/Change` (+ request DTOs), `Application/Command/Change/ChangeCommand.php` | Modify | Pointer must be one of this customer's saved addresses, checked through Customer's port (S7-R4 message); held creates (S7-R5) go through Customer's create handler, injected directly, with ids the asset save generates, in the same transaction (S7-R7, D31); "Add Address" needs `ROLE_CUSTOMER_CREATE_AND_EDIT` (S7-N2). `ChangeCommand` gets `shipToAddressId` + `shipToAddressIdSent` (D6), so the Public API asset update, which builds the same command in `OpenApi/Asset/UI/HTTP/Update/UpdateAssetCommandFactory.php`, never changes it (S15-R3). `ChangeCommandHandler::createNewVehicle()` (a VIN change on an asset shared by several customers re-creates the link) carries the pointer onto the new link; a Ship To sent in that same save lands on the link the save leaves (D6). |
| `VehicleService/Vehicles/Application/HTTP/Merge/MergeCommandHandler.php` | Modify | S7-R10 before `unlinkVehicleFromCompany()` using the already-resolved `getDestinationLink()`. |
| `VehicleService/Vehicles/Domain/Service/VehicleManager::mergeVehicles()` | Modify | Same rule on the VIN-collision path, incl. the branch that creates the destination link. |
| `VehicleService/Vehicles/Application/HTTP/ListVehicleInvoices/ListingQueryHandler.php` | Modify | `vehicle_info.ship_to_name` from the asset's link with the page's customer (S7-R8). |

#### Unit / Integration tests:
- Customer create with held addresses + default → all saved; forced customer failure → nothing saved (S1-R9); a Work-orders-only user creating a customer with any Ship To key is refused (D27).
- `ShipToAddressBookChanges` client-id mapping; default on a held create.
- "Update All": updates editable documents, skips others (a user with only 'Work orders → View' updates none), moves tax only when it was the old tax (S10-R5), writes log entries; an id that isn't Open, isn't on this address or is in another organization is ignored; a subscriber failure rolls the address change back.
- M2 list scope: other-location document listed with `can_edit = false`.
- Asset pointer validation; held create on asset save failure rolls back; both merge paths; a change that doesn't send the Ship To leaves it alone; a Public API asset update (`UpdateAssetCommandFactory`) leaves it alone (S15-R3); a VIN change keeps it.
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
| `api/templates/invoices/invoice.html.twig`, `part-sale-invoice.html.twig`, `batch-invoice.html.twig`, `credit-invoice.html.twig`, `legacy/invoice.html.twig`, `legacy/part-sale-invoice.html.twig`, `legacy/credit-invoice.html.twig`, `legacy/no-charge-work-order.html.twig` (D29) | Modify | On top of Bill To's address row: Ship To block (S11-R2, R3), Bill To / Remit split boxes when it prints (S11-R4), four-block banner (S11-R5, D14), legacy/batch add-only (S11-R6, S11-N3). Bill To left the two credit templates (`credit-invoice.html.twig`, `legacy/credit-invoice.html.twig`) unchanged, so on those the Ship To block is added to today's address row under the same rules. The Ship To CSS is unconditional, not wrapped in a Ship To check: a package of invoices (`InvoicesPdfQueryHandler`) takes the `<style>` block from its first document only. Every Ship To variable is guarded (`is defined`), because a document rendered from an older snapshot has none and `strict_variables` is on in test and dev. Watch WeasyPrint quirks (flex, SVG `currentColor`). |
| `api/src/VehicleService/WorkOrders/Application/DTO/PartSaleCredit/PartSaleCreditPdfDto.php`, `api/src/VehicleService/WorkOrders/Application/Service/PartSaleCredit/PartSaleCreditPdfDataProvider.php`, `api/src/Customer/Customers/Application/Service/CreditMemo/CreditMemoPdfDataProvider.php` | Modify | The part sale credit and the credit memo print their origin invoice's frozen Ship To (S11-R8), read through `InvoiceShipToQueryRepositoryInterface`; a credit with no origin invoice prints none (D17). |
| `api/src/VehicleService/WorkOrders/Domain/Service/Snapshot/WorkOrderSnapshotDataProvider.php`, `api/src/Invoicing/Invoice/Domain/Service/InvoiceSnapshotDataProvider.php`, `api/src/Invoicing/Invoice/Application/Snapshot/Dto/InvoiceSnapshotDto.php` | Modify | The snapshot blob gains the Ship To and the snapshot DTO exposes it, so a document rendered from its snapshot prints the same Ship To as the live one. A blob written before release has no Ship To key and reads as none. |
| `api/src/Bookkeeping/Domain/Service/Dto/InvoiceDto.php`, `CreditMemoDto.php` | Modify | `?AddressDto $shipAddress`. |
| `api/src/Bookkeeping/Application/Service/Sync/InvoiceCreateSyncService.php` | Modify | Build `shipAddress` from the **invoice's frozen copy** (not a live lookup), read through `InvoiceShipToQueryRepositoryInterface`; null for "This customer" (S13-N1). |
| `api/src/Bookkeeping/Domain/Service/EntityMap/QuickBooks/InvoiceEntityMap.php`, `CreditMemoEntityMap.php` | Modify | `$packedData['ShipAddr'] = QuickBooksAddress::packForExternal(...)` beside `BillAddr` when set; tax path untouched (S13-R3). |
| `Bookkeeping/Application/BookkeepingCreditMemo/Service/Builder/Phase2CreditMemoBuilder.php`, `BookkeepingPartSaleCredit/Service/CreditMemoSyncer.php` | Modify | Credit memo carries the origin invoice's Ship To, read through the same port (S13-R2); refund-receipt builders unchanged. |
| `api/src/Reporting/Dashboard/Infrastructure/Doctrine/SalesTaxReport/SalesTaxReportFetcher.php` | Modify | `rowColumns()` gains `ship_to` = `CONCAT_WS(', ', i.ship_to_city, i.ship_to_state_or_province)` (credit rows: origin invoice's); sort on `ship_to` (`PaginationData::getSortBy()` / `getDescending()`; the app's `shipTo` arrives snake_cased, D15) applied in both query shapes (the plain `i.`-ordered query and the credit-rows `UNION` ordered on `u.`), with a stable tiebreak (`invoice_id`); `totalsColumns()` untouched. |
| `api/src/Reporting/Dashboard/Application/SalesTaxReport/SalesTaxReportMapper.php`, `api/src/Reporting/Dashboard/Domain/SalesTaxReport/ReportInvoice.php` | Modify | `mapDatabaseRowToReportInvoice()` puts `ship_to` on `ReportInvoice` for the screen; `mapDatabaseRowToExportInvoice()` adds the CSV's "Ship To" column right after Customer (S12-R4). `fetchReportDataForExport()` runs the same `rowColumns()`, so the export gets the value with no second query. |
| `api/src/External/CustomerPortal/Http/Controllers/InvoiceResource.php`, `InvoicesQueryBuilder.php` | Modify | Additive read-only `shipTo` (S15-R1). |
| `api/src/Accounting/Outbox/Application/Service/PayloadBuilder/InvoiceCreatedPayloadBuilder.php` | No change | S14: schema is `additionalProperties: false`; add a regression test that an invoice with a Ship To produces a schema-valid, address-free payload whose tax equals the frozen tax. |

**AccountingHub (two repos):** checked the ShopView side (payload builder, `api/docs/integration/accounting-events/invoice_created.v4.schema.json`). The `shopview-accounting` consumer needs no change because the payload shape doesn't change; no contract edit, no hub sign-off (S14-R3).

#### Unit / Integration tests:
- `InvoiceBuilder`: copy frozen at creation, unchanged by a later Ship To edit; part sale credit and credit memo print the origin invoice's, none without one; a package of invoices whose first document has no Ship To still styles a later one's; a document rendered from a pre-release snapshot prints none; after a reversal, re-invoicing creates a new invoice carrying the document's current Ship To (PRD State by action).
- Twig render tests per template: "This customer" output identical to today (S11-N1, byte-compare against develop's output); three blocks; four blocks → banner; same-as-customer prints nothing; pre-release invoice prints none.
- `InvoiceEntityMap` / `CreditMemoEntityMap`: `ShipAddr` present with Ship To, absent without; tax fields identical in both cases.
- `SalesTaxReportFetcher` + `SalesTaxReportMapper`: column on invoice and credit rows, blank without Ship To, sort by Ship To both directions, through an endpoint test that sends the sort as the app does (`sortBy: shipTo`), totals unchanged; the export's CSV has "Ship To" right after Customer, in today's order.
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
| `app/src/utils/address.ts` | Create | `sameLocation()`, `sameAddress()` (D8, mirrored vectors), `formatAddressOneLine()` (S2-R1, S12-R1 shapes), `regionShortCode(country, name)`. |
| `app/src/utils/validations.ts` | Modify | `validatePostalCode(countryCode)` — "Enter a valid ZIP code" / "Enter a valid postal code" (S3-R9, S3-N2). |
| `app/src/utils/helpers.ts` | Modify | `formatPostalCode(value, countryCode)` for blur (S3-R10). |
| `app/src/api/companies/ShipToModel.ts`, `app/src/api/companies/shipTo.ts`, `queries.ts`, `keys.ts` | Create / Modify | Types and TanStack queries/mutations for Section 5; keys under `companyKeys` so customer mutations invalidate them. |

#### Unit / Integration tests:
- `app/src/components/ts/shared/tests/CountrySelect.spec.ts` (exists; add: new-search typing, pinned order only with the prop) + each consumer's spec still green: `CustomerDialog.spec.ts`, `VendorDialog.spec.ts`, `WorkplaceDialog.spec.ts`, `IBSRemitToCard.spec.ts`, and the Organization and Remit To specs.
- `useCloseGuard`: clean close, dirty asks, reformatting fields don't count as a change, Escape.
- `CustomerDialog.spec.ts` / `WorkOrderDialog.spec.ts`: no prompt when unchanged; prompt when changed.
- `address.ts`, `validatePostalCode`, `formatPostalCode` (`t2c4m5` → `T2C 4M5`; 9-digit US → `12345-6789`); `autocomplete.spec.ts` for the session API and that the global pair survives a session.

#### Verification (Definition of Done gates):
- **Static (scoped):** `eslint`, `vitest related`, `vue-tsc`.
- **Compile:** quasar/Vite up, no errors.
- **Browser-walk:** admin; open Edit Customer, Vendor, Location, Organization, Remit To and IBS Remit To — pick a country, type, confirm a new search starts; open and close New/Edit Customer and New/Edit Work Order unchanged (no prompt) and changed (prompt), via X, Cancel and Escape.

---

### Phase 6: Frontend — Add/Edit Address window, picker, other-customer suggestions

**Implements:** S3-R1, S3-R2, S3-R3, S3-R4, S3-R6, S3-R7, S3-R8, S3-R9, S3-R11, S3-R13, S3-R14, S3-R15, S3-R16, S3-R17, S3-R18, S3-R19, S3-N1, S3-N2, S3-N3, S3-N4, S3-N5, S3-E1, S3-E2, S4-R1, S4-R2, S4-R3, S4-N1, S4-N2, S6-R1, S6-R2, S6-R3, S6-R4, S6-R5, S6-R6, S6-R7, S6-R8, S6-R9, S6-R10, S6-R11, S6-R12, S6-R13, S6-R14, S6-N1, S6-N2, S6-N3, S6-N4, S5-R11 (picker typing)
**Depends on:** Phases 1, 2, 5

#### Frontend changes (`app/`):
| File | Action | Description |
|------|--------|-------------|
| `app/src/components/ts/customers/ship-to/ShipToAddressDialog.vue` | Create | `BaseFormDialog` + `useFormDialog`, modelled on `parts/dialogs/VendorDialog.vue` (template refs, **not** `document.getElementById`). Modes: `card` (with "Save to this customer's Ship To addresses", S5-R4), `held` (customer/asset windows, S6-R10), `edit-one-off` (no Delete, S3-N5). Fields per S3-R2; Address 2 via the shared `+`/`×` control extracted in this phase (next rows); `CountrySelect pin-canada-us`; `StateSelect` keyed on country (D13), required only when the country has regions; ZIP rules; phone mask from `phoneNumberFormatByCode()` only for CA/US/NZ/AU, unmasked otherwise (S3-R11, D22); Taxes; red Delete (S3-R14, S3-R15); own-address step (S3-R17, S3-R18); M2 step slot (Phase 7); `useCloseGuard` (S3-R16). Google suggestions (S3-R13): one `createAddressAutocompleteSession()` per open window on Address 1, plus Name in Edit Address only; in Add Address, Name shows `OtherCustomerAddressSuggestions` instead; the session is destroyed on close. Country default (S3-R19): the customer's `country_code` (customer payload; in New Customer, the Country picked in that window so far), else the current location's `country_code` from `useWorkplacesQuery()`, as `VendorDialog` and `CustomerDialog` read it; a suggestion's country wins. On open, a State/Province outside the country's list is cleared and required again (S3-E1), and an address with no country opens in Canada or the United States when its State/Province (name or short code) or ZIP/Postal shape matches one of them (S3-E2). In held mode the window checks S3-N3 itself against the customer's saved and held addresses with `sameLocation()` and shows "Already saved as [name]" under Address 1; the server repeats the check when the customer window saves. The own-address check (S3-R17) compares with the customer's saved address, or in New Customer with the address typed in that window so far. |
| `app/src/composables/useAddress2Toggle.ts`, `app/src/components/ts/shared/address/Address2Input.vue` | Create | Bill To's Address 2 control, moved out of `CustomerDialog.vue` unchanged. The composable holds the shown state and the focus moves (+ focuses Address 2; × clears it and focuses +); a filled Address 2, typed or autofilled, always shows (Bill To S2-R8). `Address2Input` is the Address 2 input with its ×; while collapsed it stays in the DOM so autofill can fill it, but it is out of the tab order and `aria-hidden`, with the `.address-2--collapsed` style moved with it. The + stays in each window's markup, because it sits in Address 1's `#append` slot. `data-test-id`s come in as props. |
| `app/src/components/ts/customers/CustomerDialog.vue` | Modify | Use the composable and `Address2Input` in place of the inline control, with the same `data-test-id`s (`input_customer_address_2`, `button_add_address_2`, `button_remove_address_2`) and no change in behavior. |
| `app/src/components/ts/customers/ship-to/ShipToTaxSelect.vue` | Create | "Default Tax Settings" first, then "[name] ([rate]%)" (S4-R1); pre-select only when empty + gray hint (S4-R2, S4-R3, via the tax-suggestion endpoint); disabled without Work orders edit (S4-N1). The suggestion is requested only when the user can edit taxes (`canEdit('workOrders')`), with `failsSilently`, so a disabled field is never pre-filled and a user without the permission never sees an error. Reuse `TaxSelect.vue`'s pinned-sentinel pattern. |
| `app/src/components/ts/customers/ship-to/OtherCustomerAddressSuggestions.vue` | Create | Under Name in Add Address only (S6-R14): 3 non-space chars, 250 ms (S6-R5); 2-line rows (S6-R8); keyboard model copied from `utils/autocomplete.ts` (S6-R13); fills every field, tax only with permission (S6-R9, S6-N3); "Copied from [customer]…" line (S6-R12); silent on load failure. |
| `app/src/components/ts/customers/ship-to/ShipToSelect.vue` | Create | Modelled on `work-orders/PartSelect.vue`: customer row with "This customer" (pinned like `TaxSelect`), one-off row with check + edit icon (S5-R6), saved rows "[City], [ST] · [tax]" (S6-R2) with edit icons when allowed, `#after-options` divider + "Add Address" (S6-R1, S6-N4); unscoped 320px popup class; `ShortText` truncation on line 1, wrapping line 2. Typing (S5-R11, Bill To S3-R3's behavior): Backspace clears the shown text, and the typed text narrows the saved addresses by name, street or city, case-insensitive; the "This customer" row and "Add Address" stay. |

#### Unit / Integration tests:
- `ShipToAddressDialog.spec.ts`: field order and required rules; CA/US region pick and ZIP shapes; other-country free postal; Address 2 toggle; own-address step; duplicate message from the server; close guard; each mode's Save payload; country default from the customer, then the location, and in New Customer from the window's Country; Google session on Address 1 always and on Name only in Edit Address; phone masked for CA/US and not for another country; S3-E1 clearing and S3-E2 country inference; no tax suggestion requested without Work orders edit.
- `OtherCustomerAddressSuggestions.spec.ts`: threshold, debounce, cap, keyboard, permission without tax, load failure.
- `CustomerDialog.spec.ts`: Bill To's Address 2 tests pass unchanged after the extraction; `useAddress2Toggle` unit spec (shown state, focus moves, filled always shows).
- `ShipToSelect.spec.ts`: row order, check mark, 320px class, "Add Address" hidden per S6-N4; typing filters by name, street and city, and Backspace clears the shown text.

#### Verification (Definition of Done gates):
- **Static (scoped)**; **Compile**.
- **Browser-walk:** exercised through Phase 7's surfaces (the window has no route of its own).

---

### Phase 7: Frontend — Customer card, customer windows, customer page, asset

**Implements:** S1-R1, S1-R2, S1-R3, S1-R4, S1-R5, S1-R6, S1-R7, S1-R8, S1-R9, S1-R10, S1-N1, S1-N2, S1-N3, S2-R1, S2-R2, S2-R3, S2-R4, S2-R5, S2-R6, S2-R7, S2-N1, S2-N2, S2-N3, S5-R1, S5-R2, S5-R3, S5-R4, S5-R5, S5-R6, S5-R7, S5-R8, S5-R9, S5-R10, S5-R11, S5-N1, S5-N2, S5-N3, S5-N4, S5-N5, S5-N6, S5-E1, S5-E2, S8-R6, S9-R4, S9-R5, S7-R1, S7-R1a, S7-R2, S7-R3, S7-R5, S7-R6, S7-R8, S7-N1, S7-N2, S7-N3, S7-N4, S10-R1, S10-R2, S10-R3, S10-R4, S10-N1, S10-N2, S10-N3, S1-R11 (held changes count as a change)
**Depends on:** Phases 2, 3, 6

#### Frontend changes (`app/`):
| File | Action | Description |
|------|--------|-------------|
| `app/src/components/ts/shared/customer-info/CustomerCard.vue` | Modify | Ship To block under Bill To (S5-R1): editable `ShipToSelect` with `hidden` (alignment) and a hint line (S5-R2); read-only `static-field` when not allowed / history mode / differs-only (S5-N1, S5-N2, S5-N6); Invoiced → Bill To's tooltip + toast mechanism with M1 (S5-N3); save via `useAsyncAction`, Select disabled in flight, `fetchWorkOrder()` after, 409 → refetch (S5-E2); toast from `tax_change` with `showSuccessNotification` (S9-R4, S9-R5). Permission = `canEditAuthorizer`'s union shape. "Add Address" opens the window in card mode with "Save to this customer's Ship To addresses" only for users with 'Customers → Create & Edit' on a customer that isn't Counter Sale (S5-N4, S5-N5; `is_system_default` from the view payload, D18); saved rows show their edit icon only with that permission (S5-N4). |
| `app/src/components/ts/customers/CustomerDialog.vue` | Modify | "Ship To" field after "Bill Invoices To", before `CustomerSalesRepFields` — or directly before the sales-rep fields when Bill To's field is hidden (no AP/AR permission, New Customer). Help line in Edit only (S1-R2, S1-N3); held ops + default in the save payload (D9); Counter Sale disabled "This customer" (S1-N2, Bill To's `is_system_default` from the customer view, D18). Shown only with 'Customers → Create & Edit' (D27), since New Customer also opens from New Work Order and New Part Sale. Held Ship To changes count as a change for the close guard (S1-R11). A new held address isn't the default unless it's picked (S1-R10). |
| `app/src/components/ts/customers/CustomerLeftSection.vue` | Modify | "Ship To" line after Bill To's line (S2-R1), "Change" gated on `canEdit('customers')` (S2-R2, S2-N2), hidden on Counter Sale / no default (S2-N1, S2-N3). |
| `app/src/components/ts/customers/ship-to/DefaultShipToDialog.vue` | Create | The "Ship To" window (S2-R2 to S2-R7): help line above, `ShipToSelect`, Save; held changes (a new address isn't selected until picked, S1-R10); `useCloseGuard`; invalidates `companyKeys.profile(id)`, no toast. |
| `app/src/components/ts/customers/Customer.vue` | Modify | Wire the window; invalidate on save. |
| `app/src/components/customers/ts/VehicleDialog.vue` | Modify | Ship To field + help line in the internal-category block shape (S7-R1, S7-R2); customer row label (S7-R3); "Add Address" / edit-held only with Customers edit (S7-R5, S7-R6, S7-N2); hidden per S7-N1. Close behavior unchanged. |
| `app/src/components/ts/customers/VehicleInvoices.vue` | Modify | "Ship To: [name]" after Drivetrain (S7-R8), with its own `data-test-id`. |
| `ShipToAddressDialog.vue` (Phase 6) | Modify | M2 step on Save in Edit Address (S10-R1 to S10-N3): list, "Invoiced documents never change.", M3 gray text, "Just The Saved Address" / "Update All" (hidden when nothing editable); in held mode the answer is carried in the held op (S1-R8). The M2 sentence is a computed in the dialog following PRD §8: kinds in the order work orders, estimates, part sales, only those present; "open" before the first kind; singular for 1; exactly one document reads "…uses [name]. Update it too?". |

#### Unit / Integration tests:
- `CustomerCard.spec.ts` (render through `withQueryClient()`, `provide` hub values): editable vs read-only vs hidden; Invoiced tooltip + toast; immediate save; 409 refetch; both toasts; the save-to-customer option and saved-row edit icons hidden without Customers edit and on Counter Sale.
- `CustomerDialog.spec.ts`: placement with and without Bill To's field; hidden without 'Customers → Create & Edit' (opened from New Work Order); held changes saved only on Save; a held change asks before closing; a new held address isn't the default; Cancel discards; Counter Sale.
- `CustomerLeftSection.spec.ts`, `DefaultShipToDialog.spec.ts`, `VehicleDialog.spec.ts`, `VehicleInvoices.spec.ts`, and the M2 step.

#### Verification (Definition of Done gates):
- **Static (scoped)**; **Compile**; **Smoke** (BE untouched here, run after merge of phases).
- **Browser-walk:** admin, then a user with Work orders edit but not Customers edit, then a part-sale-only user. Work order `/work-orders/<id>` Customer card: pick, add one-off, add saved, edit one-off; tax toasts; invoice it and confirm read-only + M1. Part sale card likewise. Customer page: Change. Edit Customer: add/edit/delete held, Cancel, Save. New/Edit Asset: pick, add held. Edit a used address → M2.
- **Phone-width browser-walk** (Stories 3, 4, 5, 6, 8 and 9 are mobile-optimized; Chrome device toolbar at 390×844, as a Work-orders editor): on a work order and a part sale, the Customer card shows the Ship To field, the picker opens and picks by tap, and the saved rows' edit icons are tappable. The Add Address and Edit Address window is one column, its footer buttons stack full width, and every control works without hover: Address 2 +/×, Country, State/Province, Taxes, Delete, and the other-customer suggestions under Name. A Ship To pick that moves the tax shows the toast (S9-R4). On an invoiced document, a tap on the read-only field shows the M1 toast (S5-N3).

---

### Phase 8: Frontend — Work Order Log, Sales Tax report, Print Work Order

**Implements:** S11-R9, S12-R1, S12-R2, S12-R3, S12-R4, S12-N1, S12-N2
**Depends on:** Phases 2, 4, 5

#### Frontend changes (`app/`):
| File | Action | Description |
|------|--------|-------------|
| `app/src/components/work-orders/history/AuditLogDialog.vue`, `app/src/api/work-orders/WorkOrdersModel.ts` | Modify | Ship To detail block via `formatChange()` beside Customer/Taxes (S12-R1); tax change already renders (S12-R2). |
| `app/src/components/ts/reporting/sales-tax/SalesTaxInvoices.vue`, `app/src/api/reporting/ReportingModel.ts` | Modify | `shipTo` column after Customer, `sortable: true` (server sort, D15); `useTableQuery` already sends the sort in `pagination.sortBy` / `descending`, so nothing else changes on the request; type on `SalesTaxInvoice`. The export is unchanged apart from its new column (server-side). |
| `app/src/components/ts/work-orders/print/buildPrintModel.ts` | Modify | `{ label: 'Ship To', value: formatAddressOneLine(...) }` right after "Company" (S11-R9); `presentFields()` drops it when empty. |

#### Unit / Integration tests:
- `AuditLogDialog.spec.ts` (Ship To block, "This customer" side), `SalesTaxInvoices.spec.ts` (column order, sticky total `colspan`, Ship To sortable), `buildPrintModel.spec.ts`.

#### Verification (Definition of Done gates):
- **Static (scoped)**; **Compile**.
- **Browser-walk:** Work Order Log after a Ship To change with a tax move; Sales Tax report sorted by Ship To and exported; Print Work Order with and without a Ship To.

---

## 7. Testing Strategy

### Unit tests (`api/` and `app/`)
- **Backend:** handler tests are the unit of behavior (no standalone command/controller tests). Priority: D4 tax precedence, the Ship To changer, defaulter on every creation path, held-ops service, M2 "Update All", merge paths, invoice freeze, QuickBooks entity maps, Sales Tax report column/sort.
- **Frontend:** Vitest + Testing Library + MSW per component listed in Phases 5–8; pure helpers in `utils/tests/`.
- **Edge cases to watch:** deleted tax on a saved address or default; a saved address deleted while a document shows it; invoicing between page load and pick; Counter Sale everywhere; an asset linked to two customers; "This customer" documents byte-identical on every printed template.

### Integration tests
- Functional tests per new/changed endpoint (scoped runs, not the full suite), incl. tenant isolation and the permission matrix.
- QuickBooks: entity-map tests plus a QA run with Automated Sales Tax on.
- AccountingHub: the schema-validation regression test (payload unchanged).

### Manual testing checklist
1. A shop that never sets a Ship To: work order, estimate, part sale, invoice, credit, batch invoice, QuickBooks invoice and Sales Tax report match develop.
2. Pick a saved Ship To with a tax: tax and toast change; manual tax change survives a later Ship To change; Exempt customer stays exempt.
3. Customer default and asset Ship To fill a new work order, estimate (from appointment, Maintenance, Inspection) and part sale.
4. Change Customer resets; contact-only change keeps it; Invoiced keeps it.
5. Edit a saved address used by Open documents → M2 → Update All / Just The Saved Address; delete → documents keep copies, assets reset, default cleared.
6. Printed modern and legacy invoice/estimate, part sale invoice, batch invoice, credit memo, part sale credit with 2, 3 and 4 blocks.
7. Sales Tax report column, sort and export; customer portal invoice data includes `shipTo`.

## 8. Rollback Plan

- **The previous release keeps working, given one change to it.** Every change is a new table, new nullable columns or new indexes, and the previous release reads only one of them. Rules: `api/.claude/reference/database.md` → Rollback-safe schema changes.
  - **The Customers list reads `company.default_ship_to_address_id`.** `ListingQueryHandler` selects `c.*` and strips the BINARY(16) columns by name before `json_encode`. Phase 1 adds the new column to Ship To's strip line, but the previous release (Bill To's) must strip it too, or its Customers list fails for any organization where a customer has a default Ship To. The Phase 0 prep PR (D32) ships that line off develop ahead of Ship To; `unset` of a key that doesn't exist yet does nothing. Don't release Ship To until a release that includes the prep PR is live.
  - `company_ship_to_address.company_id` is `ON DELETE CASCADE`, so the previous release can still delete a customer that has saved addresses.
  - `company.default_ship_to_address_id` and `vehicle_company.ship_to_address_id` are `ON DELETE SET NULL`. `work_order.ship_to_address_id` has no foreign key; a pointer left behind reads as a one-off address (D28).
  - `work_order.ship_to_tax_id` and `company_ship_to_address.tax_id` have no foreign key (D28), so the previous release can still delete a tax they hold; a tax id that no longer resolves reads as no tax.
- **Behavior during a rollback window** (the old release running on data the new one wrote). Listed so support can recognise them; all are acceptable for a short window:
  - A document's Ship To tax is ignored by the old tax calculator, so an Open document with a Ship To tax shows the customer's tax until roll-forward.
  - Documents created, split or reopened on the old release have no Ship To.
  - A VIN split or merge on the old release drops the asset's Ship To pointer on the link it creates.
  - An invoice created on the old release has no Ship To copy, so it prints none and syncs none.
  - A Change Customer done on the old release keeps the previous customer's Ship To copy and pointer. After roll-forward, every reader treats a pointer to another customer's address as a one-off, so it never shows as one of the new customer's saved addresses.
- **No removals or renames**, so no follow-up drop tickets.
- **Release:** the release after Bill To; the release line is set at branch cut.

## 9. Performance & Security Considerations

### Performance
- **Hot read paths.**
  - *S4-R2 / S4-R3 tax suggestion* (Phase 2): the only new query over `work_order`'s full history. Shape: `WHERE organization_id = ? AND ship_to_postal_normalized = ? AND ship_to_tax_id IS NOT NULL`, joined to `tax` so only a tax that still exists counts, then compare `ship_to_match_key` and order by `updated_at DESC LIMIT 1`; a second `LIMIT 1` for the ZIP-only hint. `AuditStampListener` moves `work_order.updated_at` whenever a column on the row is written, and the Ship To columns are on the row, so a Ship To change counts as an update. Index `(organization_id, ship_to_postal_normalized)`. Live, not derived; writer (D16).
  - *M2 open documents* (Phase 3): `WHERE ship_to_address_id = ? AND status NOT IN ('invoiced','paid')`, organization-scoped; index `wo__ship_to_address_id_idx`. Dozens of rows at most. Writer.
  - *Other-customer suggestions* (Phase 1): the word-start match runs in SQL as eight `LIKE` patterns (S6-R6), organization-scoped and read in name order on `c__organization_id_name_idx` in keyset batches of 50, with one batched address query per batch. S6-N1 and S6-N2 run in PHP before counting to 5 (S6-N2 needs the region catalog), so every row read is a real match and the loop ends at 5 survivors or when the matches run out. Debounced, 3 characters minimum. Reader.
  - *Picker list* (Phase 1): one customer's book (≤ tens), indexed `(company_id)`. Writer.
  - *Part-sale list pricing*: `ship_to_tax_id` joins the existing per-page preload — no N+1 (Phase 2).
- **Reader or writer** (D16): reader — Sales Tax report (already `#[ReadReplica]`), other-customer suggestions (picker/search; lag max ~183 ms sits inside the 2 s read-your-writes pin, and a stale hit is refused by S3-N3). Writer — picker list, M2, tax suggestion, customer page profile, work-order view, portal invoice list (all refetch-after-mutation or feed an immediate write). FE: the customer-page save invalidates `companyKeys.profile(id)`; the reads stay on the writer, so no `setQueryData` change is needed.
- **Derived data.** `ship_to_match_key` and `ship_to_postal_normalized` (and `company_ship_to_address.match_key`) are written only by `WorkOrderShipTo` / `ShipToAddress` construction; every write path goes through those constructors (card change, defaulter, Change Customer, split/reopen, "Update All", address create/change). No backfill.
- **Known risks.** `work_order` already carries ~30 indexes — add only the two above, online. "Update All" is a bounded batch by id list inside one transaction, never a load-modify-save loop over a query. Suggestions are debounced (250 ms) and need 3 characters. Phase 7's card refetches the work order once per save.

### Security
- Tenant scoping: every new read and write is organization-scoped; customer- and address-level ids are resolved within the organization (404 otherwise). The M2 list is organization-scoped (S10 prerequisite) while "Update All" writes only documents the user may edit and reach (S10-N1).
- Authorization per action (PRD Key Decisions → Permissions; atoms vs bundles, D30): saved addresses — `ROLE_CUSTOMER_CREATE_AND_EDIT`; any Ship To tax — `is_granted(EDIT_WORK_ORDER)`, exactly 'Work orders → Create & Edit' (server refusal text from S4); a document's Ship To — Change Customer's gate (`EDIT_WORK_ORDER` or type-aware `EDIT_PART_SALE`); asset pick — what editing the asset needs; "Add Address" on the asset — Customers edit (S7-N2).
- Locks enforced on the server: Invoiced (M1, row-lock re-check), Counter Sale, asset pointer must be the customer's own address.
- No new Public API or portal write surface (S15-R2, S15-N1).

## 10. Requirement Traceability

Every one of the 179 PRD requirement IDs appears below at least once. Layer: API = `api/`, App = `app/`.

| Req ID | Story (Jira) | Phase(s) | Layer | Status |
|---|---|---|---|---|
| S1-R1 | Story 1 (SV-13627) | Phase 7 | App | Planned |
| S1-R2 | Story 1 (SV-13627) | Phase 7 | App | Planned |
| S1-R3 | Story 1 (SV-13627) | Phase 7 | App | Planned |
| S1-R4 | Story 1 (SV-13627) | Phase 3, Phase 7 | API + App | Planned |
| S1-R5 | Story 1 (SV-13627) | Phase 2, Phase 3, Phase 7 | API + App | Planned |
| S1-R6 | Story 1 (SV-13627) | Phase 3, Phase 7 | API + App | Planned |
| S1-R7 | Story 1 (SV-13627) | Phase 3, Phase 7 | API + App | Planned |
| S1-R8 | Story 1 (SV-13627) | Phase 3, Phase 7 | API + App | Planned |
| S1-R9 | Story 1 (SV-13627) | Phase 3, Phase 7 | API + App | Planned |
| S1-R10 | Story 1 (SV-13627) | Phase 3, Phase 7 | API + App | Planned |
| S1-R11 | Story 1 (SV-13627) | Phase 5, Phase 7 | App | Planned |
| S1-N1 | Story 1 (SV-13627) | Phase 7 | App | Planned |
| S1-N2 | Story 1 (SV-13627) | Phase 1, Phase 3, Phase 7 | API + App | Planned |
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
| S3-E1 | Story 3 (SV-13629) | Phase 1, Phase 6 | API + App | Planned |
| S3-E2 | Story 3 (SV-13629) | Phase 6 | App | Planned |
| S4-R1 | Story 4 (SV-13630) | Phase 6 | App | Planned |
| S4-R2 | Story 4 (SV-13630) | Phase 2, Phase 6 | API + App | Planned |
| S4-R3 | Story 4 (SV-13630) | Phase 2, Phase 6 | API + App | Planned |
| S4-N1 | Story 4 (SV-13630) | Phase 1, Phase 6 | API + App | Planned |
| S4-N2 | Story 4 (SV-13630) | Phase 1, Phase 6 | API + App | Planned |
| S5-R1 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-R2 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-R3 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
| S5-R4 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-R5 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
| S5-R6 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-R7 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
| S5-R8 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-R9 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
| S5-R10 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
| S5-R11 | Story 5 (SV-13631) | Phase 6, Phase 7 | App | Planned |
| S5-N1 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-N2 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-N3 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
| S5-N4 | Story 5 (SV-13631) | Phase 7 | App | Planned |
| S5-N5 | Story 5 (SV-13631) | Phase 1, Phase 7 | API + App | Planned |
| S5-N6 | Story 5 (SV-13631) | Phase 1, Phase 5, Phase 7 | API + App | Planned |
| S5-E1 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
| S5-E2 | Story 5 (SV-13631) | Phase 2, Phase 7 | API + App | Planned |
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
| S8-R5 | Story 8 (SV-13634) | Phase 2 | API | Planned |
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
| S9-R3 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S9-R4 | Story 9 (SV-13635) | Phase 2, Phase 7 | API + App | Planned |
| S9-R5 | Story 9 (SV-13635) | Phase 2, Phase 7 | API + App | Planned |
| S9-R6 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S9-R7 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S9-N1 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S9-N2 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S9-N3 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S9-E1 | Story 9 (SV-13635) | Phase 2 | API | Planned |
| S10-R1 | Story 10 (SV-13636) | Phase 3, Phase 7 | API + App | Planned |
| S10-R2 | Story 10 (SV-13636) | Phase 7 | App | Planned |
| S10-R3 | Story 10 (SV-13636) | Phase 3, Phase 7 | API + App | Planned |
| S10-R4 | Story 10 (SV-13636) | Phase 3, Phase 7 | API + App | Planned |
| S10-R5 | Story 10 (SV-13636) | Phase 3 | API | Planned |
| S10-R6 | Story 10 (SV-13636) | Phase 3 | API | Planned |
| S10-R7 | Story 10 (SV-13636) | Phase 2, Phase 3 | API | Planned |
| S10-R8 | Story 10 (SV-13636) | Phase 1, Phase 3 | API | Planned |
| S10-N1 | Story 10 (SV-13636) | Phase 3, Phase 7 | API + App | Planned |
| S10-N2 | Story 10 (SV-13636) | Phase 3, Phase 7 | API + App | Planned |
| S10-N3 | Story 10 (SV-13636) | Phase 3, Phase 7 | API + App | Planned |
| S11-R1 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R2 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R3 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R4 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R5 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R6 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R7 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R8 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-R9 | Story 11 (SV-13637) | Phase 2, Phase 8 | API + App | Planned |
| S11-R10 | Story 11 (SV-13637) | Phase 2, Phase 4 | API | Planned |
| S11-N1 | Story 11 (SV-13637) | Phase 4 | API | Planned |
| S11-N2 | Story 11 (SV-13637) | Phase 4 | API | Planned |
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
| S15-R2 | Story 15 (SV-13641) | Phase 4 | API | Planned |
| S15-R3 | Story 15 (SV-13641) | Phase 3, Phase 4 | API | Planned |
| S15-N1 | Story 15 (SV-13641) | Phase 4 | API | Planned |

## 11. Verification Tickets

All Tasks under epic SV-13430, Product Area "Work Orders". Each lists the requirement IDs its phase covers and a checklist.

| Ticket | Phase | What it verifies | Linked stories (Relates) | Assignee |
|---|---|---|---|---|
| [SV-13851](https://shopview.atlassian.net/browse/SV-13851) | Phase 1 | Address book, region list and address matching | SV-13627, SV-13629, SV-13630, SV-13631, SV-13632, SV-13633, SV-13636 | Dipesh Changawala |
| [SV-13852](https://shopview.atlassian.net/browse/SV-13852) | Phase 2 | The document's Ship To, its tax, the starting Ship To and the Work Order Log | SV-13627, SV-13630, SV-13631, SV-13634, SV-13635, SV-13636, SV-13637, SV-13638 | Dipesh Changawala |
| [SV-13853](https://shopview.atlassian.net/browse/SV-13853) | Phase 3 | Customer and asset saves, and editing addresses that documents use | SV-13627, SV-13628, SV-13633, SV-13636, SV-13641 | Dipesh Changawala |
| [SV-13854](https://shopview.atlassian.net/browse/SV-13854) | Phase 4 | Invoice copy, printed documents, QuickBooks, Sales Tax report and customer portal | SV-13637, SV-13638, SV-13639, SV-13640, SV-13641 | Dipesh Changawala |
| [SV-13855](https://shopview.atlassian.net/browse/SV-13855) | Phase 5 | Country picker, close prompt and address helpers | SV-13627, SV-13629, SV-13631 | Dipesh Changawala |
| [SV-13856](https://shopview.atlassian.net/browse/SV-13856) | Phase 6 | Add/Edit Address window, Ship To picker and other-customer suggestions | SV-13629, SV-13630, SV-13631, SV-13632 | Dipesh Changawala |
| [SV-13857](https://shopview.atlassian.net/browse/SV-13857) | Phase 7 | Customer card, customer windows, customer page and asset | SV-13627, SV-13628, SV-13631, SV-13633, SV-13634, SV-13635, SV-13636 | Dipesh Changawala |
| [SV-13858](https://shopview.atlassian.net/browse/SV-13858) | Phase 8 | Work Order Log, Sales Tax report and Print Work Order | SV-13637, SV-13638 | Dipesh Changawala |

When all these tickets are marked Done, the feature is ready for QA.
# RQ-part3 — PRD requirements, Stories 14–19, section 8, section 9

**Feature / squad:** Fast, Flexible Purchase Orders and Receiving — "PO and Receiving" (Jira epic SV-13714)  
**Source:** Confluence page 943128585, PRD version 146, "Draft v1.3", 20 Dec 2026, owner Ammar Mughamis  
**File read:** `build/po-receiving/sources/split/PRD-part3-story14-to-end.md` — 157,308 bytes, 155,978 characters (sha256 `797c787c8232efb4…`)  
**Character ranges read:** 0–20,000 · 20,000–40,000 · 40,000–60,000 · 60,000–80,000 · 80,000–100,000 · 100,000–120,000 · 120,000–140,000 · 140,000–155,978 (end) — **100% read**, nothing skipped.  
**Section offsets:** Stories 14–19 = chars 0–47,449; §8 User Feedback Summary = 47,449–72,671; §9 Change Log = 72,671–155,978.  
**Read on:** 2026-12-21. Verbatim blocks below are copied by script from the file (no edits). "Testable behaviours", "Unclear" etc. are my plain-word analysis, not source text.

Legend for integration items: **QuickBooks** = observe in the client's QuickBooks Online company; **Accounting Hub** = observe in Accounting Hub; **API only** = Open API call, not a manual UI step.

---

## 1. Story context (verbatim preambles: Design, Jira, Form factor, Trigger, Prerequisites)

### Story 14: Keep confirmed alternate part numbers searchable

> As a parts person, I want to record the actual number delivered without losing old references so I can find the same part and stock after a confirmed supersession.
>
> Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Inventory › Part numbers; boards 12.1–12.5, 12.6 lookup at another location.
>
> Jira: [SV-13727](https://shopview.atlassian.net/browse/SV-13727); bug [SV-13874](https://shopview.atlassian.net/browse/SV-13874)
>
> Form factor: Desktop-first catalog/receiving work; existing lookup surfaces retain their current form-factor support.
>
> Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
>
> Prerequisites
>
> - Linking confirmed alternate/superseded part numbers or changing the Current part number requires Part Library and Inventory › Create & Edit. Existing permitted lookup can use already confirmed references. Confirmed reference links apply across the company, with stock/access still location-specific as below. The conflicting-link rule is stated below. Scope is staff-confirmed known references as stated below.

### Story 15: Find POs and trace purchasing history

> As a parts person, I want to find the original order and trace a part’s purchasing events before and after arrival so I can trace a purchase without changing historical obligations.
>
> Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Purchase Orders (list, list Audit Log, PO detail, history page), Vendor Invoices history and the work order’s Audit Log; boards 9.1–9.3, 9.6 list Audit Log button, 9.7 list Audit Log, 16.11.
>
> Jira: [SV-13728](https://shopview.atlassian.net/browse/SV-13728)
>
> Form factor: Desktop-first.
>
> Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
>
> Related requests: [SV-3037](https://shopview.atlassian.net/browse/SV-3037), [SV-12467](https://shopview.atlassian.net/browse/SV-12467)
>
> Prerequisites
>
> - The user can access the PO record, which includes its activity history (S16-R13). Financial details additionally require See Financial Data. Ordinary record access retains current operational state and outstanding issues.
> - PO links expose only permitted records; monetary history additionally requires See Financial Data. History access grants no editing or other financial authority.

### Story 16: Preserve page permissions and financial visibility

> As a client’s administrator, I want to let staff do their permitted parts work so I can avoid granting financial or destructive access through a new entry point.
>
> Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Settings › Roles & Permissions and Edit Role, as today; boards 13.1, 13.2, 1.7 and 1.8. Boards 1.7 and 1.8 show a role with Part Library and Inventory › Create & Edit but not Vendor and order management › Create & Edit: on Tasks it sees Inventory parts read-only, with each row’s Order button disabled and no Receive (1.7), and it can still set the current part number and add part numbers (1.8).
>
> Jira: [SV-13729](https://shopview.atlassian.net/browse/SV-13729)
>
> Form factor: Mobile-optimized for existing technician/work-order surfaces; desk receiving remains desktop-first.
>
> Phone: same as desktop; permissions apply on every screen.
>
> Prerequisites
>
> - Existing permission settings are configured for the user. PRD-27 adds no permission and no new role.

### Story 17: Keep QuickBooks bills complete and recoverable

> As a bookkeeper, I want to have the completed vendor invoice appear in QuickBooks with the same total, lines and invoice number so I can avoid missing or duplicated supplier charges.
>
> Design: no board. Badges and messages on Vendor Invoices and Receive Parts in the [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV); the export itself is backend.
>
> Jira: [SV-13730](https://shopview.atlassian.net/browse/SV-13730)
>
> Form factor: Desktop-first.
>
> Phone: not needed, because these stories change no screen a phone user opens.
>
> Trigger: Story 13 clears the last hold in S13-R23 on an actual vendor invoice, Story 10 completes a carrier invoice (S10-R3, S10-R4), or Story 9 posts an authorized actual-cost correction (S9-R12).
>
> Prerequisites
>
> - The location intends to use an already supported QuickBooks configuration, with required account mappings and tax treatment confirmed against the client’s accountant-approved policy. An intentionally unconnected client can receive without a failed-export state. This feature does not automatically configure the customer’s books or add QuickBooks Desktop support.

### Story 18: Keep Accounting Hub bills and credits aligned

> As a bookkeeper, I want to see the vendor invoice in Accounting Hub with the same total and lines so I can keep parts and accounting records consistent.
>
> Design: no board. Badges and messages on Vendor Invoices and Receive Parts in the [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV); Accounting Hub changes are backend.
>
> Jira: [SV-13731](https://shopview.atlassian.net/browse/SV-13731)
>
> Form factor: Desktop-first.
>
> Phone: not needed, because these stories change no screen a phone user opens.
>
> Trigger: Story 13 clears the last hold in S13-R23 on an actual vendor invoice, Story 10 completes a carrier invoice (S10-R3, S10-R4), Story 9 posts an authorized actual-cost correction (S9-R12), Story 7 records a separate supplier credit (S7-R9), a hold is applied to or cleared from a vendor invoice (S13-R23), or Story 13 deletes a held vendor invoice (S13-R57).
>
> Prerequisites
>
> - Per-line credit routing depends on SV-13611 (vendor credits back to COGS).
> - Engineering builds the Accounting Hub changes this feature needs as part of PRD-27: vendor payments and payment runs skip held vendor invoices (S13-R35), and Accounting Hub receives each vendor invoice’s hold status (S18-R11).
> - Engineering verifies Delete Vendor Invoice (S13-R57) and in-place edits (S13-R61) against a vendor invoice line that Accounting Hub has registered as a fixed-asset source. Accounting Hub flags a voided or changed vendor invoice and refuses an amend that would drop a live asset source claim; a refused amend follows S18-R7.
> - The client uses Accounting Hub. Each part and charge follows the client’s accountant-confirmed recognition, account-mapping and tax treatment, including its work-in-progress/cost-of-sales or cash-basis policy where applicable. This does not introduce automatic work-in-progress journals or silently configure accounting policy.

### Story 19: Expose truthful vendor invoice line destinations

> As an integrator, I want to read each vendor invoice line’s current destination and trace its original purchase so I can keep connected records truthful after an authorized reassignment.
>
> Design: no board (API only).
>
> Jira: [SV-13732](https://shopview.atlassian.net/browse/SV-13732)
>
> Form factor: API only.
>
> Phone: not needed, because these stories change no screen a phone user opens.
>
> Trigger: a vendor invoice's hold status changes under Story 13 (S13-R23), Story 13 deletes a held vendor invoice (S13-R57), or a permitted reassignment changes a line destination (S7-R10). Show the vendor invoice’s changed hold status in list, detail and updates under S19-R9.
>
> Prerequisites
>
> - Depends on an update to the vendor invoice API (SV-14670), owner Dusan Bulovan, before or with this release. Engineering defines the fields with him.
> - The organization has the existing Open API access for vendor invoices.

---

## 2. Requirements, one block per id

### S14-R1
*Story 14: Keep confirmed alternate part numbers searchable — Requirements*

**Verbatim:**

> S14-R1: When the vendor sends a different part number, staff edit the part number in place on its Tasks row (S1-R21, S1-R25, S1-R43), in Receive Parts (S6-R37) or on PO detail: the PO line and the work-order or part-sale line take the new number. The PO’s history keeps the number originally ordered (S14-R5). The edit doesn’t change the catalog part or create an alternate-number link; staff with Part Library and Inventory › Create & Edit link numbers in the Part Library (S14-R6, S16-R12). As today, the number can’t be edited once any of the line is received, or, when it is filled, once the work order or part sale is invoiced or paid. Part numbers are edited in place on work-order and part-sale PO lines (S6-R37). Inventory PO lines work as today. On PO detail, staff with Vendor and order management › Create & Edit pick a different part for an inventory line until any of it is received. In Receive Parts and on the Tasks Receive tab, staff fill in an inventory line’s missing part number. Anyone who can receive the line can edit its part number, as on today’s PO receive page; it needs no Part Library and Inventory › Create & Edit. A cancelled line’s part number can’t be edited either. A line the user can’t receive shows read-only with no part-number tooltip, whatever else applies (S16-R20). Any other locked part number shows as read-only text with a tooltip. The tooltip gives the first reason that applies, in section 8’s order. On a closed Internal or No Charge work order the part number is read-only, filled or empty, as today; staff reopen the work order from the Finance tab to change it. The description follows today’s locks: it stays editable after receipt on a work-order or part-sale vendor part, and is read-only on an inventory part and once the work order or part sale is invoiced, paid or closed.

**Testable behaviours:**

1. On the Tasks Requested, Auth To Order or Receive tab, edit a work-order part's Part Number in place on its row and press the row's Save: the PO line and the work-order line both show the new number.
2. Repeat for a part-sale part: the PO line and the part-sale line both take the new number.
3. Edit a work-order part's number in place in Receive Parts and on PO detail: same result as on Tasks.
4. Open the PO's history after the edit: the number originally ordered is still recorded (S14-R5).
5. Open the catalog (Part Library) part after the edit: it is unchanged and no alternate-number link was created.
6. Receive part of a line (e.g. 1 of 2): its part number becomes read-only text with the tooltip "The part number can’t be edited once any of it is received." on the Tasks Receive tab, in Receive Parts and on PO detail.
7. Invoice (then pay) the work order of a line with a filled part number: the number is read-only with the tooltip "The part number can’t be edited once the work order is invoiced or paid." on Requested, Auth To Order and Receive tabs, Receive Parts and PO detail; on a part sale the tooltip says "part sale".
8. Cancel a line on PO detail: its part number is read-only with tooltip "The part number can’t be edited on a cancelled line." (a cancelled line is not listed on Tasks Receive or in Receive Parts).
9. On PO detail, as a user with Vendor and order management › Create & Edit, pick a different part for an inventory line before any of it is received: the line takes the new part. After a partial receipt, this is no longer possible.
10. On an inventory line with a filled part number, on the Tasks Receive tab and in Receive Parts: read-only, tooltip "Change an inventory line’s part on PO detail."
11. On an inventory line with a missing part number, fill it in on the Tasks Receive tab and in Receive Parts: it saves.
12. Sign in as a user who can receive the line (e.g. Work orders › Order parts) but has no Part Library and Inventory › Create & Edit: the part number of a work-order line can still be edited.
13. Sign in as a user who cannot receive the line: the part number shows read-only with NO tooltip, even when the line is received/invoiced (S16-R20).
14. On a line that is both partly received and on an invoiced work order: only the first reason in section 8's order shows (the 'once any of it is received' tooltip).
15. On a closed Internal or No Charge work order: the part number is read-only, whether filled or empty, with tooltip "The part number can’t be edited once the work order is closed."; reopen the work order from the Finance tab and it becomes editable again.
16. Description: after receipt on a work-order or part-sale vendor part it is still editable; it is read-only on an inventory part; it becomes read-only once the work order or part sale is invoiced, paid or closed, with tooltip "The description can’t be edited once the work order is invoiced or paid." ("part sale" on a part sale; "once the work order is closed" on a closed Internal/No Charge work order).

**Screen / labels:**

- Tasks tabs: Requested, Auth To Order, Receive
- Receive Parts
- PO detail
- Part Library
- Finance tab
- Save
- Tooltips (section 8): "The part number can’t be edited once any of it is received." · "The part number can’t be edited on a cancelled line." · "Change an inventory line’s part on PO detail." · "The part number can’t be edited once the work order is invoiced or paid." · "The part number can’t be edited once the work order is closed." · "The description can’t be edited once the work order is invoiced or paid."
- Permissions: Part Library and Inventory › Create & Edit; Vendor and order management › Create & Edit

**Data needed:**

- Service work order with a vendor (non-inventory) part on a placed PO, qty ≥ 2
- Part sale with a vendor part on a PO
- Inventory PO with a filled line and a line with no part number
- A closed Internal or No Charge work order with a PO part (filled and empty number)
- A cancelled PO line
- Roles: receive-capable without Part Library Create & Edit; a role that cannot receive the line; Vendor and order management › Create & Edit

**"As today" / must-not-change:**

- "As today, the number can’t be edited once any of the line is received, or, when it is filled, once the work order or part sale is invoiced or paid."
- "Inventory PO lines work as today."
- "Anyone who can receive the line can edit its part number, as on today’s PO receive page"
- Closed Internal/No Charge work order read-only "as today"
- "The description follows today’s locks"

**Timing / failure:**

- Edits on Tasks are held until the row's Save (S1-R21); failed save → "Couldn’t save." with Try Again (section 8, S1-R21) — from part 1.

**Unclear / conflicting:**

- An EMPTY part number on an invoiced/paid work order: the lock applies "when it is filled", so is an empty number still editable after invoicing? (Closed Internal/No Charge locks filled or empty.)
- Description read-only on an inventory part: no tooltip text is given — is there a tooltip, or plain read-only text?
- Description tooltip is listed for "Tasks and in Receive Parts" only — what does PO detail show for a locked description?
- Is 'pick a different part for an inventory line' on PO detail an in-place edit of the number or a part picker? No label given.
- Does an in-place number edit on Tasks Requested (no PO line yet) behave the same? Text says 'the PO line and the work-order or part-sale line take the new number'.
- Section 8 order lists 'cancelled' second; a cancelled line that was partly received — first reason = received? (order is explicit, so yes; confirm in design).

**Cross-refs:** S1-R21, S1-R25, S1-R43, S6-R37, S14-R5, S14-R6, S16-R12, S16-R20

### S14-R2
*Story 14: Keep confirmed alternate part numbers searchable — Requirements*

**Verbatim:**

> S14-R2: Old and current accepted numbers remain searchable references to the same confirmed company catalog part. At each location, lookup uses that location’s stock records and quantities under the user’s existing access.

**Testable behaviours:**

1. Link an old number (e.g. AB-100) to a part whose current number is AB-200 (as an authorized user). At the same location, search each number in the part lookups (e.g. Receive search, Add Part, Parts > Inventory search): both find the same catalog part.
2. The quantity shown is that location's stock record.

**Screen / labels:**

- Part Library
- Current part number

**Data needed:**

- Catalog part with a confirmed alternate number
- User with normal lookup access at the location

**"As today" / must-not-change:**

- Lookup uses "the user’s existing access"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Which lookup screens are in scope is not listed ('lookup'); design board 12.6 shows lookup at another location.

**Cross-refs:** none

### S14-R3
*Story 14: Keep confirmed alternate part numbers searchable — Requirements*

**Verbatim:**

> S14-R3: Staff deliberately designate the Current part number; Last received number separately reflects the observed number on the most recent receipt.

**Testable behaviours:**

1. On the part's Part numbers board, designate a different number as Current part number: it becomes the Current number only by this deliberate action.
2. Receive the part under a different confirmed number: 'Last received number' shows the number on that receipt; Current part number does not change.

**Screen / labels:**

- Current part number
- Last received number

**Data needed:**

- Part with two confirmed numbers
- Role with Part Library and Inventory › Create & Edit

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- The control used to designate the Current part number and where Last received number shows are not named in the PRD; take from design boards 12.1–12.5.

**Cross-refs:** none

### S14-R4
*Story 14: Keep confirmed alternate part numbers searchable — Requirements*

**Verbatim:**

> S14-R4: Receiving old stock under an older number does not automatically replace the designated Current number.

**Testable behaviours:**

1. Receive stock under an older confirmed number after a newer Current number is set: Current part number stays the designated one.

**Screen / labels:**

- Current part number

**Data needed:**

- Part with old and current confirmed numbers; a PO line using the old number

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S14-R5
*Story 14: Keep confirmed alternate part numbers searchable — Requirements*

**Verbatim:**

> S14-R5: Preserve the originally ordered and actually received numbers in transaction history; do not rewrite old purchases or issued customer invoices.

**Testable behaviours:**

1. Order a part under number X, edit to Y before receipt, receive it: the PO history keeps X as ordered and Y as received.
2. Open an older PO and an already issued customer invoice for that part: they still show the old number (not rewritten).

**Screen / labels:**

- PO history

**Data needed:**

- PO line with an in-place number change
- Work order already invoiced with the old number

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Where the 'actually received number' is visible to a tester (PO history row, vendor invoice line?) is not stated.

**Cross-refs:** none

### S14-R7
*Story 14: Keep confirmed alternate part numbers searchable — Requirements*

**Verbatim:**

> S14-R7: An authorized confirmed alternate/superseded part-number link applies across the company’s shared catalog, so permitted staff at another location can find that same part using either confirmed number. Keep stock quantities, receiving and stock visibility location-specific; reference sharing does not merge or transfer stock, grant another location’s access or expose another company’s catalog. Existing Part Library and Inventory › Create & Edit authority still governs reference changes.

**Testable behaviours:**

1. At location A, link a confirmed alternate number. At location B, as a permitted user, search either number: the same catalog part is found.
2. Stock at A and B stays separate (no merge or transfer).
3. A user without access to location B cannot see B's stock through the shared number.
4. Another company's catalog is never shown.
5. A user without Part Library and Inventory › Create & Edit cannot add or change the link.

**Screen / labels:**

- Part Library and Inventory › Create & Edit

**Data needed:**

- Two locations in one company with the same catalog part and different stock (e.g. 5 and 8)
- User with access to A only; user with access to both

**"As today" / must-not-change:**

- Existing Part Library and Inventory › Create & Edit authority still governs

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S14-R8
*Story 14: Keep confirmed alternate part numbers searchable — Requirements*

**Verbatim:**

> S14-R8: If a proposed alternate/superseded number already identifies a different catalog part, show the permitted conflicting part and stop saving that disputed link until authorized staff verify or correct it. The conflict must not itself merge, rename or reassign either part, combine stock balances or alter transaction history. Block only the conflicting reference change: receiving remains available without applying it, under the existing explicit part-matching, quantity, destination and financial-access rules. Do not guess a catalog identity or bypass another receiving safeguard to continue.

**Testable behaviours:**

1. Try to save an alternate number that already belongs to a different catalog part: the conflicting part is shown and the link is not saved.
2. Neither part is merged, renamed or reassigned; stock balances and transaction history are unchanged.
3. Receiving can continue without the link, under the normal receiving rules.

**Screen / labels:**

- "This part number already exists." (S14-R9)

**Data needed:**

- Two Part Library parts, e.g. AB-123 and AB-456

**"As today" / must-not-change:**

- "existing explicit part-matching, quantity, destination and financial-access rules"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- 'show the permitted conflicting part' — what shows when the user is NOT permitted to see the conflicting part?

**Cross-refs:** none

### S14-R10
*Story 14: Keep confirmed alternate part numbers searchable — Requirements*

**Verbatim:**

> S14-R10: This release records known alternate/superseded part-number relationships explicitly confirmed by authorized staff, including a verified replacement part. Searching or finding a different number/manufacturer does not automatically establish compatibility. Automatic manufacturer-catalog lookup and automatic discovery/recommendation of equivalent replacement parts are outside this release and remain separate parts cross-reference work requiring its own catalog-data and compatibility validation. Recording and searching staff-confirmed links does not depend on that external lookup.

**Testable behaviours:**

1. Search a different number or manufacturer: no automatic link or compatibility is created.
2. No automatic manufacturer-catalog lookup or replacement recommendation appears (out of scope).

**Screen / labels:**

- None stated.

**Data needed:**

- Part with a staff-confirmed alternate

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Mostly a scope statement; little to test beyond 'no automatic suggestion'.

**Cross-refs:** none

### S14-R11
*Story 14: Keep confirmed alternate part numbers searchable — Requirements*

**Verbatim:**

> S14-R11: When ShopView checks for a duplicate inventory part number at a location, periods count. 332.34 and 33234 are different numbers, so both can be saved at one location. Letter case, spaces, hyphens and asterisks are still ignored, as today.

**Testable behaviours:**

1. At one location, save inventory part 332.34, then 33234: both save.
2. Save 33-234, 33 234, 33*234 or a different letter case of a lettered number where 33234 exists: blocked as a duplicate (hyphens, spaces, asterisks, case still ignored).

**Screen / labels:**

- "[part number] already exists at this location." / "33234 already exists at this location." (S14-N3)

**Data needed:**

- A location with no part 332.34 / 33234

**"As today" / must-not-change:**

- "Letter case, spaces, hyphens and asterisks are still ignored, as today."

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S14-R12
*Story 14: Keep confirmed alternate part numbers searchable — Requirements*

**Verbatim:**

> S14-R12: S14-R11 applies everywhere ShopView checks an inventory part number for duplicates at a location, including creating or renaming a part, the inventory import, Add Part on Tasks (S1-R48) and the Open API. Periods also count whenever ShopView matches a part number to an inventory or Part Library part, including on receipt, return and a part number saved from the Requested tab (S1-R19). It supersedes Part Lifecycle PL-S7-N5 for periods only.

**Testable behaviours:**

1. Periods count when creating a part, renaming a part, in the inventory import, in Add Part on Tasks (Destination Inventory) and in the Open API (API: observe via an Open API call/integration; not a manual UI step).
2. On receipt, return and a part number saved from the Requested tab, 332.34 does not match 33234 as the same inventory/Part Library part.

**Screen / labels:**

- Add Part (Tasks)
- Requested tab

**Data needed:**

- Inventory parts 332.34 and 33234 at one location; an import file

**"As today" / must-not-change:**

- Supersedes Part Lifecycle PL-S7-N5 for periods only

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Inventory import path and its error text are not given in this PRD.
- When a typed number on the Requested tab matches neither exactly (e.g. 33.234), which part, if any, is matched?

**Cross-refs:** S1-R19, S1-R48, S7-N5, S14-R11

### S14-N1
*Story 14: Keep confirmed alternate part numbers searchable — Negative cases*

**Verbatim:**

> S14-N1: Different numbers or manufacturers alone do not prove equivalence and must not trigger an automatic merge.

**Testable behaviours:**

1. Two parts with different numbers or manufacturers are never merged automatically.

**Screen / labels:**

- None stated.

**Data needed:**

- None stated.

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S14-N2
*Story 14: Keep confirmed alternate part numbers searchable — Negative cases*

**Verbatim:**

> S14-N2: A confirmed same-part number change must not create duplicate stock solely to retain the old search reference.

**Testable behaviours:**

1. After linking an old number, the inventory list shows one part with one stock quantity (no duplicate stock record).

**Screen / labels:**

- None stated.

**Data needed:**

- Part with a confirmed number change

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S14-N3
*Story 14: Keep confirmed alternate part numbers searchable — Negative cases*

**Verbatim:**

> S14-N3: A second inventory part with exactly the same number at the same location is still blocked, with today’s message, for example “33234 already exists at this location.” An inactive match shows today’s inactive message.

**Testable behaviours:**

1. Save a second inventory part with exactly 33234 at the same location: blocked with "33234 already exists at this location."
2. Match against an inactive part: today's inactive message shows.

**Screen / labels:**

- "33234 already exists at this location."

**Data needed:**

- Active part 33234; inactive part at the same location

**"As today" / must-not-change:**

- "with today’s message"; "today’s inactive message"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- The inactive message text is not quoted in the PRD (today's wording needed from production/repository labels).

**Cross-refs:** none

### S14-E1
*Story 14: Keep confirmed alternate part numbers searchable — Edge cases*

**Verbatim:**

> S14-E1: An old number received after the new Current number was set changes Last received, not the authoritative designation.

**Testable behaviours:**

1. Set a new Current number, then receive under the old number: Last received changes, Current does not.

**Screen / labels:**

- Last received
- Current part number

**Data needed:**

- Part with two confirmed numbers

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S14-E2
*Story 14: Keep confirmed alternate part numbers searchable — Edge cases*

**Verbatim:**

> S14-E2: Location A has five units and Location B has eight of the same company catalog part. After an authorized confirmed number link at A, permitted lookup at either branch can find that catalog part using either number; A still has five and B eight. A user lacking access to B does not gain its stock visibility through the shared reference.

**Testable behaviours:**

1. A has 5, B has 8 of the same catalog part. Link a number at A. At either branch, search either number: the part is found; A still shows 5 and B 8.
2. A user without access to B does not see B's stock.

**Screen / labels:**

- None stated.

**Data needed:**

- Two locations, quantities 5 and 8
- User without access to B

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S14-E3
*Story 14: Keep confirmed alternate part numbers searchable — Edge cases*

**Verbatim:**

> S14-E3: Staff try linking AB-456 to AB-123, but AB-456 already identifies another Part Library part. Show the permitted match and leave the new link unsaved; neither catalog identity or stock balance changes because of that link attempt. Staff may continue a valid receipt without applying the disputed link; normal receiving effects remain separate from any catalog-reference resolution.

**Testable behaviours:**

1. Link AB-456 to AB-123 where AB-456 is another Part Library part: the match shows, the link stays unsaved, neither part or stock changes.
2. Continue a valid receipt without the link: receipt saves normally.

**Screen / labels:**

- "This part number already exists."
- "Already used by: [part]."

**Data needed:**

- Part Library parts AB-123 and AB-456
- A PO line to receive

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S14-E4
*Story 14: Keep confirmed alternate part numbers searchable — Edge cases*

**Verbatim:**

> S14-E4: At one location, staff save inventory part 332.34 and then 33234. Both save. Saving another 332.34 or another 33234 there is blocked (S14-N3). On Receive, searching 332.34 or 33234 shows both parts with their saved numbers (S6-R5).

**Testable behaviours:**

1. Save 332.34 then 33234 at one location: both save.
2. Save another 332.34 or 33234 there: blocked.
3. On Receive, search 332.34 or 33234: both parts show with their saved numbers (S6-R5).

**Screen / labels:**

- Receive

**Data needed:**

- One location

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S6-R5, S14-N3

### S14-R6
*Story 14: Keep confirmed alternate part numbers searchable — Error handling*

**Verbatim:**

> S14-R6: “Confirm that these numbers identify the same part before saving the reference.” Keep the original part and transaction intact while staff verify the identity; do not merge on a number suggestion alone. Show it every time staff save a new alternate part-number link, with Cancel and Save Link.

**Testable behaviours:**

1. Save a new alternate part-number link: a confirmation shows "Confirm that these numbers identify the same part before saving the reference." with Cancel and Save Link — every time.
2. Cancel: no link saved, part unchanged.
3. Save Link: message "[number] saved as an alternate number. Both numbers find this part; quantities stay as they are." (section 8).
4. Enter a number already on the part: "[number] is already a number for this part." and nothing saves (section 8).

**Screen / labels:**

- Cancel
- Save Link
- "Confirm that these numbers identify the same part before saving the reference."
- "[number] is already a number for this part."
- "[number] saved as an alternate number. Both numbers find this part; quantities stay as they are."

**Data needed:**

- Role with Part Library and Inventory › Create & Edit
- Part with one number

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- Double-click Save Link: one link only (timing check, Rule 147)

**Unclear / conflicting:**

- No failure message is defined if Save Link fails.

**Cross-refs:** none

### S14-R9
*Story 14: Keep confirmed alternate part numbers searchable — Error handling*

**Verbatim:**

> S14-R9: Directly under the part number field, show the short text “This part number already exists.”, with no box. Its tooltip reads “Already used by: \[part\].”, naming the permitted conflicting part. Keep the proposed link unsaved until authorized verification/correction. Preserve receiving access and entered work under the existing matching/access rules; do not automatically merge, rename or reassign parts.

**Testable behaviours:**

1. Type an alternate number that another part already uses: directly under the field the short text "This part number already exists." shows, with no box.
2. Hover it: tooltip "Already used by: [part]." names the conflicting part.
3. The link stays unsaved; receiving and entered work are kept.

**Screen / labels:**

- "This part number already exists."
- "Already used by: [part]."

**Data needed:**

- Two parts, one number already used

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Tooltip when the user is not permitted to see the conflicting part is not defined.

**Cross-refs:** none

### S15-R1
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R1: A fully received PO leaves the Purchase Orders list (S15-R28). Global search finds it by original PO number, by part number and by a covered work-order or part-sale number; Vendor Invoices finds its vendor invoices (S13-R15). Exact PO-number lookup finds older permitted records regardless of age; it does not grant access to another location, job or financial detail.

**Testable behaviours:**

1. Fully receive a PO: it disappears from the Purchase Orders list (S15-R28).
2. Global search finds it by its PO number, by a part number on it, and by a covered work-order or part-sale number.
3. Vendor Invoices finds its vendor invoices (S13-R15).
4. Search an old PO by its exact number: found regardless of age; a PO at another location the user can't access is not found/opened.

**Screen / labels:**

- Purchase Orders
- Global search
- Vendor Invoices

**Data needed:**

- A fully received PO with a work-order line
- An old PO
- A user limited to one location

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Finding a PO by part number in global search is new (change log v0.37) — confirm global search result type shows POs.

**Cross-refs:** S13-R15, S15-R28

### S15-R2
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R2: The Purchase Orders list shows open POs, with their related receipts, vendor invoices and current operational issues where permitted. It keeps today’s columns. A fully received PO opens from global search or Vendor Invoices (S15-R1, S15-R28).

**Testable behaviours:**

1. Purchase Orders list shows only open POs, with today's columns.

**Screen / labels:**

- Purchase Orders

**Data needed:**

- Open and fully received POs

**"As today" / must-not-change:**

- "It keeps today’s columns."

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- 'shows open POs, with their related receipts, vendor invoices and current operational issues where permitted' vs 'keeps today’s columns' — where are receipts/vendor invoices/issues shown if the columns don't change?

**Cross-refs:** S15-R1, S15-R28

### S15-R3
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R3: The permitted detailed history identifies the actor and time; quantity/cost changes retain old and new values. Moves retain both destinations and appear in affected work-order history under the applicable access controls. Monetary history values remain hidden without See Financial Data.

**Testable behaviours:**

1. Change a PO line's quantity and cost: the history shows who, when, old and new values.
2. Move a line to another work order: history shows both destinations and the move appears in the affected work orders' history.
3. As a user without See Financial Data: money values in history are hidden.

**Screen / labels:**

- History

**Data needed:**

- PO with a work-order line
- Second work order
- User without See Financial Data

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- How a line is 'moved' between work orders in this feature is in another story (S7-R10) — confirm the move path.

**Cross-refs:** none

### S15-R4
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R4: Older POs show reliable available history, with “History before release may be incomplete.” above it. Do not invent missing emails or events.

**Testable behaviours:**

1. Open the history of a PO created before release: "History before release may be incomplete." shows above the history; no invented events.

**Screen / labels:**

- "History before release may be incomplete."

**Data needed:**

- PO created before release (staging data)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Needs a pre-release PO: run on staging with data created before deployment (Rule 151).

**Cross-refs:** none

### S15-R5
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R5: At release, existing open POs retain their numbers, vendors, recorded quantities and purchasing commitments and remain treated as placed until resolved. Their unreceived parts show on the Tasks Receive tab like any PO’s. Staff can sort by PO Created to find them (S1-R54).

**Testable behaviours:**

1. After release, an open pre-release PO keeps its number, vendor, quantities and is treated as placed.
2. Its unreceived parts show on the Tasks Receive tab.
3. Sort Receive by PO Created to find it (S1-R54).

**Screen / labels:**

- Receive tab
- PO Created

**Data needed:**

- Open PO created before release (staging)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Change log v0.82/v0.83 said release-day POs stay off Tasks / in an 'Open before release' view; v0.88 reversed this (they show on Receive). Confirm no 'Open before release' view remains in the design.

**Cross-refs:** S1-R54

### S15-R32
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R32: At release, in a shop with Require Ordering Parts off, the vendor parts of an open part sale that haven’t been ordered go to the Receive tab, as part-sale parts do from then on (S8-R17, S1-R15). Their Overdue clock starts on release day (S15-R10).

**Testable behaviours:**

1. In a shop with Require Ordering Parts off, an open part sale with unordered vendor parts at release: those parts are on the Receive tab, and their Overdue clock starts on release day.

**Screen / labels:**

- Require Ordering Parts
- Receive tab
- Overdue

**Data needed:**

- Shop with Require Ordering Parts off; open part sale with unordered vendor parts before release (staging)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S1-R15, S8-R17, S15-R10

### S15-R6
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R6: Release does not silently combine, split, renumber, cancel or receive existing POs. The client’s configured numbering applies to new records only.

**Testable behaviours:**

1. After release, existing POs are not combined, split, renumbered, cancelled or received.
2. A new PO uses the configured numbering; old ones keep theirs.

**Screen / labels:**

- None stated.

**Data needed:**

- Pre-release POs (staging)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S15-R7
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R7: Existing vendor invoices already in QuickBooks or Accounting Hub remain unchanged, including invoice-number suffixes.

**Testable behaviours:**

1. Vendor invoices already in QuickBooks/Accounting Hub before release are unchanged, including suffixes like -1, -2 (observe in QuickBooks / Accounting Hub).

**Screen / labels:**

- None stated.

**Data needed:**

- Pre-release exported vendor invoices with suffixes

**"As today" / must-not-change:**

- "remain unchanged"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S15-R8
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R8: Keep the existing Receive Later exception and preserve prior outstanding work and quantities on release.

**Testable behaviours:**

1. Receive Later still works as today; outstanding work and quantities from before release are preserved.

**Screen / labels:**

- Receive Later

**Data needed:**

- Service work order with Receive Later used before release

**"As today" / must-not-change:**

- "Keep the existing Receive Later exception"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Where Receive Later is used today (work order screen) is not described here.

**Cross-refs:** none

### S15-R10
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R10: For a PO open on release day, the Overdue clock (S1-R7) starts on release day. Its age before release never raises an Overdue pill.

**Testable behaviours:**

1. A PO open on release day shows no Overdue pill from its age before release; the 10-day clock (S1-R7) starts on release day.

**Screen / labels:**

- Overdue

**Data needed:**

- PO placed more than 10 days before release (staging)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S1-R7

### S15-R31
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R31: Deleting a PO that was open on release day, with Delete PO on PO detail (S5-R13), removes its unreceived lines. None return to a Tasks tab, for work-order, part-sale and inventory lines alike. Received lines and their vendor invoices stay.

**Testable behaviours:**

1. On PO detail of a release-day open PO, Delete PO: its unreceived lines are removed and none return to any Tasks tab (work-order, part-sale or inventory).
2. Received lines and their vendor invoices stay.

**Screen / labels:**

- Delete PO
- PO detail

**Data needed:**

- Release-day open PO with received and unreceived lines (staging)
- Vendor and order management › Delete

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- Failed delete → S5-R10 message (part 1)

**Unclear / conflicting:**

- Differs from S5-R14 (a normal Delete PO returns parts to Auth To Order/the tab S1-R29 gives them) — deliberate exception; worth a case pair.

**Cross-refs:** S5-R13

### S15-R11
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R11: When a part is added to a PO, before any receipt, the PO’s history records Added to PO with the actor and the date/time, for inventory, work-order and part-sale parts alike. Part History stays as today. Added to PO and Ordered show the quantity added or ordered. Adding the part to a Draft PO does not show it as ordered. Record the actual addition time immediately, including authorized original-order details entered after phone-order placement. Do not wait for receiving to make purchasing preparation traceable or backdate the addition merely to make its order in history look conventional.

**Testable behaviours:**

1. Add a part to a PO: the PO history shows Added to PO with the actor, date/time and quantity — for inventory, work-order and part-sale parts.
2. Adding to a Draft PO does not show Ordered.
3. Part History is unchanged.

**Screen / labels:**

- Added to PO
- Ordered
- Part History

**Data needed:**

- Draft PO; placed PO; parts of each destination

**"As today" / must-not-change:**

- "Part History stays as today."

**Timing / failure:**

- Recorded immediately at addition time; never backdated

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S15-R12
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R12: Adding a part to a Draft PO does not record it as ordered. Explicit placement records Ordered for the parts actually ordered. Saving, emailing, printing or downloading a draft does not place it. When original order details are entered after an actual phone-order placement, keep the original placement event separate from the later employee/data-entry time; that entry does not create another placement or a new purchase.

**Testable behaviours:**

1. Save, email, print or download a Draft PO: history shows no Ordered.
2. Place it: Ordered recorded for the parts actually ordered.
3. For a phone-order PO marked placed then completed later: history shows the original placement separately from the later data entry; no second placement.

**Screen / labels:**

- Ordered

**Data needed:**

- Draft PO
- Reserved PO marked placed after a phone order (Parts Missing)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S15-R13
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R13: Each actual receipt retains its separate receiving event and preserves the earlier Added to PO and Ordered history. Adding or placing a part does not create a receipt event or duplicate existing receipt history. Physical receipt remains separate from supplier-invoice/cost completion.

**Testable behaviours:**

1. Receive a placed part: a separate receiving event is added; Added to PO and Ordered stay.
2. Adding or placing creates no receipt event.

**Screen / labels:**

- Received

**Data needed:**

- Placed PO

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S15-R14
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R14: These events show to staff who can open the PO. PO links need access to the referenced records. Only POs the user may access are exposed. Monetary history remains hidden without See Financial Data; history access grants no editing or financial authority.

**Testable behaviours:**

1. A user who can open the PO sees its history; links to records the user can't access are not exposed; money hidden without See Financial Data; no editing rights from history.

**Screen / labels:**

- None stated.

**Data needed:**

- User without See Financial Data; user without access to a linked work order

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S15-R15
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R15: Preserve pre-release POs, whether open or completed, without bulk conversion to the new structure: retain original PO numbers, line vendors, recorded quantities, history and existing vendor invoice references. A legacy multi-vendor PO keeps its original identity; authorized receiving records only the selected vendor’s covered lines against that vendor’s invoice, without splitting, renumbering, consolidating or rewriting other lines. Normal authorized receiving and resolution can still record actual progress; this protection is not a freeze on working with old POs. For new work-order purchases, record each vendor order separately on the work-order PO. Inventory POs stay scoped to one vendor at the active location.

**Testable behaviours:**

1. Legacy multi-vendor PO: keeps its number; receiving one vendor's lines records only those against that vendor's invoice; other lines are not split or renumbered.
2. New work-order purchases record each vendor order separately on the work-order PO.
3. An inventory PO stays one vendor at the active location.

**Screen / labels:**

- None stated.

**Data needed:**

- Pre-release multi-vendor PO (staging)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S15-R18
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R18: The work order’s or part sale’s Audit Log (⋮ › Audit Log) records each change made through this feature, with who, when, and the value before and after:
>     - Line authorized, Quoted, Part ordered, Part received and Freight added;
>     - a placement undone from Tasks (S5-R16);
>     - vendor, part, quantity and cost changes;
>     - the price set at receipt (S9-R1) and each Sell override (S9-R15);
>     - Freight line edited and Freight line removed (freight doesn’t appear on Part History);
>     - a vendor invoice deleted or cancelled as not a separate vendor invoice (S13-R57, S13-R44);
>     - a part on a placed vendor order deleted (S5-R20);
>     - PO number assignment;
>     - Receive Later.

**Testable behaviours:**

1. On a work order (and a part sale), open ⋮ › Audit Log after each action: Line authorized, Quoted, Part ordered, Part received, Freight added; Undo placement from Tasks; vendor/part/quantity/cost changes; price set at receipt and each Sell override; Freight line edited/removed; vendor invoice deleted or cancelled as not a separate vendor invoice; a part on a placed order deleted; PO number assignment; Receive Later — each with who, when, before and after.
2. Freight edits do not appear on Part History.

**Screen / labels:**

- ⋮ › Audit Log
- Line authorized
- Quoted
- Part ordered
- Part received
- Freight added
- Freight line edited
- Freight line removed

**Data needed:**

- Work order and part sale exercised through each action

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Exact Audit Log event names for most items (e.g. Undo placement, PO number assignment, Receive Later) are not quoted.
- 'each Sell override (S9-R15)' — confirm S9-R15 still exists (S9-R16 retired).

**Cross-refs:** S5-R16, S5-R20, S9-R1, S9-R15, S13-R44, S13-R57

### S15-R19
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R19: In the Purchase Orders and Vendor Invoices lists, the row’s ⋮ menu offers History, after Audit Log where both apply, and opens that record’s history page, with Who, Event, Date and Time columns, in that order, and Search. Events are listed newest first. The page loads 50 events at a time, and more as staff scroll, as the Audit Log does (S15-R23).

**Testable behaviours:**

1. Purchase Orders list row ⋮ and Vendor Invoices list row ⋮: History is offered (after Audit Log where both apply).
2. History page columns: Who, Event, Date, Time, in that order, plus Search.
3. Newest first; 50 events load, more load on scroll.

**Screen / labels:**

- History
- Who
- Event
- Date
- Time
- Search

**Data needed:**

- PO and vendor invoice with more than 50 events

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- 'after Audit Log where both apply' — which row ⋮ has an Audit Log item? The Purchase Orders Audit Log is in the list-level ⋮ (S15-R23), not a row.

**Cross-refs:** S15-R23

### S15-R20
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R20: The Purchase Orders list shows one row per PO, as today. Its Vendor column shows the first vendor with an order on that PO and “+N” for the others, with every vendor in a tooltip, as today. For example, “Napa +1”.

**Testable behaviours:**

1. A PO with orders from Napa and one other vendor shows one row; Vendor column 'Napa +1'; tooltip lists every vendor.

**Screen / labels:**

- Vendor
- "Napa +1"

**Data needed:**

- Work-order PO with two vendor orders

**"As today" / must-not-change:**

- "as today"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S15-R21
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R21: PO detail lists each vendor order on the PO with its vendor, its lines, its placement state (S3-R10) and its delivery state (S5-R12).

**Testable behaviours:**

1. PO detail lists each vendor order with its vendor, lines, placement state and delivery state.

**Screen / labels:**

- PO detail

**Data needed:**

- Work-order PO with two vendor orders in different states

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- State labels come from S3-R10/S5-R12 (part 1).

**Cross-refs:** S3-R10, S5-R12

### S15-R22
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R22: On a work order open at release that already has several POs, those POs keep their numbers, vendors and lines (S15-R15). Purchases recorded after release go on the work order’s most recently created PO.

**Testable behaviours:**

1. On a work order open at release with several POs: those POs keep numbers/vendors/lines; a purchase after release goes on the most recently created PO.

**Screen / labels:**

- None stated.

**Data needed:**

- Pre-release work order with 2 POs (staging)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- 'most recently created' vs S15-R15 'record each vendor order separately on the work-order PO' — a new vendor's order on the latest legacy PO? Confirm.

**Cross-refs:** S15-R15

### S15-R23
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R23: The Purchase Orders list has a ⋮ menu to the right of New PO, with Audit Log first. Audit Log opens a modal like the work order’s Audit Log, with Search and Event, User, PO, Details, Date and Time columns, newest first. It loads 50 events at a time, and more as staff scroll, as the work order’s Audit Log does. Other Audit Logs are unchanged.

**Testable behaviours:**

1. Purchase Orders list: a ⋮ to the right of New PO with Audit Log first.
2. Audit Log modal: Search; columns Event, User, PO, Details, Date, Time; newest first; 50 at a time, more on scroll.
3. Other Audit Logs unchanged.

**Screen / labels:**

- New PO
- ⋮
- Audit Log
- Event
- User
- PO
- Details
- Date
- Time

**Data needed:**

- Location with more than 50 PO events

**"As today" / must-not-change:**

- "Other Audit Logs are unchanged."

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Change log v0.42 says 'Audit Log is a button right of New PO' and Story 15 design cites '9.6 list Audit Log button'; S15-R23 says a ⋮ menu with Audit Log first. Button or menu?

**Cross-refs:** none

### S15-R27
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R27: PO detail shows breadcrumbs in place of today’s back arrow: Tasks › Purchase Orders › \[PO number\] when opened from Tasks, otherwise Purchase Orders › \[PO number\]. The vendor invoice page shows Vendor Invoices › Delivery: \[number\] at the top left, or Receive Parts › Delivery: \[number\] when opened from Receive Parts. Create Return opened from a vendor invoice shows Vendor Invoices › Vendor Invoice \[number\] › Create Return, and from the Returns list Returns › Create Return. Create Credit shows the same, with Create Credit. Today’s bulk receive page shows Purchase Orders › Receive vendor parts in place of its back arrow (S6-R25). The History pages show Purchase Orders › History and Vendor Invoices › History. A work order opened from Tasks shows Tasks › Work Order \[number\]. List pages, such as Vendor Invoices, have no breadcrumbs. No page or message in this feature offers a Back button; staff go back with the breadcrumbs.

**Testable behaviours:**

1. PO detail from Tasks: breadcrumbs Tasks › Purchase Orders › [PO number]; otherwise Purchase Orders › [PO number].
2. Vendor invoice page: Vendor Invoices › Delivery: [number] (or Receive Parts › Delivery: [number] from Receive Parts).
3. Create Return from a vendor invoice: Vendor Invoices › Vendor Invoice [number] › Create Return; from Returns list: Returns › Create Return; Create Credit likewise.
4. Bulk receive page: Purchase Orders › Receive vendor parts.
5. History pages: Purchase Orders › History, Vendor Invoices › History.
6. Work order from Tasks: Tasks › Work Order [number].
7. List pages have no breadcrumbs; no Back button anywhere in the feature.

**Screen / labels:**

- Tasks › Purchase Orders › [PO number]
- Purchase Orders › [PO number]
- Vendor Invoices › Delivery: [number]
- Receive Parts › Delivery: [number]
- Vendor Invoices › Vendor Invoice [number] › Create Return
- Returns › Create Return
- Create Credit
- Purchase Orders › Receive vendor parts
- Purchase Orders › History
- Vendor Invoices › History
- Tasks › Work Order [number]

**Data needed:**

- PO, vendor invoice, return, credit

**"As today" / must-not-change:**

- replaces 'today’s back arrow'

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- 'Delivery: [number]' — is [number] the vendor invoice number? The page is called 'vendor invoice page'.
- Breadcrumb for a vendor invoice opened from a PO's History or from global search is not stated.

**Cross-refs:** S6-R25

### S15-R28
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R28: The Purchase Orders list shows a PO until it is fully received, as today. A PO with no lines counts as not fully received and stays listed. A fully received PO leaves the list; its vendor invoices are on Vendor Invoices, and search still finds it (S13-R15).

**Testable behaviours:**

1. A PO stays on the Purchase Orders list until fully received; a PO with no lines stays listed; once fully received it leaves, its vendor invoices are on Vendor Invoices, and search finds it.

**Screen / labels:**

- Purchase Orders

**Data needed:**

- PO with no lines; PO partly received; PO fully received

**"As today" / must-not-change:**

- "as today"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Is a PO with all remaining lines cancelled (Cancel the Rest) 'fully received'?

**Cross-refs:** S13-R15

### S15-R29
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R29: Each Purchase Orders row shows a Receive button, as today, including a PO with no lines (S6-R15); it is disabled on an inventory PO with no vendor (S6-R15). Add Part and History are in the row’s ⋮ (S2-R4, S15-R19).

**Testable behaviours:**

1. Each Purchase Orders row shows Receive (also on a PO with no lines).
2. Receive disabled on an inventory PO with no vendor (tooltip "Choose a vendor for this PO first.", section 8 S6-R15).
3. Add Part and History are in the row's ⋮.

**Screen / labels:**

- Receive
- Add Part
- History
- "Choose a vendor for this PO first."

**Data needed:**

- PO with no lines; inventory PO with no vendor

**"As today" / must-not-change:**

- "as today"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S2-R4, S6-R15, S15-R19

### S15-R24
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R24: The list Audit Log shows the events from every PO’s history page at the active location (S15-R19), including POs that were deleted (S5-R15). A deleted PO’s events stay in it with its PO number.

**Testable behaviours:**

1. The list Audit Log shows events from every PO's history at the active location, including deleted POs, with their PO number.

**Screen / labels:**

- Audit Log

**Data needed:**

- Two locations; a deleted PO

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S5-R15, S15-R19

### S15-R25
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R25: Anyone who can open the Purchase Orders list sees its Audit Log. Monetary values stay hidden without See Financial Data, as on the PO history page (S16-R13). If it fails to load, it shows “PO history could not be loaded.” with a Try Again button (S15-R9). Work-order and part-sale part events show to anyone who can open the list, with money hidden without See Financial Data, even though the work order’s own Audit Log needs Work orders › Create & Edit.

**Testable behaviours:**

1. Any user who can open the Purchase Orders list sees the Audit Log; money hidden without See Financial Data.
2. Work-order and part-sale events show to them even without Work orders › Create & Edit.
3. If loading fails: "PO history could not be loaded." with Try Again.

**Screen / labels:**

- "PO history could not be loaded."
- Try Again

**Data needed:**

- User with Vendor and order management › View only, no See Financial Data

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- Load failure message with Try Again (needs a forced failure — likely AUTOMATION/Build Verification)

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S15-R9, S16-R13

### S15-R26
*Story 15: Find POs and trace purchasing history — Requirements*

**Verbatim:**

> S15-R26: Every PO on the Purchase Orders list can be ticked, one at a time or all at once with the header checkbox. Receive Selected opens today’s bulk receive page for the ticked POs that have parts to receive (S6-R25). When none of them do, it is disabled with the tooltip “Nothing to receive on the ticked POs.” As today, only staff with Vendor and order management › Create & Edit can tick POs. Receive Selected shows once one PO is ticked; today it shows only once two are ticked. The header checkbox shows a dash when some, but not all, POs are ticked.

**Testable behaviours:**

1. Tick POs one at a time or all with the header checkbox; header shows a dash when some are ticked.
2. Receive Selected appears once one PO is ticked (today: two).
3. Receive Selected opens today's bulk receive page for the ticked POs with parts to receive.
4. If none of the ticked POs has parts to receive: disabled, tooltip "Nothing to receive on the ticked POs."
5. Only users with Vendor and order management › Create & Edit can tick.

**Screen / labels:**

- Receive Selected
- "Nothing to receive on the ticked POs."

**Data needed:**

- POs with and without receivable parts
- View-only user

**"As today" / must-not-change:**

- "As today, only staff with Vendor and order management › Create & Edit can tick POs."
- change: shows at one ticked PO (today two)

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S6-R25

### S15-N1
*Story 15: Find POs and trace purchasing history — Negative cases*

**Verbatim:**

> S15-N1: Fully received does not make the PO inaccessible or replace its history with only the vendor invoice.

**Testable behaviours:**

1. A fully received PO can still be opened and its full history shown (not only the vendor invoice).

**Screen / labels:**

- None stated.

**Data needed:**

- Fully received PO

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S15-N2
*Story 15: Find POs and trace purchasing history — Negative cases*

**Verbatim:**

> S15-N2: A migration must not fabricate an action performed by an employee.

**Testable behaviours:**

1. Pre-release POs show no fabricated employee actions in history.

**Screen / labels:**

- None stated.

**Data needed:**

- Pre-release PO (staging)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S15-N3
*Story 15: Find POs and trace purchasing history — Negative cases*

**Verbatim:**

> S15-N3: Adding a part to a Draft PO must not label it already ordered or received. Part-history events and links do not bypass existing PO, part, location or financial access, and do not fabricate missing historical events.

**Testable behaviours:**

1. A part added to a Draft PO is not labelled ordered or received.
2. History events and links respect PO, part, location and financial access.

**Screen / labels:**

- None stated.

**Data needed:**

- Draft PO

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Still mentions 'Part-history events' though v0.82 removed purchasing events from Part History — stale wording?

**Cross-refs:** none

### S15-E1
*Story 15: Find POs and trace purchasing history — Edge cases*

**Verbatim:**

> S15-E1: A legacy record with incomplete history still shows the information known and clearly distinguishes unavailable events.

**Testable behaviours:**

1. A legacy PO with incomplete history shows the known events and marks unavailable ones.

**Screen / labels:**

- "History before release may be incomplete."

**Data needed:**

- Pre-release PO (staging)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- How 'unavailable events' are distinguished on screen beyond the S15-R4 banner is not stated.

**Cross-refs:** none

### S15-E2
*Story 15: Find POs and trace purchasing history — Edge cases*

**Verbatim:**

> S15-E2: An older open PO in Purchase orders does not get a new overdue flag from its age alone.

**Testable behaviours:**

1. An older open PO gets no Overdue flag from its age alone.

**Screen / labels:**

- Overdue

**Data needed:**

- Pre-release PO older than 10 days (staging)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- 'in Purchase orders' — the Overdue pill is a Tasks feature (S1-R7); does the Purchase Orders list show Overdue at all?

**Cross-refs:** none

### S15-E4
*Story 15: Find POs and trace purchasing history — Edge cases*

**Verbatim:**

> S15-E4: A part added to PO I2-1050 at 09:00 shows Added to PO in the PO’s history with its employee and date while the draft remains Draft. Actual order confirmation at 11:00 adds Ordered as a separate event. The later physical delivery adds Received; neither the draft addition nor placement pretends the part has already arrived.

**Testable behaviours:**

1. Add a part to Draft PO (e.g. I2-1050) at 09:00: history shows Added to PO with employee and time; still Draft.
2. Place it at 11:00: Ordered added as a separate event.
3. Receive later: Received added; no earlier event claims the part arrived.

**Screen / labels:**

- Added to PO
- Ordered
- Received

**Data needed:**

- Draft PO

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S15-R9
*Story 15: Find POs and trace purchasing history — Error handling*

**Verbatim:**

> S15-R9: “PO history could not be loaded.” shows with a Try Again button. Keep the record visible and distinguish a load failure from an empty history.

**Testable behaviours:**

1. When PO history fails to load: "PO history could not be loaded." with Try Again; the record stays visible; a load failure is distinguishable from an empty history.

**Screen / labels:**

- "PO history could not be loaded."
- Try Again

**Data needed:**

- PO

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- Load failure + retry (forced failure not doable by hand → AUTOMATION: HOLD / Build Verification)

**Unclear / conflicting:**

- Empty-history display text is not defined.

**Cross-refs:** none

### S16-R1
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R1: Purchase Orders viewing uses Vendor and order management › View; normal purchase-order actions use Vendor and order management › Create & Edit. Receiving a work-order or part-sale line also works with Work orders › Order parts (Part sales › Create & Edit on a part sale), as today (S16-R20).

**Testable behaviours:**

1. User with Vendor and order management › View can open Purchase Orders; actions need Create & Edit.
2. Receive a work-order line with Work orders › Order parts (part sale: Part sales › Create & Edit), without Vendor and order management › Create & Edit.

**Screen / labels:**

- Vendor and order management › View
- Vendor and order management › Create & Edit
- Work orders › Order parts
- Part sales › Create & Edit

**Data needed:**

- Roles with each permission set

**"As today" / must-not-change:**

- "as today"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S16-R20

### S16-R2
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R2: Removal (except an unplaced part on a work-order PO, under S16-R4), draft discard and Delete PO use the right that removes a PO line today, Vendor and order management › Delete, as today. Cancel uses the right to receive the line (S5-R5).

**Testable behaviours:**

1. Remove a PO line, discard a draft, Delete PO: need Vendor and order management › Delete; without it, unavailable.
2. Removing an unplaced part on a work-order PO does not need Delete (S16-R4).
3. Cancel needs only the right to receive the line.

**Screen / labels:**

- Vendor and order management › Delete
- Cancel
- Delete PO

**Data needed:**

- Roles with and without Delete

**"As today" / must-not-change:**

- "as today"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S5-R5, S16-R4

### S16-R19
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R19: Delete PO (S5-R13) uses the right that removes a PO line today, Vendor and order management › Delete. No role gains or loses this right at release. Whole-PO delete is new. Delete Vendor Invoice (S13-R57) uses the same right, and no role gains or loses it at release.

**Testable behaviours:**

1. Delete PO and Delete Vendor Invoice are available only with Vendor and order management › Delete.
2. After release, roles have the same Delete right as before (check Edit Role).

**Screen / labels:**

- Delete PO
- Delete Vendor Invoice
- Vendor and order management › Delete

**Data needed:**

- Roles with and without Delete

**"As today" / must-not-change:**

- "No role gains or loses this right at release."

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S5-R13, S13-R57

### S16-R20
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R20: In Receive Parts, each line needs its destination’s receiving permission, whichever page Receive was opened from: Vendor and order management › Create & Edit for inventory lines, and Vendor and order management › Create & Edit or Work orders › Order parts (Part sales › Create & Edit on a part sale) for work-order and part-sale lines, as today. A line the user can’t receive shows read-only and isn’t saved. For example, a role with Work orders › Order parts and Vendor and order management › View, but not Vendor and order management › Create & Edit, can receive work order S2-1057’s radiator but sees the filters on PO I2-2001 read-only. Showing the line read-only is new; today the save is refused.

**Testable behaviours:**

1. In Receive Parts, an inventory line needs Vendor and order management › Create & Edit; a work-order/part-sale line needs that or Work orders › Order parts (Part sales › Create & Edit).
2. Role with Work orders › Order parts + Vendor and order management › View only: can receive S2-1057's radiator but PO I2-2001's filters show read-only and are not saved.
3. Same rule whichever page Receive was opened from.

**Screen / labels:**

- Receive Parts

**Data needed:**

- Role: Work orders › Order parts + Vendor and order management › View
- Work order with a radiator line; inventory PO with filters

**"As today" / must-not-change:**

- permissions "as today"
- new: "Showing the line read-only is new; today the save is refused."

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S16-R4
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R4: Use the existing work-order ordering and undo permissions for the affected lines. Applying the same action in the Tasks workspace requires the same permission and access. Apply that destination’s existing ordering permission at the active location to add a confirmed original-order omission to a placed PO. Work-order placement and undo use Work orders › Order parts for the relevant PO; Part sales actions keep Part sales › Create & Edit.

**Testable behaviours:**

1. Order and Undo placement on Tasks need the same permissions as on the work order (Work orders › Order parts; part sales: Part sales › Create & Edit).
2. Adding an omitted original-order part to a placed PO needs that destination's ordering permission at the active location.

**Screen / labels:**

- Work orders › Order parts
- Part sales › Create & Edit

**Data needed:**

- Roles with and without Order parts

**"As today" / must-not-change:**

- "existing work-order ordering and undo permissions"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S16-R5
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R5: Staff with receiving permission can record quantities. Only staff with See Financial Data can see costs, selling prices, margins, taxes and totals. This includes any part cost displayed in Tasks or Receive, whether Tasks is grouped by work order or vendor. Viewing and exporting grant no authority to edit, release or post. The vendor copy is the one exception: it shows costs and the total, as today (S3-R7).

**Testable behaviours:**

1. User without See Financial Data: no costs, sell prices, margins, taxes or totals on Tasks (either grouping) or Receive, but can enter quantities.
2. Vendor copy still shows costs and total (as today).

**Screen / labels:**

- See Financial Data

**Data needed:**

- Role with receiving but no See Financial Data

**"As today" / must-not-change:**

- vendor copy "as today"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S3-R7

### S16-R6
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R6: A user who cannot see/edit money cannot supply financial overrides through the receiving action.

**Testable behaviours:**

1. User without See Financial Data cannot enter a cost or price override while receiving.

**Screen / labels:**

- None stated.

**Data needed:**

- Role without See Financial Data

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Quick Receive without See Financial Data saves lines with cost missing (S6-R50) — consistent; Sell Price on Quick Receive follows the matrix.

**Cross-refs:** none

### S16-R7
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R7: Without action permission, the action is unavailable and direct navigation/submission cannot perform it. Preserve permitted read-only work instead of a broken page.

**Testable behaviours:**

1. Without the permission, the action is not offered; opening its page directly shows read-only content, not a broken page.

**Screen / labels:**

- "You do not have permission to perform this action." (S16-R10)

**Data needed:**

- Role lacking an action permission

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- 'direct navigation/submission cannot perform it' — direct submission is not manual-testable; direct URL navigation is.

**Cross-refs:** none

### S16-R8
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R8: Aggregating needs in the Tasks workspace does not silently grant new financial, destructive, location or job access.

**Testable behaviours:**

1. Tasks shows no money, delete actions, locations or jobs the user couldn't already see.

**Screen / labels:**

- None stated.

**Data needed:**

- Restricted role

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S16-R9
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R9: Apply existing financial and document permissions to freight allocation, a separate carrier payable and customer sell-price changes. Use the location-specific financial, vendor invoice-edit, customer-credit, settings and posting checks in S9-R12, S10-R17, S11-R17, S13-R41/R42, S18-R5 and S18-R12. Enforce the same checks on save, release and retry.

**Testable behaviours:**

1. Freight allocation, carrier payable and customer sell-price changes use the existing financial/document permissions; checks enforced on save, release and retry.

**Screen / labels:**

- None stated.

**Data needed:**

- Roles per cited checks

**"As today" / must-not-change:**

- "Apply existing financial and document permissions"

**Timing / failure:**

- Same checks on save, release and retry

**Unclear / conflicting:**

- Many cited ids are in parts 1–2; 'release' here = what action?

**Cross-refs:** S9-R12, S10-R17, S11-R17, S13-R41, S18-R12, S18-R5

### S16-R11
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R11: Allow staff to open the Tasks workspace when they have Part Library and Inventory › View or Vendor and order management › View. Supply Chain shows in the Parts menu for staff with either permission. Within it, show only the records, locations, job links and actions their existing permissions allow. Opening the workspace does not grant the other area’s record access, receiving/edit/delete authority or financial visibility.

**Testable behaviours:**

1. User with only Part Library and Inventory › View or only Vendor and order management › View: Parts menu shows Supply Chain and Tasks opens.
2. User with neither: no Supply Chain.
3. Inside, only permitted records/actions show; no extra access.

**Screen / labels:**

- Parts
- Supply Chain
- Tasks

**Data needed:**

- Roles with each View permission and with neither

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S16-R12
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R12: Linking confirmed alternate/superseded part numbers or changing the designated Current part number requires Part Library and Inventory › Create & Edit. Receiving through another permission does not itself grant permanent catalog-reference editing. Staff with existing lookup access can search already confirmed numbers within their permitted records. Keep physical receiving available while an authorized catalog editor confirms a new reference, without silently merging parts or changing the catalog.

**Testable behaviours:**

1. Linking numbers or changing Current part number requires Part Library and Inventory › Create & Edit.
2. A receiver without it can still receive and search confirmed numbers but cannot link.

**Screen / labels:**

- Part Library and Inventory › Create & Edit

**Data needed:**

- Roles with and without it

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S16-R13
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R13: Anyone who can open a PO sees its activity history, as work-order history follows access to the work order. Anyone who can open Vendor Invoices sees a vendor invoice’s history (S15-R19). Costs, prices, margins and other monetary details, including old/new monetary values in history, remain hidden without See Financial Data. Staff with permitted ordinary record access still see current ordering/receiving state and outstanding issues/follow-up needed for their work; they do not need history access for that operational context. History access does not grant financial or editing authority.

**Testable behaviours:**

1. Anyone who can open a PO sees its history; anyone who can open Vendor Invoices sees a vendor invoice's history.
2. Money (including old/new money values) hidden without See Financial Data.

**Screen / labels:**

- History

**Data needed:**

- Role without See Financial Data

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S15-R19

### S16-R14
*Story 16: Preserve page permissions and financial visibility — Requirements*

**Verbatim:**

> S16-R14: Use the existing Work orders › Receive later permission for the service work-order exception. A user without it cannot use the exception through Tasks or another entry point.

**Testable behaviours:**

1. Receive Later needs Work orders › Receive later; without it, not available via Tasks or elsewhere.

**Screen / labels:**

- Work orders › Receive later

**Data needed:**

- Roles with/without

**"As today" / must-not-change:**

- "Use the existing Work orders › Receive later permission"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Where Receive Later appears in Tasks is not described.

**Cross-refs:** none

### S16-N1
*Story 16: Preserve page permissions and financial visibility — Negative cases*

**Verbatim:**

> S16-N1: Receive Later does not grant financial access or cost-edit rights.

**Testable behaviours:**

1. Using Receive Later does not show money or allow cost edits to a user without them.

**Screen / labels:**

- None stated.

**Data needed:**

- Role with Receive later, no See Financial Data

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S16-N2
*Story 16: Preserve page permissions and financial visibility — Negative cases*

**Verbatim:**

> S16-N2: Receiving permission does not grant return, default-setting or customer-invoicing permission. Of the cancelling actions, it grants only Cancel on lines staff can receive (S5-R5).

**Testable behaviours:**

1. A user who can receive but has no return, default-setting or invoicing right cannot do those; of cancel actions only Cancel on receivable lines.

**Screen / labels:**

- Cancel

**Data needed:**

- Receive-only role

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S5-R5

### S16-E2
*Story 16: Preserve page permissions and financial visibility — Edge cases*

**Verbatim:**

> S16-E2: A staff member with Part Library and Inventory › View but no purchasing view can open the workspace for permitted inventory context without gaining full PO details. Receiving inventory lines or adding to an inventory PO requires Vendor and order management › Create & Edit, as today, and money stays hidden without See Financial Data, as today. A view-only user does not gain receiving just by opening the page.

**Testable behaviours:**

1. User with Part Library and Inventory › View only: opens Tasks, sees inventory context, no full PO details, no receiving or adding to inventory PO, no money.

**Screen / labels:**

- None stated.

**Data needed:**

- Role with Part Library and Inventory › View only

**"As today" / must-not-change:**

- "as today" (twice)

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- 'without gaining full PO details' — which PO details are visible is not defined (boards 1.7/1.8).

**Cross-refs:** none

### S16-R10
*Story 16: Preserve page permissions and financial visibility — Error handling*

**Verbatim:**

> S16-R10: “You do not have permission to perform this action.” Keep permitted read-only context, with breadcrumbs back to the page staff came from (S15-R27); do not apply any part of the denied change.

**Testable behaviours:**

1. When a denied action is attempted: "You do not have permission to perform this action."; read-only context stays; breadcrumbs lead back; nothing of the change is applied.

**Screen / labels:**

- "You do not have permission to perform this action."

**Data needed:**

- Role whose permission is removed while a page is open

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- Permission removed mid-session then action attempted (two sessions: admin edits role while user has page open)

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S15-R27

### S17-R1
*Story 17: Keep QuickBooks bills complete and recoverable — Requirements*

**Verbatim:**

> S17-R1: For an eligible vendor invoice, create one QuickBooks bill. Use the full vendor invoice number if it fits. When the vendor’s invoice number is longer than 21 characters, the QuickBooks reference is its last 21 characters. The vendor invoice shows it as QuickBooks reference. If that shortened reference is already used by another vendor invoice for the same vendor in the same QuickBooks company, show the vendor invoice in QB Unexported under S17-R4 with the reason “QuickBooks reference already used by another vendor invoice”, and generate a distinct shortened reference on retry. Receive accepts and preserves the full printed number in ShopView and Accounting Hub. Keep the original PO links traceable in ShopView. Distinct invoices against one PO export as distinct vendor invoices under their own vendors and invoice numbers. A linked vendor credit or additional vendor invoice (S13-R16) exports to QuickBooks with the original vendor invoice’s number in its memo, whether or not it comes from a return; a failure follows S17-R4. New: today only return credits reach QuickBooks (related: SV-12298).

**Testable behaviours:**

1. Receive a vendor invoice with number ≤ 21 characters: one QuickBooks bill with the full number. (Integration: observe in the client's QuickBooks Online company (sandbox) — not a ShopView-only check.)
2. Receive one with a number longer than 21 characters: QuickBooks reference = its last 21 characters; the vendor invoice page shows it as 'QuickBooks reference'; ShopView and Accounting Hub keep the full number.
3. Two long numbers from the same vendor whose last 21 characters match: the second shows in QB Unexported with reason "QuickBooks reference already used by another vendor invoice"; Retry generates a distinct shortened reference.
4. Two vendor invoices against one PO: two QuickBooks bills under their own vendors and numbers.
5. A linked vendor credit or additional vendor invoice exports with the original vendor invoice's number in its memo, also when not from a return (new).

**Screen / labels:**

- QuickBooks reference
- QB Unexported
- "QuickBooks reference already used by another vendor invoice"
- Retry

**Data needed:**

- QuickBooks-connected location
- Vendor invoices with 21-char and 22+-char numbers
- Linked credit / additional vendor invoice

**"As today" / must-not-change:**

- "New: today only return credits reach QuickBooks"

**Timing / failure:**

- Collision → QB Unexported; retry generates a distinct reference

**Unclear / conflicting:**

- How the 'distinct shortened reference' is generated on retry is not defined, so the expected reference can't be stated.
- Where on the vendor invoice page 'QuickBooks reference' shows, and whether it shows when the number fits.

**Cross-refs:** S13-R16, S17-R4

### S17-R2
*Story 17: Keep QuickBooks bills complete and recoverable — Requirements*

**Verbatim:**

> S17-R2: The QuickBooks bill has the same total, part lines, tax, freight and vendor charge amounts as the ShopView vendor invoice, each on its mapped account. Export a separately invoiced carrier amount as the carrier’s own vendor invoice. Each QuickBooks bill line carries the ShopView line total rounded to the cent (S6-R13), so the QuickBooks bill total equals the received total (S13-R7).

**Testable behaviours:**

1. Compare the QuickBooks bill with the ShopView vendor invoice: same total, part lines, tax, freight and vendor charges, each on its mapped account; each line rounded to the cent; bill total = received total. (Integration: observe in the client's QuickBooks Online company (sandbox) — not a ShopView-only check.)
2. A separately invoiced carrier amount exports as the carrier's own bill.

**Screen / labels:**

- None stated.

**Data needed:**

- QuickBooks location with account mappings; vendor invoice with parts, tax, freight, a vendor charge and a discount (negative charge)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S6-R13, S13-R7

### S17-R3
*Story 17: Keep QuickBooks bills complete and recoverable — Requirements*

**Verbatim:**

> S17-R3: Different vendors may use the same vendor invoice number. If authorized staff confirm under S13-R41 that the same vendor issued separate vendor invoices to two locations on the same books, or confirm location shares under S13-R42, export each eligible vendor invoice with its own QuickBooks bill ID. Keep the same printed number on both QuickBooks bills when it fits under S17-R1.

**Testable behaviours:**

1. Same vendor, same number at two locations on the same books, confirmed under S13-R41 (or shares under S13-R42): two QuickBooks bills with distinct IDs and the same printed number. (Integration: observe in the client's QuickBooks Online company (sandbox) — not a ShopView-only check.)

**Screen / labels:**

- Confirm Separate Documents
- Confirm Location Share

**Data needed:**

- Two locations on one QuickBooks company
- Role with S13-R41 permissions

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S13-R41, S13-R42, S17-R1

### S17-R4
*Story 17: Keep QuickBooks bills complete and recoverable — Requirements*

**Verbatim:**

> S17-R4: If an intended export fails or required setup is missing, retain the saved receipt and show the vendor invoice in QB Unexported. On Vendor Invoices, its Status cell shows a QB Unexported badge, with the reason and a Retry button under it. Only staff with See Financial Data and Vendor and order management › Create & Edit at the vendor invoice location can retry. A QuickBooks-only problem is not a hold under S13-R23 and doesn’t block payment. A delete or in-place total change that QuickBooks would refuse is caught before anything changes (S13-R64), so it doesn’t land in QB Unexported.

**Testable behaviours:**

1. Make an export fail (e.g. a missing mapping): receipt stays saved; Vendor Invoices Status cell shows QB Unexported badge, the reason and Retry under it.
2. Retry visible/usable only with See Financial Data and Vendor and order management › Create & Edit at that location.
3. The vendor invoice is not held and can still be paid.
4. Successful Retry: "Vendor invoice [number] was sent to QuickBooks." (section 8).

**Screen / labels:**

- QB Unexported
- Retry
- Status
- "Vendor invoice [number] was sent to QuickBooks."

**Data needed:**

- QuickBooks location with a missing account mapping
- Roles with and without the two rights

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- Delete/in-place total change QuickBooks would refuse is caught first (S13-R64)

**Unclear / conflicting:**

- Which setup gaps a tester can create by hand to force a failure (freight account, vendor charges account) vs real QuickBooks outages.

**Cross-refs:** S13-R23, S13-R64

### S17-R5
*Story 17: Keep QuickBooks bills complete and recoverable — Requirements*

**Verbatim:**

> S17-R5: If QuickBooks already created the vendor invoice, retrying its export reuses that ShopView vendor invoice’s own QuickBooks bill ID, including after a lost response. A matching vendor invoice number alone cannot identify the vendor invoice to reuse. Correcting setup or retrying does not receive parts again or create a duplicate.

**Testable behaviours:**

1. Retry an export that QuickBooks already created: no duplicate bill; same bill ID reused; no parts received again. (Integration: observe in the client's QuickBooks Online company (sandbox) — not a ShopView-only check.)

**Screen / labels:**

- Retry

**Data needed:**

- Vendor invoice already exported

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- Lost response then retry — not reproducible by hand (AUTOMATION/Build Verification)

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S17-R6
*Story 17: Keep QuickBooks bills complete and recoverable — Requirements*

**Verbatim:**

> S17-R6: Existing exported legacy vendor invoices remain unchanged on release. Authorized later financial corrections follow S13-R16 and the confirmed inventory/job-cost and closed-period treatment, rather than an unrequested receipt reversal. Preserve the original vendor invoice and the separately traceable correction without receiving parts or counting the supplier charge again.

**Testable behaviours:**

1. Pre-release exported vendor invoices are unchanged after release; a later correction creates a separate traceable document, no re-receipt. (Integration: observe in the client's QuickBooks Online company (sandbox) — not a ShopView-only check.)

**Screen / labels:**

- None stated.

**Data needed:**

- Pre-release exported vendor invoice (staging)

**"As today" / must-not-change:**

- "remain unchanged on release"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- 'confirmed inventory/job-cost and closed-period treatment' — not defined here.

**Cross-refs:** S13-R16

### S17-R10
*Story 17: Keep QuickBooks bills complete and recoverable — Requirements*

**Verbatim:**

> S17-R10: Authorized later actual-cost adjustments follow the confirmed inventory/job-cost outcome. For a client using Accounting Hub with Fiscal Period Closure live, they are dated under S9-R13; otherwise they post in an open period as corrections do today. Either way, there is no automatic backdating, period reopening or changes to the issued customer invoice or payment. Preserve original dates and trace the separate correction to its source vendor invoice/receipt.

**Testable behaviours:**

1. Accounting Hub client with Fiscal Period Closure: an actual-cost adjustment is dated under S9-R13; otherwise it posts in an open period. No backdating, period reopening or change to the customer invoice/payment.

**Screen / labels:**

- None stated.

**Data needed:**

- Accounting Hub client with Fiscal Period Closure; a closed period

**"As today" / must-not-change:**

- "as corrections do today"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S9-R13

### S17-R11
*Story 17: Keep QuickBooks bills complete and recoverable — Requirements*

**Verbatim:**

> S17-R11: Include every PO number linked to the vendor invoice in the note on its single QuickBooks bill, including any work-order, part-sale or inventory PO created during receiving. Use the vendor invoice reference under S17-R1 and retain the full printed supplier number in ShopView.

**Testable behaviours:**

1. A vendor invoice covering several POs (incl. ones created during receiving): the QuickBooks bill's note lists every PO number. (Integration: observe in the client's QuickBooks Online company (sandbox) — not a ShopView-only check.)

**Screen / labels:**

- None stated.

**Data needed:**

- Vendor invoice across 2+ POs

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- 'any work-order, part-sale or inventory PO created during receiving' — Receive no longer creates POs (v0.55, S6-R15); Quick Receive (S6-R42) may. Confirm which flow creates a PO during receiving.

**Cross-refs:** S17-R1

### S17-N1
*Story 17: Keep QuickBooks bills complete and recoverable — Negative cases*

**Verbatim:**

> S17-N1: A client intentionally not connected to QuickBooks is not presented as a sync failure.

**Testable behaviours:**

1. A location not connected to QuickBooks: receiving shows no QB Unexported or sync failure.

**Screen / labels:**

- QB Unexported

**Data needed:**

- Location not connected to QuickBooks

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S17-N2
*Story 17: Keep QuickBooks bills complete and recoverable — Negative cases*

**Verbatim:**

> S17-N2: A vendor invoice not sent to QuickBooks, because the client isn’t connected or the vendor invoice is held, does not count as a successful export or silently remove unresolved work.

**Testable behaviours:**

1. An unconnected or held vendor invoice is not shown as exported.

**Screen / labels:**

- None stated.

**Data needed:**

- Held vendor invoice

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S17-E1
*Story 17: Keep QuickBooks bills complete and recoverable — Edge cases*

**Verbatim:**

> S17-E1: Napa issues invoice 123 for $300 to Calgary and a separate invoice 123 for $200 to Edmonton. After confirmation under S13-R41 and export of both, QuickBooks shows two vendor invoices numbered 123 with distinct IDs. Retrying either export, even after a lost response, preserves both IDs and amounts. The count stays at two.

**Testable behaviours:**

1. Napa invoice 123 for $300 at Calgary and 123 for $200 at Edmonton, confirmed under S13-R41: QuickBooks shows two bills numbered 123 with distinct IDs; retry keeps two. (Integration: observe in the client's QuickBooks Online company (sandbox) — not a ShopView-only check.)

**Screen / labels:**

- None stated.

**Data needed:**

- Two locations (e.g. Calgary, Edmonton) on one QuickBooks company; vendor Napa

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- Retry after lost response

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S13-R41

### S17-R7
*Story 17: Keep QuickBooks bills complete and recoverable — Error handling*

**Verbatim:**

> S17-R7: “Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported.” Keep the receipt and unresolved export visible; show the actual actionable reason in QB Unexported.

**Testable behaviours:**

1. After a receipt whose export fails: "Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported."; receipt and export problem stay visible; QB Unexported shows the reason.

**Screen / labels:**

- "Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported."

**Data needed:**

- QuickBooks location with a missing mapping

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- Export failure at save

**Unclear / conflicting:**

- Where this message shows (toast on Receive Parts? Tasks?) is not stated.

**Cross-refs:** none

### S18-R1
*Story 18: Keep Accounting Hub bills and credits aligned — Requirements*

**Verbatim:**

> S18-R1: Create one Accounting Hub bill per eligible vendor invoice at each location, for the received total (S13-R7), with the original PO references kept in ShopView. A separately invoiced carrier charge has its own payable. Keep an unposted vendor invoice under review in ShopView’s Vendor Invoices. Send one vendor invoice, with the full vendor invoice number, to Accounting Hub once all holds clear. A vendor invoice with no hold posts automatically, as today.

**Testable behaviours:**

1. Accounting Hub client: one bill per eligible vendor invoice for the received total; carrier charge has its own payable. (Integration: observe in Accounting Hub (bills/payables/journal screens).)
2. A held vendor invoice stays under review in Vendor Invoices and goes to Accounting Hub (full number) once all holds clear.
3. A vendor invoice with no hold posts automatically.

**Screen / labels:**

- Vendor Invoices

**Data needed:**

- Accounting Hub location; held and unheld vendor invoices

**"As today" / must-not-change:**

- "A vendor invoice with no hold posts automatically, as today."

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S13-R7

### S18-R2
*Story 18: Keep Accounting Hub bills and credits aligned — Requirements*

**Verbatim:**

> S18-R2: Mixed stock and job/part-sale lines post to the accounts mapped for stock and for job or part-sale cost, on one vendor invoice. Every freight line posts to the Freight account (S10-R16). Every vendor charge, including a negative one for a discount, posts to the Other Vendor Charges account (S18-R13). Internal Work Orders’ category routing applies once it is released (SV-11665). A linked credit or additional vendor invoice posts each line to the account its original line used, and a tax-only correction to the tax account the original vendor invoice used. ShopView’s vendor invoices, linked credits and additional vendor invoices are corrected only in ShopView; Accounting Hub keeps them read-only.

**Testable behaviours:**

1. Mixed stock and job lines on one vendor invoice post to the stock and job/part-sale cost accounts; freight to Freight; every vendor charge (incl. negative discount) to Other Vendor Charges; linked credit/additional invoice lines to the original line's accounts. (Integration: observe in Accounting Hub (bills/payables/journal screens).)
2. In Accounting Hub these documents are read-only.

**Screen / labels:**

- Freight
- Other Vendor Charges

**Data needed:**

- Accounting Hub location with accounts set

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S10-R16, S18-R13

### S18-R3
*Story 18: Keep Accounting Hub bills and credits aligned — Requirements*

**Verbatim:**

> S18-R3: Repeating or replaying a previously recorded action does not create another payable, stock movement or vendor invoice.

**Testable behaviours:**

1. Repeating an action (double save/replay) creates no second payable, stock movement or vendor invoice.

**Screen / labels:**

- None stated.

**Data needed:**

- Vendor invoice

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- Replay/double action

**Unclear / conflicting:**

- Replay is backend; double-click Save on Receive Parts is the manual proxy.

**Cross-refs:** none

### S18-R4
*Story 18: Keep Accounting Hub bills and credits aligned — Requirements*

**Verbatim:**

> S18-R4: Keep the original vendor invoice and each separately recorded correction distinct and traceably related. Record the correction as S13-R16 defines; a correction does not itself duplicate physical stock or supplier liability.

**Testable behaviours:**

1. A correction stays a separate, linked document; no duplicate stock or liability. (Integration: observe in Accounting Hub (bills/payables/journal screens).)

**Screen / labels:**

- None stated.

**Data needed:**

- Paid or closed-period vendor invoice with a correction

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S13-R16

### S18-R5
*Story 18: Keep Accounting Hub bills and credits aligned — Requirements*

**Verbatim:**

> S18-R5: Receipt and financial follow-up remain recoverable when accounting processing is incomplete. Do not present a missing vendor invoice as successfully posted. When a receipt with freight or a carrier invoice needs the Freight account and it isn’t set, save the receipt and vendor invoice, and the vendor invoice holds as Freight account needed (S13-R23). Staff with Accounting › Accounting settings can use Open Accounting Hub settings on that vendor invoice and return to the same vendor invoice. Only staff with See Financial Data and Vendor and order management › Create & Edit at the vendor invoice location may retry after other checks clear. Post the same vendor invoice once without repeating stock movement.

**Testable behaviours:**

1. Accounting Hub client with no Freight account: a receipt with freight saves and the vendor invoice holds as Freight account needed.
2. User with Accounting › Accounting settings sees Open Accounting Hub settings on that vendor invoice, sets the account and returns to the same vendor invoice.
3. Retry only with See Financial Data and Vendor and order management › Create & Edit at that location; posts once, no second stock movement.

**Screen / labels:**

- Freight account needed
- Open Accounting Hub settings
- Accounting › Accounting settings

**Data needed:**

- Accounting Hub location without a Freight account

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- Retry posts once

**Unclear / conflicting:**

- Where Retry appears for an Accounting Hub hold (vs the QB Unexported Retry) is not stated; is the hold cleared automatically when the account is set?

**Cross-refs:** S13-R23

### S18-R12
*Story 18: Keep Accounting Hub bills and credits aligned — Requirements*

**Verbatim:**

> S18-R12: For a QuickBooks client with no freight account mapped, save the receipt and vendor invoice and show the vendor invoice in QB Unexported with Freight Account Needed (S17-R4). Once staff with access to the QuickBooks account mappings set the freight account, Retry exports it. It doesn’t block payment.

**Testable behaviours:**

1. QuickBooks client with no freight account mapped: receipt and vendor invoice save; vendor invoice in QB Unexported with Freight Account Needed.
2. Retry before mapping: "Freight Account Needed. Set the freight account in Administration › Integrations › QuickBooks, then Retry." and nothing is sent (section 8).
3. After mapping, Retry exports it; payment not blocked.

**Screen / labels:**

- QB Unexported
- Freight Account Needed
- Administration › Integrations › QuickBooks
- Retry

**Data needed:**

- QuickBooks location without freight account

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S17-R4

### S18-R13
*Story 18: Keep Accounting Hub bills and credits aligned — Requirements*

**Verbatim:**

> S18-R13: Other Vendor Charges has an account setting beside Freight: in Accounting settings for Accounting Hub clients, and as a row in the Accounts section of Administration › Integrations › QuickBooks, after the Freight account, for QuickBooks clients. Every vendor charge posts to it. Part cost, job cost and Avg Cost don’t change.

**Testable behaviours:**

1. Accounting settings (Accounting Hub) has an Other Vendor Charges account setting beside Freight.
2. Administration › Integrations › QuickBooks › Accounts has an Other Vendor Charges row after Freight.
3. Vendor charges post to it; part cost, job cost and Avg Cost don't change.

**Screen / labels:**

- Other Vendor Charges
- Accounting settings
- Administration › Integrations › QuickBooks
- Accounts
- Avg Cost

**Data needed:**

- Accounting Hub and QuickBooks locations

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S18-R14
*Story 18: Keep Accounting Hub bills and credits aligned — Requirements*

**Verbatim:**

> S18-R14: For an Accounting Hub client, when a vendor invoice with a vendor charge needs the Other Vendor Charges account and it isn’t set, the receipt and vendor invoice save and the vendor invoice holds as Vendor charges account needed (S13-R23), with a Choose Vendor Charges Account button for staff with Accounting › Accounting settings.

**Testable behaviours:**

1. Accounting Hub client with no Other Vendor Charges account: vendor invoice with a vendor charge saves and holds as Vendor charges account needed, with Choose Vendor Charges Account for users with Accounting › Accounting settings.

**Screen / labels:**

- Vendor charges account needed
- Choose Vendor Charges Account

**Data needed:**

- Accounting Hub location without that account

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- S18-R5 uses 'Open Accounting Hub settings' for freight, S18-R14 'Choose Vendor Charges Account' — two different button styles; confirm both labels in design.

**Cross-refs:** S13-R23

### S18-R15
*Story 18: Keep Accounting Hub bills and credits aligned — Requirements*

**Verbatim:**

> S18-R15: For a QuickBooks client, when a vendor invoice with a vendor charge needs the Other Vendor Charges account and it isn’t mapped, the vendor invoice shows in QB Unexported with Vendor Charges Account Needed (S17-R4). Retry exports it once the account is mapped, as S18-R12 does for freight. It doesn’t block payment.

**Testable behaviours:**

1. QuickBooks client with no Other Vendor Charges mapping: vendor invoice in QB Unexported with Vendor Charges Account Needed; Retry exports once mapped; payment not blocked.

**Screen / labels:**

- QB Unexported
- Vendor Charges Account Needed
- Retry

**Data needed:**

- QuickBooks location without that mapping

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- No 'Retry before mapping' message is given (S18-R12 has one for freight).

**Cross-refs:** S17-R4, S18-R12

### S18-R6
*Story 18: Keep Accounting Hub bills and credits aligned — Requirements*

**Verbatim:**

> S18-R6: Existing Accounting Hub bills remain unchanged at release, including historical supplier numbers.

**Testable behaviours:**

1. Existing Accounting Hub bills unchanged after release, including supplier numbers. (Integration: observe in Accounting Hub (bills/payables/journal screens).)

**Screen / labels:**

- None stated.

**Data needed:**

- Pre-release Accounting Hub bills (staging)

**"As today" / must-not-change:**

- "remain unchanged at release"

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S18-R9
*Story 18: Keep Accounting Hub bills and credits aligned — Requirements*

**Verbatim:**

> S18-R9: A supplier credit follows the originating charge’s confirmed stock/job/freight/tax treatment and remains distinct from the original vendor invoice. Keep refundable cores separate, and do not treat core, freight or fee involvement as an automatic correction exception. Distinguish price-only value adjustments from physical-return quantity effects so each occurs once. A supplier credit posts to the same accounts as the vendor invoice lines it credits. A credit against freight posts to the Freight account and changes no line’s cost.

**Testable behaviours:**

1. A supplier credit posts to the same accounts as the lines it credits; a freight credit posts to Freight and changes no line cost. (Integration: observe in Accounting Hub (bills/payables/journal screens).)

**Screen / labels:**

- Freight

**Data needed:**

- Vendor invoice with freight; credit

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S18-R11
*Story 18: Keep Accounting Hub bills and credits aligned — Requirements*

**Verbatim:**

> S18-R11: Send each vendor invoice’s hold status to Accounting Hub when a hold is applied or cleared, including on an unposted vendor invoice, so Accounting Hub can apply S13-R33 and S13-R35. When a held vendor invoice is deleted (S13-R57) or cancelled with Not A Separate Vendor Invoice (S13-R44), tell Accounting Hub, so the vendor invoice no longer blocks its period under S13-R33. For a hold under S13-R52, send the held change’s date with the hold status. When Accounting Hub reverses a deleted vendor invoice (S13-R57), the reversing entry is dated on the vendor invoice’s own date; Delete is offered only while that period is open.

**Testable behaviours:**

1. Applying/clearing a hold sends hold status to Accounting Hub (incl. unposted). (Integration: observe in Accounting Hub (bills/payables/journal screens).)
2. Deleting a held vendor invoice or Not A Separate Vendor Invoice tells Accounting Hub; it no longer blocks the period.
3. Reversal of a deleted vendor invoice is dated on its own date; Delete offered only while that period is open.

**Screen / labels:**

- Delete Vendor Invoice
- Not A Separate Vendor Invoice

**Data needed:**

- Accounting Hub location; held vendor invoice; closed period

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S13-R33, S13-R35, S13-R44, S13-R52, S13-R57

### S18-R10
*Story 18: Keep Accounting Hub bills and credits aligned — Requirements*

**Verbatim:**

> S18-R10: Actual-cost changes update the relevant inventory/job cost/cost of sales and profitability while preserving the issued customer invoice and payment. Before posting an adjustment affecting a closed period, apply S9-R13. Do not automatically backdate, reopen a period or infer an exception from a paid or partially paid vendor invoice, core, freight or fee.

**Testable behaviours:**

1. Actual-cost change updates inventory/job cost and profitability; issued customer invoice and payment unchanged; closed period follows S9-R13.

**Screen / labels:**

- None stated.

**Data needed:**

- Invoiced work order; closed period

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** S9-R13

### S18-N1
*Story 18: Keep Accounting Hub bills and credits aligned — Negative cases*

**Verbatim:**

> S18-N1: Do not split a vendor invoice merely to route stock and job costs differently.

**Testable behaviours:**

1. A vendor invoice with stock and job lines stays one vendor invoice in Accounting Hub.

**Screen / labels:**

- None stated.

**Data needed:**

- Mixed vendor invoice

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S18-N2
*Story 18: Keep Accounting Hub bills and credits aligned — Negative cases*

**Verbatim:**

> S18-N2: Do not assume QB Unexported is Accounting Hub’s recovery screen or silently convert an accounting-processing problem into another receipt.

**Testable behaviours:**

1. An Accounting Hub client never sees QB Unexported for an Accounting Hub problem; no extra receipt is created.

**Screen / labels:**

- QB Unexported

**Data needed:**

- Accounting Hub location

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- None stated.

**Cross-refs:** none

### S18-E1
*Story 18: Keep Accounting Hub bills and credits aligned — Edge cases*

**Verbatim:**

> S18-E1: Onboarding or replay of older accounting records must preserve the same original invoice identity and total without duplicating it.

**Testable behaviours:**

1. Onboarding/replay keeps original invoice identity and total, no duplicate. (Integration: observe in Accounting Hub (bills/payables/journal screens).)

**Screen / labels:**

- None stated.

**Data needed:**

- None stated.

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Not manually reproducible; developer/automation.

**Cross-refs:** none

### S18-R7
*Story 18: Keep Accounting Hub bills and credits aligned — Error handling*

**Verbatim:**

> S18-R7: “Receipt saved. Accounting completion still needs attention.” Keep the saved receipt and outstanding financial state visible; do not show the vendor invoice as successfully posted or require receiving the parts again.

**Testable behaviours:**

1. When accounting processing is incomplete after a receipt: "Receipt saved. Accounting completion still needs attention."; receipt stays; vendor invoice not shown as posted; no re-receipt needed.

**Screen / labels:**

- "Receipt saved. Accounting completion still needs attention."

**Data needed:**

- Accounting Hub location with a missing account

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- Accounting failure after save

**Unclear / conflicting:**

- Which conditions show this message vs a hold reason (Freight account needed) is unclear.

**Cross-refs:** none

### S19-R1
*Story 19: Expose truthful vendor invoice line destinations — Requirements*

**Verbatim:**

> S19-R1: Each readable vendor invoice line identifies its current permitted destination: work order, part sale or Inventory, with the relevant job reference where applicable.

**Testable behaviours:**

1. Read a vendor invoice via the API: each line names its current destination — work order, part sale or Inventory — with job reference. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** none

### S19-R2
*Story 19: Expose truthful vendor invoice line destinations — Requirements*

**Verbatim:**

> S19-R2: Retain existing PO references on vendor invoices. This feature does not add a purchase-order endpoint. The Open API’s Purchase Orders endpoints keep creating placed POs, as today; list and view show each line’s placed state, and receiving a Draft line places it. On a vendor invoice with several POs, the existing PO fields (purchase\_order\_id and purchase\_order\_number) return the lowest PO, and a new field lists every PO. Lowest compares the sequence after the dash as a whole number, and otherwise compares the full number as text ignoring letter case, so PO I2-998 is lower than PO S2-1050. Equal sequences, such as I2-3001 and A2-3001, compare the full number as text. An Open API receive call covers one PO. A second call with the same vendor and vendor invoice number as a saved vendor invoice is refused with a message naming that vendor invoice and Continue Receiving in ShopView.

**Testable behaviours:**

1. Vendor invoice with several POs via API: purchase_order_id/purchase_order_number return the lowest PO; a new field lists all. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)
2. Lowest: I2-998 before S2-1050 (sequence as number); I2-3001 vs A2-3001 compares full text (A2-3001 lowest).
3. Open API Purchase Orders endpoints still create placed POs; list/view show each line's placed state; receiving a Draft line places it.
4. A second API receive with the same vendor and vendor invoice number as a saved one is refused with a message naming that vendor invoice and Continue Receiving in ShopView.

**Screen / labels:**

- purchase_order_id
- purchase_order_number
- Continue Receiving

**Data needed:**

- Vendor invoice across POs I2-998 and S2-1050; I2-3001 and A2-3001

**"As today" / must-not-change:**

- "keep creating placed POs, as today"

**Timing / failure:**

- Duplicate receive call refused

**Unclear / conflicting:**

- In-app a matching number is added after a confirmation (S13-R4/R10) while the API refuses — deliberate; the refusal message text is not quoted.
- Name of the 'new field' listing every PO is not given.

**Cross-refs:** none

### S19-R3
*Story 19: Expose truthful vendor invoice line destinations — Requirements*

**Verbatim:**

> S19-R3: Do not infer all destinations from a vendor invoice-wide type or an order-number letter when one invoice contains mixed destinations.

**Testable behaviours:**

1. Mixed-destination invoice: each line's destination is its own, not inferred from invoice type or order-number letter. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** none

### S19-R4
*Story 19: Expose truthful vendor invoice line destinations — Requirements*

**Verbatim:**

> S19-R4: When an original source reference is unavailable, deleted or not reliably recorded in historical data, identify it as unavailable rather than guessing a job, recreating a deleted reference or silently presenting the current destination as the original purchase. Expose a current destination only where it is reliable and permitted; the original PO/vendor invoice identity and amount remain intact.

**Testable behaviours:**

1. Historical line with an unavailable source: API marks it unavailable rather than guessing. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** none

### S19-R5
*Story 19: Expose truthful vendor invoice line destinations — Requirements*

**Verbatim:**

> S19-R5: After an authorized reassignment or correction, connected systems can read the current permitted destination while the original purchasing attribution and correction history remain separately traceable within existing access. Do not overwrite the original purchasing reference merely to show the current job. Preserve the original PO/vendor invoice identity and total, and existing customer-document and accounting locks; exposing current data does not itself authorize a financial reposting or a new purchase-order endpoint.

**Testable behaviours:**

1. After a reassignment, API reads the current destination; original attribution and correction history remain traceable. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** none

### S19-R6
*Story 19: Expose truthful vendor invoice line destinations — Requirements*

**Verbatim:**

> S19-R6: Integrators can continue to identify the permitted source of each vendor invoice line with either supported PO-numbering choice.

**Testable behaviours:**

1. Both PO-numbering choices (standard and alternate, e.g. A2-) still identify each line's source. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** none

### S19-R8
*Story 19: Expose truthful vendor invoice line destinations — Requirements*

**Verbatim:**

> S19-R8: If one vendor invoice line is split between permitted destinations, connected systems can read each current destination and its assigned quantity linked to the same original invoice line. The destination quantities reconcile to the original line quantity, with one unchanged invoice total and no duplicated purchased quantity, invoice line amount or vendor invoice. Preserve separately traceable original purchasing attribution and authorized correction history; reading the split grants no new reassignment, stock, financial or record access.

**Testable behaviours:**

1. Split line: each destination and quantity readable, quantities sum to the original; total once. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** none

### S19-R9
*Story 19: Expose truthful vendor invoice line destinations — Requirements*

**Verbatim:**

> S19-R9: Return every vendor invoice under review through the vendor invoice API list, detail and updates, with its hold status. A deleted vendor invoice, or one cancelled with Not A Separate Vendor Invoice (S13-R44), no longer appears in list or detail, and updates report it as deleted (S13-R57). Keep existing record, location and financial access rules.

**Testable behaviours:**

1. Every vendor invoice under review appears in API list/detail/updates with hold status; a deleted or Not A Separate Vendor Invoice cancelled one disappears from list/detail and updates report it deleted. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** S13-R44, S13-R57

### S19-R10
*Story 19: Expose truthful vendor invoice line destinations — Requirements*

**Verbatim:**

> S19-R10: A vendor invoice covering several POs lists every PO number, and each line keeps its destination under S19-R1.

**Testable behaviours:**

1. Vendor invoice across several POs lists every PO number; lines keep destinations. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** S19-R1

### S19-N1
*Story 19: Expose truthful vendor invoice line destinations — Negative cases*

**Verbatim:**

> S19-N1: An invoice with work-order and Inventory lines returns each line’s own destination, even when the invoice-level type says Work order.

**Testable behaviours:**

1. Invoice with work-order and Inventory lines returns each line's own destination even if type says Work order. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** none

### S19-N2
*Story 19: Expose truthful vendor invoice line destinations — Negative cases*

**Verbatim:**

> S19-N2: Apply the connected app’s existing record, financial and location access to vendor invoice list, detail and updates.

**Testable behaviours:**

1. Connected app's existing access rules apply to list/detail/updates. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** none

### S19-E1
*Story 19: Expose truthful vendor invoice line destinations — Edge cases*

**Verbatim:**

> S19-E1: An invoice mixing two work orders and stock cannot be presented as three separate copies merely to supply a single type.

**Testable behaviours:**

1. Invoice with two work orders and stock is returned once, not as three copies. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** none

### S19-E2
*Story 19: Expose truthful vendor invoice line destinations — Edge cases*

**Verbatim:**

> S19-E2: A part received against work order S2-1042 is reassigned to S2-1057 by an authorized user. Connected systems read S2-1057 as the current permitted job destination, while original S2-1042 purchasing attribution and the correction remain traceable. The original PO/vendor invoice identity and amount remain intact. This does not infer that every connected system automatically rewrites its historical financial records.

**Testable behaviours:**

1. Part received on S2-1042 reassigned to S2-1057: API shows S2-1057 as current, S2-1042 attribution traceable. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** none

### S19-E3
*Story 19: Expose truthful vendor invoice line destinations — Edge cases*

**Verbatim:**

> S19-E3: One original vendor invoice line contains 10 filters: six assigned to work order S2-1042 and four to Inventory. Connected systems can read six for that job and four for Inventory, tied to that original line. The purchased quantity is still 10 and the invoice total is counted once; the split is not two copies of the ten-filter purchase. Existing authorized movement and financial safeguards still apply.

**Testable behaviours:**

1. 10 filters split 6 to S2-1042 and 4 to Inventory: API reads 6 and 4 tied to one original line; purchased qty 10, total once. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** none

### S19-E4
*Story 19: Expose truthful vendor invoice line destinations — Edge cases*

**Verbatim:**

> S19-E4: Staff save one vendor invoice with a blank line cost, so it holds (S13-R28). The vendor invoice remains visible to permitted staff in ShopView. A connected app can read the vendor invoice with its hold status while the hold remains. After the hold clears, it sees the status change on the same vendor invoice, with the original vendor invoice number and the same PO links.

**Testable behaviours:**

1. Save a vendor invoice with a blank line cost: it holds (Line cost missing) and stays visible in ShopView; API returns it with hold status; after clearing, same invoice shows changed status with same number and PO links. (API only: observe with an Open API call (developer/automation); not runnable by a manual tester in the UI. The ShopView part is manually testable.)

**Screen / labels:**

- None stated.

**Data needed:**

- Open API access for vendor invoices (SV-14670 fields)

**"As today" / must-not-change:**

- None stated.

**Timing / failure:**

- None stated.

**Unclear / conflicting:**

- Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.

**Cross-refs:** S13-R28

### S19-R7
*Story 19: Expose truthful vendor invoice line destinations — Error handling*

**Verbatim:**

> S19-R7: “Vendor invoice information could not be loaded.” shows with a Try Again button. Return the existing readable record where available without fabricating a source; detailed external error wording follows the existing API conventions.

**Testable behaviours:**

1. When vendor invoice information fails to load: "Vendor invoice information could not be loaded." with Try Again; no fabricated source.

**Screen / labels:**

- "Vendor invoice information could not be loaded."
- Try Again

**Data needed:**

- None stated.

**"As today" / must-not-change:**

- "detailed external error wording follows the existing API conventions"

**Timing / failure:**

- Load failure + retry

**Unclear / conflicting:**

- Story 19 is 'API only' with no board, yet this message has a Try Again button — which screen shows it?

**Cross-refs:** none

---

## 3. Section 8 — User Feedback Summary (verbatim rows)

Every row states an expected on-screen message and its behaviour, so every row is an expected-behaviour source (none is "context only"). Rows are copied verbatim as `Requirement | Message | Behavior`.

Total rows: 122 — 20 for Stories 14–19, 102 for Stories 1–13 (kept here because section 8 sits in this file).

### 3a. Rows for Stories 14–19

- `| S18-R15 | Vendor Charges Account Needed | QB Unexported reason for a QuickBooks client with no Other Vendor Charges account mapped; Retry once it is mapped. |`
- `| S14-R1 | The part number can’t be edited once any of it is received. | Tooltip on the read-only part number once any of the line is received, on the Tasks Receive tab, in Receive Parts and on PO detail. |`
- `| S14-R1 | The part number can’t be edited on a cancelled line. | Tooltip on a cancelled line’s read-only part number on PO detail (a cancelled line isn’t listed on the Tasks Receive tab or in Receive Parts). |`
- `| S14-R1 | Change an inventory line’s part on PO detail. | Tooltip on an inventory line’s filled, read-only part number on the Tasks Receive tab and in Receive Parts. |`
- `| S14-R1 | The part number can’t be edited once the work order is invoiced or paid. | Tooltip on a filled, read-only part number while its work order or part sale is invoiced or paid, on the Tasks Requested, Auth To Order and Receive tabs, in Receive Parts and on PO detail. On a part sale it says “part sale”. |`
- `| S14-R1 | The part number can’t be edited once the work order is closed. | Tooltip on a read-only part number, filled or empty, while its Internal or No Charge work order is closed, on the Tasks Requested, Auth To Order and Receive tabs, in Receive Parts and on PO detail. |`
- `| S14-R1 | The description can’t be edited once the work order is invoiced or paid. | Tooltip on a read-only description while its work order or part sale is invoiced or paid, on Tasks and in Receive Parts. On a part sale it says “part sale”. On a closed Internal or No Charge work order it says “once the work order is closed”. |`
- `| S14-R6 | Confirm that these numbers identify the same part before saving the reference. | Keep the original part and transaction intact while staff verify the identity; do not merge on a number suggestion alone. Show it every time staff save a new alternate part-number link, with Cancel and Save Link. |`
- `| S14-R6 | \[number\] is already a number for this part. | Show when the alternate number is already on the part. Nothing saves. |`
- `| S14-R6 | \[number\] saved as an alternate number. Both numbers find this part; quantities stay as they are. | After Save Link. |`
- `| S14-R9 | This part number already exists. | Short text directly under the part number field, with no box. Its tooltip reads “Already used by: \[part\].”, naming the permitted conflicting part. Keep the proposed link unsaved until authorized verification/correction. Preserve receiving access and entered work under the existing matching/access rules; do not automatically merge, rename or reassign parts. |`
- `| S15-R4 | History before release may be incomplete. | Show above the history of a PO created before release. Do not invent missing events. |`
- `| S15-R9 | PO history could not be loaded. | Try Again button retries it. Keep the record visible and distinguish a load failure from an empty history. |`
- `| S15-R26 | Nothing to receive on the ticked POs. | Tooltip on the disabled Receive Selected on the Purchase Orders list, when none of the ticked POs has parts to receive. |`
- `| S16-R10 | You do not have permission to perform this action. | Keep permitted read-only context and show breadcrumbs back to the page staff came from (S15-R27); do not apply any part of the denied change. |`
- `| S17-R7 | Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported. | Keep the receipt and unresolved export visible; show the actual actionable reason in QB Unexported. |`
- `| S17-R4 | Vendor invoice \[number\] was sent to QuickBooks. | After a successful Retry. |`
- `| S18-R7 | Receipt saved. Accounting completion still needs attention. | Keep the saved receipt and outstanding financial state visible; do not show the vendor invoice as successfully posted or require receiving the parts again. |`
- `| S18-R12 | Freight Account Needed. Set the freight account in Administration › Integrations › QuickBooks, then Retry. | Show when Retry runs on a vendor invoice in QB Unexported with Freight Account Needed before the freight account is set. Nothing is sent. |`
- `| S19-R7 | Vendor invoice information could not be loaded. | Try Again button retries it. Return the existing readable record where available without fabricating a source; detailed external error wording follows the existing API conventions. |`

### 3b. Rows for Stories 1–13 (in file order)

- `| S1-R8 | Parts could not be loaded. | Try Again button retries it. Keep the active location and filters; Try Again reloads the parts. Leave existing visible data identified as not refreshed. |`
- `| S1-N2 | No parts match your search. | Show with Clear Search. An empty worklist is not shown as a loading failure. |`
- `| S1-R21 | Couldn’t save. | Try Again button retries it. Show when a row’s Save on Tasks fails. Keep the typed values on the row. |`
- `| S1-R21 | Still needed: \[fields\]. | Tooltip on a row’s disabled Save while the row lacks a required field. It names the missing fields from Description, Qty and, on the Requested tab, Sell Price, for example “Still needed: Sell Price.” |`
- `| S1-R21 | Still needed on \[N\] parts: \[fields\]. | Tooltip on the Requested tab bar’s disabled Save while a ticked row lacks a required field. It counts those parts and names the missing fields. |`
- `| S1-R21 | No changes to save. | Tooltip on a row’s disabled Save while nothing on the row has changed. |`
- `| S2-R31 | Use the bar above for the ticked parts. | Tooltip on a row’s disabled Order or Receive button while two or more parts are ticked. |`
- `| S1-R25 | Choose a vendor for every ticked part first. | Show as the tooltip on Order while a ticked part shows Vendor Missing. |`
- `| S1-R48 | \[part number\] already exists at this location. | Show when + Add Part with Destination Inventory gets a part number already used at this location. Nothing is added. |`
- `| S1-R48 | Enter a part number for the Inventory part. | Show when + Add Part with Destination Inventory has no part number. Nothing is added. |`
- `| S1-R48 | Added \[part\] to Inventory. | After + Add Part with Destination Inventory. |`
- `| S1-R48 | Which line is this part for? | Title of the dialog when the chosen work order has more than one line. It says “\[work order\] has \[N\] lines. Choose the line this part goes on.”, lists the lines and has Cancel and Add Part. Add Part is disabled until a line is chosen. |`
- `| S2-R20 | Choose a vendor for every ticked part first. | Show as the tooltip on the Inventory tab’s Order while a ticked part shows Vendor Missing; staff choose the vendor with Assign Vendor on its row (S2-R20). |`
- `| S2-R20 | No inventory parts need ordering. Parts show here when on hand plus on order is at or below Min and an order quantity of at least 1 is suggested. | Show on the Inventory tab when no part is listed. |`
- `| S6-R15 | Choose a vendor for this PO first. | Tooltip on the disabled Receive, on PO detail and the Purchase Orders list, for an inventory PO with no vendor. |`
- `| S13-R16 | This vendor invoice is paid or in a closed period. A change to its total is saved as a linked credit or additional vendor invoice; the original vendor invoice stays as it is. | Yellow alert, full width at the top of the vendor invoice page below the title, while staff edit a paid vendor invoice, or one in a closed period. The S13-R67 alert sits below it. |`
- `| S13-R16 | The correction could not be saved. Your entries are kept. | Try Again button retries it. Save Vendor Invoice or Save Correction fails while staff edit the vendor invoice page. |`
- `| S13-R16 | Correction \[number\] saved. | After Save Correction saves a linked credit or additional vendor invoice. |`
- `| S13-R16 | Vendor Invoice \[invoice number\] saved. | After Save Vendor Invoice on the vendor invoice page, which creates no linked document. |`
- `| S13-R16 | Enter the tax. | Edit Vendor Invoice, when the tax is blank. |`
- `| S13-R57 | Delete vendor invoice \[number\]? Its parts go back to Receive, and the stock they added comes off. Job costs come off too, except on an invoiced, paid or closed job. | Confirmation before Delete Vendor Invoice, with Cancel and Delete Vendor Invoice. |`
- `| S13-R57 | Vendor Invoice \[number\] deleted. | After Delete Vendor Invoice succeeds. |`
- `| S13-R57 | The vendor invoice could not be deleted. | Try Again button retries it. Delete Vendor Invoice fails. |`
- `| S13-R57 | This vendor invoice is posted. It is deleted in QuickBooks or reversed in Accounting Hub. | Added to the Delete Vendor Invoice confirmation on a vendor invoice already sent to accounting. |`
- `| S13-R57 | Vendor Invoice \[number\] deleted. Needs Freight Review: Work order \[number\] keeps its customer Freight of \[amount\]; the vendor freight left on it is \[amount\], a difference of \[amount\]. | After Delete Vendor Invoice when its freight was charged to an invoiced or paid job. A part sale reads “Part sale \[number\]”. The job’s Audit Log records the same. |`
- `| S13-R64 | This vendor invoice is paid in QuickBooks. Remove the payment in QuickBooks first, then try again. | Delete, or an in-place change to the total (S13-R61), on a vendor invoice QuickBooks shows as paid. Nothing changes. |`
- `| S13-R64 | This vendor invoice is in a period closed in QuickBooks. Ask your accountant to reopen it, then try again. | Delete, or an in-place change to the total (S13-R61), when QuickBooks’ closing date covers the vendor invoice date. Nothing changes. |`
- `| S13-R64 | QuickBooks couldn’t be reached. Nothing was changed. | Try Again button retries it. The QuickBooks check before a delete or an in-place change to the total can’t run. Nothing changes. |`
- `| S8-R17 | The part sale is Approved. Complete it first, then Create Invoice. | Shown when staff choose Create Invoice on an Approved part sale. A Complete button shows while the sale is Approved. |`
- `| S8-R17 | Customer invoice created. Parts still on order can be received on the PO: stock and the vendor invoice update, and the sale’s customer prices do not change. | Show on the part sale once it is invoiced with parts still on order. |`
- `| S9-R13 | The correction could not be confirmed. | Try Again button retries it. Confirm Correction fails. |`
- `| S9-R13 | The correction could not be discarded. | Try Again button retries it. Discard Correction fails. |`
- `| S9-R13 | Discard this correction? The vendor invoice goes back to how it was before the correction. | Confirmation before Discard Correction, with Cancel and Discard Correction. |`
- `| S13-R16 | Change a quantity, a unit cost, the tax, the invoice number, the invoice date, a part number or a description first. | Save Vendor Invoice with nothing changed on the vendor invoice page. |`
- `| S13-R16 | Enter the tax as a number. | Edit Vendor Invoice, when the tax isn’t a number. |`
- `| S13-R16 | Enter the quantity and cost as numbers. | Edit Vendor Invoice, when a quantity or cost isn’t a number. Nothing saves. |`
- `| S13-R16 | Tax can’t be below $0.00. | Show in Edit Vendor Invoice when staff type a tax below $0.00. Nothing saves. |`
- `| S13-R53 | Closed period correction waiting for confirmation | Hold reason on a correction dated in the first open period (S9-R13). |`
- `| S2-R10 | The purchase order could not be saved. Your entries are kept. | A toast with a Try Again button. Keep selection, quantities and entered costs so staff can correct or retry without creating another order. |`
- `| S2-R15 | \[Part\] was ordered by \[name\] at \[time\]. Untick it to continue. | Show on each part ordered by someone else since the list loaded. Nothing is ordered until staff untick it; the other parts stay ticked. |`
- `| S2-N4 | Enter an order quantity for \[part\]. | Show when Order on the Inventory tab includes a part with a blank or 0 order quantity. Nothing is ordered. |`
- `| S2-R29 | Parts can’t be added to an invoiced or paid work order or part sale. | Tooltip on PO detail’s disabled Add Part when the PO’s work order or part sale is invoiced or paid. |`
- `| S3-R8 | The PO number could not be reserved. | Try Again button retries it. Do not show the preview as an assigned reference or create two POs when staff retry. |`
- `| S3-R9 | The PO could not be emailed. | Try Again button retries it. Keep the PO and its placement state; record only the actual send outcome, not a fabricated successful email. |`
- `| S3-R14 | Save now and add the details later? PO \[PO number\] is saved as a Draft. It shows in Drafts on Tasks until it has a vendor, parts and a destination for each part. Cancel, Save as Draft. | Confirm over the New Purchase Order modal when Save & Close has no vendor, no parts or a part with no destination. Cancel returns to the modal with the entries kept; Save as Draft saves the Draft PO. |`
- `| S3-R14 | Saved PO \[PO number\] as a Draft. | After Save as Draft in the S3-R14 confirm. On Tasks it is a toast (S1-R36). |`
- `| S3-R14 | Saved PO \[PO number\] as ordered with \[vendor\]. | After Save & Close saves a placed PO. On Tasks it is a toast (S1-R36). |`
- `| S3-R15 | Drafts (\[N\]) | Secondary button in the Tasks toolbar while any PO is a draft; hidden when none is. It opens the Drafts modal. |`
- `| S4-R10 | Placement could not be confirmed. Check the PO and try again. | Retain the last confirmed state; do not show Ordered until the action succeeds. |`
- `| S4-R12 | Choose a vendor before ordering this PO. | Show beside the disabled Order on a Draft PO with no vendor. Keep the reserved number, entries and Draft state. This validation does not prevent saving the vendorless draft. |`
- `| S4-R13 | Parts Missing | Flag on a reserved PO marked Placed after a phone order, on PO detail and in the Tasks Drafts modal (S3-R15), until staff complete the original order’s details with Order Details Complete (S4-R14). |`
- `| S5-R20 | This part is on PO \[number\], ordered from \[vendor\]. Deleting it removes its PO line, and the PO too if nothing else is left on it. Are you sure you want to delete this part? | Confirmation before deleting a part on a placed vendor order from a work order or part sale, with Cancel and Delete. |`
- `| S5-R20 | This line has parts on a placed vendor order. Deleting it removes their PO lines, and any PO left with nothing on it. Are you sure you want to delete this line? This cannot be undone. | Confirmation before deleting a work-order line with such parts, in place of today’s line confirmation, with Cancel and Delete. On a line with inspections, today’s inspection sentence follows the PO sentence. |`
- `| S5-R10 | The change could not be saved. Your entries are kept. | Try Again button retries it. Keep the last committed purchase and job records; do not report cancellation or undo as completed on failure. |`
- `| S5-R13 | \[N\] unreceived lines will be removed. Received lines and their vendor invoices stay. For example, “2 unreceived lines will be removed. Received lines and their vendor invoices stay.” (“1 unreceived line will be removed.” for one line) | Delete PO confirmation on PO detail, with Cancel and Delete PO (red). Cancel changes nothing. A failed delete shows S5-R10 and keeps the PO. |`
- `| S5-R25 | Removed \[part\] from this PO. It is back in Auth To Order. | After Remove Item. “It is back in Auth To Order.” shows only for a work-order or part-sale part. With Require Ordering Parts off, it reads “It is back in Receive.” On a line still awaiting approval, it reads “It is back in Requested.” when the part goes to the Requested tab, and has no second sentence when the part becomes Quoted. |`
- `| S5-N5 | Some ticked parts can’t go back: their vendor order has received parts. Cancel them on the PO instead. | Show as the tooltip on the disabled Undo Placement while a ticked part’s vendor order has received parts. Nothing changes. Show the second sentence only to staff with Vendor and order management › Delete. |`
- `| S5-R19 | You don’t have permission to undo some ticked parts. | Show as the tooltip on Undo Placement while staff can’t undo every ticked part. |`
- `| S5-N6 | Parts that reached the Receive tab on approval can’t be undone. | Show as the tooltip on Undo Placement while a ticked part reached the Receive tab by approval alone. When several apply, show only the first: S5-N6, then S5-R19, then S5-N5. |`
- `| S5-R6 | The job still needs these \[N\] | Tick box in the Cancel confirmation on a work-order or part-sale line, ticked by default. Ticked and locked on an invoiced, paid or closed job. |`
- `| S6-R10 | Receipt saved | After a successful save from Tasks, show the message on the refreshed list. Include the vendor invoice link only for staff with access to the vendor invoice. |`
- `| S6-E2 | This receipt no longer matches the vendor or location you started from. | Staff resolve it before saving; the parts are not reassigned silently. |`
- `| S6-R25 | POs on invoice \[number\] have different invoice dates. Make them match. | Show on the bulk receive page when POs from one vendor with the same invoice number have different Invoice dates. Nothing saves for that invoice; other invoices still save. |`
- `| S6-R11 | The receipt could not be saved. Your entries are kept. | A toast with a Try Again button. Preserve entered quantities, matches and invoice details. If availability changes, offer Refresh. Show the latest permitted details and keep what staff entered so they can review the changes before saving. Refresh does not save the receipt. |`
- `| S6-R19 | Check this against the total on the vendor invoice. | Show in grey under Total on Receive Parts. It is a reminder only: nothing is held (S6-R19). |`
- `| S6-R25 | Change vendor? What you entered for \[vendor\] will be cleared. | Confirm in Receive Parts on a PO with parts from more than one vendor (S6-R25), when staff choose another of its vendors after entering a quantity, cost, invoice number, tax, freight or total. Cancel keeps the vendor and the entries; Change Vendor clears them. |`
- `| S10-R3 | The carrier invoice could not be saved. Your entries are kept. | Try Again button retries it. Keep the carrier entries, and the open parts receipt if there is one. No carrier payable is created. |`
- `| S10-R3 | Vendor invoice \[number\] from \[carrier\] is already saved. Correct the number. | Show in the Record Carrier Invoice box when the S13-R4 duplicate check finds the number. Nothing saves. |`
- `| S11-R20 | Freight not added to \[job\]: it’s invoiced. | Show after the receipt saves, once for each covered job that can’t be edited. The receipt and its freight split are saved. |`
- `| S10-R1 | Enter the freight as a number. | Show on Receive Parts when the freight amount isn’t a number or is below $0.00. Nothing saves. |`
- `| S11-R25 | Enter the freight as an amount greater than $0.00. To remove it, use Delete line. | Show in Edit Freight on the work order when the amount is blank, isn’t a number, or is $0.00 or less. Nothing saves. |`
- `| S11-R25 | Freight changed to \[amount\]. | After Save in Edit Freight changes the amount. |`
- `| S11-R25 | Freight is now taxable. · Freight is now not taxable. | After Save in Edit Freight changes only Taxable. |`
- `| S11-R25 | Freight line removed. | After Delete line removes the Freight line. |`
- `| S11-R22 | Map a Freight or Fee item in QuickBooks settings to charge freight to customers. | Tooltip on the disabled Charge freight to customers, for a QuickBooks client with neither a Freight item nor a Fee Item mapped. |`
- `| S13-R10 | “Add to vendor invoice \[number\]?” · “Vendor invoice \[number\] from \[vendor\] already exists. These parts will be added to it.” | Confirmation when a receipt matches a saved vendor invoice under S13-R4, with Cancel and Add to Vendor Invoice. |`
- `| S13-R10 | “Vendor invoice already exists” · “Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number.” | Show directly under Vendor Invoice # when S13-R72 blocks the save. Include the Open existing invoice link only for staff who can open that vendor invoice. From the saved invoice’s page, the breadcrumbs lead back to Receive Parts, with the unsaved receipt restored for correction (S15-R27). |`
- `| S13-R10 | Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number. | Tooltip on the disabled Receive Parts button while an S13-R72 block stands. |`
- `| S13-R10 | Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number. | Show on the bulk receive page when S13-R72 blocks a vendor invoice number. Nothing saves. |`
- `| S13-R11 | This invoice changed. Refresh to see the latest details. Your entries will be kept. | Yellow alert, full width under the page title, with Refresh. Preserve unsaved entries, identify the changed record and prevent a duplicate or stale save. |`
- `| S13-R19 | This vendor invoice number is already used at another location. | Save the receipt and stock, and hold the vendor invoice under S13-R23 until an authorized staff member confirms a separate supplier document or this location’s share (S13-R41, S13-R42), staff with the S13-R41 permissions correct a mistyped number, or the duplicate vendor invoice is deleted (S13-R57). Not A Separate Vendor Invoice cancels the held vendor invoice (S13-R44). Keep restricted vendor invoice details hidden. |`
- `| S13-R19 | Invoice number \[number\] is already recorded for \[vendor\]. Enter a different number. | Show when Save Number in Correct Number gets a number that vendor already has. Nothing saves. |`
- `| S13-R41 | Confirmed separate documents for invoice \[number\]. The hold from the other location is cleared. | After Confirm Separate Documents. |`
- `| S13-R63 | Confirm Separate Documents · Correct Number | Next-step buttons on a vendor invoice held for a duplicate number at another location, for staff with the S13-R41 permissions (S13-R19). |`
- `| S13-N4 | Some parts on this receipt are invoiced or used. Correct the invoice number, or delete the duplicate vendor invoice. | Show in place of Not A Separate Vendor Invoice when S13-N4 blocks it. A corrected number (S13-R19) clears the hold; Delete Vendor Invoice (S13-R57) removes the vendor invoice. |`
- `| S13-R39 | $\[recorded\] of $\[printed total\] already recorded, for example “$340 of $500 already recorded” | Show on a location-share vendor invoice held because the shares exceed the printed total. Vendor invoices already recorded keep their status. |`
- `| S13-R53 | Over the printed total | Hold reason while location shares exceed the printed total (S13-R39). |`
- `| S13-R53 | Duplicate invoice number waiting for confirmation | Hold reason while a duplicate at another location awaits confirmation (S13-R19). |`
- `| S13-R53 | Line cost missing | Hold reason while a line cost is missing (S13-R28). |`
- `| S13-R70 | Cost missing | Amber hint under a blank cost box on Receive, the bulk receive page and Edit Vendor Invoice. It doesn’t block saving. |`
- `| S13-R53 | Freight account needed | Hold reason while an Accounting Hub client has no Freight account set (S18-R5). |`
- `| S13-R53 | Vendor charges account needed | Hold reason while an Accounting Hub client has a vendor charge with no Other Vendor Charges account set (S18-R14); next step Choose Vendor Charges Account (S13-R63). |`
- `| S9-R1 | Updating the cost also updates the sell price to keep the margin. | Today’s notice after a cost edit on a work-order or part-sale line in Receive Parts and on the bulk receive page, unchanged until Tiered Pricing is released. |`
- `| S9-R2 | Updating the cost also updates the sell price. | Replaces the notice above from Tiered Pricing’s release (Tiered Pricing TP-S11-R15). |`
- `| S9-R32 | Updating the cost updates the part’s Avg Cost and its sell price from the pricing matrix. | Notice after a cost edit on an inventory line in Receive Parts and on the bulk receive page. |`
- `| S9-R32 | Updating the cost updates the part’s Avg Cost. | The same notice on an inventory line whose part has a Fixed Sell Price. |`
- `| S9-R30 | The cost of part \[part number\] can't be changed because its work order is invoiced or paid. Reload the page and try again. | Today’s message, unchanged. Shown when a receipt would change a filled cost on an invoiced or paid service work order, for example after the work order is invoiced while Receive is open. Nothing in the receipt saves. |`
- `| S13-R32 | This can't be saved because \[month year\] is closed in Accounting. Choose a date in an open period, or ask your accounting administrator to reopen \[month year\]. | Nothing saves. Keep the entries on screen. |`
- `| S13-R3 | Vendor invoice number can be at most 100 characters. | Keep the entries and let staff correct the number. |`
- `| S13-R67 | Saving sends the updated vendor invoice to QuickBooks. | Blue alert in Edit Vendor Invoice when the save edits the vendor invoice in place (S13-R61), or changes only its number, date or descriptions. An Accounting Hub shop sees “to Accounting Hub”. |`
- `| S13-R67 | Saving creates vendor credit \[number\] and sends it to QuickBooks. | Blue alert in Edit Vendor Invoice when the change lowers the total of a paid or closed-period vendor invoice (S13-R16), for example 88150-C1. An Accounting Hub shop sees “to Accounting Hub”. |`
- `| S13-R67 | Saving creates additional vendor invoice \[number\] and sends it to QuickBooks. | Blue alert in Edit Vendor Invoice when the change raises the total of a paid or closed-period vendor invoice (S13-R16), for example 88150-A1. An Accounting Hub shop sees “to Accounting Hub”. |`

### 3c. Notes on section 8 for Stories 14–19

- Section 8 adds messages that the story text does not carry: S14-R6 "\[number\] is already a number for this part." and "\[number\] saved as an alternate number. Both numbers find this part; quantities stay as they are."; S17-R4 "Vendor invoice \[number\] was sent to QuickBooks."; S18-R12 "Freight Account Needed. Set the freight account in Administration › Integrations › QuickBooks, then Retry."; S18-R15 reason "Vendor Charges Account Needed".
- S14-R1 rows are listed "in the order they apply" (change log v0.95): received → cancelled → inventory line (change on PO detail) → invoiced or paid → closed; plus the description tooltip.
- Case difference by system: Accounting Hub hold reason "Freight account needed" / "Vendor charges account needed" (S13-R53 rows) vs QuickBooks QB Unexported reason "Freight Account Needed" / "Vendor Charges Account Needed" (S18-R12, S18-R15). Deliberate per system or a wording slip — candidate PO question.

---

## 4. Section 9 — Change Log

The Date column is **empty in every row** of the source; dates appear only inside the Change/Notes text. Every entry is reproduced verbatim below (version order as in the file), followed by my analysis of what was removed or reversed.

Entries: 98.

### 4a. All entries, verbatim (`Date | Reporter | Change | Notes`)

- **v0.1 to v0.3.** — `|  | Ammar Mughamis | v0.1 to v0.3. First draft, titled "Add and Receive Stock from the Inventory Page": the Inventory page has no way to add stock, and the purchase order route takes about ten clicks across four screens. Widened after a grill to cover stock nobody bought (leftover and donor parts), with a workaround, job and goal for it. Created in Confluence as a draft in the PM space. | Drafted from  with write-a-prd, then grilled with pm-prd-review. |`
- **v0.4.** — `|  | Ammar Mughamis | v0.4. Fixes from an adversarial review: founder and churn wording, last cost on file with no vendor bill, parts staff defined (often the owner in a small shop). FoxyDB evidence added: purchase orders for stock received within minutes of being created, quantities raised by hand, new locations with no stock, parts below zero. Moved to the personal space and published for Gate 1. | Adversarial review; FoxyDB access from Stefan Mitrovic. |`
- **v0.5.** — `|  | Ammar Mughamis | v0.5. Retitled "Fast, Flexible Purchase Orders and Inventory Receiving". Scope widened from receiving stock to the whole purchase order and receiving flow, which is rigid and slow and needs to be flexible and fast; stock trust became a second, speculated problem. Stock nobody bought dropped. Jobs rewritten around receiving, with a new job for creating one purchase order on the phone with a vendor. Goals rewritten: intuitive, details entered once, one purchase order across work orders, part sales and stock, fewer CS and Support requests, tracking hand raises and negative stock. | Gate 1 review with Sasha Grosman on : approved in principle, revise and resubmit. "One work order, one purchase order" is a hard rule that should be broken. Leftover and donor parts are covered by Chris Ward's spec. |`
- **v0.6.** — `|  | Ammar Mughamis | v0.6. Retitled "Fast, Flexible Purchase Orders and Receiving"; epic set to PRD-27. Inventory page located as Parts \> Inventory. Added one vendor invoice across several work orders, and that this PRD does not set out to fix stock trust directly. New workaround: receive everything on one work order, then move the parts (moving a received part checked on staging). First job now checks against the purchase order or the vendor invoice in hand. New job and goal: receive one vendor invoice under the vendor's own number. FoxyDB re-run: 251 of 291 locations, correcting 283 of 290 (that was the two-hour count). | Peer review from Matt Barge, . Meeting with Chris Ward and Milos, , after which "Inventory" was dropped from the title and the Inventory page's location added. |`
- **v0.7.** — `|  | Ammar Mughamis | v0.7. Withdrew the claim that quantities are raised by hand "about twice as often" as stock is received on a purchase order: it compared per-part raises with per-invoice receipts. Replaced with plain counts (49,049 at 471 locations, about two thirds from zero). Five clarity fixes. | Re-check before the Gate 1 re-read. Made clearer, not shorter. |`
- **v0.8.** — `|  | Ammar Mughamis | v0.8. Business case restructured: the problem in two sentences, examples as bullets, then what we need, then the numbers under Why it matters. "Most" corrected to "at least half". New workaround: adding -1, -2, -3 to vendor invoice numbers (about 1,070 numbers at 218 of 563 locations, FoxyDB). SV-10030 no longer cited. Jobs and goals unchanged. | Gate 1 re-read with Sasha Grosman and Mathieu Lachapelle. Related tickets left for the design phase. |`
- **v0.9.** — `|  | Ammar Mughamis | v0.9. Step 1 approved and locked. Section 4 (Key Decisions) added, with three open questions from peer review. | Approved by Sasha Grosman (design authority), with final approval from Mathieu Lachapelle. |`
- **v0.10.** — `|  | Ammar Mughamis | v0.10. Section 2 (Feature Overview) drafted, with out of scope. Section 4: key decisions recorded, proposed decisions and open questions for the design authority, engineering notes. Section 5 (Terminology) added. | Drafted from the PM's ideas; evidence from FoxyDB (90 days), customer calls, vendor account forms and code checks in core and AccountingHub. Not yet grilled, battle-tested or reviewed. |`
- **v0.11.** — `|  | Ammar Mughamis | v0.11. Sections 2, 4 and 5 rewritten shorter and in plainer language; "Rejected" relabelled "Declined". No decisions changed. Job 6 (an API user can tell each part's source: work order, part sale or inventory) and its goal added, with a matching feature bullet and engineering note. Reasons added to the two exclusions. Open questions for the design authority taken out of section 4, to go on the Review Decisions page. | Readability pass before sharing with the design authority. Job 6 requested by Sasha Grosman (design authority) on Slack, . |`
- **v0.12.** — `|  | Ammar Mughamis | v0.12. Answers to the model pre-review (R3), point by point. Section 2: one vendor per purchase order; a purchase order takes parts until it's placed with the vendor; short deliveries, backorders and cancelled parts; one-step receive for parts already in hand; an arrival marker on work orders and part sales; full purchase order history; several purchase orders received under one vendor invoice; part sales stay on their own Part Sales page instead of the work order list; new Integration behavior, On release and Out of scope parts. Section 4: open questions taken out (numbering is now two proposed decisions); Declined lines added where they were missing, and precedents cited; new decisions on one vendor per purchase order, the arrival marker, one bill per vendor invoice, upcoming jobs, history, release and permissions. Engineering notes moved to the technical design notes. Section 5: wording matched to the app (receive, PO number, part sale), plus Stock, the arrival marker, the not-arrived list and a vocabulary line. | Model pre-review R3 on the Review Decisions page, . App behaviour checked against the released code (v26.43.0) and AccountingHub. 27 related open tickets linked to PRD-27. |`
- **v0.13.** — `|  | Ammar Mughamis | v0.13. Sections 2, 4 and 5 incorporate the grill answers so far: master Parts page in scope; optional supplier freight treatment and customer charging; per-line receiving and destinations; overdue flags; arrived parts needing placement; packing-slip receiving replacing Receive later; invoice numbers per vendor at each location; vendor-invoice-line API scope; Add to PO and empty-source-PO handling; one vendor per PO retained after sizing. Clarified that receiving several purchase orders on one invoice preserves the purchase orders. Linked the direction prototype and the deferred Part Lifecycle and invoice-capture work. Numbering proposals and remaining decisions carried into the separate questions handoff. Sections 1 and 3 unchanged. | Direction draft, not Gate 2 or final design approval. Grill, battle-tests and detailed requirements remain incomplete. |`
- **v0.18.** — `|  | Ammar Mughamis | v0.18. Requirements updated after the December 1 and 2 checks (QA, financial, Build Standards, PM review, cross-feature, handoff, Milan recheck, red team): Maria’s accounting answers; location shares of one invoice; Billed Quantity; approval limits and the new Vendor Bills — Approve & Post permission; unpaid bills edited as today; repricing at receipt as Tiered Pricing does, for work orders created from release day; freight recovery capped at the full shared charge; hold status sent to Accounting Hub; success measures. Key Decisions cut to two; the rest moved to the review decisions. Proposed Business Case, Jobs and Goals updated in the Feature Overview expand. Assumptions section added. 402 requirements. | Gate 1 wording unchanged pending the December 3 design review. Not final design or Gate 3 approval. |`
- **v0.19.** — `|  | Ammar Mughamis | v0.19. Fixes from Milan’s PRD review of v26: unpaid-bill edits name Billed and Received Quantity, a partially paid bill counts as paid, and any change on a bill held for a mismatch follows S13-R30 (S9-R18, S13-R16); vendor invoice numbers up to 100 characters in ShopView (S13-R3); PO delete roles (S16-R2); Awaiting stays on the work order (Terminology); Internal Work Orders cited (S9-R1); a duplicate-number receipt saves stock and holds the bill (S13-R19, S13-R23); permissions named (S11-R17, S18-R5); ETA entry (S15-R12); QuickBooks freight mapping (S10-R6); release notes for new Receive access (S16-E1). | Design approval and Gate 1 sign-off remain for the December 3 design review. |`
- **v0.20.** — `|  | Ammar Mughamis | v0.20. Freight on a new receipt starts collapsed under Add freight +, directly below the parts list; staff can save a receipt with no freight without opening it (S10-R1, S11-R1). Follows Fabian’s suggestion. | Design approval and Gate 1 sign-off remain for the December 3 design review. |`
- **v0.21.** — `|  | Ammar Mughamis | v0.21. Fixes from the final check (QA, financial, red team, Build Standards, PM review, Milan’s review of v28, cross-feature, prototype). Ammar’s decisions: an unpaid-bill edit reruns the vendor-total comparison and holds on a mismatch (S9-R22); confirming separate vendor documents needs Vendor Bills — Approve & Post (S13-R41); a cost edit before invoicing reprices as receipt did (S9-R24); the Add freight to work order action name is removed. A duplicate number at another location saves and holds the bill, with a number correction and a “Not a separate bill” outcome (S13-R18, S13-R19, S13-R44). The QuickBooks freight mapping and basis are new (S10-R6). Story 19 needs a new API ticket. Long rules split; 411 requirements. | Design approval and Gate 1 sign-off remain for the December 3 design review. |`
- **v0.22.** — `|  | Ammar Mughamis | v0.22. Fixes from the full rerun (Milan’s review of v30, Sasha’s PM review and seams, Matt Barge’s Build Standards, pipeline gates and red-team reviewer, QA, financial, cross-feature, prototype). A corrected cost no longer reprices the line, matching Tiered Pricing S11-R10 (S9-R24). “Not a separate bill” returns PO lines to Waiting to Receive and reverts receipt effects unless invoiced or the stock was used (S13-R44, S13-R49, S13-R50). Correcting a duplicate invoice number needs the S13-R41 permissions; staff can correct their own unpaid-bill edit until the totals match; the printed total on a location share is stored and read-only; a vendor-total change counts its difference toward the approval limit. The QuickBooks freight setting sits under Administration › Integrations › QuickBooks (S10-R6). Usability test and contributor reviews waived until the design rework (Assumptions). 423 requirements. | Design approval and Gate 1 sign-off remain for the December 3 design review. |`
- **v0.23.** — `|  | Ammar Mughamis | v0.23. Story 18 notes that Engineering builds the Accounting Hub changes for held bills (S13-R35) and hold status (S18-R11) as part of this feature. S13-R38: a later receipt of billed backordered parts uses its receipt date, in the receiving location’s time zone, as the business date for the closed-period check, as Fiscal Period Closure allows. | Design approval and Gate 1 sign-off remain for the December 3 design review. |`
- **v0.24.** — `|  | Ammar Mughamis | v0.24. Milan’s review of v34: when no one else holds the permissions, a user with the Admin role and access at both locations can confirm separate documents, correct the number or choose Not a separate bill (S13-R46). The older Accept Delivery screen is retired at release and its address opens Receive Parts (S13-R51, S13-R3). | Design approval remains for the December 3 design review. |`
- **v0.25.** — `|  | Ammar Mughamis | v0.25. S5-N3 now carries the S16-R2 exception: removing an unplaced part from its work-order PO doesn’t need Delete (S16-R4). | Design approval remains for the December 3 design review. |`
- **v0.26.** — `|  | Ammar Mughamis | v0.26. S13-R52: a posted bill held after an unpaid edit keeps its posted amount in Unpaid, blocks payment until the hold clears, and blocks only the open period its change will be dated in. | Design approval remains for the December 3 design review. |`
- **v0.27.** — `|  | Ammar Mughamis | v0.27. Milan’s review of v37. Rollout: staging QA, no shop pilot, one release day for every shop (§6). Receiving keeps the margin as today, with no Tiered Pricing prerequisite (S9-R1). A $0 approval limit is a deliberate no (S16-R16, S16-R18). Withdrawing and rejecting a pending correction (S9-R27, S9-R28). Parts settings permission for PO numbering (S3-R12). Anyone entering customer freight can raise it to the cap (S11-R15). Approve & Post grant in Accounting Hub (S16-R17). Not a separate bill is blocked for the whole receipt (S13-N4, S13-R50). Held bills list their reasons (S13-R53). PO history follows PO access; part history uses View Part History (S16-R13). The marker uses the Waiting On Parts column (S12-R9). Wording fixes: §2, S1-R1, S2-R4, S9-R12, S9-R19, S9-R25, S13-R33, S13-R46, S16-E2. | Design approval and Maria’s accounting answers remain open. |`
- **v0.28.** — `|  | Ammar Mughamis | v0.28. Fabian and Mat’s December 3 design review and Ammar’s decisions. Release: first release of 2027 (§6). Tasks: newest-first sort control, approved lines always in Ready to Order, editing in place in Needs Quote, an optional assignee from parts staff (S1-R10, S1-R20–R23, S1-N3). Ordering: Mark as ordered with no review screen; ETA optional (S2-R14–R17). Receiving uses the existing receive screen with today’s column names; Billed Quantity, the destination column and damaged parts are removed (S6-R25–R28, S7-R16). A price change at receipt shows the new prices to apply or keep (S9-R1, S9-R16). The Vendor Bills — Approve & Post permission and approval limits are removed; the existing See Financial Data and Create & Edit pair applies. Freight is split evenly or not split; one Charge freight to customers checkbox; carrier bills are received like any vendor bill (S10, S11). Continue Receiving on an unpaid bill (S13-R4); the first suggested price includes the freight share (S9-R2); + Add part in Receive (S6-R7, S10-R1); part numbers edited in place (S14-R1). Billed-backorder rules removed (Story 13). | Design approval pending the next review with Fabian and Mat. |`
- **v0.29.** — `|  | Ammar Mughamis | v0.29. Design links point to the V2 working design and its boards (header and every story). Tasks and Unowned Vendor Follow-up sit under Supply Chain (S1-R1, S7-R15). Wrong-shop follow-up entries show in Unowned Vendor Follow-up, not on Tasks (S7-R4, S7-E4). Parts staff is a fourth switch in Edit Staff Member (S1-R23). New list columns: Inventory On order, On draft PO and Order quantity (S2-R9); Vendor Invoices Status and Why it is held (S13-R53); Purchase orders Follow-up and ETA (S15-R2). Assumptions board references updated to V2. | Ammar’s December 4 decisions on the V2 build. Design approval pending the next review with Fabian and Mat. |`
- **v0.30.** — `|  | Ammar Mughamis | v0.30. Milan’s December 4 review of v0.29. Tasks: opens on All; group sort keys; part-sale and Inventory groups; which cost shows; quantity edits change the work-order line in Needs Quote and only the PO line in Ready to Order; in-place edits in Ready to Order; who can assign; Parts staff switched on at release for Create & Edit staff (S1-R2, S1-R10, S1-R18, S1-R19, S1-R21–R27, S2-R13, S2-R18). Ordering: what Mark as ordered and Receive act on, all vendors or none; open inventory drafts reused; negative on-hand counts as zero; only the work order’s Order action starts approved lines ticked; PO numbers never reused (S2-R9, S2-R14–R16, S3-R5, S4-R3). Receiving: one refreshed receive screen everywhere, built on today’s PO receive page; lines grouped under PO headings, no destination column; part number edited in place as today (S6-R4, S6-R25, S6-R26, S13-R51, S14-R1). An unordered or wrong part at this shop is sorted out with the vendor, as today (S5-R12, S5-E2, S6-R9, S7-R4, S7-R11; S7-N1 and S7-N3 removed). Pricing: matrix price at the new cost with Keep current prices by default, for work-order and part-sale lines, recorded in history, no re-approval; Manual prices not listed; no freight share in the price when freight is charged to customers; invoiced or paid work orders record the cost and the receipt saves; first suggested price from the matrix until Tiered Pricing (S9-R1, S9-R2, S9-R16, S9-R20, S9-R29–R31, S9-E1, S9-E2). The closed-period approval is removed (S9-R13, S13-R16, S13-R23, S17-R10). Freight: who can enter it; carrier bills from Vendor Invoices; per-unit share and the leftover cent; per-receipt treatment; a Freight line type with its own tax setting and income mapping; QuickBooks freight account (§2, S10-R3, S10-R6, S10-R10, S10-R17–R19, S11-R1, S11-R11, S11-R12, S11-R20, S11-R21, S13-R37, S18-R5, S18-R12). Bills: invoice numbers compared ignoring case and spaces; a billed part not yet arrived is received in full; a held change is dated on the edit day; when Not a separate bill is blocked, staff correct the number or record a full vendor credit; share confirmation shows the other bill’s number, date and total; a bill in QB Unexported keeps its payment status; Status and Why it is held words; QuickBooks reference is the last 21 characters (S13-R4, S13-N3, S13-N4, S13-R19, S13-R42, S13-R45, S13-R52–R54, S17-R1, S18-R11). Other: printed total and this location’s share (§5, S6-R19); reports keep today’s layouts (§2); Goal 3 and Job 4 note (§3); per location (§4); PO list ETA and Follow-up (S15-R2); Supply Chain menu (S16-R11); Internal Work Orders dependency (S9-R21); pre-release bills export as today (S9-R25); API PO field (S19-R2); Receive from Waiting On Parts (S12-R10); Parts staff is a staff setting (Story 16); permission renamed Part Library and Inventory; Tiered Pricing IDs prefixed TP-; leftover wording removed (Stories 1, 11, 17, 18); new messages in §8. 419 requirements. | Milan’s December 4 review and Ammar’s December 4–5 decisions. Design approval pending the next review with Fabian and Mat. |`
- **v0.31.** — `|  | Ammar Mughamis | v0.31. Tasks: in Ready to Order, the cost edit changes the PO line’s unit cost, otherwise the work-order part’s cost, and never the selling price (S1-R28). 420 requirements. | Ammar’s December 5 decision. Design approval pending the next review with Fabian and Mat. |`
- **v0.32.** — `|  | Ammar Mughamis | v0.32. Matches the V2 working design (version 1796594952-84de) and Ammar’s December 6 decisions. Tasks: tabs Inventory, Needs Quote, Ready to Order and Waiting to Receive, opening on Inventory; which tab a part is on; Needs Quote holds unpriced parts on lines awaiting approval, with Send quote; every group starts collapsed; ETA as a bubble; status changed by hand; an assignee on each part from roles with Vendor and order management › Create & Edit, set in Edit Role; an Assignee filter; select all by task (S1-R2, S1-R6, S1-R17, S1-R18, S1-R22, S1-R23, S1-R25, S1-R26, S1-R29–R33, S2-R13, S2-R16, S2-R19). Inventory tab with one inventory PO per vendor (S2-R20–R22). One PO per work order, with each vendor’s order, copy and bill kept separate (S3-R11, S3-R16, S3-E3). New PO: Save now, add the details later; unfinished POs listed on Tasks; no follow-up date (S3-R13–R15). Settings › Work Orders › Parts (S3-R12). Receive opens as a modal with Qty ordered and Qty received editable, Sell editable on work-order and part-sale lines, and + Add part, + Add freight and + Record carrier bill side by side (S6-R7, S6-R25–R27, S6-R29, S10-R1, S10-R3, S10-R17). Vendor invoice total starts as a suggestion staff confirm or overwrite (S6-R19, S6-R20, S13-R28). Inventory lines priced as today; received cost becomes the part’s cost and Keep / Apply decides only the sell price (S9-R31–R33). Freight account row on the QuickBooks page (S10-R6). Customer Freight row placement (S11-R21). The Work Orders list keeps today’s Waiting On Parts link; the arrival marker is on the work order, phone, Tech View and the Board card (S12-R1, S12-R9, S12-R10). Held reasons in the status tooltip (S13-R53). No Follow-up or ETA columns on Purchase orders (S15-R2). Work Order Log and history icons (S15-R18, S15-R19). Permission named Vendor and order management, and tab and status names in Title Case, as in ShopView. Wrong-shop goods are sorted out with the vendor (S7-R4, S7-N5). 428 requirements. | Ammar’s December 5 and 6 decisions on the V2 build. Design approval pending the next review with Fabian and Mat. |`
- **v0.33.** — `|  | Ammar Mughamis | v0.33. Fixes from the December 6 reviews of v0.32 and Ammar’s answers. Tasks and ordering: Mark as ordered on the Inventory tab places a new PO with only the ticked parts, and the suggestion subtracts On order and On draft PO (S2-R9, S2-R14, S2-R20, S2-R21, S2-R23); Send quote on the work order, and who can Send quote and order from the Inventory tab (S1-R34, S1-R35, S2-R24); a placed PO with no lines shows on Waiting to Receive (S1-R5). POs: vendor order defined, with placement, Undo and delivery state per vendor order, and one Purchase Orders row per PO (§5, S5-R1, S5-R12, S5-N1, S15-R20, S15-R21); reserved and legacy POs, part-sale POs, PO-number collisions and the lowest PO number (S3-R17–R19, S15-R22, S19-R2). Receiving: Qty ordered editable with the ordering permission and logged; receiving checked per line; core and fee rows; Due date; how the vendor total is accepted and recorded (S4-R9, S6-R29–R35, S13-R4, S16-R3, S16-R20); a billed part not yet arrived is received in full (S6-R9, S13-N3, S13-N5). Returns and credits start from the bill (S7-R8, S7-R9, S7-R17); moved lines keep their vendor order (S7-R18). Pricing: the received cost becomes the part’s cost and Keep / Apply decides the price; staff without See Financial Data get the matrix price, as today; cost precision and averaging (S9-R1, S9-R16, S9-R33–R35). Freight: every vendor freight dollar posts to the Freight account, and split shares are for display only (§2, §5, S9-R1–R3, S9-R29, S9-E1, S10-R2, S10-R7, S10-R10, S10-R16, S10-R19, S10-N1, S10-E1, S11-R16, S11-E4, S13-R50, S18-R2, S18-R5, S18-R9); the customer Freight line on QuickBooks, fees and part sales (S11-R22–R24). Bills: Not a separate bill restores Average Cost and the matrix price; a full credit for a duplicate removes its stock and job cost; correcting another location’s printed total (S13-R48, S13-N4, S13-R50). PO delete granted at release to roles that can delete POs today (S16-R19). Audit Log list completed (S15-R18). Changes from today (§2). Title Case on pills and badges; client and vendor wording; Form factor and Error handling lines; §8 rows for S13-R39 and S13-R53. 452 requirements: 25 added from Ammar’s answers and the gaps the reviews found; S10-R11 retired. | Ammar’s December 6 answers to the reviews of v0.32. Design approval pending the next review with Fabian and Mat. |`
- **v0.34.** — `|  | Ammar Mughamis | v0.34. ETA removed completely (Ammar, Dec 6): no ETA on Tasks, PO detail, sort or Audit Log; S2-R17 retired. The 10-day overdue flag stays and shows as an Overdue pill. 451 requirements. | Ammar’s December 6 decision (OQ-56). Design approval pending the next review with Fabian and Mat. |`
- **v0.35.** — `|  | Ammar Mughamis | v0.35. Engineering’s codebase review of v0.34 and Ammar’s answers (Dec 6). Receiving reprices work-order and part-sale lines automatically, keeping each line’s own margin, as today; only Fixed Sell Price parts keep their price, the matrix prices only lines with no price, and the price-change choice is removed (S9-R1, S9-R2, S9-R20, S9-R24, S9-R33, S9-E1, S9-E2, S6-R29; S9-R16 and S9-R31 retired). Counter sales can be invoiced with a receipt outstanding, as today, and an invoiced or paid part sale can receive its outstanding parts at the received cost, with no price change (S8-R17, S8-N4, S8-E4, S9-R30, new S9-R36). Due date calculated and read-only, as today (S6-R33). Delete PO on PO detail is new: it removes only unreceived lines and keeps received lines and bills, and asks for the vendor’s acceptance, a reason and a note when it removes ordered lines (new S5-R13 to S5-R15, §8). A reserved PO that becomes a job’s PO takes the job’s number, and a deleted job PO’s number returns for the job’s next purchase (S3-R5, S3-R17). Remove, cancel, discard and Delete PO use today’s PO-line delete right (S16-R2, S16-R19, Story 5); vendor bill history is new (S15-R19). PO numbers and examples use today’s format (S3-R2). Duplicate check, part-number editing and the Waiting On Parts link match today (S13-R4, S14-R1, S12-R9). 453 requirements. | Ammar’s December 6 answers and follow-up answers to Engineering’s review. Design approval pending the next review with Fabian and Mat. |`
- **v0.36.** — `|  | Ammar Mughamis | v0.36. Engineering’s codebase review of v0.35 and Ammar’s answers (Dec 7). On an invoiced or paid service work order a receipt can’t change a filled cost, as today, with today’s message (S9-R30, §8). Remove, cancel, discard and Delete PO use Vendor and order management \> Delete, the right that removes a PO line today (Story 5, S5-R5, S5-R13, S5-N3, S16-R2, S16-R19). Only Fixed Line Total holds the line total; Fixed Labor totals change with the part (S9-R20). Staff without See Financial Data receive at the PO’s cost (S9-R1). Each receipt keeps its own cost, as today (S9-R33; S9-R35 retired). Inventory cost stays locked unless $0.00 (S9-R32). Core status read-only on Receive (S6-R32). Alternate numbering under Settings — App (S3-R12). PO list Vendor column, Sell on inventory lines, part-number editing, Tech View match today (S15-R20, S6-R29, S14-R1, S12-R1, S12-R9); the QuickBooks Freight row is new (S10-R6). Changes from today now list the Qty ordered edit, the excess confirmation, the work-order delete block, PO history, the Waiting On Parts default, Supply Chain access, the Vendor Invoices Status column and View Part History. 452 requirements. | Ammar’s December 7 answers to Engineering’s review. Design approval pending the next review with Fabian and Mat. |`
- **v0.37.** — `|  | Ammar Mughamis | v0.37. Engineering’s codebase review of v0.36 and Ammar’s answers (Dec 7). Ordering stock and receiving inventory lines use Vendor and order management \> Create & Edit, as today (S2-R24, S6-R15, S6-R30, S16-R3, S16-R11, S16-R20, S16-E1, S16-E2). Work-order and part-sale lines are received with Vendor and order management \> Create & Edit or Work orders › Order parts, as today (S16-R1, S16-R20, S12-R9). A later receipt’s repriced sell price applies to every part already received on the line (S9-R33). An unpriced part on an invoiced or paid service work order takes the matrix price at its first cost (S9-R30). Inventory cost editable when $0.00 or blank (S9-R32); “1 Part Waiting” (S12-R9); a filled part number locks on an invoiced or paid work order (S14-R1). The Due date shows on the vendor invoice page, not on Receive, as today (S6-R33). Changes from today now list finding a PO by part number, finding a bill by any linked PO and opening Vendor Invoices after a PO’s final receipt. 452 requirements. | Ammar’s December 7 answers to Engineering’s review of v0.36. Design approval pending the next review with Fabian and Mat. |`
- **v0.38.** — `|  | Ammar Mughamis | v0.38. Engineering’s codebase review of v0.37 and Ammar’s answers (Dec 7). Choosing the vendor for a Vendor Missing line on Receive follows today’s permissions for where Receive was opened: the vendor right from a work order or bulk receive, anyone who can receive from a PO or Tasks; staff who can’t choose save the other lines (S6-R2). “N Parts Waiting” always opens Receive Parts for the work order’s PO (S12-R10). The S16-R20 example role also has Vendor and order management \> View, and a line the user can’t receive showing read-only is listed as new (S16-R20, §2). A later receipt’s price doesn’t reach earlier parts on an invoiced or paid work order or part sale (S9-R33). The Story 16 Design line matches the redrawn boards 1.7 and 1.8. 452 requirements. | Ammar’s December 7 answers to Engineering’s review of v0.37. Design approval pending the next review with Fabian and Mat. |`
- **v0.39.** — `|  | Ammar Mughamis | v0.39. Engineering’s codebase review of v0.38 and Ammar’s answers (Dec 7). Who can choose the vendor for a Vendor Missing line is mapped for every Receive entry point: the vendor right from a work order, a part sale or the Purchase Orders list, as today; anyone who can receive the line from PO detail, the Work Orders list, Tasks or Inventory (S6-R2). This is the one exception to Receive Parts behaving the same from every entry point (S6-R25). S6-R1 points to S6-R25’s entry points. 452 requirements. | Ammar’s December 7 answers to Engineering’s review of v0.38. Design approval pending the next review with Fabian and Mat. |`
- **v0.40.** — `|  | Ammar Mughamis | v0.40. December 7 peer walkthrough and Ammar’s answers. Receiving selected POs from the Purchase Orders list keeps today’s bulk receive page; the feature retro compares its use with Tasks (§2, S6-R25). The Purchase Orders list gets an Audit Log from ⋮ next to New PO, including deleted POs (S15-R23–R25, S5-R15). Tasks layout: tabs as page headers, Search and the Assignee filter at the top right, Sort with the table, stable one-line column headers, no sideways scrolling, the bar over the tab headers, today’s PO receive page select-all checkbox on each task’s parts table, and 3 unfinished POs with Show more (S1-R10, S1-R36–R38, S2-R16, S2-R19, S3-R15). Vendor Invoices notes show on one line (S13-R55). The Needs Quote tab is renamed Requested Quote (Story 1, Story 2). 459 requirements. | Ammar’s December 7 answers after the peer walkthrough. Design approval pending the next review with Fabian and Mat. |`
- **v0.41.** — `|  | Ammar Mughamis | v0.41. SV-13874: periods count in the duplicate inventory part number check at a location, so 332.34 and 33234 can both be saved; an exact second entry is still blocked (S14-R11, S14-R12, S14-N3, S14-E4). Search still ignores periods and shows both matches with their saved numbers (S6-R5, S6-R6). 463 requirements. | Ammar’s December 7 request from bug SV-13874. Design approval pending the next review with Fabian and Mat. |`
- **v0.42.** — `|  | Ammar Mughamis | v0.42. Ammar’s December 7 prototype review. Tasks: the title with Search beside it, the tabs under it, POs missing details below the tabs, the Assignee filter beside Group by and Sort (S1-R33, S1-R36, S3-R15); no Status column (S1-R39); Move to in the bar replaces the row Status drop-down (S1-R32); the bar floats and its actions depend on the tab, with no Receive on Requested Quote or Ready to Order (S2-R13, S2-R16); one select all in the table header that skips collapsed groups (S2-R19); column headers show in full (S1-R37); no On order column and no Create Draft PO on the Inventory tab (S2-R20, S2-R21, S2-R24). Purchase Orders list: every PO can be ticked (S15-R26) and Audit Log is a button right of New PO (S15-R23, §2). 465 requirements. | Ammar’s December 7 changes to the master prototype (version 1796682309-b1c5). Design approval pending the next review with Fabian and Mat. |`
- **v0.43.** — `|  | Ammar Mughamis | v0.43. Moving ticked parts out of Waiting to Receive with Move to works like Undo placement: the same dialog, confirmation and reason, for the ticked lines only; blocked once the vendor order has received parts (S1-R32, S5-R16, S5-N5). The Vendor Missing message also shows beside Move to. 467 requirements. | Ammar’s December 7 decision; prototype version 1796682588-e401. Design approval pending the next review with Fabian and Mat. |`
- **v0.44.** — `|  | Ammar Mughamis | v0.44. Carrier bills take an optional tracking number (S10-R3, S10-R20), requested by Milos. Vendor Invoices: a narrow Note column that shows “Note” with the full note on hover (S13-R55), and a row ⋮ with Continue Receiving on bills that allow it (S13-R56, §2). 469 requirements. | Ammar’s December 7 changes; prototype version 1796684892-f41a. Design approval pending the next review with Fabian and Mat. |`
- **v0.45.** — `|  | Ammar Mughamis | v0.45. Codex’s adversarial review of v0.44, reconciled. Move to is removed; Undo placement on Waiting to Receive undoes the ticked parts only, with per-part permission, inventory and approval-alone rules (S1-R32, S5-R16 to S5-R19, S5-N5, S5-N6). Job and stock parts are ordered in two actions (S2-E4, §2). The bulk receive page’s bills follow Story 13 (S6-R25, §2). Also: hidden ticks (S2-R25), zero-quantity orders (S2-N4), read-only quantity, part, vendor and cost on Waiting to Receive (S2-R13), part-sale changes in the part sale’s Audit Log (S15-R18), specific failure messages (S2-R16) and Undo placement tooltips (§8), incomplete POs newest first (S3-R15), numbering wording (S3-R5, S3-R17), carrier bill return path (S10-R18), Continue Receiving eligibility (S13-N3), two §2 fixes. 475 requirements. | Ammar’s December 7 decisions on Codex’s review (D1–D9); prototype version 1796690626-57bd. Design approval pending the next review with Fabian and Mat. |`
- **v0.46.** — `|  | Ammar Mughamis | v0.46. Engineering’s codebase review of v0.45 (core develop December 7, accounting backend December 3) answered. The bulk receive page saves POs from one vendor with the same invoice number as one bill, with matching date and tax (S6-R25, §8; answers OQ-70). Send quote needs a part number, vendor and unit cost, as today’s Quoted rule (S1-R30, §8). A placed part stays on Waiting to Receive if its line loses approval (S1-R29). Also: the Complete work order wizard’s receive step (S6-R25), the periods rule everywhere duplicates are checked (S14-R12), Record Carrier Bill permission (S10-R18), §2 corrections and additions, Audit Logs, labels as in Edit Role. 475 requirements. | Ammar’s December 7 answers to Engineering’s review; prototype version 1796694663-6d4b. Design approval pending the next review with Fabian and Mat. |`
- **v0.47.** — `|  | Ammar Mughamis | v0.47. Engineering’s full codebase review of v0.46 (core develop December 7, accounting backend December 3) answered. Bulk receive page: only invoice dates must match, and the bill’s tax is the sum of the POs’ tax; bills aren’t held for a missing vendor total; Story 13’s duplicate checks apply (S6-R25, §8). Work orders quote parts on save as today; Requested Quote holds typed values until Send quote; S1-R34 retired (S1-R19). Today’s Part History page shows the new purchasing events (§2, S15-R11, S16-R13). Inventory replenishment page rules (S2-R26). Also: work order shows Awaiting for a placed part on an unapproved line (S1-R29), §2 Qty ordered permission, the wizard in S6-R2, moving an ordered part and named vendor charges listed as changes, periods count when receipt matches a part (S14-R12), and smaller clarifications. 475 requirements. | Ammar’s December 7 answers to Engineering’s full review of v0.46; prototype version 1796703108-674c. Design approval pending the next review with Fabian and Mat. |`
- **v0.48.** — `|  | Ammar Mughamis | v0.48. Engineering’s full codebase review of v0.47 (core develop December 7) answered. Values held in Requested Quote are saved for everyone at the location, count for Send quote and drop if the line is approved or the work order changes the field first (S1-R19). The new purchasing events follow today’s Part History access, View History Logs, with job and part-sale parts in their PO’s history; View Part History is dropped (§2, S15-R11, S15-R14, S16-R13). Inventory replenishment is dropped: Tasks’ Inventory tab suggests the order quantity (S2-R9) and drafts are made with New PO and Add to PO (S2-R21). Also: Send quote all-or-none (S1-R30), undo and delete on an unapproved line (S5-R14, S5-R16), periods in Part Library matching (S14-R12) and smaller clarifications. 472 requirements. | Ammar’s December 8 answers to Engineering’s full review of v0.47; prototype version 1796711865-605f. Design approval pending the next review with Fabian and Mat. |`
- **v0.49.** — `|  | Ammar Mughamis | v0.49. Engineering’s full codebase review of v0.48 (core develop December 8) answered. The Inventory page stays as it is today: no Receive or Add to PO there; Sections 1 and 3 drop the Inventory-page job and goal, with Mat’s go-ahead (S16-R3 and S16-E1 retired, S6-R2, S6-R25). Tasks lists parts on open work orders and estimates, not on invoiced or paid work orders, and Requested follows today’s status (S1-R29). Also: the bar’s Send quote (S1-R30), the Open API and bulk-page bill holds (S13-R28, S6-R25), the export and Vendor Invoices list (S13-R15), Inventory-tab cost and zero suggestions (S2-R20, S2-R23), the “Open before release” filter (S15-R5, S15-R10), 100-character invoice numbers everywhere (S13-R3) and smaller clarifications. 470 requirements. | Ammar’s December 8 answers to Engineering’s full review of v0.48; prototype version 1796739035-bf2f. Design approval pending the next review with Fabian and Mat. |`
- **v0.50.** — `|  | Ammar Mughamis | v0.50. Engineering’s full codebase review of v0.49 answered. Ordered parts stay on Waiting to Receive after invoicing; only Requested Quote and Ready to Order drop parts on invoiced or paid work orders and part sales (S1-R29). Stock with no PO is received through New PO with “Save now, add the details later”, then Receive and + Add part (S6-R15). Add to PO is PO detail’s Add Order Item (S2-R4). Also: a part at Min is listed only with Max above Min (S2-R20), a $0.00-cost part orders with a blank cost (S2-R23), the “Open before release” toggle (S15-R10, §2), Open API bills edited later (S13-R28), Part History quantity (S15-R11), the Proposed block’s Inventory-page job and smaller clarifications. 470 requirements. | Ammar’s December 8 answers to Engineering’s full review of v0.49; prototype version 1796740861-3844. Design approval pending the next review with Fabian and Mat. |`
- **v0.51.** — `|  | Ammar Mughamis | v0.51. Engineering’s full codebase review of v0.50 and the accounting expert’s December 8 answers applied. Stock with no PO goes on the PO staff saved with New PO, and Receive is disabled until it has a vendor (S6-R15). Add Order Item works as today on any inventory PO not fully received (S2-R4; S2-R5–R8 retired). A posted bill, paid or not, is corrected with a linked credit or additional bill (S9-R18, S13-R16, S13-R52). A part billed before it arrives is received on the same bill with Continue Receiving (S13-N5); a vendor that bills fewer than arrived invoices the rest later (S6-R9). Closed-period corrections wait for confirmation (S9-R13, S13-R23). Also: returning parts on invoiced work orders (S1-R29), $0.00 costs (S2-R23), the “Open before release” exit (S15-R10, S1-R9), the list row’s Receive (S6-R25), number order in Vendor Invoices cells (S13-R15), Min when Max is below it (S2-R9), and the requirement counts for v0.48–v0.50 corrected. Every open review item answered: tax on a shared invoice goes with the parts (S13-R37); unposted held bills stay out of A/P Aging and A/P Unpaid Invoices (S13-R31, §2); a one-cent difference holds (S6-R19); units already used keep their cost after a correction (S9-R12); Discard correction (S9-R13); linked credits and additional bills export to QuickBooks, including credits that don’t come from a return (S17-R1); no restore after a discard, undo or cancel (S5-R1); a Qty ordered change updates the PO line and the job’s part (S6-R31); S13-R46 retired; alternate PO numbers use today’s format (S3-R12); a line added with Add Order Item is Not Placed (S2-R4); Not Placed lines show on the vendor copy (S3-R7); the Open API keeps creating placed POs (S19-R2); the Vendor Bill Export adds freight, charge and discount rows (S13-R15); permission names (S1-R35, S16-R4); negative stock on a full duplicate credit (S13-N4); a filled-in cost on an inventory line can be edited on Receive (S9-R32, SV-13868); Edit Bill, Save Correction and -C1/-A1 correction numbers (S13-R16, §8); the section 2 business case, jobs, goals and success measures are adopted (no longer Proposed). S2-R5–R8 and S13-R46 retired, so 470 → 465 requirements. | Ammar’s December 8 answers to Engineering’s full review of v0.50, to the accounting expert’s replies and to every open review item; prototype version 1796752031-e6e8. Design approval pending the next review with Fabian and Mat. |`
- **v0.52.** — `|  | Ammar Mughamis | v0.52. Engineering’s full codebase review of v0.51 applied (December 8). The Vendor Invoices row ⋮ shows Continue Receiving, Edit Bill, Confirm Correction and Discard Correction where they apply (S13-R56). On a posted bill, a change that keeps the total is edited in place, a Qty received correction moves stock once, header edits stay in place, and the bill page’s pencil opens Edit Bill (S13-R16, S9-R18, §2). A line added to a placed PO can be marked placed, or is placed when received (S2-R4, S4-R14). Continue Receiving is only on unposted bills; a billed part still missing keeps the bill held (S13-N3, S13-R4). An unposted bill can be deleted with Delete Bill (S13-R57, new requirement); a duplicate is deleted (S13-N4). A linked additional bill is its own Vendor Invoices row and a linked credit is listed on Returns › Credits, open until applied to a vendor payment as today, the original number goes in the QuickBooks memo, and later corrections are -C2/-A2 (S13-R16, S17-R1). A held correction changes nothing until confirmed; Confirm and Discard need the S9-R12 permissions; closed-period holds are for Accounting Hub with Fiscal Period Closure (S9-R13, §8). A cancelled billed part is reconciled as “Billed part cancelled”, posting once at what was received (S13-N5, S13-R30, guardrail). Alternate PO numbers are A2-3001 (S3-R12). Also: S13-R37 examples, §2 goal and overview, §1 “What we need” marked superseded, Receive disabled only on inventory POs with no vendor (S6-R15), S6-R31, the primary metric, S13-R28, S9-R23, S9-R26, S9-R32, S13-R31, S13-R15, S6-R25, S5-R13, S18-R2, S19-R2, S3-R7, S9-R33, S13-N3, Story 14’s Jira line, Reconcile Bill and Reason (S13-R30), no Work Order column on Vendor Invoices and search by work-order number (S13-R15), Engineering’s review of the v0.52 draft (linked credits stay open on Returns and Credits, Edit Bill’s non-money fields, Edit Bill on a duplicate-held bill, S13-N5 reconcile amount, Reconcile Bill, Mark placed and Delete PO visibility, the Purchase Orders list’s Actions ⋮ (S6-R25, S2-R4, §2), new messages, Title Case labels, permission names, the A2- location note, PO ties, linked documents in the Vendor Bill Export and Open API), Engineering’s third review (in-place fields are invoice number, invoice date and description; same-total corrections on paid bills; linked-document row actions; credits on Returns › Credits in S7-R14, S11-R17 and §2; full credit for a wrong vendor; “Bill \[invoice number\] saved.”; today’s paid and closed-period tooltips; no reason for a line fix that clears a hold; Reconcile Bill buttons and messages; Mark Placed on the Remaining Parts tab; tax-only corrections and Accounting Hub read-only in S18-R2), › in permission names, §2 Changes from today and §8 rows. One requirement added (S13-R57): 466 requirements. | Ammar’s December 8 and 9 answers to Engineering’s full reviews of v0.51 and the v0.52 draft; prototype Design v2.99l, version 1796794828-9924. Design approval pending the next review with Fabian and Mat. |`
- **v0.53.** — `|  | Ammar Mughamis | v0.53. The December 9 checks applied. Delete Bill is offered only on a bill in Pending/Held with no payment or credit applied, not on a carrier bill or to staff without the Delete right; it reverts the receipt’s price, customer Freight line and Average Cost as Not a separate bill does, leaves an invoiced or paid job’s lines as they are, deletes an inventory PO the receipt created, and is recorded in PO history and the work order’s Audit Log; Accounting Hub and the vendor invoice API drop the bill (S13-R57, S13-R56, S13-R33, S15-R18, S16-R19, S18-R11, S19-R9, Story 18 and 19 triggers). Continue Receiving uses the same status (S13-N3, S13-R4). A duplicate held bill is deleted, not credited (S13-R19, §8 S13-R19 and S13-N4). Receipt-reversal scope names Delete Bill and the full credit (§2, S13-R44). Edit Bill’s button reads Save Bill until the correction-number field appears, then Save Correction; the wrong-vendor full credit covers tax, freight and charges and a quantity can be 0; how the bill and credit settle on unpaid and paid bills; a confirmed same-total correction in a closed period reaches Accounting Hub as an adjustment dated in the first open period; no Edit Bill on a paid bill without See Financial Data (S13-R16, §2, §8). A linked additional bill held under S9-R13 shows Confirm Correction and Discard Correction, and a held credit’s reason is in the original’s Status tooltip (S13-R56). Deleting a part on a placed vendor order warns, then allows (S5-R20, new requirement; §8). Packaged inventory lines work as today (S6-R36, new requirement). The vendor copy keeps today’s permissions and costs, the one exception to S16-R5 (S3-R7, S16-R5). Bill history access (S16-R13). Part Library part (S14-R9, S14-E3). Sections 1 and 3 now hold the adopted business case, jobs, goals and success measures from §2. A Phone line on every story. Branko or Nenad reviews the design before Fabian and Mat (§6, Story 12). Also: the Status row, the Story 3, 5, 9 and 12 design boards and S3-E3’s vendor. Two requirements added (S5-R20, S6-R36): 468 requirements. | Ammar’s December 9 answers to the full set of plugin and skill checks (pm-prd-review, pm-prd-seams, red team, Build Standards, design-check, handoff readiness, pipeline gates, Jira sync, Fable UX pass, design questions, Engineering’s review of v71); prototype Design v2.99n, version 1796801751-3293. Design approval pending Branko’s review, then Fabian and Mat. |`
- **v0.54.** — `|  | Ammar Mughamis | v0.54. Received By in the Vendor Invoices list shows the receiver’s name as plain text (S13-R58). Delete Bill and Continue Receiving apply only to an unposted bill in Pending/Held with no payment or credit applied (S13-R56, S13-R57, S13-N3). On an invoiced or paid job, a deleted or fully credited bill leaves the part Awaiting with its cost and price unchanged, and receiving it again updates only stock and the vendor bill (S13-R59, S13-N4). After a full credit for the wrong vendor, staff choose the right vendor for the returned lines in Receive Parts (S13-R60). Deleting a placed part from the job (S5-R20) is the one exception to S5-R5 and S5-N3, needs only the right to edit the job and is recorded in PO history and the Audit Log (S5-R21, S5-R22, S15-R18). On order and On draft PO count packaged lines in units (S6-R36). Also: lines the receipt added go with a deleted bill and a carrier bill on the receipt stays (S13-R57); Not a separate bill is traced like Delete Bill (S19-R9, S15-R18); the paid-bill pencil line names See Financial Data; the line-delete warning keeps today’s inspection sentence; “part sale” replaces “counter sale”; board 8.9 is cited in Story 5; the work-order stories’ Phone lines say existing work-order screens apply these rules on every screen size. 473 requirements. | Ammar’s December 9 grill answers and Engineering’s codebase review of v72; prototype Design v2.99q, version 1796825814-e42e. |`
- **v0.55.** — `|  | Ammar Mughamis | v0.55. App names throughout: tabs Requested, Auth To Order and Receive; the Order button; Vendor Invoice for the vendor’s document; PO statuses Draft, Ordered, Partial Delivery and Fulfilled; Cost, Total Qty, Under-supplied, Avg Cost and Create Invoice; Title Case on buttons. Tasks: grouped by vendor on first load with a Vendor \| Work Order switch, sortable column headers in place of the Sort, Group by and Assignee dropdowns, oldest first on Requested and Auth To Order, Expand All and Collapse All, select-all covering collapsed groups, a New pill on the left navigation for one working week, Audit Log in the page ⋮, part number and description editable on every tab, Description next to Part Number, Assign Vendor on Vendor Missing rows, + Add Part as on the work order, Inventory cost and Bin location, “No cost yet”, “1 of 2 received”, confirmation messages after ordering and quoting (S1-R40–R46, S2-R19, S2-R27). The assignee is whoever last acted on the part; staff with Reassign parts tasks change it by hand (S1-R22, S1-R26). The work order’s Order and the Inventory tab let staff set the vendor, and on Inventory the cost, for this order only (S2-R28, S4-R15). A new Reassign parts tasks permission controls changing an assignee (S16-R21). A PO with nothing ordered shows Draft; adding a part is Add Part everywhere. Delete PO is a plain confirm (S5-R13). Cancel the Rest closes a short shipment with a plain confirm, from Receive Parts, Reconcile Vendor Invoice or PO detail (S5-R5, S6-R40, S13-R30). Receive Parts: Qty received and Cost are edited there, everything else on Tasks or PO detail; Qty ordered is read-only; a receipt note is saved; Receive no longer adds parts or creates POs, so the Needs Part Assignment hold is retired; Vendor invoice total counts as matching unless typed over; the modal returns to the page it opened from (S6-R7, S6-R15, S6-R19, S6-R29, S6-R35, S6-R37–R41, S13-R28). Vendor invoices mirror customer invoices: an unpaid one in an open period is edited in place or deleted, with the delete voided in QuickBooks or Accounting Hub; a paid one or one in a closed period is corrected with a linked credit or additional vendor invoice (S9-R18, S13-R16, S13-R57, S13-R61). Rows show Posted, and every hold names its next step (S13-R62, S13-R63). A blocked work-order completion offers only the actions each part has (S8-R18). The Work Order column stays. Purchase Orders: breadcrumbs, fully received POs leave the list, Receive stays a row button, Audit Log, History and Add Part behind ⋮ (S15-R19, S15-R23, S15-R27–R29). Re-receipt on an invoiced job takes the received cost (S13-R59); a wrong-vendor fix moves only those lines (S13-R60). 486 requirements. | December 9 walkthroughs with Chris Ward and Matt Barge, Chris’s combined feedback, Ammar’s answers and decisions on the draft, and check run 2 on v0.54; prototype Design v2.99r, version 1796855018-840f. |`
- **v0.56.** — `|  | Ammar Mughamis | v0.56. Product PRD review pass 2 answers: QuickBooks clients are checked in QuickBooks before a vendor invoice is deleted or its total changes (S13-R64); a Complete, uninvoiced job loses the job cost on a delete and Create Invoice waits, and a closed Internal or No Charge job is handled like an invoiced one (S13-R65, S13-R66); Cancel the Rest carries “The job still needs these \[N\]”, locked on an invoiced or paid job (S5-R6, S5-E2), and is offered for a partly received line (S5-R23); Other Vendor Charges and Vendor Discount accounts, with a hold or QB Unexported when unset (S18-R13–R15); receipts follow Tiered Pricing once it is released (S9-R2, S9-R30). Also: assignee from any page with Pick Up (S1-R22), Avg Cost recalculated after a delete (S13-R50), in-place edits keep the job quantity (S13-R61), Reassign parts tasks rollout (S16-R21), Audit Log access (S15-R25), fully received POs found by global search (S15-R1; S15-R17 and S15-E3 retired), Accounting Hub reversal date (S18-R11), one PO per Open API receive (S19-R2), Vendor Bill Export order (S13-R15), freight charge disabled without a QuickBooks item (S11-R22); contradictions fixed in S1-R36, S2-R13, S5-R15, S13-R57, Story 16 and section 8; Changes from today extended. The Vendor \| Work Order switch stays (S1-R45). 491 requirements. | Product PRD review pass 2 (December 9) with Ammar’s round 1 answers and accepted assumptions; IT-128 item SM-3; prototype Design v2.99w, version 1796881647-7e33. |`
- **v0.57.** — `|  | Ammar Mughamis | v0.57. Codex review pass 2, reconciled and approved: Cancel the Rest needs only the right to receive the line (S5-N3, S16-R2, S16-N2); after a delete on a Complete job, Create Invoice follows Require Receiving Parts Before Completion (S13-R65); on a Complete, invoiced or paid job the cancelled quantity can be ordered from Auth To Order, and on an invoiced or paid job receiving it changes the cost only (S5-R24, S1-R29, S5-E3); unticking with nothing received removes the part from the job (S5-R6, S5-E4); a reserved PO already placed keeps its number (S3-R17, S3-E4); edge cases follow the decided receiving flows (S6-E6, S6-E7, S6-E8, S6-E10, S19-E4, S16-R4); the Purchase Orders list shows open POs (S15-R2); Vendor Bill Export tax with no part rows (S13-R15); Freight left out of the approval page’s Price Summary (S11-R21); a fixed-asset check for Engineering (Story 18); Changes from today corrected and extended. 495 requirements: S5-R24, S5-E3, S5-E4 and S3-E4 added. | Codex review pass 2 (December 10), reconciled against Draft v0.56 and approved by Ammar on December 10, with his answers to Q6, Q7 and Q8; prototype Design v2.99w, version 1796881647-7e33, unchanged. |`
- **v0.58.** — `|  | Ammar Mughamis | v0.58. Ammar’s calls on the last open review items: the additional vendor invoice’s number field is labelled Additional Invoice Number (S13-R16); one name, Qty Received, for the received quantity, including the vendor invoice page (S6-R13, S6-R26, S6-R29, S6-R37, S9-R18, S13-R15, S13-R16, section 2); Qty Ordered in Title Case (S6-R26, S6-R29); the reserved PO’s flag is named Parts Missing (S4-R13, S1-R5, S4-R14, S4-E4, S5-R12, section 8); “clients” for businesses using ShopView in sections 1 and 3. The carrier invoice’s optional tracking number is unchanged (S10-R3, S10-R20). 495 requirements, unchanged. | Ammar’s December 10 calls K1 to K5 on the last items of the December 9 review checks; prototype Design v2.99x, version 1796907963-ebf2, unchanged. |`
- **v0.59.** — `|  | Ammar Mughamis | v0.59. Ammar’s prototype review: the Vendor \| Work Order switch is labelled Group by and sits on its own line above the table (S1-R45); PO detail’s Add Part is on work-order and part-sale POs too, with lines on a Parts Missing PO counted as already ordered (S2-R29, S4-R14, S6-R7, S6-R37, S13); Assignee for Ticked opens the staff list directly (S1-R23); staff can drag the bar out of the way (S2-R30); select all ticks only parts in expanded groups (S2-R19, S2-R25, section 8). 497 requirements. | Ammar’s December 10 review of prototype v2.99y; changes approved in chat. |`
- **v0.60.** — `|  | Ammar Mughamis | v0.60. The QuickBooks check before a change covers Delete Vendor Invoice and in-place total changes only; a linked credit or additional vendor invoice isn’t checked, because it leaves the original bill untouched and exports as its own document (S13-R64, S17-R4, section 2, section 8). 497 requirements, unchanged. | Found while answering a question from the Build Standards owner on December 10; approved by Ammar. |`
- **v0.61.** — `|  | Ammar Mughamis | v0.61. A prototype review by a product colleague: the Assignee filter sits under its column header (S1-R33); rows hide their own buttons while two or more parts are ticked (S2-R31); a PO with more than one vendor opens Receive Parts with a Vendor choice, so every entry point opens the same modal (S6-R25); Edit Vendor Invoice says what saving sends to QuickBooks or Accounting Hub (S13-R67); the vendor invoice page totals read like a receipt (S13-R68). 500 requirements. | Raised by the Build Standards owner on December 10; approved by Ammar. |`
- **v0.62.** — `|  | Ammar Mughamis | v0.62. The accounting notice in Edit Vendor Invoice uses the shop’s connected accounting system, with no new setting (S13-R67). 500 requirements. | Owning PM’s call on the prototype’s open questions, December 10. |`
- **v0.63.** — `|  | Ammar Mughamis | v0.63. A product colleague’s prototype review: Select all expands collapsed groups (S2-R19); Assignee filter icon beside the label (S1-R33); an incomplete Draft PO opens as a popup on Tasks (S3-R15, S3-R20); PO column on Tasks (S1-R47); row numbers link to their records (S1-R3); Back keeps the tab and scroll position (S1-R18); one label for the freight-account button (S18-R5). 502 requirements. | The owning PM’s calls on a product colleague’s prototype review, December 11; prototype v2.99z8. |`
- **v0.64.** — `|  | Ammar Mughamis | v0.64. PO detail columns named (S2-R32); the message for invoicing an Approved part sale (S8-R17, section 8); the QB Unexported reason for a QuickBooks reference already in use (S17-R1). 503 requirements. | The owning PM’s calls on prototype v2.99z9, December 12. |`
- **v0.65.** — `|  | Ammar Mughamis | v0.65. Labels from the prototype added, no rule changes: Confirm Location Share (S13-R42); Printed invoice total and Different total on this vendor invoice (S13-R47); Correct Printed Total and Save Printed Total (S13-R48); Order Details Complete (S4-R14); the outstanding quantity wording (S12-R2). 503 requirements. | The owning PM’s rule that the prototype leads and the PRD follows; prototype v2.99z12, December 12. |`
- **v0.66.** — `|  | Ammar Mughamis | v0.66. A PO flagged Parts Missing opens over Tasks in the Add Part modal, with a summary of the order, Open PO and Order Details Complete (S4-R16, S4-R17, S4-R18; S3-R15, S4-R14 and the Story 4 design line updated). Saving Add Part keeps the flag, matching S4-R14 (S2-R29). 506 requirements. | The owning PM’s decision, December 13, extending the Tasks popup for incomplete Draft POs to placed POs; prototype v2.99z13. |`
- **v0.67.** — `|  | Ammar Mughamis | v0.67. A PO flagged Parts Missing is listed with the incomplete POs on Tasks, matching the prototype (S1-R5, S4-R13 in section 8). 506 requirements. | The owning PM’s call, December 13, that the PRD follows prototype v2.99z13 here. |`
- **v0.68.** — `|  | Ammar Mughamis | v0.68. Labels from the prototype: Received and Cancelled (S5-R5); Not taxable and Edit freight (S11-R21); the freight amount message (S11-R20, section 8); the bulk receive page has no freight control (S6-R25). 506 requirements. | The owning PM’s calls on the prototype v2.99z14 retest, December 13. |`
- **v0.69.** — `|  | Ammar Mughamis | v0.69. S6-R8 retired: receiving stock with no PO follows S6-R15. A part added on Tasks for Inventory goes on the Inventory tab (S1-R48). A return or credit started from a vendor invoice opens today’s Create Return or Create Credit page, filled in from that vendor invoice (S7-R8). The Freight row’s ⋮ with Edit Freight and Delete line (S11-R25, section 8); freight in the Audit Log, not Part History (S15-R18). Matched to the master prototype and today’s ShopView: Tasks keeps one sort across tabs and drops the work order, part sale and stock filter (S1-R10, S1-R4); a placed PO with no lines shows as No Parts Yet (S1-R49); Remove Item (S5-R25); Delete PO returns parts to Auth To Order (S5-R14); a core follows its part when a vendor invoice is deleted (S13-R69); deleting a vendor invoice on an invoiced job keeps the customer Freight line and flags Needs Freight Review (S13-R57); one Freight line per job (S11-R20); the printed total stays as printed (S13-N5); the QuickBooks Freight Item (S11-R22); arrival details on the phone only (S12-R2, S12-R4); labels Avg Cost, Not A Separate Vendor Invoice and Edit Freight. 510 requirements. | The owning PM’s calls on S6-R8, the Tasks Add Part destination, the vendor return screen, the freight labels and matching today’s ShopView, December 13. |`
- **v0.70.** — `|  | Ammar Mughamis | v0.70. Fixes from Milan’s PRD review of v0.69. A return or credit started from a vendor invoice lists its inventory lines; its job lines are returned from their work order or part sale, as today, with a link; the buttons and who sees them (S7-R8, S7-R9, S7-R17, S7-R19). Deleting or crediting a vendor invoice takes only its share off a job’s Freight line; an invoiced job keeps the line, flagged Needs Freight Review on the vendor invoice, the deletion message and the Audit Log (S11-R17, S11-R20, S13-R50, S13-R57, section 8). A vendor invoice is owed, posted, paid and exported for what was received; the printed total is kept for reference (S13-R7, S13-R15, S13-R30, S13-N5, S17-R2, S18-R1). Tasks: Search fields, the Inventory tab sort and the page-level Add Part for Inventory (S1-R4, S1-R10, S1-R48, section 8). Remove Item, Delete PO and work-order delete send parts to the tab S1-R29 gives them (S5-R7, S5-R14, S5-R25, section 8); no Delivery status dialog on Receive Parts (S5-R5). Cores, stock returns and the Accounting Hub reversal on Delete Vendor Invoice (S13-R57, S13-R69). The unpaid vendor invoice’s in-place edit and its rights, and a vendor change (S13-R16, S13-R61, S13-R63). Freight row ⋮ on part sales and its right; Mark Reviewed clears Needs Freight Review; Freight on the estimate, portal, Open API and exports, and in the card processing fee; Fees & Discounts Items panel; vendor charge account rows in the QuickBooks Accounts section (S11-R17, S11-R21, S11-R22, S11-R23, S11-R25, S18-R13). A part added on Tasks for Inventory can be removed (S1-R48). The bulk receive page no longer asks for the Delivery status (S5-R5). Wording matched to today’s ShopView (S8-R4, S12-R2, S12-E1, S15-R28, section 2). Design sign-off by two or three of Mat, Milos Vasic and Chris Ward, who present it to Fabian (header, section 6, Story 12). 511 requirements: S7-R19 split from S7-R8. 511 requirements. | The owning PM’s answers M1 to M8 on Milan’s review, December 13; design sign-off route from December 11. |`
- **v0.71.** — `|  | Ammar Mughamis | v0.71. Changes from the designer’s review of the master prototype, December 14. Tasks: a toolbar with Search at the left and, at the right, the Group By dropdown, the “items need attention” button, + Add Part and the ⋮ menu (S1-R1, S1-R10, S1-R36, S1-R42, S1-R45, S1-R48, section 2). Checkboxes on three levels with a minus state; select all ticks every matching part, collapsed groups included (S2-R19, S2-R25). The bar is full width just above the table, can’t be moved, and its X clears the selection (S2-R16, S2-R30). Every confirmation on Tasks is a toast at the bottom right (S1-R36, section 8). Group arrows as on work order lines, group separators and a table that scrolls in its own area (S1-R18, S1-R37, S1-R38). POs missing a vendor or parts are listed in a modal opened from the attention button, which hides when nothing needs attention (S1-R5, S3-R15, S3-R20, S4-R16, section 8). Vendor invoice page: one Edit Vendor Invoice button at the top right makes every field of the page editable, with Create Return and Create Credit beside it; the correction rules are unchanged (S7-R19, S13-R16, S13-R67, section 2, section 8). Breadcrumbs replace every Back button, as in the master prototype v2.99z17: the vendor invoice, Create Return, Create Credit, bulk receive and History pages, a work order opened from Tasks, and the permission and duplicate-invoice messages; list pages have none (S6-R10, S6-R25, S7-R8, S15-R27, S16-R10, section 2, section 8); closing Receive Parts returns to Tasks (S6-N1). The design uses the Shopview Design System (section 6). 511 requirements. | The designer’s review of prototype v2.99z16 and the owning PM’s answers, December 14. |`
- **v0.72.** — `|  | Ammar Mughamis | v0.72. Follow-ups to the designer’s December 14 review, from the owning PM’s board check against prototype v2.99z19. The attention modal lists PO number, what is missing, vendor, status and Created On, with Open PO on each row and Close (S3-R15, S3-R20, S4-R16). In edit mode the vendor invoice page keeps its panels, table and totals, and Subtotal and Total update as values change (S13-R16). The paid or closed-period line sits at the top right below Save and Cancel, with the accounting notice below it (S13-R67, section 8). A quantity or cost change on a taxed line updates the tax at the vendor’s rate, and the tax never goes below $0.00 (S13-R16, section 8). 511 requirements. | The owning PM’s board check of prototype v2.99z19 and decision on the tax floor, December 14. |`
- **v0.73** — `|  | Ammar Mughamis | v0.73: peer review brush-ups. An open Tasks group’s row stays pinned under the table header while staff scroll, as in reports (S1-R18). Receive Parts shows the grey hint “Check this against the total on the vendor invoice.” under the filled-in Vendor invoice total in place of an automatic Totals match (S6-R19, section 8). Work order numbers show without a WO prefix (S1-R31, S6). Design matches prototype v2.99z22. 511 requirements. | Peer review with Chris Ward and the owning PM’s wording choice, December 14. |`
- **v0.74** — `|  | Ammar Mughamis | v0.74: keeps the receiving and ordering fixes Product makes on today’s screens this year. Receive Parts shows Part Number and Description as separate columns, and staff edit both in place on work-order and part-sale lines (S6-R26, S6-R37, S14-R1). On the work order, Auth To Order parts have checkboxes under their line, ticked by default, with a checkbox for the whole work order and Order (N) (S4-R15, S4-R3, S2-R2, section 8). Completing a line keeps Order on its parts (S4-R19). Design matches prototype v2.99z23. 512 requirements. | Chris Ward’s alignment with the year-end fixes from the December 9 design review, and the owning PM’s agreement, December 14. |`
- **v0.75** — `|  | Ammar Mughamis | v0.75: rules matched to the ordering and receiving fixes SV-14242 ships on today’s screens this year, with part statuses from the Work Order Status Flow page. A part is Quoted with a description, quantity and sell price, and Send Quote needs a description, quantity and a sell price or cost (S1-R17, S1-R29, S1-R30, S1-R31, section 8). Undo Placement on an unapproved line can leave a part Requested (S5-R16). Receive from a work-order part ticks the vendor’s other waiting parts on that work order (S6-R1). The bulk receive page keeps its updated layout (S6-R25). A part that comes off its PO after its work order or part sale is invoiced, paid or closed can be ordered again, and Cancel the Rest covers closed work orders (S1-R29, S5-R14, S5-R24, S5-R25). Part-sale reorders go on the sale’s PO, and Require Ordering Parts and Require Receiving Parts Before Completion apply only to work orders (S3-R18, S5-R24, S8-R17). Work-order part checkboxes start unticked, with Order in a bar while parts are ticked (S4-R15, S4-R3, S2-R2, section 8). Design matches prototype v2.99z24. 512 requirements. | Chris Ward’s rule changes for SV-14242 and the owning PM’s agreement, December 15. |`
- **v0.75 wording** — `|  | Ammar Mughamis | v0.75 wording: the locked tick box in the Cancel the Rest confirmation covers closed jobs, as S5-R24 does (S5-R6, section 8). A part reordered under S5-R24 takes its received cost (S9-R30). 512 requirements. | Chris Ward’s wording review and the owning PM’s agreement, December 15. |`
- **v0.76** — `|  | Ammar Mughamis | v0.76: the December 16 design review with the design authority and Chris Ward, matched to the z25 prototype. Requested: Send Quote is removed; Tasks and the work order edit the same part record, and the tab shows Sell Price and Margin (S1-R17, S1-R19, S1-R30, S1-R31, S1-R35, S1-E4, S2-R16, section 8). Group By opens on Work Order and is saved for each user; with Require Ordering Parts off, Auth To Order is hidden (S1-R2, S1-R15, S1-R16, S1-R45). + Add Part uses the work order’s add-part row, with a Destination search, a line picker and + Add Part under each Inventory vendor group (S1-R44, S1-R48). Inventory shows Min and Max as two columns (S2-R27), and the attention list shows Created By (S3-R15). Receive Parts: Total is calculated, staff change Tax to match the vendor invoice, a discount is a negative vendor charge, and staff choose the bin for a part with several bins (S6-R4, S6-R13, S6-R19, S6-R20, S13-R6). The typed vendor invoice total, its mismatch and missing-total holds and Reconcile Vendor Invoice are retired, and a missing line cost holds as Line cost missing (S5-R5, S6-R25, S6-E8, S9-R25, S13-R23, S13-R28, S13-R31, S13-R40, S13-R53, S13-R63, S19-E4, section 8). Continue Receiving is offered on any unpaid vendor invoice in an open period whose POs still have parts to receive, which is how a part billed before it arrives is received (S13-R4, S13-R56, S13-N3, S13-N5). Every vendor charge posts to the Other Vendor Charges account, and the Vendor Discount account is removed (S13-R15, S17-R2, S18-R2, S18-R13, S18-R14, S18-R15). Out of scope: a Parts setting that forces a typed total. Retired: S6-R18, S6-R34, S6-R35, S6-E9, S6-E10, S9-R22, S9-R23, S9-R26, S13-R26, S13-R27, S13-R29, S13-R30, S13-R43. 499 requirements. | Design review with the design authority and Chris Ward, and the owning PM’s decisions, December 16. |`
- **v0.77** — `|  | Ammar Mughamis | v0.77: the owning PM’s review of the z25a prototype, matched to z25b. Assignee is read-only: it shows who last acted on each part, a part nobody has acted on shows a blank Assignee, and the filter offers No one yet; Pick Up, Assignee for ticked and the Reassign parts tasks permission are removed (S1-R22, S1-R33, S2-R16, S2-R31, S15-R18, Story 16, section 8). Each editable row on Requested, Auth To Order and Receive has Save, disabled until the row is complete; edits are held until Save, the Requested bar’s Save saves every ticked row, all or none, and a Requested part is Quoted only on Save (S1-R19, S1-R21, S1-R25, S1-R28, S1-R31, S1-R43, S1-E4, S2-R13, S2-R16, section 8). + Add Part is a link under each work-order and part-sale group’s lines on every tab and under each Inventory vendor group, and the toolbar button is Add Part (S1-R36, S1-R42, S1-R44, S1-R48). Tasks tables fit the page width, column headers may wrap to two lines, and long read-only descriptions wrap (S1-R33, S1-R37, S1-R38). Retired: S1-R23, S1-R26, S16-R21. 496 requirements. | The owning PM’s review of prototype v2.99z25a |`
- **v0.78** — `|  | Ammar Mughamis | v0.78: the Tasks tabs are ordered Requested, Auth To Order, Inventory and Receive, and Tasks opens on Requested (S1-R2), matching prototype v2.99z25c. 496 requirements. | The owning PM’s decision after the December 16 design review |`
- **v0.79** — `|  | Ammar Mughamis | v0.79: while two or more parts are ticked, each row’s Order and Receive buttons stay visible and disabled with a tooltip pointing to the bar (S2-R31), matching prototype v2.99z25d. 496 requirements. | The owning PM’s review of prototype v2.99z25c |`
- **v0.80** — `|  | Ammar Mughamis | v0.80: the PRD follows prototype v2.99z25f, from the designer’s review on December 17. A partly received part shows “1 remaining” (S1-R6, S6-R40). Group By is a filter chip (S1-R45). Select all ticks only the parts in open groups (S2-R19). The bar takes the toolbar’s place (S2-R30). A failed order or receipt shows a toast with a Try again button (S2-R10, S6-R11). The invoice-changed message is a yellow alert under the title (S13-R11). A part number already in use shows short text under the field (S14-R9). History pages have Who, Event, Date and Time columns (S15-R19). On Edit Vendor Invoice, the paid or closed-period alert and the accounting alert are full width under the title (S13-R16, S13-R67, section 8). 496 requirements. | The designer’s review of the master prototype, December 17 |`
- **v0.81** — `|  | Ammar Mughamis | v0.81: every message that ends in Try again now has a Try Again button instead, and the button runs the failed action again with the entries kept (S1-R8, S1-R21, S2-R10, S3-R8, S3-R9, S5-R10, S6-R11, S9-R13, S10-R3, S12-R11, S13-R16, S13-R57, S13-R64, S15-R9, S19-R7, section 8). Messages that ask staff to do something first are unchanged. 496 requirements. | The owning PM’s review of the master prototype, December 17 |`
- **v0.82** — `|  | Ammar Mughamis | v0.82: screens outside the feature stay as today. Removed the whole-job arrival marker (Story 12 keeps only the Waiting On Parts link to Receive Parts), the default-on Waiting On Parts column, the rebuilt completion-blocked message, the Delete Work Order block, purchasing events on Part History and the work order’s tick-and-Order bar; the work order keeps today’s Order button on each part (S4-R15). POs open on release day stay off Tasks, can be deleted together with Delete POs, and lose only their unreceived lines (S15-R5, S15-R30, S15-R31). The Vendor Invoices list shows Multiple orders and Multiple work orders with a tooltip (S13-R15). 484 requirements. | The owning PM’s scope review after the huddle with Milos Vasic, December 17 |`
- **v0.83** — `|  | Ammar Mughamis | v0.83: a PO open on release day also leaves the Open before release view, with its parts going to the Receive tab, when staff add a part to it (S15-R5). Each row in that view has Delete PO in its ⋮ menu for one PO (S15-R30). 484 requirements. | The owning PM’s run-through with Chris Ward, December 17 |`
- **v0.84** — `|  | Ammar Mughamis | v0.84: on Tasks, Receive works on one vendor’s parts at a time. With parts from more than one vendor ticked, it shows a warning toast instead of opening Receive Parts (S6-R2, §8). 484 requirements. | The owning PM’s prototype review before the design review, December 17 |`
- **v0.85** — `|  | Ammar Mughamis | v0.85: New PO has no “Save now, add the details later” checkbox. Save & Close with no vendor or no parts asks “Save now and add the details later?”, with Cancel and Save as Draft (S3-R13, S3-R14, S6-R15, §8). 484 requirements. | The owning PM’s prototype review, December 18 |`
- **v0.86** — `|  | Ammar Mughamis | v0.86: New PO part lines have a Destination, and a line with none is a missing detail (S3-R13, S3-R14, S3-R15, S3-R21 to S3-R24, §8). Missing costs show an amber “Cost missing” hint that doesn’t block saving (S13-R70). Vendors becomes Vendors and Carriers, with a Carriers tab and New Carrier (S10-R21 to S10-R24). Require Picking Inventory Parts is followed as today (S1-R50). 494 requirements. | The owning PM’s review with Chris Ward, December 18 |`
- **v0.87** — `|  | Ammar Mughamis | v0.87: A PO with no lines always shows in the attention modal as Parts Missing, and its No Parts Yet group on Receive has + Add Part (S1-R49, S3-R25, S3-R26). 496 requirements. | The owning PM’s prototype review, December 18 |`
- **v0.88** — `|  | Ammar Mughamis | v0.88: Changes from the final design review with Fabian and Chris Ward, December 18. Drafts replaces the attention button on Tasks (S3-R15, §8). Destination starts as Inventory, and a work order with more than one line asks which line (S3-R23, S3-R26, S3-R27). POs open on release day show on the Receive tab, with a PO Created column and an Overdue clock from release day (S1-R54, S15-R5, S15-R10). Receive tab: a Status column with Cancel, editable vendor, cost and sell price, and one vendor at a time (S1-R39, S1-R43, S1-R55, S5-R5, S6-R2). Unsaved edits are marked and asked about once (S1-R51 to S1-R53). Moved lines are highlighted (S1-R56). Receive Parts: editable vendor and sell price, no Show other waiting (S6-R1, S6-R29, S6-R37, S6-R49). Carriers are vendors, with no tracking number (S10-R3, S10-R25, S10-R26). Quick Receive is new (S6-R42 to S6-R48). 506 requirements. | Final design review with Fabian and Chris Ward, December 18, and the owning PM’s answers |`
- **v0.89** — `|  | Ammar Mughamis | v0.89: Matches prototype v2.99z25x. The assignee is set only from the login of the staff member who acts on a part; no screen lets staff set it, and no Tasks tab shows an Assignee column (S1-R22, S1-R30, S2-R27). The Assignee filter is a chip beside Group By, like today’s Work Orders filters, and Group By’s X returns it to Work Order (S1-R33, S1-R36, S1-R45, S1-R57). On the Receive tab the Status column shows “\[N\] remaining” on one line with Cancel under it (S1-R6, S1-R39). Work Order and Part Number headers stay on one line, and Sell Price is centred (S1-R37). 507 requirements. | The owning PM’s prototype review, December 18 |`
- **v0.90** — `|  | Ammar Mughamis | v0.90: Matches prototype v2.99z25y. Phone screens removed: they were drawn for a mobile app that isn't released, and PRD-27 designs nothing for it. The design lists of Stories 1, 2 and 11 no longer cite phone boards, S2-R19 no longer describes a phone layout, and §6 no longer mentions phone boards. Staff who open the web app on a phone see the same feature. 507 requirements. | The owning PM’s decision, December 19 |`
- **v0.91** — `|  | Ammar Mughamis | v0.91: Matches prototype v2.99z25z. Quick Receive part lines have a Destination column, which starts as Inventory, as on New PO (S6-R44, S6-R45). 507 requirements. | The owning PM’s prototype review, December 19 |`
- **v0.92** — `|  | Ammar Mughamis | v0.92: Three sentences now match the current rules. S2-R13: on the Receive tab staff edit part number, description, vendor, cost and sell price and save them with the row’s Save (S1-R43). S15-R31: a release-day PO is deleted with Delete PO on PO detail (S5-R13). S15-E2 no longer offers a way to confirm an old PO is outstanding. Jira matched to the PRD. 507 requirements. | The PRD and Jira sync check, December 19 |`
- **v0.93** — `|  | Ammar Mughamis | v0.93: Two sentences match the current rules. S1-R1: Tasks opens grouped by work order, as S1-R16 and S1-R45 say. S13-R53: the status tooltip lists hold reasons in the S13-R23 order. New S5-N7, agreed December 15 and until now only in Jira: receiving a replacement part doesn’t let the same sale be credited to the customer twice. Jira matched to the PRD. 508 requirements. | The PRD and Jira sync check, December 19 |`
- **v0.94** — `|  | Ammar Mughamis | v0.94: Second sync check. S5-R8 and S5-R9 retired: Delete Work Order has no block, so there is no Resolve message and no Reassign to Inventory step (S5-R7). S5-R6: closed jobs lock the quantity like invoiced and paid ones. S1-R43: the part number follows S14-R1. Section 2 and S6-R4 name Quick Receive (S6-R42). S14-R12 cites S1-R48. S14-R1: a locked part number shows as read-only text with a tooltip giving the reason, and a cancelled line’s part number is locked (section 8). Jira matched to the PRD. 506 requirements. | Second PRD and Jira sync check, December 19 |`
- **v0.95** — `|  | Ammar Mughamis | v0.95: Check of v0.94. S14-R1: part-number editing is on work-order and part-sale lines (S6-R37), and a part-sale line takes the new number too. A filled number also locks once a part sale is invoiced or paid. A line the user can’t receive shows no part-number tooltip, whatever else applies (S16-R20). Section 8 lists the part-number tooltips in the order they apply, with the screens each shows on. Changes from today lists the new tooltip. 506 requirements. | Check of PRD Draft v0.94, December 19 |`
- **v0.96** — `|  | Ammar Mughamis | v0.96: Ammar’s December 19 answers to the v0.95 re-check. Inventory PO lines keep today’s part-number editing (S14-R1). With Require Ordering Parts off, work-order and part-sale parts skip Order and go to the Receive tab (S1-R15, S8-R17). S4-R1, S5-R14, S5-R25 and S6-R37 follow. A closed Internal or No Charge work order locks the part number, and the description follows today’s locks (S14-R1). A line’s core can’t be changed after receipt (S13-R16). A Line cost missing hold leads to Edit Vendor Invoice (S13-R63). Add Part on a work-order PO starts at Inventory (S2-R29). Wording fixes: S9-R18, S15-R26, S15-R28, S15-R29, S6-R46, S3-R15, S3-R20, S5-R1, S6-R38, S16-R9, S1-E2, section 2 and section 8. 506 requirements. | Re-check of PRD Draft v0.95, December 19 |`
- **v0.97** — `|  | Ammar Mughamis | v0.97: The rest of the v0.95 re-check, verified against v0.96. On a Complete work order, Order places a part that came off its PO, as after Cancel (S5-R24). The Remove Item message names the Requested tab for a part on a line awaiting approval (section 8). Wording, messages and rule references aligned across the PRD and Jira. 506 requirements. | Verified re-check of PRD Draft v0.95, December 19 |`
- **v0.98** — `|  | Ammar Mughamis | v0.98: PM grill and Engineering PRD review of v0.97, December 19. At release, unordered part-sale parts go to Receive when Require Ordering Parts is off (S15-R32). Quick Receive works without See Financial Data, with costs left for the office (S6-R42), and its Sell Price follows the pricing matrix (S6-R44). Deleting a Quick Receive vendor invoice removes what it created (S13-R71). Destinations are open jobs as today (S13-R9). A receipt with a saved vendor invoice number is added to it after a confirmation (S13-R4, S13-R10, S13-R72). Changing a vendor invoice’s vendor needs See Financial Data (S13-R16). Vendor invoices saved before release under the same number stay separate (S9-R25). 509 requirements. | The owning PM’s December 19 grill answers and answers to the Engineering PRD review |`
- **v0.99** — `|  | Ammar Mughamis | v0.99: Engineering PRD review answers, December 19. History pages list events newest first, 50 at a time (S15-R19). Rollout says clients on Accounting Hub or QuickBooks are told before release to set a Freight account. 509 requirements. | The owning PM’s answers to the Engineering PRD review’s Consider items |`
- **v1.0** — `|  | Ammar Mughamis | v1.0: Engineering PRD review of the v0.98 changes, December 19. Adding a receipt to a saved vendor invoice keeps its date and adds the typed tax, freight and charges, and the confirmation shows the new total (S13-R4, S13-R10). Deleting a vendor invoice takes off its Quick Receive lines and returns the rest to Receive (S13-R71). A cost entered later on a line saved without one prices it from the matrix (S9-R24). §2 wording. 509 requirements. | The owning PM’s answers to the Engineering PRD review of v0.98 |`
- **v1.1** — `|  | Ammar Mughamis | v1.1: two fixes from the Engineering PRD review, December 20. The save button is disabled only when a duplicate is blocked; a number that can take more parts asks first (S6-R38). A receipt matching several older vendor invoices goes to the most recent one that can still take parts, or is blocked (S9-R25). 509 requirements. | The owning PM’s answers to the Engineering PRD review |`
- **v1.2** — `|  | Ammar Mughamis | v1.2: Quick Receive decisions with Chris Ward, December 20. When staff without See Financial Data use Quick Receive, each part line is saved with its cost missing, and the first cost prices it from the pricing matrix (S6-R50, S9-R24, S13-R28). Quick Receive lines need a part number and description, and work-order and part-sale lines need a Sell Price, as today (S6-R46). Stock received with a blank cost goes into Avg Cost at $0.00, as today (S9-R32). Wording fix: S9-R12. 510 requirements. | The owning PM’s decisions with Chris Ward |`
- **v1.3** — `|  | Ammar Mughamis | v1.3: Quick Receive keyboard focus. Quick Receive opens with the cursor in Vendor. + Add Part puts the cursor in the new line’s Part Number, and Tab moves through the line, its delete icon, the next line and + Add Part (S6-R43, S6-R44). Fabian approved the Quick Receive changes on December 20. Design is prototype Main v2.99z31. 510 requirements. | Fabian’s approval of the Quick Receive changes, December 20 |`

### 4b. Retired IDs paragraph (verbatim)

> **Retired IDs.** These IDs are not reused. Retired in v0.28: S6-R23, S6-R24, S7-R1, S7-R2, S7-R3, S7-N2, S7-E2, S9-R17, S9-R19, S9-R27, S9-R28, S10-R8, S10-R9, S10-R12, S10-E4, S11-R2, S11-R4, S11-R9, S11-R13, S11-R14, S11-R15, S11-R18, S11-R19, S11-E5, S13-R13, S13-R22, S13-R38, S13-E1, S13-E3, S13-E7, S16-R15, S16-R16, S16-R17, S16-R18. Retired before v0.27: S1-R11, S1-R13, S8-R5, S8-R8–R15, S8-E3, S9-R5, S9-R6, S9-R7, S9-R10, S9-R11, S10-R5, S10-R13, S10-R14, S10-R15, S11-R5, S11-R6, S11-R10, S13-R20, S13-R21, S13-R36, S17-R8, S17-R9, S18-R8. Retired in v0.30: S7-N1, S7-N3. Retired in v0.32: S1-N3, S1-R14, S1-R27, S4-R7, S4-R8, S4-R11, S4-E2, S4-E3, S7-R11, S7-R15, S7-E4. Retired in v0.33: S10-R11. Retired in v0.34: S2-R17. Retired in v0.35: S9-R16, S9-R31. Retired in v0.36: S9-R35. Retired in v0.47: S1-R34. Retired in v0.48: S2-R12, S2-R26, S2-E2. Retired in v0.49: S16-R3, S16-E1. Retired in v0.51: S2-R5, S2-R6, S2-R7, S2-R8, S13-R46. Retired in v0.55: S6-R14, S6-R16, S6-R17, S6-R30, S6-R31, S6-E12, S7-R6, S7-R7, S13-R24, S13-R25. Retired in v0.56: S15-R17, S15-E3. Retired in v0.69: S6-R8. Retired in v0.76: S6-R18, S6-R34, S6-R35, S6-E9, S6-E10, S9-R22, S9-R23, S9-R26, S13-R26, S13-R27, S13-R29, S13-R30, S13-R43. Retired in v0.77: S1-R23, S1-R26, S16-R21. Citations of other PRDs carry a prefix: TP- for Tiered Pricing (for example Tiered Pricing TP-S10-R1), FPC- for Fiscal Period Closure, SM- for Simple Mode and PL- for Part Lifecycle. Retired in v0.82: S12-R1 to S12-R8, S12-R11, S12-N1, S12-N2, S12-E1, S12-E2, S8-R18. Retired in v0.88: S10-R20 to S10-R24, S15-R16, S15-R30. Retired in v0.94: S5-R8, S5-R9.

### 4c. What was REMOVED or REVERSED — analysis (so no case tests it)

Quotes are verbatim from the entries above; the plain note after the arrow is mine.

**Latest versions v1.0 – v1.3 (19–20 Dec 2026) — all additions/clarifications, no removals:**
- **v1.0** — "Adding a receipt to a saved vendor invoice keeps its date and adds the typed tax, freight and charges, and the confirmation shows the new total (S13-R4, S13-R10). Deleting a vendor invoice takes off its Quick Receive lines and returns the rest to Receive (S13-R71). A cost entered later on a line saved without one prices it from the matrix (S9-R24)." → refines v0.98.
- **v1.1** — "The save button is disabled only when a duplicate is blocked; a number that can take more parts asks first (S6-R38). A receipt matching several older vendor invoices goes to the most recent one that can still take parts, or is blocked (S9-R25)." → narrows when Save is disabled.
- **v1.2** — "When staff without See Financial Data use Quick Receive, each part line is saved with its cost missing, and the first cost prices it from the pricing matrix (S6-R50, S9-R24, S13-R28). Quick Receive lines need a part number and description, and work-order and part-sale lines need a Sell Price, as today (S6-R46). Stock received with a blank cost goes into Avg Cost at $0.00, as today (S9-R32)."
- **v1.3** — "Quick Receive opens with the cursor in Vendor. + Add Part puts the cursor in the new line’s Part Number, and Tab moves through the line, its delete icon, the next line and + Add Part (S6-R43, S6-R44). Fabian approved the Quick Receive changes on December 20. Design is prototype Main v2.99z31."

**v0.9x (19 Dec) — changes touching Stories 14–19:**
- **v0.92** — "S15-R31: a release-day PO is deleted with Delete PO on PO detail (S5-R13). S15-E2 no longer offers a way to confirm an old PO is outstanding." → no confirm-outstanding action for old POs; Delete POs (bulk, v0.82) gone.
- **v0.94** — "S5-R8 and S5-R9 retired: Delete Work Order has no block, so there is no Resolve message and no Reassign to Inventory step" · "S14-R1: a locked part number shows as read-only text with a tooltip giving the reason, and a cancelled line’s part number is locked".
- **v0.95** — "S14-R1: part-number editing is on work-order and part-sale lines (S6-R37), and a part-sale line takes the new number too. A filled number also locks once a part sale is invoiced or paid. A line the user can’t receive shows no part-number tooltip, whatever else applies (S16-R20)."
- **v0.96** — "Inventory PO lines keep today’s part-number editing (S14-R1). With Require Ordering Parts off, work-order and part-sale parts skip Order and go to the Receive tab (S1-R15, S8-R17)." · "A closed Internal or No Charge work order locks the part number, and the description follows today’s locks (S14-R1)." · wording fixes S15-R26, S15-R28, S15-R29, S16-R9.
- **v0.98** — "At release, unordered part-sale parts go to Receive when Require Ordering Parts is off (S15-R32)." · "A receipt with a saved vendor invoice number is added to it after a confirmation (S13-R4, S13-R10, S13-R72)." → in-app no longer a hard block; **the Open API still refuses a second receive (S19-R2)**.
- **v0.99** — "History pages list events newest first, 50 at a time (S15-R19). Rollout says clients on Accounting Hub or QuickBooks are told before release to set a Freight account."

**Reversals a case writer must not follow from older text:**
- **Release-day open POs on Tasks.** v0.82: "POs open on release day stay off Tasks, can be deleted together with Delete POs, and lose only their unreceived lines (S15-R5, S15-R30, S15-R31)." v0.83: "also leaves the Open before release view … Each row in that view has Delete PO in its ⋮ menu for one PO (S15-R30)." → **REVERSED by v0.88**: "POs open on release day show on the Receive tab, with a PO Created column and an Overdue clock from release day (S1-R54, S15-R5, S15-R10)", and **S15-R30 retired in v0.88**; v0.92 sets Delete PO on PO detail. No "Open before release" view, no bulk "Delete POs", no row ⋮ Delete PO.
- **Purchasing events on Part History.** v0.47/v0.48 added them ("Today’s Part History page shows the new purchasing events") → **REMOVED by v0.82** ("purchasing events on Part History" removed); S15-R11 now: "Part History stays as today." Also "View Part History is dropped" (v0.48).
- **Purchase Orders list Audit Log.** v0.40 "Audit Log from ⋮ next to New PO"; v0.42 "Audit Log is a button right of New PO"; v0.55 "Audit Log, History and Add Part behind ⋮" → current S15-R23 says a ⋮ to the right of New PO with Audit Log first; S15-R29 puts Add Part and History in the row ⋮. (Design line still says "9.6 list Audit Log button" — open point.)
- **Receive Selected threshold.** S15-R26 (v0.42 "every PO can be ticked"; v0.96 wording) → shows at one ticked PO; today two.
- **Delete PO rights.** v0.33 "PO delete granted at release to roles that can delete POs today (S16-R19)" → v0.35/v0.36: uses Vendor and order management › Delete; current S16-R19 "No role gains or loses this right at release."
- **Approval permissions.** v0.18 "approval limits and the new Vendor Bills — Approve & Post permission" → **REMOVED v0.28** ("The Vendor Bills — Approve & Post permission and approval limits are removed; the existing See Financial Data and Create & Edit pair applies"); S16-R15–R18 retired. v0.21's "confirming separate vendor documents needs Vendor Bills — Approve & Post" is superseded.
- **Assignee / Reassign parts tasks permission (Story 16).** v0.55 added "A new Reassign parts tasks permission controls changing an assignee (S16-R21)" → **REMOVED v0.77** ("Pick Up, Assignee for ticked and the Reassign parts tasks permission are removed"; S16-R21 retired); v0.89 "The assignee is set only from the login of the staff member who acts on a part; no screen lets staff set it, and no Tasks tab shows an Assignee column".
- **Inventory page receiving (Story 16).** **REMOVED v0.49**: "The Inventory page stays as it is today: no Receive or Add to PO there … (S16-R3 and S16-E1 retired …)".
- **Vendor Discount account (Story 18).** v0.56 "Other Vendor Charges and Vendor Discount accounts" → **REMOVED v0.76**: "Every vendor charge posts to the Other Vendor Charges account, and the Vendor Discount account is removed (… S18-R13, S18-R14, S18-R15)"; a discount is a negative vendor charge.
- **Typed vendor invoice total / Reconcile.** v0.32 "Vendor invoice total starts as a suggestion staff confirm or overwrite"; v0.52 "Reconcile Bill" → **REMOVED v0.76**: "The typed vendor invoice total, its mismatch and missing-total holds and Reconcile Vendor Invoice are retired, and a missing line cost holds as Line cost missing (… S19-E4 …)". S19-E4 now uses the Line cost missing hold.
- **Carrier tracking number and Carriers tab.** v0.44 optional tracking number; v0.86 "Vendors becomes Vendors and Carriers, with a Carriers tab and New Carrier (S10-R21 to S10-R24)" → **REMOVED v0.88**: "Carriers are vendors, with no tracking number (S10-R3, S10-R25, S10-R26)"; S10-R20–R24 retired.
- **ETA.** **REMOVED v0.34**: "ETA removed completely (Ammar, Dec 6): no ETA on Tasks, PO detail, sort or Audit Log; S2-R17 retired." (v0.29's Purchase orders Follow-up and ETA columns were already dropped in v0.32.)
- **Price-change choice at receipt.** v0.28/v0.30 Keep / Apply choice → **REMOVED v0.35** ("the price-change choice is removed … S9-R16 and S9-R31 retired"). S15-R18 still cites "each Sell override (S9-R15)" — check S9-R15 in part 2.
- **Phone screens.** **REMOVED v0.90**: "Phone screens removed … Staff who open the web app on a phone see the same feature."
- **Story 12 arrival marker etc.** **REMOVED v0.82**: "Removed the whole-job arrival marker …, the default-on Waiting On Parts column, the rebuilt completion-blocked message, the Delete Work Order block, purchasing events on Part History and the work order’s tick-and-Order bar"; retired S12-R1 to S12-R8, S12-R11, S12-N1, S12-N2, S12-E1, S12-E2, S8-R18.
- **Send Quote.** Added v0.33, **REMOVED v0.76** ("Requested: Send Quote is removed").
- **Global search for fully received POs.** v0.56 "fully received POs found by global search (S15-R1; S15-R17 and S15-E3 retired)".
- **"Not a separate bill"** became "Not A Separate Vendor Invoice" (v0.69 labels); "bill" wording replaced by "Vendor Invoice" (v0.55) — older entries say "bill".

**Story 14–19 history in brief (for the "From" of each case):** S14-R9 short text under the field (v0.80); S14-R11/R12 periods rule from bug SV-13874 (v0.41, extended v0.46–v0.48); S15-R19 History columns Who, Event, Date, Time (v0.80) and newest-first 50 at a time (v0.99); S15-R27 / S16-R10 breadcrumbs replace Back (v0.71); S15-R25 Audit Log access (v0.56); S16-R20 read-only line is new (v0.37–v0.38); S17-R1 last-21 characters (v0.30), linked credits to QuickBooks (v0.51–v0.52), reference-in-use reason (v0.64); S17-R4 QuickBooks check covers delete and in-place total only (v0.60); S18-R5 one freight-account button label (v0.63); S18-R11 Accounting Hub reversal date (v0.56); S19-R2 lowest-PO rule and one PO per API receive (v0.33, v0.51, v0.56); S19-R9 deleted vendor invoice dropped from API (v0.53–v0.54).


---

## 5. Requirement id list (Stories 14–19)

**117 ids defined** (regex `^- (S1[4-9]-[A-Z]+[0-9]+):` over chars 0–47,449; all unique). Per story: S14 19, S15 35, S16 18, S17 12, S18 17, S19 16.

By kind: R (requirement, incl. error-handling rows) 89, N (negative) 14, E (edge) 14.

- **S14** (19): S14-R1, S14-R2, S14-R3, S14-R4, S14-R5, S14-R7, S14-R8, S14-R10, S14-R11, S14-R12, S14-N1, S14-N2, S14-N3, S14-E1, S14-E2, S14-E3, S14-E4, S14-R6, S14-R9
- **S15** (35): S15-R1, S15-R2, S15-R3, S15-R4, S15-R5, S15-R32, S15-R6, S15-R7, S15-R8, S15-R10, S15-R31, S15-R11, S15-R12, S15-R13, S15-R14, S15-R15, S15-R18, S15-R19, S15-R20, S15-R21, S15-R22, S15-R23, S15-R27, S15-R28, S15-R29, S15-R24, S15-R25, S15-R26, S15-N1, S15-N2, S15-N3, S15-E1, S15-E2, S15-E4, S15-R9
- **S16** (18): S16-R1, S16-R2, S16-R19, S16-R20, S16-R4, S16-R5, S16-R6, S16-R7, S16-R8, S16-R9, S16-R11, S16-R12, S16-R13, S16-R14, S16-N1, S16-N2, S16-E2, S16-R10
- **S17** (12): S17-R1, S17-R2, S17-R3, S17-R4, S17-R5, S17-R6, S17-R10, S17-R11, S17-N1, S17-N2, S17-E1, S17-R7
- **S18** (17): S18-R1, S18-R2, S18-R3, S18-R4, S18-R5, S18-R12, S18-R13, S18-R14, S18-R15, S18-R6, S18-R9, S18-R11, S18-R10, S18-N1, S18-N2, S18-E1, S18-R7
- **S19** (16): S19-R1, S19-R2, S19-R3, S19-R4, S19-R5, S19-R6, S19-R8, S19-R9, S19-R10, S19-N1, S19-N2, S19-E1, S19-E2, S19-E3, S19-E4, S19-R7

**Gaps in numbering inside Stories 14–19, all accounted for by the Retired IDs paragraph:** S15-R16 (retired v0.88), S15-R17 (v0.56), S15-R30 (v0.88), S15-E3 (v0.56); S16-R3 (v0.49), S16-R15–R18 (v0.28), S16-R21 (v0.77), S16-E1 (v0.49); S17-R8, S17-R9 (before v0.27); S18-R8 (before v0.27). No case may test a retired id.

Ids from other stories cited inside Stories 14–19 (49; defined in PRD parts 1–2): S1-R15, S1-R19, S1-R21, S1-R25, S1-R43, S1-R48, S1-R54, S1-R7, S2-R4, S3-R10, S3-R7, S5-R12, S5-R13, S5-R15, S5-R16, S5-R20, S5-R5, S6-R13, S6-R15, S6-R25, S6-R37, S6-R5, S7-N5, S7-R10, S7-R9, S8-R17, S9-R1, S9-R12, S9-R13, S9-R15, S10-R16, S10-R17, S10-R3, S10-R4, S11-R17, S13-R15, S13-R16, S13-R23, S13-R28, S13-R33, S13-R35, S13-R41, S13-R42, S13-R44, S13-R52, S13-R57, S13-R61, S13-R64, S13-R7. Note "PL-S7-N5" in S14-R12 is Part Lifecycle's id, not this PRD's S7-N5; "S13-R41/R42" in S16-R9 cites S13-R42 as well.

---

## 6. Open points (all "Unclear / conflicting" items, candidate PO questions)

1. **S14-R1** — An EMPTY part number on an invoiced/paid work order: the lock applies "when it is filled", so is an empty number still editable after invoicing? (Closed Internal/No Charge locks filled or empty.)
2. **S14-R1** — Description read-only on an inventory part: no tooltip text is given — is there a tooltip, or plain read-only text?
3. **S14-R1** — Description tooltip is listed for "Tasks and in Receive Parts" only — what does PO detail show for a locked description?
4. **S14-R1** — Is 'pick a different part for an inventory line' on PO detail an in-place edit of the number or a part picker? No label given.
5. **S14-R1** — Does an in-place number edit on Tasks Requested (no PO line yet) behave the same? Text says 'the PO line and the work-order or part-sale line take the new number'.
6. **S14-R1** — Section 8 order lists 'cancelled' second; a cancelled line that was partly received — first reason = received? (order is explicit, so yes; confirm in design).
7. **S14-R2** — Which lookup screens are in scope is not listed ('lookup'); design board 12.6 shows lookup at another location.
8. **S14-R3** — The control used to designate the Current part number and where Last received number shows are not named in the PRD; take from design boards 12.1–12.5.
9. **S14-R5** — Where the 'actually received number' is visible to a tester (PO history row, vendor invoice line?) is not stated.
10. **S14-R8** — 'show the permitted conflicting part' — what shows when the user is NOT permitted to see the conflicting part?
11. **S14-R10** — Mostly a scope statement; little to test beyond 'no automatic suggestion'.
12. **S14-R12** — Inventory import path and its error text are not given in this PRD.
13. **S14-R12** — When a typed number on the Requested tab matches neither exactly (e.g. 33.234), which part, if any, is matched?
14. **S14-N3** — The inactive message text is not quoted in the PRD (today's wording needed from production/repository labels).
15. **S14-R6** — No failure message is defined if Save Link fails.
16. **S14-R9** — Tooltip when the user is not permitted to see the conflicting part is not defined.
17. **S15-R1** — Finding a PO by part number in global search is new (change log v0.37) — confirm global search result type shows POs.
18. **S15-R2** — 'shows open POs, with their related receipts, vendor invoices and current operational issues where permitted' vs 'keeps today’s columns' — where are receipts/vendor invoices/issues shown if the columns don't change?
19. **S15-R3** — How a line is 'moved' between work orders in this feature is in another story (S7-R10) — confirm the move path.
20. **S15-R4** — Needs a pre-release PO: run on staging with data created before deployment (Rule 151).
21. **S15-R5** — Change log v0.82/v0.83 said release-day POs stay off Tasks / in an 'Open before release' view; v0.88 reversed this (they show on Receive). Confirm no 'Open before release' view remains in the design.
22. **S15-R8** — Where Receive Later is used today (work order screen) is not described here.
23. **S15-R31** — Differs from S5-R14 (a normal Delete PO returns parts to Auth To Order/the tab S1-R29 gives them) — deliberate exception; worth a case pair.
24. **S15-R18** — Exact Audit Log event names for most items (e.g. Undo placement, PO number assignment, Receive Later) are not quoted.
25. **S15-R18** — 'each Sell override (S9-R15)' — confirm S9-R15 still exists (S9-R16 retired).
26. **S15-R19** — 'after Audit Log where both apply' — which row ⋮ has an Audit Log item? The Purchase Orders Audit Log is in the list-level ⋮ (S15-R23), not a row.
27. **S15-R21** — State labels come from S3-R10/S5-R12 (part 1).
28. **S15-R22** — 'most recently created' vs S15-R15 'record each vendor order separately on the work-order PO' — a new vendor's order on the latest legacy PO? Confirm.
29. **S15-R23** — Change log v0.42 says 'Audit Log is a button right of New PO' and Story 15 design cites '9.6 list Audit Log button'; S15-R23 says a ⋮ menu with Audit Log first. Button or menu?
30. **S15-R27** — 'Delivery: [number]' — is [number] the vendor invoice number? The page is called 'vendor invoice page'.
31. **S15-R27** — Breadcrumb for a vendor invoice opened from a PO's History or from global search is not stated.
32. **S15-R28** — Is a PO with all remaining lines cancelled (Cancel the Rest) 'fully received'?
33. **S15-N3** — Still mentions 'Part-history events' though v0.82 removed purchasing events from Part History — stale wording?
34. **S15-E1** — How 'unavailable events' are distinguished on screen beyond the S15-R4 banner is not stated.
35. **S15-E2** — 'in Purchase orders' — the Overdue pill is a Tasks feature (S1-R7); does the Purchase Orders list show Overdue at all?
36. **S15-R9** — Empty-history display text is not defined.
37. **S16-R6** — Quick Receive without See Financial Data saves lines with cost missing (S6-R50) — consistent; Sell Price on Quick Receive follows the matrix.
38. **S16-R7** — 'direct navigation/submission cannot perform it' — direct submission is not manual-testable; direct URL navigation is.
39. **S16-R9** — Many cited ids are in parts 1–2; 'release' here = what action?
40. **S16-R14** — Where Receive Later appears in Tasks is not described.
41. **S16-E2** — 'without gaining full PO details' — which PO details are visible is not defined (boards 1.7/1.8).
42. **S17-R1** — How the 'distinct shortened reference' is generated on retry is not defined, so the expected reference can't be stated.
43. **S17-R1** — Where on the vendor invoice page 'QuickBooks reference' shows, and whether it shows when the number fits.
44. **S17-R4** — Which setup gaps a tester can create by hand to force a failure (freight account, vendor charges account) vs real QuickBooks outages.
45. **S17-R6** — 'confirmed inventory/job-cost and closed-period treatment' — not defined here.
46. **S17-R11** — 'any work-order, part-sale or inventory PO created during receiving' — Receive no longer creates POs (v0.55, S6-R15); Quick Receive (S6-R42) may. Confirm which flow creates a PO during receiving.
47. **S17-R7** — Where this message shows (toast on Receive Parts? Tasks?) is not stated.
48. **S18-R3** — Replay is backend; double-click Save on Receive Parts is the manual proxy.
49. **S18-R5** — Where Retry appears for an Accounting Hub hold (vs the QB Unexported Retry) is not stated; is the hold cleared automatically when the account is set?
50. **S18-R14** — S18-R5 uses 'Open Accounting Hub settings' for freight, S18-R14 'Choose Vendor Charges Account' — two different button styles; confirm both labels in design.
51. **S18-R15** — No 'Retry before mapping' message is given (S18-R12 has one for freight).
52. **S18-E1** — Not manually reproducible; developer/automation.
53. **S18-R7** — Which conditions show this message vs a hold reason (Freight account needed) is unclear.
54. **S19-R1** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
55. **S19-R2** — In-app a matching number is added after a confirmation (S13-R4/R10) while the API refuses — deliberate; the refusal message text is not quoted.
56. **S19-R2** — Name of the 'new field' listing every PO is not given.
57. **S19-R3** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
58. **S19-R4** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
59. **S19-R5** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
60. **S19-R6** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
61. **S19-R8** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
62. **S19-R9** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
63. **S19-R10** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
64. **S19-N1** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
65. **S19-N2** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
66. **S19-E1** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
67. **S19-E2** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
68. **S19-E3** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
69. **S19-E4** — Field names are not defined in the PRD ('Engineering defines the fields with him') — expected API shape unknown.
70. **S19-R7** — Story 19 is 'API only' with no board, yet this message has a Try Again button — which screen shows it?
71. **Section 8** — Accounting Hub hold reasons are sentence case ("Freight account needed", "Vendor charges account needed") while the QuickBooks QB Unexported reasons are Title Case ("Freight Account Needed", "Vendor Charges Account Needed"). Deliberate per system?
72. **Story 15 design line vs S15-R23** — design cites "9.6 list Audit Log button" while S15-R23 says Audit Log is the first item of a ⋮ menu to the right of New PO.
73. **Change Log** — the Date column is empty in every row; dates exist only inside the text, so "latest wins" ordering relies on version numbers.
74. **Story 17 trigger** — cites S10-R4 (carrier invoice completion); confirm S10-R4 still exists in part 2 (S10-R20–R24 were retired in v0.88).
75. **Story 19** — the vendor invoice API update (SV-14670, owner Dusan Bulovan) defines the fields; until it exists no API expected result can name a field except purchase_order_id and purchase_order_number.


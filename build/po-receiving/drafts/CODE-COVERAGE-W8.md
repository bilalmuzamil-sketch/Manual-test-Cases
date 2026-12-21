# Code coverage — W8 "What must not change" (PO and Receiving, 21 Dec 2026)

Feature squad: **PO and Receiving** (epic SV-13714, PRD Confluence 943128585 v146, PO Ammar Mughamis). Worker W8. Drafts: `DRAFTS-W8-2026-12-21.json` (137 drafts).
Updated 21 Dec 2026 after reading the review-decisions digest, the Ideal-Test-Case Standard and FLOWS.md in full, and the parts of DESIGN-VS-PRD.md that touch the screens these cases use (reading coverage at the bottom).

Every row of `build/po-receiving/v1-baseline/INVARIANTS.md` (90 rows: 65 CASE, 18 COVERED-BY-NEW, 7 PO-QUESTION) is listed below with the drafts that cover it,
or the story that already covers it (COVERED-BY-NEW, no W8 case). The eighth high-risk item (the Delivery status prompt, REROUTED, INVARIANTS.md
"8 highest-risk" item 7) is held draft **PR-INV-091**, question **W8-Q5**. Three PO-QUESTION rows (INV-32, INV-48, INV-77) are settled by PRD v146 together
with the review page's answers, so their questions are withdrawn and their cases released (kept in `PO-QUESTIONS-W8.md` under "Withdrawn").

Code is evidence of today's behaviour, never the expected result. Where a row had a PRD "as today" sentence with concrete words, the draft
asserts those words directly. Where the PRD is silent or says "unchanged" with no detail, the draft is a before-and-after comparison on
staging (Rule 141 conditions, Rule 149 "before" pictures on staging before deployment) and sits in **"To be Run On Staging"** (Rule 151).
Where code and PRD disagree, the draft is held and the question is in `PO-QUESTIONS-W8.md`.

## Folders
| Folder | Drafts |
|---|---|
| PO and Receiving > What must not change | 89 (of which 6 held) |
| PO and Receiving > To be Run On Staging | 46 |
| PO and Receiving > What must not change > API | 2 (Rule 4; AUTOMATION: HOLD, no_manual true) |

## Row by row
| Row | Class | What must not change | Drafts / story |
|---|---|---|---|
| INV-01 | CASE | The Parts menu still calls the catalog "Part Library". | PR-INV-001 |
| INV-02 | CASE | Inventory's Under-supplied filter works exactly as before. | PR-INV-002 (staging) |
| INV-03 | CASE | Part History is unchanged, and a receipt still records "Received" there. | PR-INV-003, PR-INV-003-2 (staging) |
| INV-04 | CASE | After ordering, the work-order part shows Awaiting. The PO shows Ordered, then Partial Delivery, then Fulfi… | PR-INV-004, PR-INV-004-2, PR-INV-004-3 |
| INV-05 | CASE | The Require Picking Inventory Parts setting still decides whether inventory parts need a Pick step. | PR-INV-005, PR-INV-005-2 |
| INV-06 | CASE | A work order's PO number is the work-order number: type letter, shop number, dash, sequence. | PR-INV-006, PR-INV-006-2 |
| INV-07 | CASE | If a job's PO is deleted and the job orders again, the new PO gets the same number. | PR-INV-007 |
| INV-08 | CASE | Existing PO numbers never change: not at release, not when the numbering setting changes. | PR-INV-008 (staging), PR-INV-008-2 |
| INV-09 | CASE | Inventory POs keep their per-location number series. | PR-INV-009 (staging), PR-INV-009-2 (staging) |
| INV-10 | CASE | Download and Print of the vendor copy need Part Library and Inventory › View. Email needs › Create & Edit. … | PR-INV-010, PR-INV-010-2, PR-INV-010-3 |
| INV-11 | COVERED-BY-NEW | New PO opens the New Purchase Order window. Save & Close with a vendor and a part saves a placed PO. | no W8 case — Story 3 (SV-6941) — New PO window, S3-R13/R14 |
| INV-12 | COVERED-BY-NEW | Emailing, printing, downloading or opening a PO does not change whether it is placed. | no W8 case — Story 4 (SV-13717) |
| INV-13 | CASE | On the work order, each Auth To Order part still has a blue Order button. A part with no vendor can still b… | PR-INV-013, PR-INV-013-2 |
| INV-14 | CASE | Order and Receive on the work order still need Work orders › Order parts (Part sales › Create & Edit on a p… | PR-INV-014, PR-INV-014-2, PR-INV-014-3 (staging) |
| INV-15 | CASE | Order works only on authorised lines. Otherwise: "This action can only be performed on the authorized lines." | PR-INV-015 (staging) |
| INV-16 | CASE | Turning on Order Parts in a role also turns on See Financial Data. | PR-INV-016 (staging) |
| INV-17 | CASE | Deleting a work order with nothing received deletes it and its PO. A work order with received, unreturned p… | PR-INV-017, PR-INV-017-2 (staging) |
| INV-18 | PO-QUESTION | Deleting a work order whose received parts were all returned leaves its PO behind with no work order (today… | PR-INV-018 (held) — question W8-Q3 |
| INV-19 | CASE | Deleting a work-order line with ordered parts removes its PO line, and the PO too if nothing is left. It ne… | PR-INV-007, PR-INV-019, PR-INV-019-2, PR-INV-019-3, PR-INV-019-4 |
| INV-20 | CASE | A PO line with anything received still can't be removed (Remove is not offered on it). | PR-INV-020, PR-INV-020-2 |
| INV-21 | CASE | On an invoiced, paid or closed job, part quantities can't be changed, with today's message. | PR-INV-021 (staging) |
| INV-22 | CASE | Returns are unchanged: the Returns tab, Create Return and Create Credit pages and their fields. | PR-INV-022 (staging), PR-INV-022-2 (staging) |
| INV-23 | COVERED-BY-NEW | The receive page keeps its title "Purchase Order [number]", the Purchase Order Details card and Change Vendor. | no W8 case — Story 6 (SV-13719) |
| INV-24 | COVERED-BY-NEW | Receiving against a PO starts from the PO's cost. | no W8 case — Story 6 / Story 9 (SV-13719, SV-13722) |
| INV-25 | COVERED-BY-NEW | Quick Receive needs vendor, invoice number, MM/DD/YYYY date, a line with part number, description, quantity… | no W8 case — Story 6 (SV-13719) |
| INV-26 | COVERED-BY-NEW | Vendor tax fills from the vendor's tax rate and can still be edited. | no W8 case — Story 6 (SV-13719) |
| INV-27 | COVERED-BY-NEW | Inventory lines show no Sell price on Receive. | no W8 case — Story 6 (SV-13719) |
| INV-28 | CASE | Core and environmental-fee rows follow their part. Status shows read-only as "OK · returned" or "Not OK · c… | PR-INV-028, PR-INV-028-2 |
| INV-29 | CASE | Each vendor invoice has one Due date, from invoice date plus vendor terms. Read-only on the vendor invoice … | PR-INV-029, PR-INV-029-2, PR-INV-029-3 |
| INV-30 | COVERED-BY-NEW | Who can pick the vendor for a Vendor Missing line depends on the page Receive was opened from. | no W8 case — Story 6 (SV-13719) |
| INV-31 | CASE | Inventory parts received go to the part's default bin, or General Storage for a new part, once per receipt. | PR-INV-031, PR-INV-031-2 |
| INV-32 | PO-QUESTION | Part-number search ignores spaces, hyphens, dots, asterisks and letter case. | PR-INV-032 — question withdrawn: PRD v146 S6-R5 + review OQ-21 (today's search ignores asterisks and spaces); case released |
| INV-33 | CASE | A part that was retired or renamed after ordering can still be received. | PR-INV-033, PR-INV-033-2 |
| INV-34 | CASE | Packaged inventory lines (Package, N items per package) order and receive as before. | PR-INV-034 |
| INV-35 | CASE | Decimal quantities (for example 1.3) can be ordered, received and seen on the vendor invoice. | PR-INV-035 (staging), PR-INV-035-2 (staging) |
| INV-36 | CASE | PO and receipt dates follow the shop's time zone, whatever the user's computer time zone. | PR-INV-036 (staging) |
| INV-37 | CASE | A cost of 1,000 or more keeps its comma grouping after leaving the field. | PR-INV-037 (staging) |
| INV-38 | CASE | A work-order PO line with a $0.00 sell price can still be received. | PR-INV-038 (staging) |
| INV-39 | COVERED-BY-NEW | A receipt dated in a closed accounting period is refused. | no W8 case — Story 13 (SV-13726) |
| INV-40 | CASE | Receive later stays behind the Work orders › Receive later right and only appears where receiving is required. | PR-INV-040, PR-INV-040-2, PR-INV-040-3 (staging) |
| INV-41 | CASE | With Require Receiving Parts Before Completion on, an outstanding receipt blocks work-order completion, rev… | PR-INV-041, PR-INV-041-2, PR-INV-041-3 (staging), PR-INV-041-4 (staging) |
| INV-42 | CASE | On a part sale, Create Invoice is allowed with a receipt still outstanding once the sale is Complete. | PR-INV-042 |
| INV-43 | PO-QUESTION | Receiving at a new cost reprices the line to keep its margin. A price typed before the first cost is kept. … | PR-INV-043 (held), PR-INV-043-2 (held) — question W8-Q1 |
| INV-44 | COVERED-BY-NEW | Manual price reprices. Fixed Sell Price keeps its price. Fixed Line Total: part reprices, total unchanged. … | no W8 case — Story 9 (SV-13722); also basis of the held draft PR-INV-043 (question W8-Q1) |
| INV-45 | CASE | On an invoiced or paid service work order a filled cost can't change. The message is "The cost of part [par… | PR-INV-045 |
| INV-46 | COVERED-BY-NEW | A line received at several costs adds each receipt at its own cost. The selling price follows the latest re… | no W8 case — Story 9 (SV-13722) |
| INV-47 | CASE | Inventory receipt: blank cost goes into Avg Cost at $0.00, the PO line takes the received cost, and Avg Cos… | PR-INV-047, PR-INV-047-2, PR-INV-047-3, PR-INV-047-4 |
| INV-48 | PO-QUESTION | Editing a received inventory line's quantity or cost on the vendor invoice re-averages the part's Avg Cost. | PR-INV-048, PR-INV-048-2 — question withdrawn: PRD v146 S9-R12, S9-R18 and S13-R57 settle Avg Cost (review IT-31); case released |
| INV-49 | CASE | Vendor invoices saved before release export as before and are never merged, even when several share one num… | PR-INV-049 (staging), PR-INV-049-2 (staging), PR-INV-049-3 (staging) |
| INV-50 | COVERED-BY-NEW | A partly paid vendor invoice counts as paid for edit rules. | no W8 case — Story 9 / Story 13 (SV-13722, SV-13726) |
| INV-51 | CASE | Staff without See Financial Data can still receive. They receive at the PO's cost, and money fields are rem… | PR-INV-051, PR-INV-051-2 |
| INV-52 | CASE | The Vendors page and New Vendor are unchanged. | PR-INV-052 (staging) |
| INV-53 | COVERED-BY-NEW | Until a Freight item is set, the Freight line exports as the client's existing Fee Item. | no W8 case — Story 11 (SV-13724) |
| INV-54 | CASE | Waiting On Parts keeps its name. It shows "N Parts Waiting" / "1 Part Waiting" or "—", is a link only for s… | PR-INV-054, PR-INV-054-2, PR-INV-054-3 (staging), PR-INV-054-4 |
| INV-55 | COVERED-BY-NEW | Receive, New PO and Quick Receive offer only open jobs as destinations. | no W8 case — Story 13 (SV-13726) |
| INV-56 | CASE | The Vendor Invoices list keeps its Work Order column and its other columns (Invoice number, Order number, V… | PR-INV-056 (staging) |
| INV-57 | CASE | The Vendor Bill Export needs Reports access and has one row per vendor invoice line with its PO. | PR-INV-057, PR-INV-057-2 |
| INV-58 | CASE | A line's core can't be changed after receipt. | PR-INV-058 |
| INV-59 | COVERED-BY-NEW | Invoice number, date and description edit in place. The due date follows the invoice date. | no W8 case — Story 13 (SV-13726) — S13-R16 in-place edit |
| INV-60 | CASE | On an unpaid vendor invoice, the invoice and its credit are settled with a $0.00 vendor payment, which clos… | PR-INV-060 |
| INV-61 | CASE | Paid / closed-period tooltips are exactly "A delivery has already been paid. Delete payment before editing.… | PR-INV-061, PR-INV-061-2, PR-INV-061-3 |
| INV-62 | CASE | Received By shows N/A when no receiver is recorded. | PR-INV-062 (staging) |
| INV-63 | CASE | Reports other than A/P Aging and A/P Unpaid Invoices keep their layouts. The Vendor Bill Export lists held … | PR-INV-063 (staging), PR-INV-063-2 |
| INV-64 | CASE | Vendor credits stay open on Returns › Credits until applied to a vendor payment. | PR-INV-064, PR-INV-064-2 |
| INV-65 | CASE | A part number can't be edited once any of the line is received, or once filled and the job is invoiced or p… | PR-INV-065, PR-INV-065-2 |
| INV-66 | CASE | Inventory PO lines keep today's part-number editing. Anyone who can receive edits it. A closed Internal / N… | PR-INV-066, PR-INV-066-2, PR-INV-066-3, PR-INV-066-4, PR-INV-066-5 |
| INV-67 | CASE | A second inventory part with the same number at the same location is blocked: "33234 already exists at this… | PR-INV-067, PR-INV-067-2 (staging) |
| INV-68 | CASE | The Purchase Orders list keeps its columns. | PR-INV-068 (staging) |
| INV-69 | CASE | One row per PO. The Vendor column shows the first vendor plus "+N", with all vendors in a tooltip. | PR-INV-069 |
| INV-70 | CASE | A PO stays on the Purchase Orders list until it is fully received. | PR-INV-070 |
| INV-71 | CASE | Each Purchase Orders row has a Receive button (not on a fully received PO). | PR-INV-071 |
| INV-72 | CASE | Only staff with Vendor and order management › Create & Edit can tick POs. | PR-INV-072, PR-INV-072-2 |
| INV-73 | PO-QUESTION | Who sees Receive on the Purchase Orders list and PO detail. | PR-INV-073 (held) — question W8-Q4 |
| INV-74 | CASE | The Purchase Orders list is newest first, shows only the current location's POs, and its search keeps match… | PR-INV-074 (staging), PR-INV-074-2 (staging), PR-INV-074-3 (staging) |
| INV-75 | CASE | Audit Logs other than the new Purchase Orders one are unchanged. | PR-INV-075 (staging) |
| INV-76 | CASE | Receiving inventory lines or adding to an inventory PO needs Vendor and order management › Create & Edit. M… | PR-INV-076, PR-INV-076-2 |
| INV-77 | PO-QUESTION | Which permission removes a PO line (and, after release, deletes a whole PO). | PR-INV-077 — question withdrawn: PRD v146 S16-R2 + review IT-49 and OQ-67 (server to follow the screen); case released |
| INV-78 | CASE | A vendor invoice with no hold posts to QuickBooks / Accounting Hub automatically when it is saved. | PR-INV-078, PR-INV-078-2 |
| INV-79 | COVERED-BY-NEW | If the QuickBooks export fails, the receipt stays saved and appears in QB Unexported. | no W8 case — Story 17 (SV-13730) — S17-R4 QB Unexported + Retry |
| INV-80 | PO-QUESTION | If sending a vendor invoice to Accounting Hub fails, the receipt is still saved and staff can see it failed. | PR-INV-080 (held) — question W8-Q2 |
| INV-81 | CASE | With bookkeeping turned off, nothing is sent to QuickBooks. | PR-INV-081 (staging) |
| INV-82 | COVERED-BY-NEW | A QuickBooks document number already in use is shown as a failure, not a crash, and the receipt stays saved. | no W8 case — Story 17 (SV-13730) — S17-R1 reason |
| INV-83 | CASE | A PO still missing a vendor (bought before release) is not sent to QuickBooks or the Vendor Bill Export. | PR-INV-083 (staging) |
| INV-84 | CASE | The Open API keeps creating placed POs. Vendor invoices keep `purchase_order_id` / `purchase_order_number`. | PR-INV-084 (API, not manual), PR-INV-084-2 (API, not manual) |
| INV-85 | CASE | Global search still finds a PO by its number, part numbers, vendor, part names and ordered-by name. | PR-INV-085 (staging), PR-INV-085-2 (staging) |
| INV-86 | COVERED-BY-NEW | Global search still finds a vendor invoice by its number. | no W8 case — Story 13 (SV-13726) — S13-R15 |
| INV-87 | CASE | Receiving more than ordered still raises the PO's quantity and total once confirmed. | PR-INV-087 (staging) |
| INV-88 | CASE | The Purchase Orders and Vendor Invoices lists show only the current location's records. | PR-INV-088 (staging) |
| INV-89 | CASE | Settings › Work Orders keeps its three Parts switches with their names and descriptions. | PR-INV-089, PR-INV-089-2 (staging) |
| INV-90 | CASE | A part with no part number creates no inventory item and no Part History. | PR-INV-090 (staging) |

## "Stays as today" items in the review-decisions digest (Confluence 966524935 v84) — PRD v146 wins over older answers
| Digest item | What stays the same | Covered by |
|---|---|---|
| Change log v0.82 — work order keeps its Order button (S4-R15) | Blue Order on each Auth To Order part | PR-INV-013, PR-INV-013-2 (also the Story 4 folder) |
| Change log v0.82 — deleting a work order works as today (S5-R7) | Work order and PO deleted; received parts block | PR-INV-017, PR-INV-017-2; PR-INV-018 held (W8-Q3) |
| Change log v0.82 — Part History unchanged (S15-R11); IT-81 (Part History stays on View History Logs) | Part History records Received, same layout | PR-INV-003, PR-INV-003-2 (the same user who saw Part History before; the View History Logs switch is hidden in Edit Role today, review IT-112 C9, so it cannot be set by hand) |
| Change log v0.82 — completion-blocked message as today (S8-R18 retired) | Message when a waiting part blocks completion | **PR-INV-093 (new, staging)**, PR-INV-041 |
| Change log v0.82 — Waiting On Parts link only, column not on by default (S12-R9, S12-R10) | Waiting On Parts texts, link, defaults | PR-INV-054 to PR-INV-054-4 |
| IT-1, IT-112, change log v0.49 — Inventory page has no Receive or Add to PO | Part rows offer no purchasing; v146 S6-R42 adds only Quick Receive next to Search | **PR-INV-092 (new)** |
| IT-11 — Receive keeps Core OK / Not OK, read-only | Core rows read-only | PR-INV-028 |
| IT-12 — "Part Library" label | Parts menu label | PR-INV-001 |
| IT-31 / S9-R12 — correction updates Avg Cost of units in stock, used units keep their cost | Avg Cost after a cost edit | **PR-INV-048 (released), PR-INV-048-2 (new)** |
| IT-49 / OQ-67 — Remove Item and Delete PO use Vendor and order management › Delete | Rights for removal | **PR-INV-077 (released, reworded: Delete PO is in the PO detail ⋮)** |
| OQ-21 — today's search ignores asterisks and spaces | Part-number matching on Receive | **PR-INV-032 (released)** |
| OQ-16 — no customer re-approval after a receipt reprices a line; history is the Parts received entry | No re-approval | Story 9 folder (PRD Story 9 example "no customer re-approval is asked"); the price itself waits on W8-Q1 |
| OQ-40 — an unpicked In Stock part is not in the line total until Pick | Line total before / after Pick | **PR-INV-094 (new, staging)** |
| OQ-41 — a received vendor part and a picked stock part show the same status | Status wording on the work order | **PR-INV-095 (new, staging)**. The design's board 19.10 shows "Picked" while the review answer (from the code) says both show "Received": the case compares with the "before" screenshot and does not assert either word; the difference is for the design worker's divergence register (Rule 130) |
| OQ-42 — the PRD does not change today's return/credit totals (tax after the restocking fee) | Create Return totals | **PR-INV-096 (new, staging)** |
| OQ-47 / S1-R17 — work order shows Requested for an unpriced part awaiting approval | Requested status | Story 1 folder (S1-R17) |
| OQ-53 / S9-R33 — each receipt adds its own part at its own cost | Several receipts at different costs | Story 9 folder (S9-R33) |
| IT-55, IT-67, IT-84, IT-85 — a new cost reprices automatically as today (no Keep / Apply); Fixed Line Total and Fixed Labor lines as today; earlier received parts take the repriced sell price; an unpriced part on an invoiced job gets the matrix price | Repricing at receipt | Story 9 folder (S9-R1, S9-R2, S9-R20, S9-R30, S9-R33); the margin wording itself is held under W8-Q1 (PR-INV-043, PR-INV-043-2) |
| IT-57 — an invoiced or paid service work order refuses a cost-changing receipt with today's message | Receipt on an invoiced job | PR-INV-045 |
| IT-56 — a part sale can be invoiced with a receipt outstanding, as today | Invoicing a part sale | PR-INV-042 |
| IT-58, IT-87 — Due date read-only from invoice date and terms, shown on the vendor invoice page | Due date | PR-INV-029 to PR-INV-029-3 |
| IT-60 — PO number format (type letter, shop number, dash, sequence; work-order PO uses the work-order number) | PO numbers | PR-INV-006, PR-INV-006-2, PR-INV-008 |
| IT-70 — core rows read-only "OK · returned" / "Not OK · charged" | Core rows | PR-INV-028 |
| IT-76 — PO list Vendor column shows first vendor and "+N" | PO list vendor column | PR-INV-069 |
| IT-78 — inventory lines on Receive have no Sell | Sell column | Story 6 folder (S6-R29) |
| IT-82, IT-83 — ordering and receiving use today's rights (vendor right; Work Orders — Order Parts on work-order lines) | Receiving rights | Story 16 folder (S16-R1, S16-R20); PR-INV-077, PR-INV-073 (held, W8-Q4) |
| IT-89 — "1 Part Waiting" for one part | Waiting On Parts text | PR-INV-054 |
| IT-104 — periods now count in the duplicate inventory part number check; search still ignores periods | Duplicate check and part search | Story 14 folder (S14-R11, S14-R12) for the change; PR-INV-032 (search ignoring dots) agrees with it |
| IT-109 — other Audit Logs unchanged | Work Order Audit Log | PR-INV-075 |
| IT-125 — unchanged on purpose: quoted parts on unapproved lines stay on the work order; ordering without a cost stays allowed; freight never goes into part cost or sell price | Unapproved lines, no-cost ordering, freight | PR-INV-015 (unapproved line); Story 2 folder (S2-R23, $0.00 cost); Story 9 folder (S9-R29, freight) |
| IT-127, OQ-30 — Receive stays a visible button on Purchase Orders rows | PO row Receive | PR-INV-083 (hover on the row's Receive); who sees it is held under W8-Q4 (PR-INV-073) |
| OQ-64 / S9-R1 — staff without See Financial Data never reprice | Receipt keeps PO cost and price | PR-INV-051-2 |
| OQ-22 — receive the billed quantity, the rest stays waiting | Short-billed receipt | Story 6 folder (S6-R9) |
| OQ-29 — a cancelled quantity or undone placement can't be restored | Cancel confirmation | Story 5 folder (S5-R1) |
| OQ-69 — typed cost on a $0 inventory line (today's defect, fixed by the build) | Not a "must not change": today fails | Story 9 folder (S9-R32); not a W8 case |
| OQ-9 — three cases handed to the QA test plan (one invoice across two POs exported as one bill; two invoices on one PO; same number from two vendors) | New behaviour | Story 13 / Story 17 folders — **coordinator: confirm a worker has them** |

## Labels corrected from the design files and PRD v146
- "Receive Later" (menu item, PRD and design 6.1 / M29b) replaces "Receive later" in PR-INV-040, -040-2, -040-3, -041-2, -041-4; the permission keeps its own name, Work orders › Receive later.
- Completion is started with "Complete" on the line in the Lines tab (design 19.7 / 19.8, S8-R4 "A technician can still complete the job line"), not a "Complete Work Order" button: PR-INV-041, -041-2, -041-3.
- Pick results no longer name a "Picked" pill (see OQ-41 above): PR-INV-005, -005-2 check that "In Stock" and the "Pick" button go away.
- Delete PO sits in the PO detail ⋮ with Expand All Rows and Collapse All Rows (design 17.11): PR-INV-077.
- An inventory PO with no vendor: Receive disabled with the tooltip "Choose a vendor for this PO first." (S6-R15): PR-INV-083.
- PR-INV-067 keeps the PRD message "[number] already exists at this location." The design shows "This part number already exists." (DESIGN-VS-PRD difference 7); PRD v146 wins.

## Not testable by hand
- **PR-INV-084, PR-INV-084-2** (INV-84, Open API, S19-R2): need Open API calls with an API key. Marked `AUTOMATION: HOLD - needs Open API calls…`, `no_manual: true`.
- **PR-INV-080** (held, INV-80, W8-Q2): making the Accounting Hub send fail needs a developer on staging.

## Rule 147 check 4 ("unchanged" checked in the new states)
- New PO state **Draft**: PR-INV-068 checks the Purchase Orders columns on a Draft row as well as a placed one.
- New vendor-invoice state **Needs Export Review** (held): PR-INV-056 and PR-INV-063-2 include a held vendor invoice.
- **Receive Later** / Require Receiving paths: PR-INV-040-x, PR-INV-041-x and PR-INV-093 cover setting on/off and with/without the right.
- New **Cancel** path replacing the Delivery status prompt: PR-INV-020, PR-INV-020-2, PR-INV-019-3 and held PR-INV-091.
- **Pre-release records** (POs, vendor invoices, POs missing a vendor): PR-INV-008, -017-2, -049, -049-2, -049-3, -062, -083 (staging).

## Rule 152 state check
Done "from the requirements only": each step's state (unreceived / partly received / invoiced / paid / closed period / closed Internal work order)
is taken from the PRD sentence named in the draft's refs; nothing was checked on the app.

## Reading coverage (100% read unless stated)
| File | Size | Lines read |
|---|---|---|
| WORKER-BRIEF-CASES.md (with the token charter), WORKER-ASSIGNMENTS.md | — | all |
| v1-baseline/INVARIANTS.md | 150 lines | 1–150 |
| v1-baseline/V1-BASELINE.md | 291 lines | 1–291 |
| v1-baseline/RUN-LOG-digest.md | 72 lines | 1–72 |
| requirements/REVIEW-DECISIONS-digest.md | 464 lines, 171,958 bytes | lines 1–464, 100% read (1–120 and 201–464 in the first pass; 121–200, items IT-55 to IT-131, in this pass) |
| requirements/RQ-part1..3.md | — | every requirement W8 cites, verbatim (49.7 KB extract) plus S5-R7, S6-R4, S6-R15, S6-R42, S8-R4, S9-R12, S9-R18, S9-R33, S12-R10, S13-R16, S13-R57, S14-R1, S15-R11, S15-R20, S16-R2, S16-E2, S19-R2 and §8 |
| build/skills/IDEAL-TEST-CASE-STANDARD.md | 181 lines | 1–181 |
| design-2026-12-21/FLOWS.md | 373 lines | 1–373 |
| design-2026-12-21/DESIGN-VS-PRD.md | 808 lines, 103,854 bytes | 1–40 (counts, top ten) and every line matching the screens W8 uses (Receive Later, completion, Picked, Waiting On Parts, Part History, Qty Received, restocking, part-number message) — not read whole |
| skill 17, LESSONS-REGISTER.md, rules 57, 58, 96, 114, 116, 117 (amendments 14–17), 134–138, 141, 144, 147, 149, 151, 152 | — | all |
| existing-cases.json | 144 cases | 24 case bodies used for labels only |

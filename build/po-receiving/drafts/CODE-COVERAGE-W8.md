# Code coverage — W8 "What must not change" (PO and Receiving, 21 Dec 2026)

Feature squad: **PO and Receiving** (epic SV-13714, PRD Confluence 943128585 v146, PO Ammar Mughamis). Worker W8. Drafts: `DRAFTS-W8-2026-12-21.json` (131 drafts).

Every row of `build/po-receiving/v1-baseline/INVARIANTS.md` (90 rows: 65 CASE, 18 COVERED-BY-NEW, 7 PO-QUESTION) is listed below with the drafts that cover it,
or the story that already covers it (COVERED-BY-NEW, no W8 case). The eighth high-risk item (the Delivery status prompt, REROUTED, INVARIANTS.md
"8 highest-risk" item 7) is held draft **PR-INV-091**, question **W8-Q7**.

Code is evidence of today's behaviour, never the expected result. Where a row had a PRD "as today" sentence with concrete words, the draft
asserts those words directly. Where the PRD is silent or says "unchanged" with no detail, the draft is a before-and-after comparison on
staging (Rule 141 conditions, Rule 149 "before" pictures on staging before deployment) and sits in **"To be Run On Staging"** (Rule 151).
Where code and PRD disagree, the draft is held and the question is in `PO-QUESTIONS-W8.md`.

## Folders
| Folder | Drafts |
|---|---|
| PO and Receiving > What must not change | 87 (of which 9 held) |
| PO and Receiving > To be Run On Staging | 42 |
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
| INV-18 | PO-QUESTION | Deleting a work order whose received parts were all returned leaves its PO behind with no work order (today… | PR-INV-018 (held) — question W8-Q5 |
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
| INV-32 | PO-QUESTION | Part-number search ignores spaces, hyphens, dots, asterisks and letter case. | PR-INV-032 (held) — question W8-Q8 |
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
| INV-48 | PO-QUESTION | Editing a received inventory line's quantity or cost on the vendor invoice re-averages the part's Avg Cost. | PR-INV-048 (held) — question W8-Q2 |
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
| INV-73 | PO-QUESTION | Who sees Receive on the Purchase Orders list and PO detail. | PR-INV-073 (held) — question W8-Q6 |
| INV-74 | CASE | The Purchase Orders list is newest first, shows only the current location's POs, and its search keeps match… | PR-INV-074 (staging), PR-INV-074-2 (staging), PR-INV-074-3 (staging) |
| INV-75 | CASE | Audit Logs other than the new Purchase Orders one are unchanged. | PR-INV-075 (staging) |
| INV-76 | CASE | Receiving inventory lines or adding to an inventory PO needs Vendor and order management › Create & Edit. M… | PR-INV-076, PR-INV-076-2 |
| INV-77 | PO-QUESTION | Which permission removes a PO line (and, after release, deletes a whole PO). | PR-INV-077 (held) — question W8-Q4 |
| INV-78 | CASE | A vendor invoice with no hold posts to QuickBooks / Accounting Hub automatically when it is saved. | PR-INV-078, PR-INV-078-2 |
| INV-79 | COVERED-BY-NEW | If the QuickBooks export fails, the receipt stays saved and appears in QB Unexported. | no W8 case — Story 17 (SV-13730) — S17-R4 QB Unexported + Retry |
| INV-80 | PO-QUESTION | If sending a vendor invoice to Accounting Hub fails, the receipt is still saved and staff can see it failed. | PR-INV-080 (held) — question W8-Q3 |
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

## Not testable by hand
- **PR-INV-084, PR-INV-084-2** (INV-84, Open API, S19-R2): need Open API calls with an API key. Marked `AUTOMATION: HOLD - needs Open API calls…`, `no_manual: true`.
- **PR-INV-080** (held, INV-80): making the Accounting Hub send fail needs a developer on staging; revisit once W8-Q3 is answered.

## Rule 147 check 4 ("unchanged" checked in the new states)
- New PO state **Draft**: PR-INV-068 checks the Purchase Orders columns on a Draft row as well as a placed one.
- New vendor-invoice state **Needs Export Review** (held): PR-INV-056 (Vendor Invoices columns) and PR-INV-063-2 (Vendor Bill Export) include a held vendor invoice.
- New **Receive later** / Require Receiving paths: PR-INV-040-x and PR-INV-041-x cover setting on/off and with/without the right.
- New **Cancel** path replacing the Delivery status prompt: PR-INV-020, PR-INV-020-2, PR-INV-019-3 and held PR-INV-091.
- New **pre-release records** (POs, vendor invoices, POs missing a vendor): PR-INV-008, -017-2, -049, -049-2, -049-3, -062, -083 (staging).

## Rule 152 state check
Done "from the requirements only": each step's state (unreceived / partly received / invoiced / paid / closed period / closed Internal work order)
is taken from the PRD sentence named in the draft's refs; nothing was checked on the app.

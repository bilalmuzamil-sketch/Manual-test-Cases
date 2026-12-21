# Code coverage — W2 (Stories 3, 4 and 5), PO and Receiving, 21 Dec 2026

Source: `build/po-receiving/requirements/RQ-part1.md` lines 2313-4370 (PRD Confluence 943128585 v146, verbatim), context 1-86, open points 4388-end; §8 rows from `RQ-part3.md` 4248-4390. Drafts: `DRAFTS-W2-2026-12-21.json` (144 drafts, 16 held).

## 1. Every requirement id → drafts

| Id | Drafts |
|---|---|
| S3-R1 | PR-S3-01, PR-S3-20 (held), PR-S3-51 |
| S3-R2 | PR-S3-01, PR-S3-03, PR-S3-11 (held), PR-S3-12, PR-S3-13, PR-S3-14, PR-S3-26, PR-S3-28, PR-S3-46 (held) |
| S3-R3 | PR-S3-22 (held) |
| S3-R4 | PR-S3-01, PR-S3-21 |
| S3-R5 | PR-S3-23, PR-S3-24, PR-S3-43, PR-S3-45 (held) |
| S3-R6 | PR-S3-15, PR-S3-18 |
| S3-R7 | PR-S3-15, PR-S3-16, PR-S3-17 |
| S3-R10 | PR-S3-16 |
| S3-R11 | PR-S3-14, PR-S3-26, PR-S3-29, PR-S3-48, PR-S3-49 |
| S3-R12 | PR-S3-25, PR-S3-26, PR-S3-27, PR-S3-28, PR-S3-29, PR-S3-30 (held) |
| S3-R13 | PR-S3-03, PR-S3-05 |
| S3-R14 | PR-S3-01, PR-S3-02, PR-S3-03, PR-S3-04 (held), PR-S3-34, PR-S3-36, PR-S3-52 (held), PR-S4-28 (held) |
| S3-R15 | PR-S3-31, PR-S3-32, PR-S3-33 (held), PR-S3-37, PR-S3-38 |
| S3-R20 | PR-S3-34, PR-S3-35, PR-S3-36, PR-S3-37 |
| S3-R21 | PR-S3-05, PR-S3-06 |
| S3-R22 | PR-S3-06, PR-S3-07, PR-S3-09, PR-S3-10, PR-S3-11 (held), PR-S3-39 |
| S3-R23 | PR-S3-03, PR-S3-04 (held), PR-S3-41 |
| S3-R24 | PR-S3-39 |
| S3-R25 | PR-S3-32, PR-S3-40 |
| S3-R26 | PR-S3-41, PR-S3-42 |
| S3-R27 | PR-S3-07, PR-S3-08, PR-S3-09, PR-S3-42 |
| S3-R16 | PR-S3-15 |
| S3-R17 | PR-S3-43, PR-S3-44, PR-S3-45 (held), PR-S3-46 (held), PR-S3-47 |
| S3-R18 | PR-S3-13, PR-S3-48 |
| S3-R19 | not testable by hand: the generated-number clash cannot be forced from the screen (a tester cannot make the next generated number already taken). For developers / automated checks. Two-user numbering is checked by PR-S3-21. |
| S3-N1 | PR-S3-16, PR-S3-18 |
| S3-N2 | PR-S3-28, PR-S3-29 |
| S3-E1 | PR-S3-21, PR-S3-22 (held) |
| S3-E2 | PR-S3-50 |
| S3-E3 | PR-S3-14, PR-S3-15, PR-S3-26 |
| S3-E4 | PR-S3-47 |
| S3-R8 | PR-S3-20 (held), PR-S3-51 |
| S3-R9 | PR-S3-19 |
| S4-R1 | PR-S4-01, PR-S4-02, PR-S4-03 |
| S4-R2 | PR-S4-01, PR-S4-02 |
| S4-R3 | PR-S4-01, PR-S4-04, PR-S4-09 |
| S4-R15 | PR-S4-04, PR-S4-05, PR-S4-06, PR-S4-23 |
| S4-R19 | PR-S4-07 |
| S4-R4 | PR-S4-08 |
| S4-R5 | PR-S3-49, PR-S4-08, PR-S4-24, PR-S4-26 |
| S4-R6 | PR-S4-05, PR-S4-09 |
| S4-R9 | PR-S4-10, PR-S4-11 (held) |
| S4-R13 | PR-S3-50, PR-S4-12 |
| S4-R14 | PR-S4-14, PR-S4-15, PR-S4-16, PR-S4-19, PR-S4-27 (held), PR-S4-29 (held) |
| S4-R16 | PR-S4-17 |
| S4-R17 | PR-S4-17, PR-S4-18, PR-S4-19 |
| S4-R18 | PR-S4-20, PR-S4-29 (held) |
| S4-N1 | PR-S3-16, PR-S3-18, PR-S4-01 |
| S4-N2 | PR-S4-21 |
| S4-N3 | PR-S4-13 |
| S4-N4 | PR-S4-12, PR-S4-24, PR-S4-25 |
| S4-E1 | PR-S4-12 |
| S4-E4 | PR-S4-12, PR-S4-14, PR-S4-15 |
| S4-R10 | PR-S4-22, PR-S4-23 |
| S4-R12 | PR-S4-13 |
| S5-R1 | PR-S5-01, PR-S5-02, PR-S5-04, PR-S5-53 |
| S5-R2 | PR-S5-01, PR-S5-43, PR-S5-44 |
| S5-R3 | PR-S5-05, PR-S5-06 |
| S5-R4 | PR-S3-23, PR-S5-06, PR-S5-57 |
| S5-R5 | PR-S5-09, PR-S5-10, PR-S5-11, PR-S5-16, PR-S5-17, PR-S5-56, PR-S5-59 |
| S5-R6 | PR-S5-09, PR-S5-11, PR-S5-12, PR-S5-13, PR-S5-14 |
| S5-R23 | PR-S5-19 |
| S5-R25 | PR-S5-20, PR-S5-21, PR-S5-22, PR-S5-23, PR-S5-24, PR-S5-25, PR-S5-26, PR-S5-27, PR-S5-58, PR-S5-63 (held) |
| S5-R24 | PR-S5-14, PR-S5-15, PR-S5-27 |
| S5-R7 | PR-S5-28 |
| S5-R20 | PR-S5-29, PR-S5-30, PR-S5-31, PR-S5-32, PR-S5-33 |
| S5-R21 | PR-S5-29, PR-S5-32 |
| S5-R22 | PR-S5-30 |
| S5-R11 | PR-S5-09, PR-S5-13 |
| S5-R12 | PR-S4-15, PR-S5-09, PR-S5-16, PR-S5-17, PR-S5-60 |
| S5-R13 | PR-S5-08, PR-S5-34, PR-S5-35, PR-S5-36, PR-S5-37, PR-S5-38, PR-S5-39, PR-S5-40, PR-S5-41 |
| S5-R14 | PR-S3-24, PR-S5-36, PR-S5-38, PR-S5-42, PR-S5-63 (held) |
| S5-R15 | PR-S5-37, PR-S5-41 |
| S5-R16 | PR-S5-43, PR-S5-44, PR-S5-45, PR-S5-46, PR-S5-47, PR-S5-63 (held) |
| S5-R17 | PR-S5-43, PR-S5-44 |
| S5-R18 | PR-S5-48, PR-S5-49 |
| S5-R19 | PR-S5-50, PR-S5-54 |
| S5-N1 | PR-S5-03, PR-S5-51 |
| S5-N2 | PR-S5-07 |
| S5-N3 | PR-S5-05, PR-S5-08, PR-S5-26 |
| S5-N4 | PR-S5-09, PR-S5-18 (held) |
| S5-N5 | PR-S5-51, PR-S5-52, PR-S5-54 |
| S5-N6 | PR-S5-04, PR-S5-53, PR-S5-54 |
| S5-N7 | PR-S5-62 (held) |
| S5-E1 | PR-S5-61 |
| S5-E2 | PR-S5-11, PR-S5-12 |
| S5-E3 | PR-S5-14, PR-S5-15 |
| S5-E4 | PR-S5-13 |
| S5-R10 | PR-S5-40, PR-S5-55, PR-S5-56, PR-S5-57, PR-S5-58, PR-S5-59 |

## 2. §8 messages, confirmations, flags and tooltips in scope → drafts

| §8 row (verbatim words) | Drafts that show it |
|---|---|
| S3-R8 “The PO number could not be reserved.” + Try Again | PR-S3-20 (held W2-Q3) |
| S3-R9 “The PO could not be emailed.” + Try Again | PR-S3-19 |
| S3-R14 “Save now and add the details later? PO [PO number] is saved as a Draft. It shows in Drafts on Tasks until it has a vendor, parts and a destination for each part.” Cancel, Save as Draft | PR-S3-01 (Save as Draft), PR-S3-02 (Cancel), PR-S3-36, PR-S3-04 (held W2-Q4) |
| S3-R14 “Saved PO [PO number] as a Draft.” | PR-S3-01, PR-S3-21, PR-S3-36, PR-S3-51 |
| S3-R14 “Saved PO [PO number] as ordered with [vendor].” (toast on Tasks) | PR-S3-02, PR-S3-03, PR-S3-07, PR-S3-09, PR-S3-10, PR-S3-34 (toast at the bottom right of Tasks) |
| S3-R15 “Drafts ([N])” hidden when none | PR-S3-31, PR-S3-32 |
| S4-R10 “Placement could not be confirmed. Check the PO and try again.” | PR-S4-22 |
| S4-R12 “Choose a vendor before ordering this PO.” beside disabled Order, draft still savable | PR-S4-13 |
| S4-R13 “Parts Missing” flag on PO detail and in Drafts until Order Details Complete | PR-S4-12, PR-S4-14, PR-S4-15, PR-S4-16, PR-S4-17, PR-S4-19, PR-S3-40, PR-S3-32 |
| S5-R20 part warning “This part is on PO [number], ordered from [vendor]. … Are you sure you want to delete this part?” Cancel, Delete | PR-S5-29 (Delete), PR-S5-31 (Cancel), PR-S5-30 |
| S5-R20 line warning “This line has parts on a placed vendor order. … This cannot be undone.” Cancel, Delete; inspection sentence follows | PR-S5-32, PR-S5-33 |
| S5-R10 “The change could not be saved. Your entries are kept.” + Try Again | PR-S5-40 (Delete PO), PR-S5-55 (Undo Placement), PR-S5-56 (Cancel), PR-S5-57 (Discard Draft), PR-S5-58 (Remove Item) |
| S5-R13 “[N] unreceived lines will be removed. Received lines and their vendor invoices stay.” / “1 unreceived line will be removed.” Cancel, Delete PO (red) | PR-S5-36 (2 lines, red Delete PO), PR-S5-37, PR-S5-38, PR-S5-42 (1 line), PR-S5-39 (Cancel), PR-S5-40 (failed delete) |
| S5-R25 “Removed [part] from this PO. It is back in Auth To Order.” / “It is back in Receive.” / “It is back in Requested.” / no second sentence | PR-S5-20, PR-S5-27 (Auth To Order), PR-S5-21 (Receive), PR-S5-22 (Requested), PR-S5-23 (Quoted), PR-S5-24 (inventory) |
| S5-N5 tooltip “Some ticked parts can’t go back: their vendor order has received parts. Cancel them on the PO instead.” (second sentence only with Delete) | PR-S5-51 (both sentences), PR-S5-52 (first only), PR-S5-54 (priority) |
| S5-R19 tooltip “You don’t have permission to undo some ticked parts.” | PR-S5-50, PR-S5-54 |
| S5-N6 tooltip “Parts that reached the Receive tab on approval can’t be undone.” (priority S5-N6, S5-R19, S5-N5) | PR-S5-53, PR-S5-54 |
| S5-R6 tick box “The job still needs these [N]” / “this 1”, ticked by default, locked on invoiced/paid/closed | PR-S5-11 (ticked), PR-S5-12 (cleared), PR-S5-13 (“this 1”), PR-S5-14 (locked) |

Related cross-story words shown in W2 drafts: S1-R48 “Which line is this part for?” (PR-S3-07, PR-S3-08, PR-S3-42); S5-R5 Cancel confirmation title/body with “Keep on Order” and “Cancel” (PR-S5-09, PR-S5-10, PR-S5-11, PR-S5-16); S4-R18 tooltip “Save the parts you added first, or remove them.” (PR-S4-20); S4-R17 “Phoned in at …, recorded … by …” and “Open PO [number]” (PR-S4-17, PR-S4-18); S5-R4 checkbox “I confirm nothing was actually ordered or received” (PR-S5-06, PR-S3-23, PR-S5-57); S5-R16 “No order was given to the vendor for these parts.” (PR-S5-01, PR-S5-43…49, PR-S5-55).

## 3. “As today” sentences in scope → drafts or W8

| Id | As-today sentence (short) | Covered by |
|---|---|---|
| S3-R2 | PO number is the work-order number in today’s format; existing references kept | PR-S3-12, PR-S3-13, PR-S3-14; existing references at release: W8 (INV-08) |
| S3-R5 | after a job’s PO is deleted the new PO takes the same number | PR-S3-24; W8 (INV-07) |
| S3-R7 | Download/Print need Part Library and Inventory › View, Send Email › Create & Edit; copy shows costs and total | PR-S3-15, PR-S3-17, PR-S3-18; W8 (INV-10) |
| S3-R12 | switch below today’s three Parts switches; setting change never renumbers | PR-S3-25, PR-S3-28, PR-S3-29; W8 (INV-89, INV-08) |
| S3-R13 | New PO opens today’s New Purchase Order modal | PR-S3-01, PR-S3-03; W8 (INV-11) |
| S3-R14 | Save & Close with vendor and part saves a placed PO | PR-S3-03; W8 (INV-11) |
| S3-R20 | Open PO opens today’s New Purchase Order modal over Tasks | PR-S3-34 |
| S3-R17 | otherwise the part goes on the destination’s existing PO | PR-S3-44 |
| S3-R18 | later purchase on a part sale goes on its existing PO | PR-S3-48 |
| S3-N2 | an existing PO is not renumbered | PR-S3-28, PR-S3-29; W8 (INV-08) |
| S4-R1 | automatic move to Receive with the setting off | PR-S4-02, PR-S4-03 |
| S4-R15 | blue Order button per Auth To Order part; vendorless part orderable | PR-S4-04, PR-S4-05, PR-S4-06; W8 (INV-13) |
| S4-R19 | today Order disappears once the line is completed (a change) | PR-S4-07 |
| S4-R5 | later purchase is a separate order under the existing PO | PR-S3-49, PR-S4-08, PR-S4-26 |
| S4-R6 | existing Order action from the job or Tasks | PR-S4-05, PR-S4-09 |
| S4-R13 | existing placement permission records the phone order | PR-S4-12 |
| S4-R14 | existing part, location, cost and financial permissions | PR-S4-14 (role in preconditions); W8 (INV-14) |
| S4-N1 | emailing/printing/downloading/opening leaves placement unchanged | PR-S3-16, PR-S3-18; W8 (INV-12) |
| S5-R1 | each one-way action asks for confirmation first | PR-S5-01, PR-S5-06, PR-S5-09, PR-S5-20 |
| S5-R5 | no Delivery status question after a short receipt (a change) | PR-S5-17 |
| S5-R6 | invoiced/paid/closed job quantity can’t change | PR-S5-14; W8 (INV-21) |
| S5-R23 | partly received line offers Cancel instead of Delete (a change) | PR-S5-19; W8 (INV-20) |
| S5-R24 | Order refused on Complete/invoiced/paid/closed jobs except as stated | PR-S5-14, PR-S5-15, PR-S5-27 |
| S5-R7 | deleting a work order deletes it and its PO | PR-S5-28; W8 (INV-17, INV-18) |
| S5-R20 | PO line removed, PO too if empty | PR-S5-29, PR-S5-30, PR-S5-32; W8 (INV-19) |
| S5-R21 | needs only the right to edit the work order | PR-S5-29 (role without Delete); W8 (INV-19) |
| S5-R11 | received units unchanged; existing Returns flow | PR-S5-09; Returns: W8 (INV-22) |
| S5-R12 | PO shows Fulfilled as today | PR-S5-09, PR-S5-60; W8 (INV-04) |
| S5-R13 | Delete PO added to the existing ⋮ after Expand/Collapse All Rows | PR-S5-34, PR-S5-35, PR-S5-08 |
| S5-R14 | returned lines aren’t placed again by themselves | PR-S5-36 |
| S5-R15 | delete recorded as other deletes are today | PR-S5-37, PR-S5-41 |
| S5-N3 | existing job deletion locks remain | W8 (INV-17) |
| S5-E1 | received goods use the existing return flow | PR-S5-61; Returns: W8 (INV-22) |
| S5-E2 | existing invoice or cost follow-up stays visible | PR-S5-09 (vendor invoice unchanged); follow-up lists: W5 (Story 13) |

## 4. Rule 147 zero-leak checks for the changed flows

| Check | Drafts / questions |
|---|---|
| 1 Save with nothing changed | PR-S3-36 (reopened Draft saved unchanged), PR-S3-35 (closed without saving); confirmation asked in W2-Q10 (not held) |
| 2 A way back for every one-way change | Cancel in save-later confirmation PR-S3-02; which-line Cancel PR-S3-08; Undo Placement PR-S5-01, PR-S5-43…49 and its dialog closed PR-S5-02; Keep on Order PR-S5-10; Keep PR-S5-25; delete-part Cancel PR-S5-31; Delete PO Cancel PR-S5-39; discard reversible only by a new PO (PRD S5-R1: can’t be restored) PR-S3-23; alternate numbering on→off PR-S3-29; Order Details Complete has no stated way back → W2-Q8 |
| 3 New status on every surface | Parts Missing: PO detail, Drafts window, Add Part window (PR-S4-12, PR-S4-16, PR-S4-17); Draft: PO detail, vendor copy, Receive tab (PR-S3-16, PR-S4-10, PR-S5-43); Received and Cancelled on the work order (PR-S5-11); Vendor Missing on Drafts and Receive (PR-S3-32, PR-S4-02); “[N] remaining” + Cancel on Receive (PR-S5-16, PR-S5-17) |
| 4 Unchanged in the new states | vendor invoice unchanged after Cancel (PR-S5-09) and Delete PO (PR-S5-36); paid invoice unchanged after reorder receipt (PR-S5-15); placement unchanged after email/print/download (PR-S3-16, PR-S3-18); PO number unchanged after vendor choice/phone order (PR-S3-50, PR-S3-47); other vendor order unchanged (PR-S4-21, PR-S5-03, PR-S5-43) |
| 5 PRD decision vs requirement | W2-Q11 (S5-N5 second sentence shown only with Delete although Cancel needs only the receive right; cases follow the PRD) |
| 6 Timing on one page | double-click Save as Draft PR-S3-51, Order PR-S4-23, Delete PO PR-S5-41, Cancel PR-S5-59; pick twice PR-S3-06; two users PR-S3-21; act before save finishes / confirm during save / other user acts first: PR-S3-52, PR-S4-29, PR-S5-18 (held W2-Q12) |
| 7 No silent failure | PR-S3-19, PR-S3-20 (held), PR-S4-22, PR-S5-40, PR-S5-55, PR-S5-56, PR-S5-57, PR-S5-58; actions with no PRD message held on W2-Q9: PR-S3-30, PR-S4-27, PR-S4-28 |

## 5. Reading coverage

- `WORKER-BRIEF-CASES.md` 1-207 (100%); `WORKER-ASSIGNMENTS.md` (100%); `LESSONS-REGISTER.md` all rows L-01…L-29.
- `RQ-part1.md` 1-86, 2313-4370, 4370-4474 and the open points for S3-S5 (100% of the assigned ranges); `RQ-part3.md` §8 rows 4248-4390 for S1-S5 and S16.
- `sources/split/PRD-part1-header-to-story5.md`: Stories 3-5 (lines 324-495, to the end of the file) and every cross-referenced id read verbatim.
- `INTAKE-2026-12-21.md`, `PROJECT-STATE.md`, `REVIEW-DECISIONS-digest.md` (hits for S3-S5), `v1-baseline/V1-BASELINE.md` sections 1-6, `v1-baseline/INVARIANTS.md` rows for S3-S5.
- Design (labels and pictures only): `design-2026-12-21/FLOWS.md`, `work/captions.md`, `TEXT-INVENTORY.json`, `DESIGN-VS-PRD.md` (searched for every S3-S5 board: 2.1-2.10, 3.9, 8.1-8.10, 9.2-9.11, 17.11, 19.1-19.12).
- Rules read in full before applying: 57, 58, 96, 114, 116, 117 (14th-17th amendments), 130, 134-138, 141, 144, 147 (+18 Dec), 149, 151, 152; skill `IDEAL-TEST-CASE-STANDARD.md`.

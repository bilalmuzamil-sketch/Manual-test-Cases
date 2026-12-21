# W6 code coverage: Story 14 and Story 15 (PO and Receiving)

Drafts: `DRAFTS-W6-2026-12-21.json` (122 drafts; every key below is the full draft key). "held Qn" = waiting on question W6-Qn; NM = not testable by hand.

## Requirement ids in scope (54 of 54 covered; retired S15-R16, R17, R30, E3 not used)

| Id | Draft keys | Note |
|---|---|---|
| S14-R1 | PR-S14-01, PR-S14-02, PR-S14-03 (held Q2), PR-S14-04, PR-S14-05, PR-S14-06, PR-S14-07 (held Q1), PR-S14-08, PR-S14-09, PR-S14-10, PR-S14-11, PR-S14-12 (held Q2), PR-S14-13, PR-S14-14, PR-S14-15, PR-S14-16, PR-S14-17, PR-S14-18, PR-S14-19, PR-S14-20, PR-S14-45 | All parts covered: Tasks Receive edit (01), Receive Parts edit (02), PO detail edit (03, held Q2), receipt lock (04), invoiced locks (05, 06; empty number 07 held Q1), cancelled (08), inventory line (09-13; PO detail picker 12 held Q2), no Part Library right needed (14), read-only line with no tooltip (15), first reason only (16), closed Internal/No Charge (17), reopen from Finance (18), description locks (05, 06, 17, 19, 20), history keeps ordered number (45). |
| S14-R2 | PR-S14-21, PR-S14-26, PR-S14-28, PR-S14-33 |  |
| S14-R3 | PR-S14-21, PR-S14-26, PR-S14-27 |  |
| S14-R4 | PR-S14-27 |  |
| S14-R5 | PR-S14-45, PR-S14-46 (held Q14), PR-S14-47 |  |
| S14-R7 | PR-S14-33, PR-S14-34, PR-S14-35 |  |
| S14-R8 | PR-S14-29, PR-S14-30, PR-S14-31 (held Q4) |  |
| S14-R10 | PR-S14-32 | Scope statement; the testable part (no automatic merge or suggestion) is 32. Manufacturer-catalog lookup is out of this release: nothing to test. |
| S14-R11 | PR-S14-36, PR-S14-38, PR-S14-39, PR-S14-40, PR-S14-41 |  |
| S14-R12 | PR-S14-40, PR-S14-41, PR-S14-42, PR-S14-44 (held Q7) | Create/rename (40), import (41), Tasks Add Part (42), receipt/search matching (43), Requested tab (44, held Q7). **Open API: not testable by hand** (needs API calls; no manual UI). Return matching: covered by the same rule on Receive search (43); a return-specific match case is left to the returns story owner. |
| S14-N1 | PR-S14-32 |  |
| S14-N2 | PR-S14-21 |  |
| S14-N3 | PR-S14-37, PR-S14-39 |  |
| S14-E1 | PR-S14-27 |  |
| S14-E2 | PR-S14-33, PR-S14-34 |  |
| S14-E3 | PR-S14-29, PR-S14-30 |  |
| S14-E4 | PR-S14-36, PR-S14-37, PR-S14-43 |  |
| S14-R6 | PR-S14-21, PR-S14-22, PR-S14-23, PR-S14-24, PR-S14-25, PR-S14-28 |  |
| S14-R9 | PR-S14-29, PR-S14-30, PR-S14-31 (held Q4) |  |
| S15-R1 | PR-S15-01, PR-S15-02, PR-S15-03, PR-S15-04, PR-S15-S01 |  |
| S15-R2 | PR-S15-01, PR-S15-06 (held Q8) |  |
| S15-R3 | PR-S15-07, PR-S15-08 (held Q2), PR-S15-09, PR-S15-10 (held Q21), PR-S15-18 |  |
| S15-R4 | PR-S15-S02 |  |
| S15-R5 | PR-S15-S03 |  |
| S15-R32 | PR-S15-S06 |  |
| S15-R6 | PR-S15-S03, PR-S15-S07 |  |
| S15-R7 | PR-S15-S08, PR-S15-S09 |  |
| S15-R8 | PR-S15-S10 |  |
| S15-R10 | PR-S15-S04, PR-S15-S05, PR-S15-S06 |  |
| S15-R31 | PR-S15-S11, PR-S15-S12, PR-S15-S13, PR-S15-S14 |  |
| S15-R11 | PR-S15-11, PR-S15-12, PR-S15-13, PR-S15-16, PR-S15-26 |  |
| S15-R12 | PR-S15-11, PR-S15-12, PR-S15-14, PR-S15-15, PR-S15-16 |  |
| S15-R13 | PR-S15-12, PR-S15-14, PR-S15-17 |  |
| S15-R14 | PR-S15-04, PR-S15-09, PR-S15-18 |  |
| S15-R15 | PR-S15-19, PR-S15-20, PR-S15-S01, PR-S15-S15, PR-S15-S16, PR-S15-S17 |  |
| S15-R18 | PR-S15-21, PR-S15-22, PR-S15-23, PR-S15-24, PR-S15-25, PR-S15-26, PR-S15-27, PR-S15-28, PR-S15-29, PR-S15-30 (held Q15), PR-S15-31, PR-S15-32 | Every listed change has a case: Quoted/Line authorized/Part ordered/Part received (21), undo placement (22), vendor/part/quantity/cost (23), price at receipt and Sell override (24), freight added/edited/removed (25), freight not on Part History (26), vendor invoice deleted (27), Not A Separate Vendor Invoice (28), placed part deleted (29), PO number assignment (30, held Q15), Receive Later (31), part sale Audit Log (32). |
| S15-R19 | PR-S15-33, PR-S15-34, PR-S15-35, PR-S15-42 (NM) |  |
| S15-R20 | PR-S15-19, PR-S15-36 |  |
| S15-R21 | PR-S15-19, PR-S15-37 |  |
| S15-R22 | PR-S15-S17 |  |
| S15-R23 | PR-S15-38, PR-S15-39 |  |
| S15-R27 | PR-S15-33, PR-S15-34, PR-S15-44, PR-S15-48, PR-S15-49, PR-S15-50 (held Q10), PR-S15-51 (held Q10), PR-S15-52, PR-S15-53, PR-S15-54 |  |
| S15-R28 | PR-S15-01, PR-S15-05, PR-S15-55 (held Q11) |  |
| S15-R29 | PR-S15-33, PR-S15-56, PR-S15-57 |  |
| S15-R24 | PR-S15-40 |  |
| S15-R25 | PR-S15-41, PR-S15-43 (NM) | Visibility and money hiding: 41. Load failure: 43 (not testable by hand, see S15-R9). |
| S15-R26 | PR-S15-44, PR-S15-45, PR-S15-46, PR-S15-47 |  |
| S15-N1 | PR-S15-58 (held Q20) |  |
| S15-N2 | PR-S15-S02 |  |
| S15-N3 | PR-S15-11 |  |
| S15-E1 | PR-S15-S02 |  |
| S15-E2 | PR-S15-S04 |  |
| S15-E4 | PR-S15-14 |  |
| S15-R9 | PR-S15-42 (NM), PR-S15-43 (NM) | **Not testable by hand**: the load failure cannot be forced from the UI (42, 43 kept with AUTOMATION HOLD, no_manual). Empty-history text is undefined (Q13). |

## Cross-story ids touched inside these cases (owned by other workers; listed for traceability)

- S1-R43: PR-S15-23
- S1-R48: PR-S14-42
- S1-R5: PR-S15-S10
- S1-R54: PR-S15-S03
- S1-R7: PR-S15-S04, PR-S15-S05
- S13-R15: PR-S15-02
- S13-R44: PR-S15-28
- S13-R57: PR-S15-27
- S16-R12: PR-S14-28
- S16-R13: PR-S15-09, PR-S15-18
- S16-R20: PR-S14-14, PR-S14-15
- S5-R12: PR-S15-37
- S5-R13: PR-S15-40, PR-S15-S11, PR-S15-S12, PR-S15-S13, PR-S15-S14
- S5-R15: PR-S15-40
- S5-R16: PR-S15-22
- S5-R20: PR-S15-29
- S6-R15: PR-S15-56, PR-S15-57
- S6-R37: PR-S14-02, PR-S14-10, PR-S14-11
- S6-R5: PR-S14-43
- S8-R17: PR-S14-05
- S9-R1: PR-S15-24
- S9-R15: PR-S15-24

## §8 User Feedback rows in scope (RQ-part3 §3, lines 4257-4270), word for word

| Trigger | Message | Draft keys |
|---|---|---|
| S14-R1 | The part number can’t be edited once any of it is received. | PR-S14-04 (Tasks Receive tab, Receive Parts, PO detail), PR-S14-13 (inventory line on PO detail), PR-S14-16 (first reason wins) |
| S14-R1 | The part number can’t be edited on a cancelled line. | PR-S14-08 (PO detail; the line is absent from the Receive tab) |
| S14-R1 | Change an inventory line’s part on PO detail. | PR-S14-09 (Tasks Receive tab, Receive Parts) |
| S14-R1 | The part number can’t be edited once the work order is invoiced or paid. ("part sale" on a part sale) | PR-S14-05 (part sale: Receive tab, Receive Parts, PO detail), PR-S14-06 (work order: Auth To Order, Receive, PO detail). Requested tab: not reachable with a filled number on an invoiced job in these cases (a Requested-tab part is on a line still awaiting approval); kept in Q3's note for the PO. |
| S14-R1 | The part number can’t be edited once the work order is closed. | PR-S14-17 (filled and empty, Receive tab, Receive Parts, PO detail) |
| S14-R1 | The description can’t be edited once the work order is invoiced or paid. (part sale / closed variants) | PR-S14-05 (part sale), PR-S14-06 (work order), PR-S14-17 (closed: "once the work order is closed") |
| S14-R6 | Confirm that these numbers identify the same part before saving the reference. | PR-S14-21, PR-S14-22 (Cancel), PR-S14-24 (every time), PR-S14-25 (double-click), PR-S14-33 |
| S14-R6 | [number] is already a number for this part. | PR-S14-23 |
| S14-R6 | [number] saved as an alternate number. Both numbers find this part; quantities stay as they are. | PR-S14-21 |
| S14-R9 | This part number already exists. / tooltip "Already used by: [part]." | PR-S14-29, PR-S14-30; the not-permitted variant PR-S14-31 (held Q4) |
| S15-R4 | History before release may be incomplete. | PR-S15-S02 (with a no-banner control on a new PO) |
| S15-R9 | PO history could not be loaded. (Try Again) | PR-S15-42, PR-S15-43 (not testable by hand) |
| S15-R26 | Nothing to receive on the ticked POs. | PR-S15-46 |

Other exact words used: "Choose a vendor for this PO first." (S6-R15 via S15-R29) PR-S15-57; Delete PO confirmation "1 unreceived line will be removed. Received lines and their vendor invoices stay." (S5-R13 §8 via S15-R31/R24) PR-S15-40, PR-S15-S11 to S14; "[n] already exists at this location." (S14-N3, today's message) PR-S14-37, 38, 40; today's inactive message (repository label, production not compared) PR-S14-39; "Added [part] to Inventory." (S1-R48) PR-S14-42.

## "As today" sentences in scope

| Sentence (story) | Where checked |
|---|---|
| S14-R1 number can't be edited once received / once invoiced or paid when filled | PR-S14-04, 05, 06 |
| S14-R1 inventory PO lines work as today | PR-S14-09, 13, 20 |
| S14-R1 anyone who can receive the line can edit its part number, as on today's PO receive page | PR-S14-14 |
| S14-R1 closed Internal/No Charge read-only, filled or empty, as today; reopen from Finance | PR-S14-17, 18 |
| S14-R1 description follows today's locks | PR-S14-05, 06, 17, 19, 20 |
| S14-R11 letter case, spaces, hyphens and asterisks still ignored, as today | PR-S14-38 |
| S14-N3 exact duplicate blocked with today's message; today's inactive message | PR-S14-37, 39 |
| S15-R2 keeps today's columns | PR-S15-06 (held Q8); W8 owns the column invariant (INV rows on the list) |
| S15-R20 one row per PO, as today; Vendor "+N" with tooltip, as today | PR-S15-19, 36 |
| S15-R26 only Vendor and order management → Create & Edit can tick POs, as today | PR-S15-47 |
| S15-R28 shown until fully received, as today | PR-S15-01, 05 |
| S15-R29 Receive button on each row, as today | PR-S15-56, 57 |
| S15-R11 Part History stays as today | PR-S15-26 (freight not on Part History); the full Part History invariant is W8 |
| S15-R27 bulk receive page as SV-14242 updates it | PR-S15-44 |
| S15-R8 existing Receive Later exception kept | PR-S15-S10, PR-S15-31; W8 INV-40 (Receive Later after release) |
| S15-R23 other Audit Logs unchanged | W8 (INV rows naming S15) |
| S15-R7 bills in QuickBooks / Accounting Hub unchanged | PR-S15-S08, S09 |

## Rule 147 zero-leak checks for these flows

1. Save with nothing changed: the Tasks row Save tooltip "No changes to save." is S1-R21 (W1). An empty "Add Number" in the Part Numbers dialog is undefined in the PRD: asked in Q5.
2. A way back: Set as Current can be reversed (PR-S14-26); Cancel on the link confirmation (22); Cancel on Delete PO (PR-S15-S14); reopen a closed Internal work order (PR-S14-18). Removing a saved alternate number is undefined: Q5.
3. New badges and states on every surface: Overdue pill on the Tasks row and PO detail (PR-S15-S04, S05); "Current"/"Alternate" (dialog only, 21, 26); Receive Selected after one tick (44).
4. Unchanged in the new states: catalog part unchanged after an in-place edit (01); quantities unchanged after a link (21, 33); old POs and invoices unchanged after a Current change (47); release-day POs keep number, vendor, quantities (S03, S07, S15, S16).
5. PRD decisions that conflict: Q9 (Audit Log button or ⋮ menu), Q16 (most recent PO vs separate vendor orders), Q18 (Part History wording).
6. Timing on one page: double-click Save Link (25). Double-clicking Delete PO (S5-R13) and the Tasks row Save (S1-R21) belong to the workers who own those buttons (W2, W1); noted in PATH-MAP.
7. No silent failure: history and list Audit Log load failure (42, 43, not by hand); Save Link failure has no PRD message (Q5); row Save failure "Couldn’t save." is S1-R21 (W1).

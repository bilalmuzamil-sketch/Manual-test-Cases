# PO and Receiving — existing cases the PRD changes or removes (REPORT ONLY)

Feature squad: **PO and Receiving** · Epic **SV-13714** · PRD Confluence 943128585 **v146** · Built 21 Dec 2026.

**Nothing has been written to TMS.**
- These cases belong to other suites (Core app cases › Parts › Purchase Orders, Multi Bin, Simple Flow).
- Most were created by someone else: Vladimir Tomovic (user 2) and Parth Fadadu (user 9). Cases created under the QA lead's account are user 4 (Bilal Muzamil).
- Under Rules 38 / 123 / 143 / 71, no case is retired, edited or deleted without the QA lead's go-ahead.
- Automated cases are also reported to Vlad (Rule 65).

"Action" is a recommendation for the QA lead:
- **RETIRE**: the behaviour is gone.
- **REWRITE**: the behaviour still exists but the flow or result changes.
- **HOLD**: waiting on a PO question in `INVARIANTS.md`.

Source of the list: `existing-cases.json` (144 cases, read 21 Dec 2026). Each candidate's body was read.

## A. Behaviour removed or replaced by the PRD

| C-id | Title (short) | Created by | Automated? | What changes | Superseding PRD id | Rerouted / lost | Action |
|---|---|---|---|---|---|---|---|
| C1330 | [SV-2883] Partial Delivery | Vladimir Tomovic | Yes | Goes through the Delivery status window and the `/accept-delivery/` address. Both are retired. Partial Delivery as a PO status stays. | S5-R5, S5-R6, S6-R25, S13-R51 | Rerouted (Cancel on Receive Parts / PO detail) | REWRITE |
| C29302 | Receive Parts opens the shared Accept Delivery page | Bilal Muzamil | Yes | The Accept Delivery page is retired. Every entry point opens Receive Parts as a modal. | S6-R25, S13-R51 | Rerouted | RETIRE (new-suite cases cover Receive Parts) |
| C29370 | Receive action opens the shared Accept Delivery surface | Bilal Muzamil | No | Same as above. | S6-R25, S13-R51 | Rerouted | RETIRE |
| C22224 | PO receive UI remains unchanged | Bilal Muzamil | Yes | The receive screen is refreshed (one modal, new rows). "Unchanged against the prior baseline" no longer holds. The bin rule it guards stays (INV-31). | S6-R25 | Rerouted | REWRITE (keep only "no bin fields added") |
| C29344 | PO list has select-all and per-PO checkboxes | Bilal Muzamil | Yes | Every PO can be ticked. The header checkbox shows a dash when some are ticked. | S15-R26 | — | REWRITE |
| C29345 | Selecting POs shows 'N purchase orders selected', Clear and Receive Selected | Bilal Muzamil | Yes | Receive Selected shows from **1** ticked PO (today 2+). It is disabled with "Nothing to receive on the ticked POs." when none has parts. | S15-R26 | Rerouted (widened) | REWRITE |
| C29346 | Receive Selected opens the PO Bulk Receive page | Bilal Muzamil | Yes | It opens the bulk page only for ticked POs that have parts to receive. | S15-R26 | — | REWRITE |
| C53488 | Selecting POs shows the bulk bar, Select all covers one page | Bilal Muzamil | No | Same threshold change. | S15-R26 | — | REWRITE |
| C29350 | Bulk Receive 'Back To Purchase Orders' link | Bilal Muzamil | No | Breadcrumbs replace the back arrow. | S15-R27 | Rerouted | REWRITE |
| C29354 | Per-PO 'Receive parts (N)' disabled until an invoice number is entered | Bilal Muzamil | No | One vendor invoice per vendor + invoice number across POs. The per-PO save changes. | S13-R1, S6-R25 | Rerouted | REWRITE |
| C29355 | Bulk Receive field editability (cost editable only when $0) | Bilal Muzamil | No | A filled inventory cost becomes editable on Receive. The work-order cost rule follows S9-R33 / S9-R30. | S9-R32, S9-R33 | — | REWRITE |
| C29357 | Receive All receives everything selected at once | Bilal Muzamil | No | Saves as one vendor invoice per vendor + number. | S13-R1 | — | REWRITE |
| C29358 | Bulk Receive uses the same pipeline (Delivery → Vendor Bill → QuickBooks) | Bilal Muzamil | No | One bill per vendor invoice across POs. The QuickBooks bill carries every PO number. | S13-R1, S17-R1 | — | REWRITE |
| C29360 | Each vendor group has an invoice number field | Bilal Muzamil | No | The invoice number becomes up to 100 characters, with vendor-scoped duplicate checks. | S13-R1, S13-R3, S13-R4 | — | REWRITE |
| C29361 | A typed invoice number fills only the selected POs of that vendor | Bilal Muzamil | No | Same. | S13-R1, S13-R4 | — | REWRITE |
| C29362 | Invoice number scoped per vendor; same number can be reused ("uniqueness relaxed") | Bilal Muzamil | No | Develop still blocks reuse (vendor ignored). The PRD makes a repeat by the **same** vendor ask to add to the saved invoice, and a different vendor allowed. | S13-R4, S13-R10, S13-R18 | — | REWRITE |
| C44584 | Receiving needs vendor, invoice number and date, cost and tax prefilled | Bilal Muzamil | No | Over-receipt now shows "More than ordered…" (today not checked). The invoice number limit moves from 21 to 100 characters. The rest stays (INV-24, INV-26). | S6-R9, S13-R3 | — | REWRITE |
| C163082 | Fully received PO with no delivery keeps the warning and returns to the list | Vladimir Tomovic | No | A fully received PO stays openable with its history. The final receipt opens Vendor Invoices searched by PO number. | S15-N1, S6-R10 | Rerouted | REWRITE |
| C163083 | Fully received PO with several deliveries keeps the warning | Vladimir Tomovic | No | Same. | S15-N1 | Rerouted | REWRITE |
| C163084 | Fully received PO keeps the warning for a user who can't reach the delivery | Vladimir Tomovic | No | Same. | S15-N1 | Rerouted | REWRITE |
| C2181 | Create PO from WO and cancel it | Vladimir Tomovic | No | Cancel now asks whether the job still needs the cancelled quantity. | S5-R5, S5-R6 | — | REWRITE |
| C2451 | Delete Unreceived Purchase Order Without Error (trash icon) | Vladimir Tomovic | Yes | Develop has no Delete PO on screen. The PRD adds PO detail ⋮ › Delete PO with VOM › Delete and a confirmation. | S5-R13, S16-R2, S15-R31 | Rerouted (new route) | REWRITE |
| C715530 | Remove an unreceived line from a partly delivered work-order PO | Vladimir Tomovic | Yes | Deleting a partly received line offers Cancel. Add Part now shows on work-order POs (the case expects "no Add Order Item"). | S5-R23, S2-R29 | — | REWRITE |
| C146195 | Add Order Item on an existing PO: Description lock and special-order row | Vladimir Tomovic | Yes | Add Part creates a **Draft** line until ordered (today it is placed with the PO). | S2-R4, S2-R29 | — | REWRITE |
| C10005949 | Admin sees the Special order row and picks it on Add Order Item | Parth Fadadu | Yes | Same. | S2-R4 | — | REWRITE |
| C123 | New PO: verify required fields | Vladimir Tomovic | Yes | New PO can save a Draft with no vendor or parts. Save & Close with vendor + part still saves a placed PO. | S3-R14, S3-R15 | — | REWRITE |

**Count: 26 cases.**
- By creator: Bilal Muzamil 16, Vladimir Tomovic 9, Parth Fadadu 1.
- Automated: 11 (C1330, C29302, C22224, C29344, C29345, C29346, C2451, C715530, C146195, C10005949, C123). These must go to Vlad before any change (Rule 65).

## B. Held on a PO question (not retired; result depends on the answer)

| C-id | Title (short) | Created by | Automated? | Waiting on |
|---|---|---|---|---|
| C55676 | Changing a part's cost while receiving it keeps the margin | Vladimir Tomovic | Yes | INV-43 (Tiered Pricing already in develop) |
| C10000613 | PO receive: editing a work-order part cost previews and saves the matching sell price | Parth Fadadu | No | INV-43 |
| C29371 | Receive action hidden for office / read-only users and for fulfilled POs | Bilal Muzamil | No | INV-73 (which permission shows Receive) |
| C2183 | Create PO from WO, receive it and then return it | Vladimir Tomovic | No | INV-18 (PO left behind after the work order is deleted) |

## C. Checked and kept (they guard a "must not change" row)

- C10000614 → INV-45 (an exact match to S9-R30)
- C29340, C29343 → INV-83
- C44592, C44593, C53573, C53574 → INV-40
- C22225–C22229 → INV-31, INV-47
- C2446–C2449 → INV-35
- C2465–C2467, C1340 → INV-36
- C30617 → INV-37
- C39446 → INV-38
- C2184 → INV-17
- C43595, C43596 → INV-10
- C120, C29369 → INV-71
- C2554–C2560 → INV-22, INV-52
- C29303, C29307–C29311 → INV-41
- C29363–C29368 → INV-65, INV-66
- C29313, C29359, C53493 → INV-28
- C29335 → INV-90
- C44587 → INV-51

To check against the refreshed bulk page and Receive Parts layout once the design pass runs (SV-14242: Part Number / Description columns, subtotal / tax / total, breadcrumbs):
- C29351, C29352, C29353, C29356 (bulk page grouping and selection)
- C44583, C44589, C44590, C44591 (Simple Flow V2 receive window and bulk page)
- C53572 (mobile restack)

None of these is a retire candidate on the PRD alone.

## D. Stale against develop, not because of the PRD (for the owning suite)

- **C118** expects the column "Total Price". Develop's Purchase Orders list says "Total cost" (`Orders.vue:446-520`). The PRD keeps today's columns (S15-R2). The label needs checking on the build, not a PRD change.
- **C29362** "uniqueness relaxed" never matched develop (see section A).

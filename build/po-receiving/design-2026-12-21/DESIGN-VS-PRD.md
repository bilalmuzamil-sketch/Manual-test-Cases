# Design vs PRD — Fast, Flexible Purchase Orders and Receiving (PO and Receiving)

Design: claude.ai artifact EGZySpWd8PyEb7DSxmiHsV, version 1797792174-b3a8 ("Design v2.99z31"), 194 boards. PRD: Confluence 943128585 v146 ("Draft v1.3"), read 21 Dec 2026. Compared 21 Dec 2026 (Rule 130, design ↔ PRD both ways). Behaviour comes from the PRD; the design gives the look and labels only.

## Counts
- PRD quoted texts (§8 messages, §7 quoted strings and bold labels) checked against every design text (rendered boards, master journeys, one-click sweep, and the design source code for text the master builds at run time): **256** rows — MATCH **219**, DIFFERS **24**, PRD-ONLY **3**, example data only **10**.
- Requirement-level differences found by reading boards, captions and the master against the PRD (table 2): **14** (DIFFERS 8, PRD-ONLY 2, DESIGN-ONLY 2, possible conflict 1, stale note 1, prototype artefact 1).
- Design labels with no PRD wording: **467** — DESIGN-ONLY **104**; the rest are example data (228), today's screens kept as today (119) and page frame / prototype bar (16).
- Look problems seen when rendering at 1440 and 1536 px: **4** (table 3).

## 1 · The ten most important differences

| # | Where | Design | PRD | Verdict |
|---|---|---|---|---|
| 1 | Flow9-4 caption (bulk receive from Purchase Orders) | "An invoice number that already exists for the same vendor is blocked (S13-R4)." | S13-R4: "If the same vendor and vendor invoice number already exist at this location, including on another PO, Receive Parts, the bulk receive page and Quick Receive ask before saving (S13-R10). Add to Vendor Invoice saves the receipt on the saved vendor invoice…" | **DIFFERS** Design blocks on the bulk receive page; the PRD asks to add (Add to vendor invoice [number]?) there too. Only S13-R72 cases (paid / closed period) are blocked. |
| 2 | 5.8 Receive Parts: Vendor is editable | "Changing it sets the vendor on the parts being received, and the vendor invoice is saved under the new vendor. Cost and Sell Price stay as entered." | S6-R25 message: "Change vendor? What you entered for [vendor] will be cleared." (on a PO with parts from more than one vendor, after entering a quantity, cost, invoice number, tax, freight or total); S13-R60 (header Vendor for credited lines) | **POSSIBLE CONFLICT** The master code has the Change vendor? confirmation, but board 5.8 says entries stay. PO question: which case keeps the entries and which clears them? |
| 3 | 1.36 + master | Dialog "You have unsaved changes on 2 lines", subtitle "Save them to update the work orders, or keep editing.", Keep Editing / Save Changes. With one row: "on 1 line". | S1-R52: "…asks once: “You have unsaved changes on [N] lines.”, with Keep Editing and Save Changes. … If an unsaved row lacks a required field, the prompt stays open and says “[N] lines need finishing before they can be saved. Finish them or keep editing.”" | **PRD-ONLY + DESIGN-ONLY** The "need finishing" state is not drawn and not in the master; the subtitle is design-only; the 1.36 caption names only leaving Tasks and switching tabs (PRD: also choosing Receive). |
| 4 | Quick Receive 20.2, 20.3, 20.11, 20.16 and master (Receive Parts button tooltip) | Disabled Receive Parts tooltips: "Still needed: Vendor Invoice #, at least one part.", "Still needed: Vendor from the list, Vendor Invoice #, at least one part.", "Choose a vendor from the list.", "Description is required." | S6-R46: "Its tooltip says what is still needed, as in S6-R38." S6-R38 order and words: “Tick the parts you received.”, “Enter the vendor invoice number.”, “Vendor invoice number can be at most 100 characters.”, “Vendor invoice [number] from [vendor] can’t take more parts. Correct the number.”, “Enter the invoice date as MM/DD/YYYY.” | **DIFFERS** Quick Receive tooltips use their own wording, not S6-R38’s sentences (Receive Parts itself uses S6-R38’s, e.g. "Enter the vendor invoice number."). |
| 5 | Master failure messages (Simulation panel failures) | 12 messages still end with the words "Try again.", e.g. "Couldn’t save. Try again.", "The PO number could not be reserved. Try again.", "The receipt could not be saved. Your entries are kept. Try again.", "The vendor invoice could not be deleted. Try again." | PRD change log v0.81: "every message that ends in Try again now has a Try Again button instead, and the button runs the failed action again with the entries kept (S1-R8, S1-R21, S2-R10, S3-R8, S3-R9, S5-R10, S6-R11, S9-R13, S10-R3, S12-R11, S13-R16, S13-R57, S13-R64, S15-R9, S19-R7, section 8)"; e.g. S3-R8 "The PO number could not be reserved." + Try Again button; S1-R21 "Couldn’t save." with a Try Again button | **DIFFERS** The words "Try again." remain in the message text (the master also has Try Again buttons in some places). Cases quote the PRD message without the trailing words. |
| 6 | 17.5 + master Vendor Invoices Status tooltip | "Location shares above the printed total" | S13-R53 tooltip words: "Over the printed total" | **DIFFERS** Hold-reason wording. |
| 7 | Master Tasks Add Part (Destination Inventory); 12.5 Part Numbers | "This part number already exists." | S1-R48 / S14-N3: "[part number] already exists at this location." (e.g. "33234 already exists at this location.") | **DIFFERS** Design drops the number and "at this location". (12.5 is an alternate-number conflict; the PRD has no own message for that case beyond S14-R6.) |
| 8 | Master Tasks toolbar; 1.31-1.35 | Chip reads "Group By" while grouped by Work Order; "Group By: Vendor" when Vendor | S1-R45: "It reads “Group By: Work Order” or “Group By: Vendor”" | **DIFFERS** Default chip text. |
| 9 | Master Settings › Work Orders; 19.1-19.10, 19.12 | Switch "Use alternate PO numbering" | S3-R12: "manage the Alternate purchase order numbering switch there, below today’s three Parts switches" | **DIFFERS** Boards 2.4 and 19.11 use the PRD words, so the design is inconsistent with itself. |
| 10 | Receive Parts from a PO; New PO dialog | Description input too narrow: "Cab mount bushing" shows as "Cab mount bush" (127 px of text in a 104 px box) at 1440 and 1536; (costs with five decimals, "$ 185.00000", follow S6-R22 and are correct); with the Freight column added the inputs show only "Hc", "Alt", "Ca" and the Description/Destination headers run together. New PO: The parts table (791 px) is wider than its area (670 px): the columns after Cost (Total Cost, Action) are cut off and need sideways scrolling; the blue Add button under the form is half hidden at the bottom edge, at 1440 and 1536 | Design look (Rule 126): nothing cut off at 1440/1536 | **DESIGN DEFECT**  |

## 2 · Requirement-level differences (all)

| Screen / board | Design (verbatim) | PRD id + verbatim | Verdict | Note |
|---|---|---|---|---|
| Flow9-4 caption (bulk receive from Purchase Orders) | "An invoice number that already exists for the same vendor is blocked (S13-R4)." | S13-R4: "If the same vendor and vendor invoice number already exist at this location, including on another PO, Receive Parts, the bulk receive page and Quick Receive ask before saving (S13-R10). Add to Vendor Invoice saves the receipt on the saved vendor invoice…" | **DIFFERS** | Design blocks on the bulk receive page; the PRD asks to add (Add to vendor invoice [number]?) there too. Only S13-R72 cases (paid / closed period) are blocked. |
| 17.5 + master Vendor Invoices Status tooltip | "Location shares above the printed total" | S13-R53 tooltip words: "Over the printed total" | **DIFFERS** | Hold-reason wording. |
| Master Tasks Add Part (Destination Inventory); 12.5 Part Numbers | "This part number already exists." | S1-R48 / S14-N3: "[part number] already exists at this location." (e.g. "33234 already exists at this location.") | **DIFFERS** | Design drops the number and "at this location". (12.5 is an alternate-number conflict; the PRD has no own message for that case beyond S14-R6.) |
| Master Tasks toolbar; 1.31-1.35 | Chip reads "Group By" while grouped by Work Order; "Group By: Vendor" when Vendor | S1-R45: "It reads “Group By: Work Order” or “Group By: Vendor”" | **DIFFERS** | Default chip text. |
| 1.36 + master | Dialog "You have unsaved changes on 2 lines", subtitle "Save them to update the work orders, or keep editing.", Keep Editing / Save Changes. With one row: "on 1 line". | S1-R52: "…asks once: “You have unsaved changes on [N] lines.”, with Keep Editing and Save Changes. … If an unsaved row lacks a required field, the prompt stays open and says “[N] lines need finishing before they can be saved. Finish them or keep editing.”" | **PRD-ONLY + DESIGN-ONLY** | The "need finishing" state is not drawn and not in the master; the subtitle is design-only; the 1.36 caption names only leaving Tasks and switching tabs (PRD: also choosing Receive). |
| Master Settings › Work Orders; 19.1-19.10, 19.12 | Switch "Use alternate PO numbering" | S3-R12: "manage the Alternate purchase order numbering switch there, below today’s three Parts switches" | **DIFFERS** | Boards 2.4 and 19.11 use the PRD words, so the design is inconsistent with itself. |
| 1.1a Drafts window (master) | Columns: PO, Missing, Vendor, Created, Created By, (Open PO); caption 1.1a still says "…the vendor, its status and the date…"; caption 2.8 says "There is no Status column" | S3-R15: "Each row shows the PO number, what is missing (Vendor Missing, Parts Missing, Destination Missing, Freight Hold, or more than one), the vendor, Created By and the Created On date." | **DIFFERS** | Order (Created before Created By) and label "Created" vs "Created On"; stale 1.1a caption. |
| 5.8 Receive Parts: Vendor is editable | "Changing it sets the vendor on the parts being received, and the vendor invoice is saved under the new vendor. Cost and Sell Price stay as entered." | S6-R25 message: "Change vendor? What you entered for [vendor] will be cleared." (on a PO with parts from more than one vendor, after entering a quantity, cost, invoice number, tax, freight or total); S13-R60 (header Vendor for credited lines) | **POSSIBLE CONFLICT** | The master code has the Change vendor? confirmation, but board 5.8 says entries stay. PO question: which case keeps the entries and which clears them? |
| Quick Receive 20.2, 20.3, 20.11, 20.16 and master (Receive Parts button tooltip) | Disabled Receive Parts tooltips: "Still needed: Vendor Invoice #, at least one part.", "Still needed: Vendor from the list, Vendor Invoice #, at least one part.", "Choose a vendor from the list.", "Description is required." | S6-R46: "Its tooltip says what is still needed, as in S6-R38." S6-R38 order and words: “Tick the parts you received.”, “Enter the vendor invoice number.”, “Vendor invoice number can be at most 100 characters.”, “Vendor invoice [number] from [vendor] can’t take more parts. Correct the number.”, “Enter the invoice date as MM/DD/YYYY.” | **DIFFERS** | Quick Receive tooltips use their own wording, not S6-R38’s sentences (Receive Parts itself uses S6-R38’s, e.g. "Enter the vendor invoice number."). |
| Master failure messages (Simulation panel failures) | 12 messages still end with the words "Try again.", e.g. "Couldn’t save. Try again.", "The PO number could not be reserved. Try again.", "The receipt could not be saved. Your entries are kept. Try again.", "The vendor invoice could not be deleted. Try again." | PRD change log v0.81: "every message that ends in Try again now has a Try Again button instead, and the button runs the failed action again with the entries kept (S1-R8, S1-R21, S2-R10, S3-R8, S3-R9, S5-R10, S6-R11, S9-R13, S10-R3, S12-R11, S13-R16, S13-R57, S13-R64, S15-R9, S19-R7, section 8)"; e.g. S3-R8 "The PO number could not be reserved." + Try Again button; S1-R21 "Couldn’t save." with a Try Again button | **DIFFERS** | The words "Try again." remain in the message text (the master also has Try Again buttons in some places). Cases quote the PRD message without the trailing words. |
| Every board, header right (DW avatar) | A transparent prototype button "Account and shop menu" covers the header right side and opens the as-today menu (15.1: Edit Profile, Change Location, My Timesheets, Customer Portal, Billing, What's New, Settings, Clock Out & Logout, Logout, Light / Dark). The design-system header's own DW "User menu" (Edit profile, Shop, Account settings, Log out, Light, Dark) sits under it and opens only with a forced click. | PRD silent; 15.1: "Top-right menu, as today" | **PROTOTYPE ARTEFACT** | Use the 15.1 (as-today) menu; the hidden DW menu is not a product screen. |
| None (error state) | — | S19-R7: "Vendor invoice information could not be loaded." with Try Again | **PRD-ONLY** | No board and no master simulation for it. |
| Quick Receive 20.11-20.15; work-order Receive (master) | Section header "Receive parts" (lower-case p) above the parts table | S6-R25: titled “Purchase Order [number]” from a PO, “Receive Parts” from every other entry point | **DESIGN-ONLY** | Modal titles match (Purchase Order S2-1070 / Receive Parts); the extra lower-case section header is not in the PRD. |
| canvas.json "about" note; pattern report item 1 | "Draft v0.71 / Design v2.99z19"; "Add Order Item" | PRD v146 (Draft v1.3); current labels | **STALE DESIGN NOTE** | Notes only, not screens; ignore for cases. |

## 3 · Look problems at 1440 and 1536 px

Measured with `work/visual-measure.json` (screenshots `shots/visual/<screen>-1440.png` and `-1536.png`).

| Screen | Problem | Kind |
|---|---|---|
| Receive Parts opened from a PO (master, Purchase Order S2-1070) | Description input too narrow: "Cab mount bushing" shows as "Cab mount bush" (127 px of text in a 104 px box) at 1440 and 1536; (costs with five decimals, "$ 185.00000", follow S6-R22 and are correct); with the Freight column added the inputs show only "Hc", "Alt", "Ca" and the Description/Destination headers run together | cut-off text (L-01) |
| New PO dialog (master, 2.1) | The parts table (791 px) is wider than its area (670 px): the columns after Cost (Total Cost, Action) are cut off and need sideways scrolling; the blue Add button under the form is half hidden at the bottom edge, at 1440 and 1536 | cut-off content (L-01) |
| Tasks › Receive tab (master, 1.1a, 1.26, 3.1, 20.1, 20.11) | Qty header cell is only 40 px; the measured text box is wider than the cell, but the screenshot shows no visible overlap with Vendor | measured only; check on the build |
| Every page (header search) | Placeholder "Search customers, work orders, parts..." cut off (as today) | as today, out of scope |

## 4 · Tool check: build/testing-tools/spec_to_design_check.py

Run on 21 Dec 2026 against all 194 boards and sv27-shared.js (PRD copy with requirement ids in bold so the tool can read them; empty scratch register, nothing written to the project register). It listed 43 PRD quoted texts not literally in the files; 23 are built at run time by the master (every literal part found), and S1-R21 "Couldn’t save.", S2-R29 "Parts can’t be added to an invoiced or paid work order or part sale." and S1-R57 ", +[N]" are in the master with escaped apostrophes or built text. The rest are the example-data rows and the differences above. Output: `work/spec-to-design-check.json`.

## 5 · Every PRD quoted text against the design

| PRD id | Kind | PRD verbatim | Design text found (closest) | Boards | Verdict | How |
|---|---|---|---|---|---|---|
| S1-R21 | PRD message (§8) | Couldn't save. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S1-R21 | PRD quoted text (§7) | Couldn't save. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S1-R21 | PRD quoted text (§7) | Couldn't save. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S1-R45 | PRD quoted text (§7) | Group By: Work Order | Flow 10: Work Orders |  | **DIFFERS** | Design chip reads "Group By" while Work Order is chosen (master grpChipText) and "Group By: Vendor" for Vendor. PRD: reads "Group By: Work Order" or "Group By: Vendor". |
| S1-R48 | PRD message (§8) | [part number] already exists at this location. | This part number already exists. |  | **DIFFERS** | Design (master Add Part with Destination Inventory, and 12.5): "This part number already exists." PRD: "[part number] already exists at this location." |
| S10-R3 | PRD message (§8) | The carrier invoice could not be saved. Your entries are kept. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S10-R3 | PRD quoted text (§7) | The carrier invoice could not be saved. Your entries are kept. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S13-R16 | PRD message (§8) | The correction could not be saved. Your entries are kept. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S13-R53 | PRD message (§8) | Over the printed total | Save Printed Total |  | **DIFFERS** | Design (17.5, master Status tooltip): "Location shares above the printed total". PRD hold-reason words: "Over the printed total". |
| S13-R57 | PRD message (§8) | The vendor invoice could not be deleted. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S13-R64 | PRD message (§8) | QuickBooks couldn't be reached. Nothing was changed. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S14-N3 | PRD quoted text (§7) | 33234 already exists at this location. | Calgary North (this location) |  | **DIFFERS** | Same as S1-R48: design shows "This part number already exists." without the number or "at this location". |
| S2-R10 | PRD message (§8) | The purchase order could not be saved. Your entries are kept. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S2-R10 | PRD quoted text (§7) | The purchase order could not be saved. Your entries are kept. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S3-R8 | PRD message (§8) | The PO number could not be reserved. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S3-R8 | PRD quoted text (§7) | The PO number could not be reserved. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S3-R9 | PRD message (§8) | The PO could not be emailed. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S3-R9 | PRD quoted text (§7) | The PO could not be emailed. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S5-R10 | PRD message (§8) | The change could not be saved. Your entries are kept. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S5-R10 | PRD quoted text (§7) | The change could not be saved. Your entries are kept. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S6-R11 | PRD message (§8) | The receipt could not be saved. Your entries are kept. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S6-R11 | PRD quoted text (§7) | The receipt could not be saved. Your entries are kept. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S9-R13 | PRD message (§8) | The correction could not be confirmed. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S9-R13 | PRD message (§8) | The correction could not be discarded. |  |  | **DIFFERS** | Design text adds the words "Try again." after the message; PRD v0.81 replaced those words with a Try Again button. |
| S1-R52 | PRD quoted text (§7) | [N] lines need finishing before they can be saved. Finish them or keep editing. | {…} lines, {…} parts. {…} part(s) need a quote before they can be ordered, and {…} part(s) are on order. |  | **PRD-ONLY** | Not drawn and not in the master code. The design's dialog (1.36, master) shows only "You have unsaved changes on [N] lines" + subtitle "Save them to update the work orders, or keep editing." (subtitle |
| S19-R7 | PRD message (§8) | Vendor invoice information could not be loaded. | The vendor invoice could not be deleted. |  | **PRD-ONLY** | Not in any board or the master code. |
| S19-R7 | PRD quoted text (§7) | Vendor invoice information could not be loaded. | The vendor invoice could not be deleted. |  | **PRD-ONLY** | Not in any board or the master code. |
| S1-R7 | PRD quoted text (§7) | Overdue 10 days |  |  | **DATA** | Example values only. |
| S1-R7 | PRD quoted text (§7) | Overdue 20 days | Overdue 10 days |  | **DATA** | Example values only. |
| S2-R25 | PRD quoted text (§7) | 12 parts selected, 8 in collapsed groups | 2 parts selected, 2 in collapsed groups |  | **DATA** | Example values only (template "[N] parts selected, [N] in collapsed groups" matches). |
| S4-R17 | PRD quoted text (§7) | Phoned in at 09:00, recorded 12:14 by Dana Wells | Phoned in at 12:30, recorded 12:40 by Dana Wells |  | **DATA** | Example times only. |
| S5-E2 | PRD quoted text (§7) | The job still needs these 4 |  |  | **DATA** | Example counts only. |
| S5-E4 | PRD quoted text (§7) | The job still needs this 1 | The job still needs these 4 |  | **DATA** | Example counts only. |
| S5-R6 | PRD message (§8) | The job still needs these [N] |  |  | **DATA** | Example counts only. |
| S5-R6 | PRD quoted text (§7) | The job still needs these [N] |  |  | **DATA** | Example counts only. |
| S5-R6 | PRD quoted text (§7) | The job still needs this 1 | The job still needs these 4 |  | **DATA** | Example counts only. |
| S6-R26 | PRD quoted text (§7) | S2-1057 · PO S2-1057 |  |  | **DATA** | Example PO numbers only. |
| S1-N2 | PRD message (§8) | No parts match your search. |  |  | **MATCH** | rendered |
| S1-N2 | PRD quoted text (§7) | No parts match your search. |  |  | **MATCH** | rendered |
| S1-R1 | PRD quoted text (§7) | Part Library |  |  | **MATCH** | rendered |
| S1-R20 | PRD quoted text (§7) | No cost yet |  |  | **MATCH** | rendered |
| S1-R21 | PRD message (§8) | Still needed: [fields]. |  |  | **MATCH** | rendered (placeholders filled) |
| S1-R21 | PRD message (§8) | Still needed on [N] parts: [fields]. |  |  | **MATCH** | rendered (placeholders filled) |
| S1-R21 | PRD message (§8) | No changes to save. |  |  | **MATCH** | rendered |
| S1-R21 | PRD quoted text (§7) | Still needed: [fields]. |  |  | **MATCH** | rendered (placeholders filled) |
| S1-R21 | PRD quoted text (§7) | No changes to save. |  |  | **MATCH** | rendered |
| S1-R21 | PRD quoted text (§7) | Still needed on [N] parts: [fields]. |  |  | **MATCH** | rendered (placeholders filled) |
| S1-R21 | PRD quoted text (§7) | No changes to save. |  |  | **MATCH** | rendered |
| S1-R25 | PRD message (§8) | Choose a vendor for every ticked part first. |  |  | **MATCH** | rendered |
| S1-R25 | PRD quoted text (§7) | Choose a vendor for every ticked part first. |  |  | **MATCH** | rendered |
| S1-R39 | PRD quoted text (§7) | [N] remaining |  |  | **MATCH** | rendered (placeholders filled) |
| S1-R45 | PRD quoted text (§7) | Group By: Vendor |  |  | **MATCH** | Design: "Group By: Vendor" chip when Vendor is chosen (1.31-1.35, master). |
| S1-R48 | PRD message (§8) | Enter a part number for the Inventory part. |  |  | **MATCH** | source only (not rendered at first load) |
| S1-R48 | PRD message (§8) | Added [part] to Inventory. |  |  | **MATCH** | rendered (placeholders filled) |
| S1-R48 | PRD message (§8) | Which line is this part for? |  |  | **MATCH** | rendered |
| S1-R48 | PRD quoted text (§7) | Which line is this part for? |  |  | **MATCH** | rendered |
| S1-R48 | PRD quoted text (§7) | [work order] has [N] lines. Choose the line this part goes on. |  |  | **MATCH** | rendered (placeholders filled) |
| S1-R49 | PRD quoted text (§7) | No Parts Yet |  |  | **MATCH** | rendered |
| S1-R51 | PRD quoted text (§7) | Unsaved |  |  | **MATCH** | rendered |
| S1-R52 | PRD quoted text (§7) | You have unsaved changes on [N] lines. |  |  | **MATCH** | fixed pieces found |
| S1-R57 | PRD quoted text (§7) | Assignee: [first choice] |  |  | **MATCH** | rendered (placeholders filled) |
| S1-R57 | PRD quoted text (§7) | , +[N] |  |  | **MATCH** | rendered (placeholders filled) |
| S1-R6 | PRD quoted text (§7) | 1 remaining |  |  | **MATCH** | rendered |
| S1-R6 | PRD quoted text (§7) | 1 of 2 received |  |  | **MATCH** | rendered |
| S1-R8 | PRD message (§8) | Parts could not be loaded. |  |  | **MATCH** | source only (not rendered at first load) |
| S1-R8 | PRD quoted text (§7) | Parts could not be loaded. |  |  | **MATCH** | source only (not rendered at first load) |
| S10-R1 | PRD message (§8) | Enter the freight as a number. |  |  | **MATCH** | source only (not rendered at first load) |
| S10-R3 | PRD message (§8) | Vendor invoice [number] from [carrier] is already saved. Correct the number. |  |  | **MATCH** | fixed pieces found |
| S11-R1 | PRD bold label (§7) | Charge freight to customers |  |  | **MATCH** | rendered |
| S11-R20 | PRD message (§8) | Freight not added to [job]: it's invoiced. |  |  | **MATCH** | rendered (placeholders filled) |
| S11-R20 | PRD quoted text (§7) | Freight not added to [job]: it's invoiced. |  |  | **MATCH** | rendered (placeholders filled) |
| S11-R21 | PRD quoted text (§7) | Vendor freight charged to the customer |  |  | **MATCH** | rendered |
| S11-R22 | PRD message (§8) | Map a Freight or Fee item in QuickBooks settings to charge freight to customers. |  |  | **MATCH** | source only (not rendered at first load) |
| S11-R25 | PRD message (§8) | Enter the freight as an amount greater than $0.00. To remove it, use Delete line. |  |  | **MATCH** | rendered |
| S11-R25 | PRD message (§8) | Freight changed to [amount]. |  |  | **MATCH** | fixed pieces found |
| S11-R25 | PRD message (§8) | Freight is now taxable. · Freight is now not taxable. | freight line, exports to Freight account: |  | **MATCH** | Master code: "Freight is now taxable." / "Freight is now not taxable." |
| S11-R25 | PRD message (§8) | Freight line removed. |  |  | **MATCH** | source only (not rendered at first load) |
| S11-R25 | PRD quoted text (§7) | Are you sure you want to delete this line? This cannot be undone. The vendor invoice keeps its freight. | Are you sure you want to delete this role? This action cannot be undone. |  | **MATCH** | Built at run time in the master code (every literal part found in the design source). |
| S12-R10 | PRD quoted text (§7) | N Parts Waiting |  |  | **MATCH** | rendered |
| S12-R9 | PRD quoted text (§7) | N Parts Waiting |  |  | **MATCH** | rendered |
| S12-R9 | PRD quoted text (§7) | 1 Part Waiting |  |  | **MATCH** | rendered |
| S13-N4 | PRD message (§8) | Some parts on this receipt are invoiced or used. Correct the invoice number, or delete the duplicate vendor invoice. |  |  | **MATCH** | rendered |
| S13-N4 | PRD quoted text (§7) | Some parts on this receipt are invoiced or used. Correct the invoice number, or delete the duplicate vendor invoice. |  |  | **MATCH** | rendered |
| S13-R10 | PRD message (§8) | "Add to vendor invoice [number]?" · "Vendor invoice [number] from [vendor] already exists. These parts will be added to it." | Vendor invoice 41301 from Northline already exists. These parts will be added to it. Its invoice date stays Dec 3, 2026. The vendor invoice total will be $81.00 |  | **MATCH** | Built at run time in the master code (every literal part found in the design source). |
| S13-R10 | PRD message (§8) | "Vendor invoice already exists" · "Vendor invoice [number] from [vendor] can't take more parts. Correct the number." | Vendor invoice {…} from {…} can't take more parts. Correct the number. |  | **MATCH** | Built at run time in the master code (every literal part found in the design source). |
| S13-R10 | PRD message (§8) | Vendor invoice [number] from [vendor] can't take more parts. Correct the number. |  |  | **MATCH** | rendered (placeholders filled) |
| S13-R10 | PRD message (§8) | Vendor invoice [number] from [vendor] can't take more parts. Correct the number. |  |  | **MATCH** | rendered (placeholders filled) |
| S13-R10 | PRD quoted text (§7) | Add to vendor invoice [number]? |  |  | **MATCH** | rendered (placeholders filled) |
| S13-R10 | PRD quoted text (§7) | Vendor invoice [number] from [vendor] already exists. These parts will be added to it. |  |  | **MATCH** | rendered (placeholders filled) |
| S13-R10 | PRD quoted text (§7) | Vendor invoice already exists |  |  | **MATCH** | rendered |
| S13-R10 | PRD quoted text (§7) | Vendor invoice [number] from [vendor] can't take more parts. Correct the number. |  |  | **MATCH** | rendered (placeholders filled) |
| S13-R11 | PRD message (§8) | This invoice changed. Refresh to see the latest details. Your entries will be kept. |  |  | **MATCH** | rendered |
| S13-R11 | PRD quoted text (§7) | This invoice changed. Refresh to see the latest details. Your entries will be kept. |  |  | **MATCH** | rendered |
| S13-R15 | PRD quoted text (§7) | Multiple orders |  |  | **MATCH** | rendered |
| S13-R15 | PRD quoted text (§7) | Multiple work orders |  |  | **MATCH** | rendered |
| S13-R16 | PRD message (§8) | This vendor invoice is paid or in a closed period. A change to its total is saved as a linked credit or additional vendor invoice; the original vendor invoice stays as it is. |  |  | **MATCH** | rendered |
| S13-R16 | PRD message (§8) | Correction [number] saved. |  |  | **MATCH** | rendered (placeholders filled) |
| S13-R16 | PRD message (§8) | Vendor Invoice [invoice number] saved. |  |  | **MATCH** | rendered (placeholders filled) |
| S13-R16 | PRD message (§8) | Enter the tax. |  |  | **MATCH** | rendered |
| S13-R16 | PRD message (§8) | Change a quantity, a unit cost, the tax, the invoice number, the invoice date, a part number or a description first. |  |  | **MATCH** | source only (not rendered at first load) |
| S13-R16 | PRD message (§8) | Enter the tax as a number. |  |  | **MATCH** | source only (not rendered at first load) |
| S13-R16 | PRD message (§8) | Enter the quantity and cost as numbers. |  |  | **MATCH** | source only (not rendered at first load) |
| S13-R16 | PRD message (§8) | Tax can't be below $0.00. |  |  | **MATCH** | source only (not rendered at first load) |
| S13-R16 | PRD quoted text (§7) | A delivery has already been paid. Delete payment before editing. |  |  | **MATCH** | rendered |
| S13-R16 | PRD quoted text (§7) | This transaction is in a closed accounting period. |  |  | **MATCH** | rendered |
| S13-R16 | PRD quoted text (§7) | Correction [number] saved. |  |  | **MATCH** | rendered (placeholders filled) |
| S13-R16 | PRD quoted text (§7) | Vendor Invoice [invoice number] saved. |  |  | **MATCH** | rendered (placeholders filled) |
| S13-R19 | PRD message (§8) | This vendor invoice number is already used at another location. |  |  | **MATCH** | source only (not rendered at first load) |
| S13-R19 | PRD message (§8) | Invoice number [number] is already recorded for [vendor]. Enter a different number. | This vendor invoice number is already used at another location. |  | **MATCH** | Built at run time in the master code (every literal part found in the design source). |
| S13-R19 | PRD quoted text (§7) | This vendor invoice number is already used at another location. |  |  | **MATCH** | source only (not rendered at first load) |
| S13-R3 | PRD message (§8) | Vendor invoice number can be at most 100 characters. |  |  | **MATCH** | rendered |
| S13-R3 | PRD quoted text (§7) | Vendor invoice number can be at most 100 characters. |  |  | **MATCH** | rendered |
| S13-R32 | PRD message (§8) | This can't be saved because [month year] is closed in Accounting. Choose a date in an open period, or ask your accounting administrator to reopen [month year]. |  |  | **MATCH** | rendered (placeholders filled) |
| S13-R32 | PRD quoted text (§7) | This can't be saved because November 2026 is closed in Accounting. Choose a date in an open period, or ask your accounting administrator to reopen November 2026. |  |  | **MATCH** | rendered |
| S13-R39 | PRD message (§8) | $[recorded] of $[printed total] already recorded, for example "$340 of $500 already recorded" | is already recorded for |  | **MATCH** | Master code builds "[recorded] of [printed] already recorded". |
| S13-R39 | PRD quoted text (§7) | $340 of $500 already recorded | already recorded |  | **MATCH** | Master code builds "[recorded] of [printed] already recorded". |
| S13-R41 | PRD message (§8) | Confirmed separate documents for invoice [number]. The hold from the other location is cleared. | Confirmed separate documents for invoice |  | **MATCH** | Built at run time in the master code (every literal part found in the design source). |
| S13-R53 | PRD message (§8) | Closed period correction waiting for confirmation |  |  | **MATCH** | rendered |
| S13-R53 | PRD message (§8) | Duplicate invoice number waiting for confirmation |  |  | **MATCH** | rendered |
| S13-R53 | PRD message (§8) | Line cost missing |  |  | **MATCH** | rendered |
| S13-R53 | PRD message (§8) | Freight account needed |  |  | **MATCH** | rendered |
| S13-R53 | PRD message (§8) | Vendor charges account needed |  |  | **MATCH** | rendered |
| S13-R53 | PRD quoted text (§7) | Duplicate invoice number waiting for confirmation |  |  | **MATCH** | rendered |
| S13-R55 | PRD quoted text (§7) | Note |  |  | **MATCH** | rendered |
| S13-R57 | PRD message (§8) | Delete vendor invoice [number]? Its parts go back to Receive, and the stock they added comes off. Job costs come off too, except on an invoiced, paid or closed job. | Its parts go back to Receive, and the stock they added comes off. Job costs come off too, except on an invoiced, paid or closed job. |  | **MATCH** | Title and body drawn as separate title/body; words match. |
| S13-R57 | PRD message (§8) | Vendor Invoice [number] deleted. |  |  | **MATCH** | rendered (placeholders filled) |
| S13-R57 | PRD message (§8) | This vendor invoice is posted. It is deleted in QuickBooks or reversed in Accounting Hub. |  |  | **MATCH** | rendered |
| S13-R57 | PRD message (§8) | Vendor Invoice [number] deleted. Needs Freight Review: Work order [number] keeps its customer Freight of [amount]; the vendor freight left on it is [amount], a difference of [amount]. | 17.19 Vendor invoice that needs export review: the Edit Vendor Invoice button |  | **MATCH** | Master code builds "Vendor Invoice [n] deleted." + the Needs Freight Review note; 16.x/17.x draw the note as an alert title + body. |
| S13-R57 | PRD quoted text (§7) | Delete vendor invoice [number]? |  |  | **MATCH** | Title and body drawn as separate title/body; words match. |
| S13-R57 | PRD quoted text (§7) | Its parts go back to Receive, and the stock they added comes off. Job costs come off too, except on an invoiced, paid or closed job. |  |  | **MATCH** | rendered |
| S13-R6 | PRD quoted text (§7) | To enter a discount, type a negative amount. |  |  | **MATCH** | rendered |
| S13-R63 | PRD message (§8) | Confirm Separate Documents · Correct Number | Confirm Separate Documents |  | **MATCH** | Both buttons drawn (3.7, master row ⋮): Confirm Separate Documents and Correct Number. |
| S13-R63 | PRD quoted text (§7) | An accountant clears this hold. | This vendor invoice is in a period closed in QuickBooks. Ask your accountant to reopen it, then try again. |  | **MATCH** | Master code: "An accountant clears this hold." |
| S13-R64 | PRD message (§8) | This vendor invoice is paid in QuickBooks. Remove the payment in QuickBooks first, then try again. |  |  | **MATCH** | source only (not rendered at first load) |
| S13-R64 | PRD message (§8) | This vendor invoice is in a period closed in QuickBooks. Ask your accountant to reopen it, then try again. |  |  | **MATCH** | source only (not rendered at first load) |
| S13-R67 | PRD message (§8) | Saving sends the updated vendor invoice to QuickBooks. |  |  | **MATCH** | rendered |
| S13-R67 | PRD message (§8) | Saving creates vendor credit [number] and sends it to QuickBooks. |  |  | **MATCH** | rendered (placeholders filled) |
| S13-R67 | PRD message (§8) | Saving creates additional vendor invoice [number] and sends it to QuickBooks. |  |  | **MATCH** | rendered (placeholders filled) |
| S13-R70 | PRD message (§8) | Cost missing |  |  | **MATCH** | rendered |
| S13-R70 | PRD quoted text (§7) | Cost missing |  |  | **MATCH** | rendered |
| S13-R71 | PRD quoted text (§7) | Its parts and the stock they added come off. Job costs come off too, except on an invoiced, paid or closed job. |  |  | **MATCH** | rendered |
| S14-R1 | PRD message (§8) | The part number can't be edited once any of it is received. |  |  | **MATCH** | rendered |
| S14-R1 | PRD message (§8) | The part number can't be edited on a cancelled line. |  |  | **MATCH** | rendered |
| S14-R1 | PRD message (§8) | Change an inventory line's part on PO detail. |  |  | **MATCH** | rendered |
| S14-R1 | PRD message (§8) | The part number can't be edited once the work order is invoiced or paid. |  |  | **MATCH** | source only (not rendered at first load) |
| S14-R1 | PRD message (§8) | The part number can't be edited once the work order is closed. |  |  | **MATCH** | source only (not rendered at first load) |
| S14-R1 | PRD message (§8) | The description can't be edited once the work order is invoiced or paid. |  |  | **MATCH** | source only (not rendered at first load) |
| S14-R6 | PRD message (§8) | Confirm that these numbers identify the same part before saving the reference. |  |  | **MATCH** | rendered |
| S14-R6 | PRD message (§8) | [number] is already a number for this part. | Enter a part number for the Inventory part. |  | **MATCH** | Built at run time in the master code (every literal part found in the design source). |
| S14-R6 | PRD message (§8) | [number] saved as an alternate number. Both numbers find this part; quantities stay as they are. |  |  | **MATCH** | rendered (placeholders filled) |
| S14-R6 | PRD quoted text (§7) | Confirm that these numbers identify the same part before saving the reference. |  |  | **MATCH** | rendered |
| S14-R9 | PRD message (§8) | This part number already exists. |  |  | **MATCH** | rendered |
| S14-R9 | PRD quoted text (§7) | This part number already exists. |  |  | **MATCH** | rendered |
| S14-R9 | PRD quoted text (§7) | Already used by: [part]. |  |  | **MATCH** | fixed pieces found |
| S15-R20 | PRD quoted text (§7) | +N |  |  | **MATCH** | rendered |
| S15-R20 | PRD quoted text (§7) | Napa +1 |  |  | **MATCH** | rendered |
| S15-R25 | PRD quoted text (§7) | PO history could not be loaded. |  |  | **MATCH** | rendered |
| S15-R26 | PRD message (§8) | Nothing to receive on the ticked POs. |  |  | **MATCH** | source only (not rendered at first load) |
| S15-R26 | PRD quoted text (§7) | Nothing to receive on the ticked POs. |  |  | **MATCH** | source only (not rendered at first load) |
| S15-R4 | PRD message (§8) | History before release may be incomplete. |  |  | **MATCH** | rendered |
| S15-R4 | PRD quoted text (§7) | History before release may be incomplete. |  |  | **MATCH** | rendered |
| S15-R9 | PRD message (§8) | PO history could not be loaded. |  |  | **MATCH** | rendered |
| S15-R9 | PRD quoted text (§7) | PO history could not be loaded. |  |  | **MATCH** | rendered |
| S16-R10 | PRD message (§8) | You do not have permission to perform this action. | You don't have permission to undo some ticked parts. |  | **MATCH** | Built at run time in the master code (every literal part found in the design source). |
| S16-R10 | PRD quoted text (§7) | You do not have permission to perform this action. | You don't have permission to undo some ticked parts. |  | **MATCH** | Built at run time in the master code (every literal part found in the design source). |
| S17-R1 | PRD quoted text (§7) | QuickBooks reference already used by another vendor invoice |  |  | **MATCH** | rendered |
| S17-R4 | PRD message (§8) | Vendor invoice [number] was sent to QuickBooks. |  |  | **MATCH** | fixed pieces found |
| S17-R7 | PRD message (§8) | Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported. |  |  | **MATCH** | source only (not rendered at first load) |
| S17-R7 | PRD quoted text (§7) | Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported. |  |  | **MATCH** | source only (not rendered at first load) |
| S18-R12 | PRD message (§8) | Freight Account Needed. Set the freight account in Administration › Integrations › QuickBooks, then Retry. |  |  | **MATCH** | source only (not rendered at first load) |
| S18-R15 | PRD message (§8) | Vendor Charges Account Needed |  |  | **MATCH** | source only (not rendered at first load) |
| S18-R7 | PRD message (§8) | Receipt saved. Accounting completion still needs attention. |  |  | **MATCH** | source only (not rendered at first load) |
| S18-R7 | PRD quoted text (§7) | Receipt saved. Accounting completion still needs attention. |  |  | **MATCH** | source only (not rendered at first load) |
| S2-N4 | PRD message (§8) | Enter an order quantity for [part]. |  |  | **MATCH** | rendered (placeholders filled) |
| S2-N4 | PRD quoted text (§7) | Enter an order quantity for [part]. |  |  | **MATCH** | rendered (placeholders filled) |
| S2-R14 | PRD quoted text (§7) | Ordered 4 parts on PO S2-1042 (Napa). | Ordered 1 part on PO S2-1057 (Northline). |  | **MATCH** | Same template; example values differ ("Ordered 2 parts on PO I2-1101 (Valley Diesel)."). |
| S2-R15 | PRD message (§8) | [Part] was ordered by [name] at [time]. Untick it to continue. |  |  | **MATCH** | rendered (placeholders filled) |
| S2-R15 | PRD quoted text (§7) | [Part] was ordered by [name] at [time]. Untick it to continue. |  |  | **MATCH** | rendered (placeholders filled) |
| S2-R19 | PRD quoted text (§7) | Select all |  |  | **MATCH** | rendered |
| S2-R19 | PRD quoted text (§7) | Deselect all |  |  | **MATCH** | rendered |
| S2-R20 | PRD message (§8) | Choose a vendor for every ticked part first. |  |  | **MATCH** | rendered |
| S2-R20 | PRD message (§8) | No inventory parts need ordering. Parts show here when on hand plus on order is at or below Min and an order quantity of at least 1 is suggested. |  |  | **MATCH** | source only (not rendered at first load) |
| S2-R20 | PRD quoted text (§7) | Choose a vendor for every ticked part first. |  |  | **MATCH** | rendered |
| S2-R24 | PRD quoted text (§7) | Ordering needs Vendor and order management › Create & Edit. |  |  | **MATCH** | rendered |
| S2-R27 | PRD quoted text (§7) | Vendor and Cost here change this order only. The Inventory part is not edited. |  |  | **MATCH** | rendered |
| S2-R29 | PRD message (§8) | Parts can't be added to an invoiced or paid work order or part sale. |  |  | **MATCH** | source only (not rendered at first load) |
| S2-R29 | PRD quoted text (§7) | Parts can't be added to an invoiced or paid work order or part sale. |  |  | **MATCH** | source only (not rendered at first load) |
| S2-R31 | PRD message (§8) | Use the bar above for the ticked parts. |  |  | **MATCH** | rendered |
| S2-R31 | PRD quoted text (§7) | Use the bar above for the ticked parts. |  |  | **MATCH** | rendered |
| S3-R14 | PRD message (§8) | Save now and add the details later? PO [PO number] is saved as a Draft. It shows in Drafts on Tasks until it has a vendor, parts and a destination for each part. Cancel, Save as Draft. | PO {…} is saved as a Draft. It shows in Drafts on Tasks until it has a vendor, parts and a destination for each part. |  | **MATCH** | Title and body drawn as separate title/body; words match. |
| S3-R14 | PRD message (§8) | Saved PO [PO number] as a Draft. |  |  | **MATCH** | rendered (placeholders filled) |
| S3-R14 | PRD message (§8) | Saved PO [PO number] as ordered with [vendor]. |  |  | **MATCH** | rendered (placeholders filled) |
| S3-R14 | PRD quoted text (§7) | Save now and add the details later? |  |  | **MATCH** | Title and body drawn as separate title/body; words match. |
| S3-R15 | PRD message (§8) | Drafts ([N]) |  |  | **MATCH** | Template "Drafts (N)"; design shows Drafts (10) / (11). |
| S3-R15 | PRD quoted text (§7) | Drafts (6) | Drafts (9) |  | **MATCH** | Template "Drafts (N)"; design shows Drafts (10) / (11). |
| S3-R27 | PRD quoted text (§7) | Which line is this part for? |  |  | **MATCH** | rendered |
| S4-R10 | PRD message (§8) | Placement could not be confirmed. Check the PO and try again. |  |  | **MATCH** | rendered |
| S4-R10 | PRD quoted text (§7) | Placement could not be confirmed. Check the PO and try again. |  |  | **MATCH** | rendered |
| S4-R12 | PRD message (§8) | Choose a vendor before ordering this PO. |  |  | **MATCH** | rendered |
| S4-R12 | PRD quoted text (§7) | Choose a vendor before ordering this PO. |  |  | **MATCH** | rendered |
| S4-R13 | PRD message (§8) | Parts Missing |  |  | **MATCH** | rendered |
| S4-R18 | PRD quoted text (§7) | Save the parts you added first, or remove them. |  |  | **MATCH** | source only (not rendered at first load) |
| S5-N5 | PRD message (§8) | Some ticked parts can't go back: their vendor order has received parts. Cancel them on the PO instead. | Some ticked parts can't go back: their vendor order has received parts. |  | **MATCH** | Master code shows the second sentence only for the Delete role (uDelRole), as the PRD says. |
| S5-N6 | PRD message (§8) | Parts that reached the Receive tab on approval can't be undone. |  |  | **MATCH** | rendered |
| S5-R13 | PRD message (§8) | [N] unreceived lines will be removed. Received lines and their vendor invoices stay. For example, "2 unreceived lines will be removed. Received lines and their vendor invoices stay." ("1 unreceived line will be removed." for one line) | 2 unreceived lines will be removed. Received lines and their vendor invoices stay. |  | **MATCH** | 8.8 and master: "2 unreceived lines will be removed. Received lines and their vendor invoices stay." |
| S5-R16 | PRD quoted text (§7) | No order was given to the vendor for these parts. |  |  | **MATCH** | rendered |
| S5-R19 | PRD message (§8) | You don't have permission to undo some ticked parts. |  |  | **MATCH** | rendered |
| S5-R20 | PRD message (§8) | This part is on PO [number], ordered from [vendor]. Deleting it removes its PO line, and the PO too if nothing else is left on it. Are you sure you want to delete this part? |  |  | **MATCH** | rendered (placeholders filled) |
| S5-R20 | PRD message (§8) | This line has parts on a placed vendor order. Deleting it removes their PO lines, and any PO left with nothing on it. Are you sure you want to delete this line? This cannot be undone. |  |  | **MATCH** | rendered |
| S5-R25 | PRD message (§8) | Removed [part] from this PO. It is back in Auth To Order. |  |  | **MATCH** | rendered (placeholders filled) |
| S5-R25 | PRD quoted text (§7) | Remove this item from the PO? |  |  | **MATCH** | rendered |
| S5-R4 | PRD quoted text (§7) | I confirm nothing was actually ordered or received |  |  | **MATCH** | rendered |
| S5-R5 | PRD quoted text (§7) | Cancel the [N] [part] not yet received? |  |  | **MATCH** | rendered (placeholders filled) |
| S5-R5 | PRD quoted text (§7) | The unreceived [N] of [part] will be cancelled on the order. What was received stays. It is recorded in the PO history. |  |  | **MATCH** | rendered (placeholders filled) |
| S6-E2 | PRD message (§8) | This receipt no longer matches the vendor or location you started from. |  |  | **MATCH** | rendered |
| S6-E2 | PRD quoted text (§7) | This receipt no longer matches the vendor or location you started from. |  |  | **MATCH** | rendered |
| S6-R10 | PRD message (§8) | Receipt saved |  |  | **MATCH** | rendered |
| S6-R10 | PRD quoted text (§7) | Receipt saved |  |  | **MATCH** | rendered |
| S6-R15 | PRD message (§8) | Choose a vendor for this PO first. |  |  | **MATCH** | rendered |
| S6-R15 | PRD quoted text (§7) | Choose a vendor for this PO first. |  |  | **MATCH** | rendered |
| S6-R19 | PRD message (§8) | Check this against the total on the vendor invoice. |  |  | **MATCH** | rendered |
| S6-R19 | PRD quoted text (§7) | Check this against the total on the vendor invoice. |  |  | **MATCH** | rendered |
| S6-R2 | PRD quoted text (§7) | Receive one vendor at a time. Untick the other vendor to pick this one. |  |  | **MATCH** | rendered |
| S6-R2 | PRD quoted text (§7) | Needs Vendor and order management › Create & Edit to set the vendor. |  |  | **MATCH** | source only (not rendered at first load) |
| S6-R25 | PRD message (§8) | POs on invoice [number] have different invoice dates. Make them match. |  |  | **MATCH** | rendered (placeholders filled) |
| S6-R25 | PRD message (§8) | Change vendor? What you entered for [vendor] will be cleared. | Change on Edit Vendor Invoice Result Linked vendor invoice Stock and history |  | **MATCH** | Master code: title "Change vendor?", body "What you entered for [vendor] will be cleared." (not drawn on a board; see 5.8 note in the top list). |
| S6-R25 | PRD quoted text (§7) | Purchase Order [number] |  |  | **MATCH** | rendered (placeholders filled) |
| S6-R25 | PRD quoted text (§7) | Receive Parts |  |  | **MATCH** | rendered |
| S6-R25 | PRD quoted text (§7) | POs on invoice [number] have different invoice dates. Make them match. |  |  | **MATCH** | rendered (placeholders filled) |
| S6-R27 | PRD bold label (§7) | + Add Freight |  |  | **MATCH** | rendered |
| S6-R27 | PRD bold label (§7) | + Record Carrier Invoice |  |  | **MATCH** | rendered |
| S6-R32 | PRD quoted text (§7) | OK · returned |  |  | **MATCH** | rendered |
| S6-R32 | PRD quoted text (§7) | Not OK · charged |  |  | **MATCH** | rendered |
| S6-R37 | PRD quoted text (§7) | Moves to [vendor] when received. |  |  | **MATCH** | rendered (placeholders filled) |
| S6-R38 | PRD quoted text (§7) | Receive Parts (N) | Receive Parts (3) |  | **MATCH** | Template; design shows Receive Parts (1)/(2)/(3). |
| S6-R38 | PRD quoted text (§7) | Save to Saved Invoice (N) | Save to Saved Invoice ( |  | **MATCH** | Template; master builds "Save to Saved Invoice (N)". |
| S6-R38 | PRD quoted text (§7) | Tick the parts you received. |  |  | **MATCH** | source only (not rendered at first load) |
| S6-R38 | PRD quoted text (§7) | Enter the vendor invoice number. |  |  | **MATCH** | rendered |
| S6-R38 | PRD quoted text (§7) | Vendor invoice number can be at most 100 characters. |  |  | **MATCH** | rendered |
| S6-R38 | PRD quoted text (§7) | Vendor invoice [number] from [vendor] can't take more parts. Correct the number. |  |  | **MATCH** | rendered (placeholders filled) |
| S6-R38 | PRD quoted text (§7) | Enter the invoice date as MM/DD/YYYY. |  |  | **MATCH** | source only (not rendered at first load) |
| S6-R40 | PRD quoted text (§7) | 1 remaining |  |  | **MATCH** | rendered |
| S6-R42 | PRD quoted text (§7) | Receiving needs Vendor and order management › Create & Edit. |  |  | **MATCH** | rendered |
| S6-R45 | PRD quoted text (§7) | Which line is this part for? |  |  | **MATCH** | rendered |
| S6-R9 | PRD quoted text (§7) | More than ordered: [N] ordered originally, [M] already received. |  |  | **MATCH** | fixed pieces found |
| S6-R9 | PRD quoted text (§7) | Receive more than is on the order? |  |  | **MATCH** | source only (not rendered at first load) |
| S8-R17 | PRD message (§8) | The part sale is Approved. Complete it first, then Create Invoice. |  |  | **MATCH** | source only (not rendered at first load) |
| S8-R17 | PRD message (§8) | Customer invoice created. Parts still on order can be received on the PO: stock and the vendor invoice update, and the sale's customer prices do not change. |  |  | **MATCH** | source only (not rendered at first load) |
| S9-R1 | PRD message (§8) | Updating the cost also updates the sell price to keep the margin. |  |  | **MATCH** | source only (not rendered at first load) |
| S9-R13 | PRD message (§8) | Discard this correction? The vendor invoice goes back to how it was before the correction. | The vendor invoice goes back to how it was before the correction. |  | **MATCH** | Title and body drawn as separate title/body; words match. |
| S9-R2 | PRD message (§8) | Updating the cost also updates the sell price. |  |  | **MATCH** | rendered |
| S9-R25 | PRD quoted text (§7) | Vendor invoice 88412 from Napa (PO S2-1042) already exists. These parts will be added to it. | Vendor invoice 88421 from Napa already exists. These parts will be added to it. Its invoice date stays Dec 3, 2026. The vendor invoice total will be $97.00. |  | **MATCH** | Same template; design adds the invoice-date sentence that S13-R4/S13-R10 describe. |
| S9-R30 | PRD message (§8) | The cost of part [part number] can't be changed because its work order is invoiced or paid. Reload the page and try again. |  |  | **MATCH** | rendered (placeholders filled) |
| S9-R30 | PRD quoted text (§7) | Read-only: its work order is invoiced or paid. |  |  | **MATCH** | source only (not rendered at first load) |
| S9-R32 | PRD message (§8) | Updating the cost updates the part's Avg Cost and its sell price from the pricing matrix. |  |  | **MATCH** | source only (not rendered at first load) |
| S9-R32 | PRD message (§8) | Updating the cost updates the part's Avg Cost. |  |  | **MATCH** | source only (not rendered at first load) |

## 6 · Design labels with no PRD wording

DESIGN-ONLY rows first; the categories below them are listed for completeness (example data, today's screens, page frame).

| Design text | Boards (count) | Category | Note |
|---|---|---|---|
| Edit profile | Flow1-8 (after click), Flow10-1 (after click), Flow10-2 (after click), Flow10-3 (after click) (80) | DESIGN-ONLY | Design-system header menu hidden under the prototype "Account and shop menu" hotspot; opens only with a forced click. Prototype artefact; 15.1 as-today menu applies. |
| Account settings | Flow1-8 (after click), Flow10-1 (after click), Flow10-2 (after click), Flow10-3 (after click) (80) | DESIGN-ONLY | See Edit profile. |
| Log out | Flow1-8 (after click), Flow10-1 (after click), Flow10-2 (after click), Flow10-3 (after click) (80) | DESIGN-ONLY | See Edit profile. |
| Work Order Part Number | Flow1-1, Flow1-10, Flow1-11, Flow1-11a (66) | DESIGN-ONLY |  |
| Status PO PO Created Cost | Flow1-11a, Flow1-14, Flow1-27, Flow1-28 (51) | DESIGN-ONLY |  |
| Dismiss | Flow1-10, Flow1-13, Flow1-2, Flow1-27 (37) | DESIGN-ONLY |  |
| Receive parts | Flow20-11, Flow20-12, Flow20-13, Flow20-14 (36) | DESIGN-ONLY | Section header in lower-case "parts" (Quick Receive 20.11-20.15, work-order receive); the modal title is "Receive Parts". |
| Category | Flow1-15, Flow1-16, Flow1-17, Flow1-18 (32) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| + Add Vendor Charge | Flow3-1, Flow3-1 (after click), Flow3-11, Flow3-11 (after click) (24) | DESIGN-ONLY |  |
| Receive Parts New | Flow3-1, Flow3-1 (after click), Flow3-11, Flow3-11 (after click) (23) | DESIGN-ONLY |  |
| Manufacturer | Flow16-9, Flow17-17, Flow17-19, Flow17-2 (19) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| All Pending/Held Unpaid Partial Paid | Flow16-11, Flow16-12, Flow17-1, Flow17-15 (17) | DESIGN-ONLY |  |
| Sell price | Flow1-15, Flow1-16, Flow1-17, Flow1-18 (17) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| All Needs Export Review QB Unexported | Flow16-11, Flow16-12, Flow17-1, Flow17-15 (16) | DESIGN-ONLY |  |
| PO Cost | Flow1-1, Flow1-10, Flow1-11, Flow1-11b (15) | DESIGN-ONLY |  |
| Build Lines | Flow1-24, Flow10-2, Flow10-5, Flow10-6 (14) | DESIGN-ONLY |  |
| More options | Flow1-15, Flow1-16, Flow1-17, Flow1-18 (11) | DESIGN-ONLY |  |
| Vendor Invoice # * | Flow3-1 (after click), Flow3-11 (after click), Flow3-13 (after click), Flow3-14 (after click) (11) | DESIGN-ONLY |  |
| Invoice Date * | Flow3-1 (after click), Flow3-11 (after click), Flow3-13 (after click), Flow3-14 (after click) (11) | DESIGN-ONLY |  |
| PO Bin Location | Flow1-12, Flow1-13, Flow1-15, Flow1-16 (10) | DESIGN-ONLY |  |
| Min Max Cost | Flow1-12, Flow1-13, Flow1-15, Flow1-16 (10) | DESIGN-ONLY |  |
| Sell Price Margin | Flow1-11, Flow1-21, Flow1-22, Flow1-5 (9) | DESIGN-ONLY |  |
| Part Number Description Destination PO Cost Sell Qty Ordered Qty Received Total | Flow3-1 (after click), Flow3-11 (after click), Flow3-13 (after click), Flow3-14 (after click) (9) | DESIGN-ONLY |  |
| Clear selection | Flow1-1, Flow1-11b, Flow1-12, Flow1-3 (8) | DESIGN-ONLY |  |
| Work Order Number | Flow16-9, Flow17-19, Flow17-2, Flow17-20 (8) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Date received | Flow16-9, Flow17-17, Flow17-19, Flow17-2 (8) | DESIGN-ONLY |  |
| Ordered by | Flow16-9, Flow17-17, Flow17-19, Flow17-2 (8) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Received by | Flow16-9, Flow17-17, Flow17-19, Flow17-2 (8) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Total Cost | Flow16-6, Flow16-9, Flow17-17, Flow17-19 (8) | DESIGN-ONLY |  |
| Core Charge | Flow1-18, Flow2-1, Flow2-2, Flow2-5 (7) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Columns | Flow10-1, Flow2-1, Flow2-2, Flow9-1 (7) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Please add parts to order | Flow2-1, Flow2-2, Flow2-5, Flow2-9 (6) | DESIGN-ONLY |  |
| Use alternate PO numbering | Flow19-1, Flow19-11, Flow19-12, Flow19-2 (6) | DESIGN-ONLY | PRD S3-R12 names the switch "Alternate purchase order numbering"; boards 2.4 and 19.11 use the PRD words, the master and 19.1-19.12 show this label. |
| Set as Current | Flow1-8, Flow12-2, Flow12-3, Flow12-4 (5) | DESIGN-ONLY |  |
| Add Number | Flow1-8, Flow12-2, Flow12-3, Flow12-4 (5) | DESIGN-ONLY |  |
| Part Numbers | Flow1-8, Flow12-2, Flow12-3, Flow12-4 (5) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Number Status | Flow1-8, Flow12-2, Flow12-3, Flow12-4 (5) | DESIGN-ONLY |  |
| Alternate or superseded part number | Flow1-8, Flow12-2, Flow12-3, Flow12-4 (5) | DESIGN-ONLY |  |
| Inventory Add to stock, no work order | Flow1-16, Flow2-5, Flow20-12, Flow20-4 (5) | DESIGN-ONLY |  |
| Work orders and part sales | Flow1-16, Flow2-5, Flow20-12, Flow20-4 (5) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| No part lines on this PO yet. | Flow2-3, Flow3-6, Flow8-2, Flow9-2 (4) | DESIGN-ONLY |  |
| Remove vendor charge | Flow3-3, Flow5-6, Flow5-7, Flow5-8 (4) | DESIGN-ONLY |  |
| Requested At | Flow10-4, Flow19-10, Flow19-3, Flow4-6 (4) | DESIGN-ONLY |  |
| Parts totals | Flow10-4, Flow19-10, Flow19-3, Flow4-6 (4) | DESIGN-ONLY |  |
| Require Ordering Parts is now off. | Flow19-2, Flow19-3, Flow19-4, Flow19-5 (4) | DESIGN-ONLY |  |
| PO Missing Vendor Created Created By | Flow1-11a, Flow2-8, Main (after click) (3) | DESIGN-ONLY | Drafts window columns: PRD S3-R15 lists PO number, what is missing, vendor, Created By, Created On. Design: PO, Missing, Vendor, Created, Created By. |
| Vendor charge name | Flow5-6, Flow5-7, Flow5-8 (3) | DESIGN-ONLY |  |
| Vendor charge amount | Flow5-6, Flow5-7, Flow5-8 (3) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Date Ordered | Flow3-6, Flow3-6 (after click) (2) | DESIGN-ONLY |  |
| Ordered By | Flow3-6, Flow3-6 (after click) (2) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Look up a part at another location | Flow12-6, Flow20-10 (2) | DESIGN-ONLY |  |
| Part Numbers Looked Up At Total Qty | Flow12-6, Flow20-10 (2) | DESIGN-ONLY |  |
| Event User Line Details Date Time | Flow17-18, Flow9-3 (2) | DESIGN-ONLY |  |
| Receive This PO (0) | Flow9-5, Flow9-9 (2) | DESIGN-ONLY |  |
| Part Number Description Qty Cost Sell | Flow9-5, Flow9-9 (2) | DESIGN-ONLY |  |
| COST TOTAL | Flow9-5, Flow9-9 (2) | DESIGN-ONLY |  |
| PARTS SELECTED | Flow9-5, Flow9-9 (2) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| POS SELECTED | Flow9-5, Flow9-9 (2) | DESIGN-ONLY |  |
| Require Ordering Parts is now on. | Flow19-6, Flow19-9 (2) | DESIGN-ONLY |  |
| Remove part | Flow20-4, Flow20-5 (2) | DESIGN-ONLY |  |
| Assignee: Unassigned, +1 | Flow1-38, Flow1-39 (2) | DESIGN-ONLY |  |
| Net 15 | Flow18-3 (after click), Flow18-4 (after click) (2) | DESIGN-ONLY |  |
| Net 45 | Flow18-3 (after click), Flow18-4 (after click) (2) | DESIGN-ONLY |  |
| GST (5%) | Flow18-3 (after click), Flow18-4 (after click) (2) | DESIGN-ONLY |  |
| HST (13%) | Flow18-3 (after click), Flow18-4 (after click) (2) | DESIGN-ONLY |  |
| Choose vendor | Flow8-2 (1) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| The PO could not be emailed. Try Again | Flow9-2 (1) | DESIGN-ONLY |  |
| Vendor invoice details | Flow14-4 (1) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Vendor Invoice History | Flow14-4 (1) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Who Event Date Time | Flow14-4 (1) | DESIGN-ONLY |  |
| Saved with the receipt | Flow14-4 (1) | DESIGN-ONLY |  |
| Number Status Total Price Created On | Flow16-5 (1) | DESIGN-ONLY |  |
| Purchase Order Number | Flow16-6 (1) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Purchase Order Log | Flow9-7 (1) | DESIGN-ONLY |  |
| Event User PO Details Date Time | Flow9-7 (1) | DESIGN-ONLY |  |
| Other vendor charge | Flow17-2 (1) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Tax left blank | Flow17-2 (1) | DESIGN-ONLY |  |
| Number Type Total Status | Flow17-4 (1) | DESIGN-ONLY |  |
| Location shares above the printed total | Flow17-5 (1) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| If marking fails | Flow17-9 (1) | DESIGN-ONLY |  |
| Line Cost Note row under the line | Flow17-10 (1) | DESIGN-ONLY |  |
| Part Qty Status | Flow8-9 (1) | DESIGN-ONLY |  |
| Posted QB Unexported | Flow16-12 (1) | DESIGN-ONLY |  |
| All Needs Export Review | Flow5-4 (1) | DESIGN-ONLY |  |
| Remove Part | Flow1-15 (1) | DESIGN-ONLY |  |
| Core OK · returned Core NOT OK · charged | Flow4-5 (1) | DESIGN-ONLY |  |
| Freight reviewed. | Flow17-18 (1) | DESIGN-ONLY |  |
| Save Part | Flow1-18 (1) | DESIGN-ONLY |  |
| New Part Request | Flow1-18 (1) | DESIGN-ONLY |  |
| Source | Flow1-18 (1) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Discard Part | Flow1-19 (1) | DESIGN-ONLY |  |
| The details you entered will be lost. | Flow1-19 (1) | DESIGN-ONLY |  |
| For Inventory | Flow1-23 (1) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Receive Selected (0) | Flow9-9 (1) | DESIGN-ONLY |  |
| Part history | Flow20-10 (1) | DESIGN-ONLY | same words, different capitals or punctuation in the PRD |
| Part Number Description Destination Qty | Flow20-14 (1) | DESIGN-ONLY |  |
| Prototype reset. Every order, receipt, vendor invoice and setting is back to the starting data. | Main (after click) (1) | DESIGN-ONLY |  |
| Purchase orders that are missing a vendor, parts, a destination or a freight account. | Main (after click) (1) | DESIGN-ONLY |  |
| Part Number Description Destination Cost Sell Price Qty Total | Main (after click) (1) | DESIGN-ONLY |  |
| Vendor(s) | Flow3-6 (after click) (1) | DESIGN-ONLY |  |
| Follows the part's quantity · OK · returned | Flow3-6 (after click) (1) | DESIGN-ONLY |  |
| Part Number Description Destination PO Cost Sell Qty Ordered Qty Received Total Freight | Flow4-2 (after click) (1) | DESIGN-ONLY |  |
| Core OK · returned | Flow4-5 (after click) (1) | DESIGN-ONLY |  |
| Core NOT OK · charged | Flow4-5 (after click) (1) | DESIGN-ONLY |  |
| Permissions: All permissions | Flow13-3, Flow13-3 (after click), Flow13-4 (3) | AS-TODAY screen (not compared) |  |
| Locations: All locations | Flow13-3, Flow13-3 (after click), Flow13-4 (3) | AS-TODAY screen (not compared) |  |
| Departments: All departments | Flow13-3, Flow13-3 (after click), Flow13-4 (3) | AS-TODAY screen (not compared) |  |
| Delete role | Flow13-1, Flow13-2 (2) | AS-TODAY screen (not compared) | same words, different capitals or punctuation in the PRD |
| Show cores only | Flow14-1, Flow14-1 (after click) (2) | AS-TODAY screen (not compared) |  |
| New Staff Member | Flow13-3, Flow13-4 (2) | AS-TODAY screen (not compared) |  |
| Yes | Flow13-4, Flow13-4 (after click) (2) | AS-TODAY screen (not compared) |  |
| Assigned to me | Flow10-1 (1) | AS-TODAY screen (not compared) |  |
| Asset on Site | Flow10-1 (1) | AS-TODAY screen (not compared) |  |
| Classification | Flow10-1 (1) | AS-TODAY screen (not compared) |  |
| Board View | Flow10-1 (1) | AS-TODAY screen (not compared) |  |
| Create Work Order | Flow10-1 (1) | AS-TODAY screen (not compared) |  |
| Estimates | Flow10-1 (1) | AS-TODAY screen (not compared) | same words, different capitals or punctuation in the PRD |
| Add Work Order Fee / Discount | Flow10-2 (1) | AS-TODAY screen (not compared) |  |
| Convert to No Charge | Flow10-2 (1) | AS-TODAY screen (not compared) |  |
| Print Work Order | Flow10-2 (1) | AS-TODAY screen (not compared) |  |
| Status Waiting On Parts Number Customer | Flow10-3 (1) | AS-TODAY screen (not compared) |  |
| Create Custom Role | Flow13-1 (1) | AS-TODAY screen (not compared) |  |
| Role deleted successfully. | Flow13-1 (1) | AS-TODAY screen (not compared) |  |
| Parts Manager | Flow13-2 (1) | AS-TODAY screen (not compared) | same words, different capitals or punctuation in the PRD |
| Full parts and inventory control | Flow13-2 (1) | AS-TODAY screen (not compared) |  |
| Reset To Template | Flow13-2 (1) | AS-TODAY screen (not compared) |  |
| Basic Details | Flow13-2 (1) | AS-TODAY screen (not compared) |  |
| Parts Department | Flow13-2 (1) | AS-TODAY screen (not compared) |  |
| Show cores only Cores only: on | Flow14-1 (1) | AS-TODAY screen (not compared) |  |
| Returned | Flow14-1 (1) | AS-TODAY screen (not compared) | same words, different capitals or punctuation in the PRD |
| Status: Estimate, +2 | Flow14-2 (1) | AS-TODAY screen (not compared) |  |
| New Part Sale | Flow14-2 (1) | AS-TODAY screen (not compared) |  |
| Edit Profile | Flow15-1 (1) | AS-TODAY screen (not compared) |  |
| My Timesheets | Flow15-1 (1) | AS-TODAY screen (not compared) |  |
| Customer Portal | Flow15-1 (1) | AS-TODAY screen (not compared) | same words, different capitals or punctuation in the PRD |
| Billing | Flow15-1 (1) | AS-TODAY screen (not compared) | same words, different capitals or punctuation in the PRD |
| What's New | Flow15-1 (1) | AS-TODAY screen (not compared) |  |
| Clock Out & Logout | Flow15-1 (1) | AS-TODAY screen (not compared) |  |
| Logout | Flow15-1 (1) | AS-TODAY screen (not compared) |  |
| Resend Invitation | Flow13-4 (1) | AS-TODAY screen (not compared) |  |
| Deactivate Account | Flow13-4 (1) | AS-TODAY screen (not compared) |  |
| First Name | Flow13-4 (1) | AS-TODAY screen (not compared) |  |
| Last Name | Flow13-4 (1) | AS-TODAY screen (not compared) |  |
| Salary Type | Flow13-4 (1) | AS-TODAY screen (not compared) |  |
| Salary | Flow13-4 (1) | AS-TODAY screen (not compared) |  |
| Job Title | Flow13-4 (1) | AS-TODAY screen (not compared) |  |
| Billable | Flow13-4 (1) | AS-TODAY screen (not compared) | same words, different capitals or punctuation in the PRD |
| Time Clock | Flow13-4 (1) | AS-TODAY screen (not compared) |  |
| TECHNICIAN HOURS | Flow13-4 (1) | AS-TODAY screen (not compared) |  |
| Set working hours for this technician | Flow13-4 (1) | AS-TODAY screen (not compared) |  |
| Role changes may impact billing. | Flow13-4 (1) | AS-TODAY screen (not compared) |  |
| Lead technician | Flow16-4 (1) | AS-TODAY screen (not compared) |  |
| Service advisor | Flow16-4 (1) | AS-TODAY screen (not compared) | same words, different capitals or punctuation in the PRD |
| Outside this feature | Flow16-7 (1) | AS-TODAY screen (not compared) |  |
| Not part of this prototype. | Flow16-7 (1) | AS-TODAY screen (not compared) |  |
| Receive This PO (3) | Flow9-5 (1) | AS-TODAY screen (not compared) |  |
| Receive This PO (1) | Flow9-5 (1) | AS-TODAY screen (not compared) |  |
| Receive Selected (4) | Flow9-5 (1) | AS-TODAY screen (not compared) |  |
| Name * | Flow18-3 (1) | AS-TODAY screen (not compared) |  |
| Cores only: on | Flow14-1 (after click) (1) | AS-TODAY screen (not compared) |  |
| Date: 60 days | Flow14-3 (after click) (1) | AS-TODAY screen (not compared) |  |
| Date: 30 days | Flow14-3 (after click) (1) | AS-TODAY screen (not compared) |  |
| Date: All time | Flow14-3 (after click) (1) | AS-TODAY screen (not compared) |  |
| Day & Ross | Flow1-1, Flow1-10, Flow1-11b, Flow1-12 (83) | DATA (sample data) |  |
| Requested 3 | Flow1-10, Flow1-11, Flow1-11a, Flow1-13 (67) | DATA (sample data) |  |
| Inventory 8 | Flow1-10, Flow1-11, Flow1-11a, Flow1-14 (66) | DATA (sample data) |  |
| Auth To Order 9 | Flow1-11, Flow1-11a, Flow1-13, Flow1-14 (56) | DATA (sample data) |  |
| Filters | Flow1-15, Flow1-15 (after click), Flow1-16, Flow1-16 (after click) (37) | DATA (sample data) | same words, different capitals or punctuation in the PRD |
| Select all in Inventory | Flow1-11a, Flow1-14, Flow1-27, Flow1-28 (37) | DATA (sample data) |  |
| Expand or collapse Inventory | Flow1-11a, Flow1-14, Flow1-27, Flow1-28 (37) | DATA (sample data) |  |
| Brakes | Flow1-15, Flow1-15 (after click), Flow1-16, Flow1-16 (after click) (32) | DATA (sample data) |  |
| Oil filters | Flow1-17, Flow1-31, Flow1-32, Flow1-33 (29) | DATA (sample data) | same words, different capitals or punctuation in the PRD |
| Radiator | Flow1-1, Flow1-10, Flow1-3, Flow1-31 (26) | DATA (sample data) | same words, different capitals or punctuation in the PRD |
| Hose | Flow1-1, Flow1-3, Flow1-31, Flow1-32 (26) | DATA (sample data) | same words, different capitals or punctuation in the PRD |
| Wheel seal | Flow1-1, Flow1-11b, Flow1-3, Flow1-31 (25) | DATA (sample data) |  |
| Seals | Flow1-15, Flow1-15 (after click), Flow1-16, Flow1-16 (after click) (25) | DATA (sample data) |  |
| Select Hose | Flow1-1, Flow1-3, Flow1-31, Flow1-32 (24) | DATA (sample data) |  |
| Select all in Napa | Flow1-12, Flow1-13, Flow1-15, Flow1-16 (24) | DATA (sample data) |  |
| Expand or collapse Napa | Flow1-12, Flow1-13, Flow1-15, Flow1-16 (24) | DATA (sample data) |  |
| Select all in Northline | Flow1-12, Flow1-13, Flow1-15, Flow1-16 (24) | DATA (sample data) |  |
| Expand or collapse Northline | Flow1-12, Flow1-13, Flow1-15, Flow1-16 (24) | DATA (sample data) |  |
| Select Gasket | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (23) | DATA (sample data) |  |
| Select Hydraulic hose | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (23) | DATA (sample data) |  |
| Fluids | Flow1-15, Flow1-15 (after click), Flow1-16, Flow1-16 (after click) (23) | DATA (sample data) |  |
| Gasket | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (22) | DATA (sample data) |  |
| Hydraulic hose | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (22) | DATA (sample data) |  |
| Select Radiator | Flow1-1, Flow1-10, Flow1-3, Flow1-31 (21) | DATA (sample data) |  |
| Wipers | Flow1-15, Flow1-15 (after click), Flow1-16, Flow1-16 (after click) (21) | DATA (sample data) |  |
| Brake pads | Flow1-1, Flow1-3, Flow1-31, Flow1-32 (20) | DATA (sample data) | same words, different capitals or punctuation in the PRD |
| Select Wheel seal | Flow1-1, Flow1-11b, Flow1-3, Flow1-31 (20) | DATA (sample data) |  |
| Uncategorized | Flow1-15, Flow1-15 (after click), Flow1-16, Flow1-16 (after click) (20) | DATA (sample data) |  |
| Belts | Flow1-15, Flow1-15 (after click), Flow1-16, Flow1-16 (after click) (20) | DATA (sample data) |  |
| Hardware | Flow1-15, Flow1-15 (after click), Flow1-16, Flow1-16 (after click) (20) | DATA (sample data) |  |
| Wondee | Flow16-9, Flow17-17, Flow17-19, Flow17-2 (18) | DATA (sample data) |  |
| Jaime Johnson | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (18) | DATA (sample data) |  |
| Air filters | Flow1-17, Flow1-31, Flow1-32, Flow1-33 (17) | DATA (sample data) |  |
| Corbin | Flow16-9, Flow17-19, Flow17-2, Flow17-20 (16) | DATA (sample data) |  |
| Lee Chan | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (16) | DATA (sample data) |  |
| Select Brake pads | Flow1-1, Flow1-3, Flow1-31, Flow1-32 (15) | DATA (sample data) |  |
| Select Alternator | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (15) | DATA (sample data) |  |
| Select Cab mount bushing | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (15) | DATA (sample data) |  |
| Napa Northline Valley Diesel Kenworth Purolator Day & Ross | Flow3-1, Flow3-11, Flow3-13, Flow3-14 (14) | DATA (sample data) |  |
| Receive Parts (1) | Flow3-11, Flow3-11 (after click), Flow3-13, Flow3-13 (after click) (14) | DATA (sample data) |  |
| Alternator | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (14) | DATA (sample data) |  |
| Cab mount bushing | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (14) | DATA (sample data) |  |
| Select Oil filters | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (14) | DATA (sample data) |  |
| Select Air filters | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (14) | DATA (sample data) |  |
| Wiper blades | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (14) | DATA (sample data) |  |
| Hub bolts | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (14) | DATA (sample data) |  |
| Select Cabin air filter | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (14) | DATA (sample data) |  |
| Cabin air filter | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (14) | DATA (sample data) |  |
| Select Wiper blades | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (13) | DATA (sample data) |  |
| Select Hub bolts | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (13) | DATA (sample data) |  |
| Select Fuel pump relay | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (13) | DATA (sample data) |  |
| Fuel pump relay | Flow1-31, Flow1-32, Flow1-33, Flow1-34 (13) | DATA (sample data) |  |
| Select all in Vendor Missing | Flow1-12, Flow1-13, Flow1-15, Flow1-16 (12) | DATA (sample data) |  |
| Expand or collapse Vendor Missing | Flow1-12, Flow1-13, Flow1-15, Flow1-16 (12) | DATA (sample data) |  |
| Preventative maintenance | Flow1-20, Flow1-24, Flow10-5, Flow10-6 (12) | DATA (sample data) |  |
| Second radiator ships Monday | Flow16-11, Flow17-16, Flow17-17, Flow17-22 (12) | DATA (sample data) |  |
| Replace - Radiator | Flow1-20, Flow1-24, Flow10-2, Flow10-5 (11) | DATA (sample data) |  |
| Electrical | Flow2-1, Flow2-1 (after click), Flow2-2, Flow2-5 (10) | DATA (sample data) |  |
| Hydraulics | Flow2-1, Flow2-1 (after click), Flow2-2, Flow2-5 (10) | DATA (sample data) |  |
| Suspension | Flow2-1, Flow2-1 (after click), Flow2-2, Flow2-5 (10) | DATA (sample data) |  |
| Prairie Freight Ltd | Flow1-24, Flow10-5, Flow10-7, Flow16-1 (10) | DATA (sample data) |  |
| Receive Parts (2) | Flow3-1, Flow3-1 (after click), Flow5-1, Flow5-6 (9) | DATA (sample data) |  |
| Select all in Valley Diesel | Flow1-12, Flow1-15, Flow1-16, Flow1-17 (9) | DATA (sample data) |  |
| Expand or collapse Valley Diesel | Flow1-12, Flow1-15, Flow1-16, Flow1-17 (9) | DATA (sample data) |  |
| Sam Kerr | Flow1-38, Flow16-1, Flow16-3, Flow17-18 (8) | DATA (sample data) |  |
| Leaking at top tank | Flow1-20, Flow1-24, Flow10-5, Flow10-7 (8) | DATA (sample data) |  |
| Service - Wheel seals | Flow1-20, Flow1-24, Flow10-5, Flow10-7 (8) | DATA (sample data) |  |
| Replace - Belt tensioner | Flow1-20, Flow1-24, Flow10-5, Flow10-7 (8) | DATA (sample data) |  |
| Noisy at idle | Flow1-20, Flow1-24, Flow10-5, Flow10-7 (8) | DATA (sample data) |  |
| Select Fan belt | Flow1-1, Flow1-11b, Flow1-3, Flow19-5 (7) | DATA (sample data) |  |
| Fan belt | Flow1-1, Flow1-11b, Flow1-3, Flow19-5 (7) | DATA (sample data) |  |
| Select Door handle | Flow1-1, Flow1-11b, Flow1-3, Flow19-5 (7) | DATA (sample data) |  |
| Door handle | Flow1-1, Flow1-11b, Flow1-3, Flow19-5 (7) | DATA (sample data) |  |
| Priya Rao | Flow1-38, Flow17-17, Flow17-2, Flow17-21 (7) | DATA (sample data) |  |
| Receive Gasket | Flow3-11, Flow3-2, Flow3-3, Flow3-4 (7) | DATA (sample data) |  |
| Select Air dryer cartridge | Flow1-12, Flow1-23, Flow1-5, Flow1-7 (6) | DATA (sample data) |  |
| Manufacturer Corbin Wondee | Flow2-1, Flow2-2, Flow2-5, Flow2-9 (6) | DATA (sample data) |  |
| Northern Haul Co | Flow10-6, Flow16-3, Flow16-5, Flow17-18 (6) | DATA (sample data) |  |
| Select Belt tensioner | Flow1-21, Flow1-22, Flow1-5, Flow1-9 (5) | DATA (sample data) |  |
| Belt tensioner | Flow1-21, Flow1-22, Flow1-5, Flow1-9 (5) | DATA (sample data) |  |
| Select all rows | Flow2-1, Flow2-2, Flow9-1, Flow9-6 (5) | DATA (sample data) |  |
| Lines (3) | Flow1-24, Flow19-10, Flow19-3, Flow19-7 (5) | DATA (sample data) |  |
| Prairie Freight Lines | Flow18-4, Flow18-5, Flow18-6, Flow18-7 (5) | DATA (sample data) |  |
| HOS-20 · Hose | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| OF-51 · Oil filters | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| GSK-11 · Gasket | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| AF-22 · Air filters | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| WB-18 · Wiper blades | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| GR-05 · Grease cartridge | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| HB-09 · Hub bolts | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| BT-60 · Belt tensioner | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| STR-90 · Starter motor | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| BLT-75 · Fan belt | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| CLN-50 · Coolant | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| WSL-12 · Wheel seal | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| MFS-02 · Mud flap set | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| FF-12 · Fuel filters | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| AD-30 · Air dryer cartridge | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| BT-44 · Serpentine belts | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| BF-04 · Brake fluid | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| HS-22 · Hose clamps | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| HYD-40 · Hydraulic hose | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| DK-12 · Desiccant kit | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| FF-33 · Fuel filter | Flow2-1 (after click), Flow2-5 (after click), Flow2-9 (after click), Flow9-10 (after click) (5) | DATA (sample data) |  |
| Air dryer cartridge | Flow1-5, Flow1-9, Flow1-9a, Flow20-10 (4) | DATA (sample data) |  |
| Receive Cab mount bushing | Flow3-6, Flow5-6, Flow5-7, Flow5-8 (4) | DATA (sample data) |  |
| Core charge for Alternator | Flow3-6, Flow3-6 (after click), Flow9-5, Flow9-9 (4) | DATA (sample data) |  |
| Wiper blade | Flow1-10, Flow1-18, Flow1-19, Flow1-20 (4) | DATA (sample data) |  |
| Cascade Carriers | Flow16-2, Flow16-4, Flow16-5, Flow4-5 (4) | DATA (sample data) |  |
| Parts (6) | Flow1-24, Flow19-3, Flow19-7, Flow19-8 (4) | DATA (sample data) |  |
| Alberta | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| British Columbia | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| Manitoba | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| New Brunswick | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| Newfoundland and Labrador | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| Nova Scotia | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| Ontario | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| Prince Edward Island | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| Quebec | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| Saskatchewan | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| Northwest Territories | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| Nunavut | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| Yukon | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| Canada | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| United States | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | DATA (sample data) |  |
| Select all in Kenworth | Flow1-31, Flow5-6, Flow5-7, Flow5-8 (4) | DATA (sample data) |  |
| Expand or collapse Kenworth | Flow1-31, Flow5-6, Flow5-7, Flow5-8 (4) | DATA (sample data) |  |
| Hose clamp | Flow20-12, Flow20-13, Flow20-14, Flow20-15 (4) | DATA (sample data) |  |
| Select Brake rotor | Flow1-1, Flow1-10, Flow1-3 (3) | DATA (sample data) |  |
| Brake rotor | Flow1-1, Flow1-10, Flow1-3 (3) | DATA (sample data) |  |
| Select Starter motor | Flow1-1, Flow1-11b, Flow1-3 (3) | DATA (sample data) |  |
| Starter motor | Flow1-1, Flow1-11b, Flow1-3 (3) | DATA (sample data) |  |
| Morgan Bell | Flow1-38, Main, Main (after click) (3) | DATA (sample data) |  |
| Receive Hose | Flow3-1, Flow3-6, Flow5-1 (3) | DATA (sample data) |  |
| Napa Northline Valley Diesel Kenworth | Flow17-2, Flow17-20, Flow3-6 (3) | DATA (sample data) |  |
| Foothills Hauling | Flow10-2, Flow10-4, Flow16-5 (3) | DATA (sample data) |  |
| Overheating | Flow10-2, Flow2-6, Flow20-6 (3) | DATA (sample data) |  |
| Replace - Brake rotors | Flow10-2, Flow2-6, Flow20-6 (3) | DATA (sample data) |  |
| Worn beyond spec | Flow10-2, Flow2-6, Flow20-6 (3) | DATA (sample data) |  |
| Service - Hydraulic hose | Flow10-2, Flow2-6, Flow20-6 (3) | DATA (sample data) |  |
| Leak at fitting | Flow10-2, Flow2-6, Flow20-6 (3) | DATA (sample data) |  |
| Select Fuel filters | Flow1-12, Flow1-23, Flow1-7 (3) | DATA (sample data) |  |
| Grease cartridge | Flow17-17, Flow17-2, Flow20-10 (3) | DATA (sample data) |  |
| Parts (4) | Flow17-18, Flow19-10, Flow4-6 (3) | DATA (sample data) |  |
| Select all lines | Flow1-24, Flow19-7, Flow19-8 (3) | DATA (sample data) |  |
| Receive Brake pads | Flow5-6, Flow5-7, Flow5-8 (3) | DATA (sample data) |  |
| Requested 0 | Flow1-6, Flow1-7 (2) | DATA (sample data) |  |
| Receive Radiator | Flow3-1, Flow5-1 (2) | DATA (sample data) |  |
| Environmental fee | Flow17-2, Flow3-3 (2) | DATA (sample data) | same words, different capitals or punctuation in the PRD |
| Volume discount | Flow17-2, Flow3-3 (2) | DATA (sample data) |  |
| Receive Parts (3) | Flow3-6, Flow3-6 (after click) (2) | DATA (sample data) |  |
| 2 Parts Waiting | Flow10-1, Flow10-3 (2) | DATA (sample data) |  |
| Select Wiper blade | Flow1-10, Flow1-15 (2) | DATA (sample data) |  |
| Active (7) | Flow13-3, Flow13-4 (2) | DATA (sample data) |  |
| Deactivated (1) | Flow13-3, Flow13-4 (2) | DATA (sample data) |  |
| Service - Wiper blades | Flow10-6, Flow16-2 (2) | DATA (sample data) |  |
| Customer request | Flow10-6, Flow16-2 (2) | DATA (sample data) |  |
| Replace - Air filter | Flow16-3, Flow17-18 (2) | DATA (sample data) |  |
| Service - Grease chassis | Flow16-3, Flow17-18 (2) | DATA (sample data) |  |
| Select Mud flap set | Flow1-13, Flow1-15 (2) | DATA (sample data) |  |
| Cost for Hose | Flow9-5, Flow9-9 (2) | DATA (sample data) |  |
| Lines (2) | Flow17-18, Flow4-6 (2) | DATA (sample data) |  |
| Fuel filters | Flow1-17, Flow20-10 (2) | DATA (sample data) |  |
| 1 Replace - Radiator Overheating | Flow2-6, Flow20-6 (2) | DATA (sample data) |  |
| 2 Replace - Brake rotors Worn beyond spec | Flow2-6, Flow20-6 (2) | DATA (sample data) |  |
| 3 Service - Hydraulic hose Leak at fitting | Flow2-6, Flow20-6 (2) | DATA (sample data) |  |
| Receive Fan belt | Flow3-13, Flow3-14 (2) | DATA (sample data) |  |
| Canada United States | Flow18-3, Flow18-4 (2) | DATA (sample data) |  |
| Heater hose | Flow20-4, Flow20-5 (2) | DATA (sample data) |  |
| Moves to Northline when received. | Flow5-8, Flow5-8 (after click) (2) | DATA (sample data) |  |
| Auth To Order 5 | Flow1-2 (1) | DATA (sample data) |  |
| Auth To Order 2 | Flow1-6 (1) | DATA (sample data) |  |
| Inventory 0 | Flow1-6 (1) | DATA (sample data) |  |
| Receive 0 | Flow1-6 (1) | DATA (sample data) |  |
| Assignee: Dana Wells | Flow1-6 (1) | DATA (sample data) |  |
| Receive Alternator | Flow3-6 (1) | DATA (sample data) |  |
| 3 Parts Waiting | Flow10-1 (1) | DATA (sample data) |  |
| Auth To Order 0 | Flow1-7 (1) | DATA (sample data) |  |
| Receive 9 | Flow1-7 (1) | DATA (sample data) |  |
| Vendor Napa Northline | Flow14-1 (1) | DATA (sample data) |  |
| Select return | Flow14-1 (1) | DATA (sample data) |  |
| Yesterday | Flow14-1 (1) | DATA (sample data) |  |
| Lee | Flow13-4 (1) | DATA (sample data) |  |
| lee.chan@example.com | Flow13-4 (1) | DATA (sample data) |  |
| Replace - Starter motor | Flow10-6 (1) | DATA (sample data) |  |
| Slow crank | Flow10-6 (1) | DATA (sample data) |  |
| Service - Brake pads | Flow10-6 (1) | DATA (sample data) |  |
| Replace - Air dryer | Flow16-1 (1) | DATA (sample data) |  |
| Not holding pressure | Flow16-1 (1) | DATA (sample data) |  |
| Service - Oil change | Flow16-2 (1) | DATA (sample data) |  |
| Replace - Wheel seals | Flow16-2 (1) | DATA (sample data) |  |
| Oil leak at hub | Flow16-2 (1) | DATA (sample data) |  |
| Walk-in part sale | Flow16-5 (1) | DATA (sample data) |  |
| Rita Cho | Flow16-6 (1) | DATA (sample data) |  |
| Tom Ellis | Flow16-6 (1) | DATA (sample data) |  |
| Inventory 6 | Flow1-13 (1) | DATA (sample data) |  |
| Entered by mistake | Flow1-4 (1) | DATA (sample data) |  |
| Cost for Gasket | Flow9-5 (1) | DATA (sample data) |  |
| Inventory 9 | Flow1-15 (1) | DATA (sample data) |  |
| Lines (1) | Flow4-5 (1) | DATA (sample data) |  |
| Parts (3) | Flow4-5 (1) | DATA (sample data) |  |
| Replace - Alternator | Flow4-5 (1) | DATA (sample data) |  |
| Not charging | Flow4-5 (1) | DATA (sample data) |  |
| Fuel filter | Flow1-17 (1) | DATA (sample data) |  |
| 1 Replace - Radiator Leaking at top tank | Flow1-20 (1) | DATA (sample data) |  |
| 2 Service - Wheel seals Preventative maintenance | Flow1-20 (1) | DATA (sample data) |  |
| 3 Replace - Belt tensioner Noisy at idle | Flow1-20 (1) | DATA (sample data) |  |
| HELD1 | Flow17-20 (1) | DATA (sample data) |  |
| Cost for Oil filters | Flow17-20 (1) | DATA (sample data) |  |
| billing@prairiefreight.example | Flow18-4 (1) | DATA (sample data) |  |
| Pra | Flow18-7 (1) | DATA (sample data) |  |
| Coolant hose | Flow1-29 (1) | DATA (sample data) |  |
| Vendor Napa Northline Valley Diesel Kenworth | Flow9-10 (1) | DATA (sample data) |  |
| Wheel sensor | Flow20-5 (1) | DATA (sample data) |  |
| Calgary North (this location) Calgary South | Flow20-10 (1) | DATA (sample data) |  |
| Serpentine belts | Flow20-10 (1) | DATA (sample data) |  |
| Brake fluid | Flow20-10 (1) | DATA (sample data) |  |
| Hose clamps | Flow20-10 (1) | DATA (sample data) |  |
| Mud flap set | Flow20-10 (1) | DATA (sample data) |  |
| Calgary South | Flow20-10 (1) | DATA (sample data) |  |
| Dana Wells has access to Calgary South | Flow20-10 (1) | DATA (sample data) |  |
| Clear Assignee filter | Flow1-39 (1) | DATA (sample data) |  |
| OF-5 | Flow20-16 (1) | DATA (sample data) | same words, different capitals or punctuation in the PRD |
| — 1 | Flow3-6 (after click) (1) | DATA (sample data) |  |
| — 1 — | Flow3-6 (after click) (1) | DATA (sample data) |  |
| — 2 | Flow3-6 (after click) (1) | DATA (sample data) |  |
| — — | Flow4-2 (after click) (1) | DATA (sample data) |  |
| (Expense) Repair And Maintenance | Flow5-5 (after click) (1) | DATA (sample data) |  |
| Calgary North | Flow1-1, Flow1-10, Flow1-11, Flow1-11a (274) | SHELL (page frame / prototype bar) |  |
| Dashboard | Flow1-1, Flow1-10, Flow1-11, Flow1-11a (194) | SHELL (page frame / prototype bar) |  |
| Schedule | Flow1-1, Flow1-10, Flow1-11, Flow1-11a (194) | SHELL (page frame / prototype bar) |  |
| Customers | Flow1-1, Flow1-10, Flow1-11, Flow1-11a (194) | SHELL (page frame / prototype bar) | same words, different capitals or punctuation in the PRD |
| Stop time clock | Flow1-1, Flow1-10, Flow1-11, Flow1-11a (194) | SHELL (page frame / prototype bar) |  |
| Account and shop menu | Flow1-1, Flow1-10, Flow1-11, Flow1-11a (194) | SHELL (page frame / prototype bar) |  |
| PROTOTYPE | Flow1-1, Flow1-10, Flow1-11, Flow1-11a (163) | SHELL (page frame / prototype bar) | same words, different capitals or punctuation in the PRD |
| All screens | Flow1-1, Flow1-10, Flow1-11, Flow1-11a (163) | SHELL (page frame / prototype bar) |  |
| PARTS | Flow1-1, Flow1-10, Flow1-11, Flow1-11a (158) | SHELL (page frame / prototype bar) | same words, different capitals or punctuation in the PRD |
| SALES & SERVICE | Flow1-1, Flow1-10, Flow1-11, Flow1-11a (146) | SHELL (page frame / prototype bar) |  |
| SUPPLY CHAIN | Flow1-1, Flow1-10, Flow1-11, Flow1-11a (146) | SHELL (page frame / prototype bar) | same words, different capitals or punctuation in the PRD |
| Light | Flow1-8 (after click), Flow10-1 (after click), Flow10-2 (after click), Flow10-3 (after click) (81) | SHELL (page frame / prototype bar) | same words, different capitals or punctuation in the PRD |
| Dark | Flow1-8 (after click), Flow10-1 (after click), Flow10-2 (after click), Flow10-3 (after click) (81) | SHELL (page frame / prototype bar) |  |
| Reset prototype | Main (1) | SHELL (page frame / prototype bar) |  |
| Working as | Main (1) | SHELL (page frame / prototype bar) |  |
| Simulation | Main (1) | SHELL (page frame / prototype bar) |  |
| Sales Representative | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (20) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| New Line | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (19) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| Stats | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (19) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| AI SHOPCOACH ANALYSIS | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (18) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Progress | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (18) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| Lead Technician | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (18) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Service Advisor | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (18) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| Contact | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (18) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Authorizer | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (18) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| VIN/Serial # | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (18) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Mileage | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (18) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Engine Hours | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (18) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| License Plate | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (18) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| SHOPCOACH ANALYSIS | Flow1-24, Flow10-2, Flow10-4, Flow10-5 (18) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| In Progress | Flow1-24, Flow10-1, Flow10-2, Flow10-4 (15) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| AI SHOPCOACH LINE BUILDER | Flow1-24, Flow10-2, Flow10-5, Flow10-6 (14) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Name/Description | Flow1-24, Flow10-2, Flow10-5, Flow10-6 (14) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Actual/Estimate | Flow1-24, Flow10-2, Flow10-5, Flow10-6 (14) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Rate | Flow1-24, Flow10-2, Flow10-5, Flow10-6 (14) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| SHOPCOACH LINE BUILDER | Flow1-24, Flow10-2, Flow10-5, Flow10-6 (14) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Taxes | Flow13-1, Flow13-2, Flow13-3, Flow13-4 (14) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| Add tech story for this line | Flow1-24, Flow10-2, Flow10-5, Flow10-6 (13) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Departments | Flow13-1, Flow13-2, Flow13-3, Flow13-4 (12) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Categories | Flow13-1, Flow13-2, Flow13-3, Flow13-4 (12) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| SETTINGS | Flow13-1, Flow13-2, Flow13-3, Flow13-4 (12) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| INTEGRATIONS | Flow13-1, Flow13-2, Flow13-3, Flow13-4 (12) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| Needs Approval | Flow1-24, Flow10-5, Flow10-7, Flow16-1 (8) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Completed | Flow10-1, Flow10-7, Flow16-2, Flow16-3 (7) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| Organization | Flow19-1, Flow19-11, Flow19-12, Flow19-2 (7) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| Invoiced | Flow10-1, Flow16-3, Flow17-18, Flow4-6 (5) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| Picked | Flow16-2, Flow16-3, Flow17-18, Flow19-10 (5) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| Name ▲ | Flow18-1, Flow18-2, Flow18-3, Flow18-4 (5) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Telephone | Flow18-1, Flow18-2, Flow18-3, Flow18-4 (5) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Address 1 | Flow18-1, Flow18-2, Flow18-3, Flow18-4 (5) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Address 2 | Flow18-1, Flow18-2, Flow18-3, Flow18-4 (5) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| City | Flow18-1, Flow18-2, Flow18-3, Flow18-4 (5) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| State/Province | Flow18-1, Flow18-2, Flow18-3, Flow18-4 (5) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Zip/Postal Code | Flow18-1, Flow18-2, Flow18-3, Flow18-4 (5) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Not set | Flow4-4, Flow4-4 (after click), Flow5-5, Flow5-5 (after click) (4) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| COD | Flow18-3, Flow18-3 (after click), Flow18-4, Flow18-4 (after click) (4) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| Packaging Slip | Flow14-5, Flow16-9, Flow7-1 (3) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Save Return | Flow14-5, Flow16-9, Flow7-1 (3) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| (Cost of Goods Sold) Cost Of Goods Sold | Flow4-4, Flow5-5, Flow5-5 (after click) (3) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| (Expense) Freight and Delivery | Flow4-4, Flow4-4 (after click), Flow5-5 (after click) (3) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Not set (uses the fee income account) | Flow4-4, Flow4-4 (after click), Flow5-5 (after click) (3) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Qty To Return | Flow14-5, Flow7-1 (2) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Restocking Fee | Flow14-5, Flow7-1 (2) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Restricted | Flow16-3, Flow17-18 (2) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| ACCOUNTS | Flow4-4, Flow5-5 (2) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| ADVANCED MAPPING | Flow4-4, Flow5-5 (2) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| Sales - Freight Income | Flow5-5, Flow5-5 (after click) (2) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Other Income | Flow5-5, Flow5-5 (after click) (2) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| ZIP/Postal Code | Flow18-3, Flow18-4 (2) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Website | Flow18-3, Flow18-4 (2) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) | same words, different capitals or punctuation in the PRD |
| Country | Flow18-3, Flow18-4 (2) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Credit Terms | Flow18-3, Flow18-4 (2) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Credit Limit | Flow18-3, Flow18-4 (2) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Save Settings | Flow2-4 (1) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| Accounting Hub accounts | Flow5-5 (1) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |
| (Expense) Other Vendor Charges | Flow5-5 (after click) (1) | TODAY'S SCREEN (work order record, Settings, Vendors, Returns: kept as today) |  |

## 7 · Boards and parts that are hand-drawn, retired or prototype only

| Item | What the design says | Use for cases |
|---|---|---|
| 17.10 Receive cost notices | canvas note z25Status: "Still drawn by hand, not captured from Master: 17.10"; the board has no caption strip | Look only; behaviour from S9-R1, S9-R32 |
| 17.8 Reconcile Vendor Invoice | "retired in z25a: Total is calculated, so nothing can mismatch" — not on the canvas | None |
| Grey simulation boxes (Delete permission, invoiced work order, teammate order, …) | Pattern report item 13: "Prototype only: grey simulation boxes … are not in ShopView." | None (prototype only) |
| Master Simulation panel, Reset prototype, Working as, See Financial Data switch, prototype bar | Prototype controls; Reset prototype tooltip "(prototype only)" | None; use real roles/permissions in cases |
| 16.7 Dashboard | "not part of this prototype (the master shows an outside-this-feature note)" | Out of scope |
| 5.5 Accounting settings | "Accounting Hub, prototype simulation" | Labels only |
| 16.12 QB Unexported filter | "QuickBooks clients only; prototype simulation, as in Main" | Labels only |
| 12.6 "Dana Wells has access to Calgary South (prototype simulation)" | Prototype switch | None |
| "(Prototype simulation)" on See Financial Data notes; timer "(prototype behaviour)" | Prototype wording | None |
| 31 boards without a prototype bar; 10 boards only on the canvas | Navigation limit of the prototype (FLOWS.md) | None |

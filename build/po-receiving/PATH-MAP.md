# Path map — PO and Receiving (feature squad "PO and Receiving"), 21 Dec 2026

Rule 147 (18 Dec 2026 amendment): every existing and new dialog, confirmation, menu, prompt, toast and message on each flow this feature changes,
the way back, and the failure path, each with the draft cases that open, confirm and cancel it. Merged from the eight workers' path maps
(`drafts/PATH-MAP-W1.md` … `W8.md`; the design worker W9 wrote none); every row and line of theirs is kept, regrouped into one section per
flow. Question numbers follow `PO-QUESTIONS-ALL-2026-12-21.md`. Everything comes from PRD v146 and the design's FLOWS.md; nothing was checked
on a build (no QA build exists). (H) / "held" = waiting on a PO question; (NM) = not runnable by hand.

**Tech plan: not yet provided.** No technical plan has been shared for PO and Receiving, so there are no tech-plan race or "no catch" lines to
map (`TECH-PLAN-RISK-MAP.json` is `{}`). When the tech plan arrives, every race / missing-catch line in it becomes a case or a PO question
(Rule 147 check 7) and this map is updated the same day.

## How each worker described its part (kept word for word)

- **Stories 1–2 (W1):** This is the Rule 147 (18 Dec amendment) map for the flows Stories 1 and 2 change. For each flow it lists every dialog, prompt, toast and message on the way, the way back, and the failure path, each with the draft that covers it. Everything comes from PRD v146; nothing was checked on a build (no QA build exists). (H) = held on a PO question; (NM) = not runnable by hand.
- **Stories 3–5 (W2):** Every dialog, confirmation, menu and window on each flow Stories 3-5 change (from PRD v146 and `design-2026-12-21/FLOWS.md` boards 2.1-2.10, 3.9, 8.1-8.10, 9.2-9.11, 17.11, 19.1-19.12), and the W2 drafts that open, confirm and cancel/close each one. "held" = waiting on a PO question.
- **Stories 6, 7, 8, 12 (W3):** Every dialog, confirmation, menu and message on each changed flow (from PRD v146 and FLOWS.md), with the drafts that open, confirm and cancel it.
- **Stories 9–11 (W4):** Feature squad: PO and Receiving. Every dialog, confirmation and menu on each changed flow (from PRD v146 and design FLOWS.md boards 3, 4, 5, 17, 18) and the drafts that open, confirm and cancel it. "—" = no draft in W4 (owner named).
- **Story 13 (W5):** For each changed flow, every dialog, confirmation and menu (from PRD v146 and the design's FLOWS.md flows 3, 9, 16, 17, 20) and the drafts that open, confirm and cancel it.
- **Stories 14–15 (W6):** For each changed flow, every dialog, confirmation, menu and message on it (from PRD v146 and `design-2026-12-21/FLOWS.md` flows 9 and 12), with the drafts that open, confirm and cancel it. "Owner" marks a dialog that sits on this flow but belongs to another worker's story.
- **Stories 16–19 (W7):** Feature squad: PO and Receiving. Every dialog, confirmation and menu on the flows Stories 16-19 change, from PRD v146 and the design's FLOWS.md, with the W7 drafts that open, confirm and cancel each one. "Owner" names the story that defines the dialog when it is not a W7 story.
- **What must not change (W8):** Rule 147 (18 Dec 2026 amendment): every existing dialog, confirmation, message and tooltip on each flow this folder touches, and which W8 draft opens, confirms or cancels it. Dialog words are quoted from the PRD (section 8 or the requirement named). "—" = covered by another worker's story folder, not W8.

## Flow index

1. Open Tasks and find a part — Stories 1–2
2. Edit a part in its row and save — Stories 1–2
3. Leave with unsaved rows — Stories 1–2
4. Tick parts and use the bar — Stories 1–2
5. Order from Auth To Order — Stories 1–2
6. Order from the Inventory tab — Stories 1–2
7. Add Part on Tasks — Stories 1–2
8. Add Part on PO detail and the Purchase Orders list — Stories 1–2
9. Other dialogs and pages on these flows (owned by other stories; reached, not re-tested) — Stories 1–2
10. New PO — Stories 3–5
11. New PO / Draft reopened — Stories 3–5
12. New PO / Add Part — Stories 3–5
13. Tasks — Stories 3–5
14. Tasks / PO detail — Stories 3–5
15. PO detail — Stories 3–5
16. PO detail (Draft) — Stories 3–5
17. PO detail / Tasks Receive bar — Stories 3–5
18. PO detail / Receive tab — Stories 3–5
19. Receive Parts — Stories 3–5
20. Work order / part sale — Stories 3–5
21. Work order — Stories 3–5
22. Purchase Orders list — Stories 3–5
23. Settings → Work Orders — Stories 3–5
24. Receive Parts (modal; S6-R25) — from work order, part sale, PO detail, Purchase Orders row, Work Orders list, Tasks, Complete wizard — Stories 6, 7, 8, 12
25. Bulk receive page (Purchase Orders › Receive vendor parts) — Stories 6, 7, 8, 12
26. Quick Receive (Tasks and Inventory) — Stories 6, 7, 8, 12
27. Create Return / Create Credit from a vendor invoice (S7) — Stories 6, 7, 8, 12
28. Receive Later and part-sale invoicing (S8) — Stories 6, 7, 8, 12
29. Waiting On Parts (S12) — Stories 6, 7, 8, 12
30. Receive Parts — cost (Story 9) — Stories 9–11
31. Edit Vendor Invoice and corrections (Story 9) — Stories 9–11
32. Add freight box (Story 10) — Stories 9–11
33. Record Carrier Invoice (Story 10) — Stories 9–11
34. Customer Freight line (Story 11) — Stories 9–11
35. Keep one vendor invoice across POs — every Story 13 dialog and menu — Story 13
36. edit a part number (S14-R1) — Tasks Receive tab, Receive Parts, PO detail — Stories 14–15
37. Part Numbers dialog (S14-R2, R3, R6, R8, R9) — Parts → Inventory → blue part number — Stories 14–15
38. duplicate part number checks (S14-R11, R12, N3) — Stories 14–15
39. Purchase Orders list (S15-R1, R20, R23, R26, R28, R29) — Stories 14–15
40. PO and vendor invoice history (S15-R3, R4, R9, R11-R14, R19) — Stories 14–15
41. work order / part sale Audit Log (S15-R18) — Stories 14–15
42. Delete PO on a PO open on release day (S15-R31; S5-R13 is Owner W2) — Stories 14–15
43. breadcrumbs (S15-R27); no page offers a "Back" button — Stories 14–15
44. PO detail ⋮ — Stories 16–19
45. Delete PO — Stories 16–19
46. Vendor Invoices row ⋮ — Stories 16–19
47. Delete Vendor Invoice — Stories 16–19
48. QuickBooks check before delete — Stories 16–19
49. Line Cancel (Tasks Receive tab / PO detail) — Stories 16–19
50. PO line removal — Stories 16–19
51. Undo Placement — Stories 16–19
52. Tasks Group By — Stories 16–19
53. Tasks Drafts — Stories 16–19
54. Quick Receive — Stories 16–19
55. Receive Parts — Stories 16–19
56. Receive Parts: + Add Freight — Stories 16–19
57. Receive Parts: + Vendor charge — Stories 16–19
58. Receive Parts: + Record Carrier Invoice — Stories 16–19
59. Permission denied — Stories 16–19
60. Vendor Invoices Export filter — Stories 16–19
61. Vendor Invoices Status filter — Stories 16–19
62. QB Unexported Retry — Stories 16–19
63. Held vendor invoice next steps — Stories 16–19
64. Duplicate number hold — Stories 16–19
65. Edit Vendor Invoice — Stories 16–19
66. Closed-period correction — Stories 16–19
67. Create Credit — Stories 16–19
68. History — Stories 16–19
69. Work order Receive — Stories 16–19
70. Vendor copy — Stories 16–19
71. Settings → Roles & Permissions — Stories 16–19
72. Administration › Integrations › QuickBooks — Stories 16–19
73. Accounting settings (Accounting Hub) — Stories 16–19
74. Delete a part on a placed vendor order — What must not change
75. Delete a line with parts on a placed order — What must not change
76. Delete a work order — What must not change
77. Delete a work order with received parts — What must not change
78. Short receipt (old Delivery status prompt) — What must not change
79. Receive more than ordered — What must not change
80. Receive Later (arrow beside Receive) — What must not change
81. Complete work order with an unreceived part — What must not change
82. Receive cost change — What must not change
83. Create Return with a restocking fee — What must not change
84. Receive on an invoiced work order (two tabs) — What must not change
85. New inventory part with a number already used — What must not change
86. New inventory part matching an inactive part — What must not change
87. Edit Vendor Invoice save — What must not change
88. Edit Vendor Invoice on a paid invoice — What must not change
89. Edit Vendor Invoice in a closed period — What must not change
90. Locked part number on Receive Parts — What must not change
91. PO list Vendor cell — What must not change
92. Remove Item / Delete PO — What must not change
93. Cancel the rest of a line — What must not change
94. Vendor payment applying a credit — What must not change
95. QuickBooks / Accounting Hub posting — What must not change
96. Accounting Hub send failure — What must not change
97. New PO "Save as Draft" confirmation / duplicate vendor invoice number — What must not change
98. Inventory PO with no vendor — What must not change
99. Complete the last line with a part still waiting (Require Receiving on) — What must not change
100. Timing (check 6) and silent failure (check 7) — what must not change — What must not change

## Flow 1 — Open Tasks and find a part (Stories 1–2, W1)

Parts → Supply Chain → Tasks (PR-S1-01) → Requested tab (PR-S1-05) → Search (PR-S1-27, PR-S1-28, PR-S1-29 (H)) → expand a group (PR-S1-65) or use Expand All / Collapse All (PR-S1-69) → page through the list (PR-S1-43, PR-S1-44, PR-S1-45, PR-S1-46).
- Messages: "No parts match your search." with Clear Search (PR-S1-31). Empty Inventory tab sentence (PR-S2-44). Empty message on the other tabs (PR-S1-141 (H)).
- Failure: "Parts could not be loaded." with Try Again, keeping the last data (PR-S1-32 (NM)). Loading state (PR-S1-33 (NM)).
- Leave and return: browser Back keeps everything (PR-S1-66). Opening from the menu starts collapsed (PR-S1-67). Group By from the menu (PR-S1-60 (H)). Location switch (PR-S1-04).

## Flow 2 — Edit a part in its row and save (Stories 1–2, W1)

Click a cell (text selected) → type → amber "Unsaved" (PR-S1-12, PR-S1-72) → row Save.
- Requested: Save writes to the work order part and quotes it (PR-S1-70, PR-S1-72, PR-S1-76). Auth To Order: cost edit (PR-S1-12, PR-S1-88), quantity (PR-S1-89), vendor (PR-S1-91, PR-S1-94). Receive: part number, sell price (PR-S1-97), vendor (PR-S1-99 (H)).
- Disabled Save tooltips: "Still needed: Sell Price." (PR-S1-73), "Still needed: Description." (PR-S1-74), "Still needed: Qty." (PR-S1-87), "No changes to save." (PR-S1-87, PR-S1-92), unchanged and incomplete (PR-S1-75 (H)).
- Bar Save (Requested): saves all ticked rows (PR-S1-77). Its tooltips (PR-S1-78 (H)).
- Way back: type back the saved value (PR-S1-106 (H)). Quoted back to Requested (PR-S1-140 (H)).
- Failure: "Couldn’t save." with Try Again, values kept — row (PR-S1-79 (NM)) and bar, all or none (PR-S1-80 (NM)).
- Timing: double-click Save (PR-S1-93), pick twice (PR-S1-94), type during the save (PR-S1-95 (H)).
- Lock: part number after a partial receipt (PR-S1-98).

## Flow 3 — Leave with unsaved rows (Stories 1–2, W1)

Switch tab / choose Receive / leave Tasks → prompt "You have unsaved changes on [N] lines." with Keep Editing and Save Changes (PR-S1-100, PR-S1-103, PR-S1-104).
- Keep Editing stays (PR-S1-100). Save Changes saves and continues (PR-S1-101). Rows missing a field: "[N] lines need finishing before they can be saved. Finish them or keep editing." (PR-S1-102).
- Reload, close or location switch: no prompt is defined (PR-S1-105 (H)).
- Failure of Save Changes (PR-S1-107 (NM)).

## Flow 4 — Tick parts and use the bar (Stories 1–2, W1)

Tick a row, a group checkbox or select all (PR-S2-50, PR-S2-51, PR-S2-52) → the bar replaces the toolbar (PR-S2-46) → count (PR-S2-53, PR-S2-54 (H)) → tab actions (PR-S2-47).
- Two or more ticked: row Order / Receive disabled, "Use the bar above for the ticked parts." (PR-S2-48, PR-S2-49).
- Way back: X on the bar clears every tick (PR-S2-46). Tab switch clears ticks (PR-S2-45).
- Receive one vendor at a time: Story 6 (S6-R2), not repeated here.

## Flow 5 — Order from Auth To Order (Stories 1–2, W1)

Row Order or bar Order → order recorded at once, no review screen (PR-S2-02) → toast at bottom right with Open PO (PR-S2-55, PR-S1-08) → part moves to Receive on Tasks and the work order (PR-S1-08, PR-S1-09).
- Routing: existing work order PO reused (PR-S2-01), one PO per work order (PR-S2-03), job vs inventory PO (PR-S2-05), three POs (PR-S2-06). Toast for several POs (PR-S2-04 (H)).
- Checks that stop the whole Order: Vendor Missing, "Choose a vendor for every ticked part first." (PR-S1-90). Teammate ordered first, "[Part] was ordered by [name] at [time]. Untick it to continue." (PR-S2-07, PR-S2-08 (H)). Over-quantity (PR-S2-13 (H)).
- Order fewer: the rest stays (PR-S1-89).
- Way back: Undo Placement on the Receive bar (PR-S2-47; dialog is Story 5). Cancel of an unreceived rest (PR-S1-40 (H)).
- Failure: "The purchase order could not be saved. Your entries are kept." with Try Again (PR-S2-09 (NM)). Refresh on a changed order (PR-S2-12 (H)).
- Timing: double-click Order (PR-S2-10), tick during Order (PR-S2-11 (H)).

## Flow 6 — Order from the Inventory tab (Stories 1–2, W1)

Inventory tab (suggestions: PR-S2-26, PR-S2-27, PR-S2-28, PR-S2-29, PR-S2-15) → edit Order Qty, Vendor or Cost for this order (PR-S2-30, PR-S2-32, PR-S2-33) → Order → a new inventory PO per vendor (PR-S2-30, PR-S2-37) → Receive tab → receiving raises Total Qty (PR-S2-39).
- Vendor Missing: Assign Vendor for this order only; Order disabled until then (PR-S2-35).
- Quantity blank or 0: "Enter an order quantity for [part]." and nothing ordered (PR-S2-42, PR-S2-43).
- Permission: "Ordering needs Vendor and order management › Create & Edit." (PR-S2-41). No See Financial Data (PR-S2-34).
- Unchanged: the vendor's draft PO (PR-S2-36), the Inventory part's own vendor and cost (PR-S2-32, PR-S2-33, PR-S2-35).

## Flow 7 — Add Part on Tasks (Stories 1–2, W1)

Page Add Part (PR-S1-111) / group + Add Part (PR-S1-108, PR-S1-109) / Inventory vendor group + Add Part (PR-S1-120) / No Parts Yet + Add Part (PR-S1-142).
- Work order with two or more lines: dialog "Which line is this part for?" with Cancel and Add Part (Add Part disabled until a line is chosen) (PR-S1-112). Cancel adds nothing (PR-S1-113). One line: no dialog (PR-S1-114).
- Inventory destination: "Added [part] to Inventory." (PR-S1-115). No vendor → Vendor Missing (PR-S1-116). Refusals: "[part number] already exists at this location." (PR-S1-117) and "Enter a part number for the Inventory part." (PR-S1-118). Part Library part not stocked here (PR-S1-119 (H)). Permission (PR-S1-122 (H)).
- Way back: Remove on the Inventory row, recorded in the Audit Log (PR-S1-121).

## Flow 8 — Add Part on PO detail and the Purchase Orders list (Stories 1–2, W1)

PO detail Add Part (inventory PO: PR-S2-14; work order PO: PR-S2-20; part sale PO: PR-S2-25) or the PO row ⋮ (PR-S2-16) → Draft line → Order beside the vendor order's name → Ordered (PR-S2-14).
- Parts Missing PO: Ordered at once, flag kept, time unchanged (PR-S2-21). After Order Details Complete: Draft (PR-S2-22).
- Disabled: invoiced or paid job, "Parts can’t be added to an invoiced or paid work order or part sale." (PR-S2-23). Fully received inventory PO (PR-S2-19). No Create & Edit: no Order (PR-S2-17). Invoiced destination (PR-S2-24 (H)). Placed part bought again (PR-S2-57 (H)).
- Failure: "Placement could not be confirmed. Check the PO and try again." (PR-S2-18 (NM)).
- A draft is not placed by downloading (PR-S2-58) or confirming (PR-S2-59 (H)).

## Flow 9 — Other dialogs and pages on these flows (owned by other stories; reached, not re-tested) (Stories 1–2, W1)

- Drafts modal (S3-R15): reached in PR-S1-22, PR-S1-23. Its Open PO and the Add Part modal over Tasks (S4-R16) belong to Stories 3 and 4.
- Receive Parts (S6-R1): opened in PR-S1-24, PR-S1-38, PR-S2-33, PR-S2-38, PR-S2-39. Its own messages belong to Story 6.
- Cancel confirmation (S5-R5): reached in PR-S1-40. Undo Placement dialog (S5-R16): offered in PR-S2-47.
- Audit Log modal (S15-R23): PR-S1-121, PR-S1-123, PR-S1-132.
- Quick Receive (S6-R42): shown in the toolbar order (PR-S1-124).

## Flow 10 — New PO (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| New PO | "New Purchase Order" window (Destination box per line) | PR-S3-01…11, PR-S3-20, PR-S3-21, PR-S3-51, PR-S3-52 (held), PR-S4-28 (held) | Save & Close placed: PR-S3-02, PR-S3-03, PR-S3-06, PR-S3-07, PR-S3-09, PR-S3-10, PR-S3-11 (held) | closed without saving: PR-S3-22 (held), PR-S3-52 (held) |
| New PO | Destination search list ("Inventory" first, then jobs) | PR-S3-05, PR-S3-06, PR-S3-07, PR-S3-39, PR-S3-42, PR-S3-43 | choice made: PR-S3-06 (twice), PR-S3-07, PR-S3-09, PR-S3-10 | cleared: PR-S3-05, PR-S3-04 (held) |

## Flow 11 — New PO / Draft reopened (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| New PO / Draft reopened | "Save now and add the details later?" — Cancel, Save as Draft | PR-S3-01, PR-S3-02, PR-S3-20 (held), PR-S3-21, PR-S3-23, PR-S3-31, PR-S3-36, PR-S3-51, PR-S3-04 (held) | Save as Draft: PR-S3-01, PR-S3-21, PR-S3-23, PR-S3-31, PR-S3-36, PR-S3-51 | Cancel: PR-S3-02 |

## Flow 12 — New PO / Add Part (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| New PO / Add Part | "Which line is this part for?" — Cancel, Add Part | PR-S3-07, PR-S3-08, PR-S3-42 | Add Part: PR-S3-07, PR-S3-42 | Cancel: PR-S3-08 |

## Flow 13 — Tasks (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| Tasks | Drafts window (table, Open PO, Close) | PR-S3-31…38, PR-S3-40, PR-S3-45 (held), PR-S4-12, PR-S4-16…20, PR-S4-29 (held) | Open PO → New Purchase Order: PR-S3-34, PR-S3-35, PR-S3-36; → PO detail (Freight Hold): PR-S3-37; → Add Part window: PR-S4-17…20 | Close: PR-S3-32 (button checked) |

## Flow 14 — Tasks / PO detail (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| Tasks / PO detail | Add Part window for a Parts Missing PO (vendor, Ordered, Parts Missing, "Phoned in at …, recorded … by …", "Open PO [number]", Order Details Complete, Save & Close) | PR-S4-17, PR-S4-18, PR-S4-19, PR-S4-20, PR-S4-29 (held) | Order Details Complete: PR-S4-19, PR-S4-20; Open PO link: PR-S4-18 | closed without saving: PR-S4-17 |

## Flow 15 — PO detail (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| PO detail | Vendor copy: Download, Print, Send Email (email window) | PR-S3-15, PR-S3-16, PR-S3-17, PR-S3-18, PR-S3-19 | email sent: PR-S3-18, PR-S3-19 (after Try Again) | print window closed: PR-S3-16 |
| PO detail | Order beside a vendor order with Draft lines | PR-S4-21, PR-S4-22 | PR-S4-21, PR-S4-22 (after failure) | — |
| PO detail | Add Part row (Destination starts at Inventory) | PR-S3-41, PR-S3-42, PR-S3-43, PR-S3-44, PR-S3-47, PR-S4-13, PR-S4-14, PR-S4-15 | saved: same drafts | removed unsaved row: PR-S4-20 |
| PO detail | Order Details Complete | PR-S4-15, PR-S4-27 (held) | PR-S4-15 | way back: question 42 (no case yet) |
| PO detail | Remove Item confirmation "Remove this item from the PO?" — Remove Item, Keep | PR-S5-05, PR-S5-20…25, PR-S5-27, PR-S5-58, PR-S5-63 (held) | PR-S5-05, PR-S5-20…24, PR-S5-27, PR-S5-58 | Keep: PR-S5-25; not offered: PR-S5-19, PR-S5-26 |
| PO detail | ⋮ menu: Expand All Rows, Collapse All Rows, Delete PO | PR-S5-34, PR-S5-35, PR-S5-07, PR-S5-08, PR-S5-36…42, PR-S3-24 | — | Delete PO absent: PR-S5-08, PR-S5-35 |
| PO detail | Delete PO confirmation "[N] unreceived lines will be removed. …" — Cancel, Delete PO (red) | PR-S5-36…42, PR-S3-24 | PR-S5-36, PR-S5-37, PR-S5-38, PR-S5-41, PR-S5-42, PR-S3-24, PR-S5-40 (after Try Again) | Cancel: PR-S5-39 |

## Flow 16 — PO detail (Draft) (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| PO detail (Draft) | "Choose a vendor" list; "Phoned in at"; Order (disabled with "Choose a vendor before ordering this PO.") | PR-S3-50, PR-S4-12, PR-S4-13 | Order: PR-S3-50, PR-S4-12 | — (disabled Order clicked: PR-S4-13) |
| PO detail (Draft) | Discard Draft dialog ("I confirm nothing was actually ordered or received") | PR-S5-06, PR-S3-23, PR-S3-31, PR-S5-57 | PR-S5-06, PR-S3-23, PR-S3-31, PR-S5-57 | not offered: PR-S5-07, PR-S5-08 |

## Flow 17 — PO detail / Tasks Receive bar (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| PO detail / Tasks Receive bar | Undo Placement dialog ("Reason", "No order was given to the vendor for these parts.") | PR-S5-01, PR-S5-02, PR-S5-43…49, PR-S5-55 | PR-S5-01, PR-S5-43…49, PR-S5-55 (after Try Again) | closed: PR-S5-02; disabled with tooltips: PR-S5-50…54 |

## Flow 18 — PO detail / Receive tab (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| PO detail / Receive tab | Cancel confirmation "Cancel the [N] [part] not yet received?" — Keep on Order, Cancel; tick box "The job still needs these [N]" | PR-S5-09…14, PR-S5-16, PR-S5-56, PR-S5-59, PR-S5-60, PR-S5-18 (held) | PR-S5-09, PR-S5-11…14, PR-S5-16, PR-S5-59, PR-S5-60 | Keep on Order: PR-S5-10 |

## Flow 19 — Receive Parts (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| Receive Parts | short receipt (no Delivery status question) | PR-S5-17 | PR-S5-17 | — |

## Flow 20 — Work order / part sale (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| Work order / part sale | Delete part warning "This part is on PO [number], ordered from [vendor]. …" — Cancel, Delete | PR-S5-29, PR-S5-30, PR-S5-31 | PR-S5-29, PR-S5-30 | Cancel: PR-S5-31 |

## Flow 21 — Work order (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| Work order | Delete line warning "This line has parts on a placed vendor order. … This cannot be undone." — Cancel, Delete (+ inspection sentence) | PR-S5-32, PR-S5-33 | PR-S5-32 | Cancel: W8 (INV-19) |
| Work order | Delete work order (today's confirmation) | PR-S5-28 | PR-S5-28 | W8 (INV-17) |
| Work order | ⋮ → Audit Log | PR-S5-30, PR-S5-37 | — | — |

## Flow 22 — Purchase Orders list (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| Purchase Orders list | ⋮ right of New PO → Audit Log | PR-S5-06, PR-S5-37, PR-S5-41 | — | — |

## Flow 23 — Settings → Work Orders (Stories 3–5, W2)

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| Settings → Work Orders | "Alternate purchase order numbering" switch | PR-S3-25, PR-S3-28, PR-S3-29, PR-S3-30 (held) | on: PR-S3-28; off: PR-S3-29 | failure: PR-S3-30 (held, question 43) |

## Flow 24 — Receive Parts (modal; S6-R25) — from work order, part sale, PO detail, Purchase Orders row, Work Orders list, Tasks, Complete wizard (Stories 6, 7, 8, 12, W3)

| Dialog / element | Opens | Confirms | Cancels / way back |
|---|---|---|---|
| Receive Parts window | PR-S6-01, -03, -07, -13, -14, PR-S12-03 (and most S6 drafts) | "Receive Parts (N)" PR-S6-04, -28 | Cancel PR-S6-01, PR-S6-38; X PR-S6-03, -07, -11 |
| Purchase Orders row entry | PR-S6-12 (held question 47), PR-S6-37 | PR-S6-37 | PR-S6-12 |
| Assign Vendor choice (Vendor Missing) | PR-S6-02, -34, -35 | PR-S6-02, -34, -35 | not offered without rights PR-S6-33, -36, -37, -38 |
| Vendor choice on a two-vendor PO | PR-S6-20 | PR-S6-20 | — |
| "Change vendor? What you entered for [vendor] will be cleared." | PR-S6-21 | Change Vendor PR-S6-21 | Cancel PR-S6-21; no confirm when nothing entered PR-S6-20, PR-S6-21 |
| "Add to vendor invoice [number]?" (S13-R10) | PR-S6-18 | Add to Vendor Invoice PR-S6-18 | Cancel PR-S6-18 |
| "Vendor invoice already exists" block (S13-R72) | PR-S6-29 | — | correct the number PR-S6-29 |
| "Receive more than is on the order?" | PR-S6-45 | PR-S6-45 | — (no cancel case: the PRD names no cancel button) |
| Cancel on a short line → "Cancel the [N] [part] not yet received?" (S5-R5, Keep on Order / Cancel) | offered PR-S6-10 | W5 (Story 5) | W5 |
| + Add Freight box (Cancel, X, Add Freight) | PR-S6-24, -47, -64, -67 | Add Freight PR-S6-24, -47, -67 | Cancel PR-S6-64 |
| + Record Carrier Invoice box | PR-S6-64 | W6 (Story 10) | X PR-S6-64 |
| + Vendor charge row | PR-S6-47, -52 | PR-S6-47 | delete icon PR-S6-52 |
| Tax box (hover, click to type) | PR-S6-52 | PR-S6-52 | locked PR-S6-54 |
| Closed period message (S13-R32) | PR-S6-06 | — | change date and save PR-S6-06 |
| Toast "The receipt could not be saved. Your entries are kept." + Try Again | PR-S6-60 | Try Again PR-S6-60 | — |
| Refresh (availability changed) | PR-S6-61 | Refresh then save PR-S6-61 | — |
| Mismatch alert (S6-E2) | PR-S6-59 (held question 54) | — | PR-S6-59 |
| "Receipt saved" (+ link) on Tasks | PR-S6-08 | link PR-S6-08 | no link PR-S6-09 |
| Disabled save button tooltips | PR-S6-28, -29 | — | — |
| Way back for a saved receipt | Delete Vendor Invoice (W5, Story 13) | | |

## Flow 25 — Bulk receive page (Purchase Orders › Receive vendor parts) (Stories 6, 7, 8, 12, W3)

| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| Receive Selected | PR-S6-15, -16, -17, -18, -19, -40 | Receive this PO PR-S6-16, -17, -18, -19 | breadcrumb "Purchase Orders" PR-S6-15 |
| "POs on invoice [number] have different invoice dates. Make them match." | PR-S6-17 | fix the date and save PR-S6-17 | — |
| S13-R10 confirmation | PR-S6-18 | PR-S6-18 | PR-S6-18 |

## Flow 26 — Quick Receive (Tasks and Inventory) (Stories 6, 7, 8, 12, W3)

| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| Quick Receive window | PR-S6-69 (Tasks and Inventory) | Receive Parts PR-S6-75, -76 | X PR-S6-69 |
| Disabled button + tooltip | PR-S6-70 | — | — |
| + Add Part row (delete icon) | PR-S6-71 | — | delete icon in Tab order PR-S6-71 |
| Destination list | PR-S6-72, -80 | PR-S6-72 | changed back PR-S6-80 |
| "Which line is this part for?" (Cancel / Add Part) | PR-S6-72 | Add Part PR-S6-72 | Cancel PR-S6-72 |
| Failure toast | PR-S6-81 | Try Again PR-S6-81 | — |
| Line cost missing hold → Edit Vendor Invoice | PR-S6-77, -78 | Save Vendor Invoice PR-S6-77, -78 | — |

## Flow 27 — Create Return / Create Credit from a vendor invoice (S7) (Stories 6, 7, 8, 12, W3)

| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| Create Return button | PR-S7-01, -03, -06, -10, -12, -13 | save PR-S7-06, -10, -12 | leave without saving PR-S7-03 |
| Create Credit button | PR-S7-02, -07, -10, -11 | save PR-S7-07, -10, -11 | — |
| Buttons absent (carrier invoice / no rights) | PR-S7-04, -05 | | |
| Returns › Create Return / Create Credit (as today) | PR-S7-03, -07 | PR-S7-07 | PR-S7-03 |
| Failed return save message (as today) | PR-S7-13 | — | — |

## Flow 28 — Receive Later and part-sale invoicing (S8) (Stories 6, 7, 8, 12, W3)

| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| Arrow beside Receive → Receive Later | PR-S8-02, -10 | Receive Later PR-S8-02 | not offered PR-S8-04, PR-S8-08 |
| Complete work order stopped while a part waits | PR-S8-01 | — | Receive Later PR-S8-02; setting off PR-S8-05 |
| "The part sale is Approved. Complete it first, then Create Invoice." + Complete | PR-S8-06 | Complete PR-S8-06 | — |
| "Customer invoice created. Parts still on order …" | PR-S8-06 | — | — |
| Failed Receive Later message (as today) | PR-S8-10 | — | — |

## Flow 29 — Waiting On Parts (S12) (Stories 6, 7, 8, 12, W3)

| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| "N Parts Waiting" link | PR-S12-01, -03 | save returns to Work Orders PR-S12-03 | plain text PR-S12-02 |
| Several POs | PR-S12-05 (held question 57) | | |

## Flow 30 — Receive Parts — cost (Story 9) (Stories 9–11, W4)

| Dialog / menu / message | Opens | Confirms | Cancels / way back |
|---|---|---|---|
| Cost box with notice (work-order line, §8 S9-R1) | PR-S9-02 (held question 64) | PR-S9-01 (held) | — |
| Cost box with notice (inventory line, §8 S9-R32 and Fixed Sell Price variant) | PR-S9-14, PR-S9-15, PR-S9-18 | PR-S9-14, PR-S9-15, PR-S9-18 | PR-S9-39/40 (fix later) |
| Amber "Cost missing" (S13-R70) | PR-S9-19, PR-S9-59 | PR-S9-19 (save allowed) | PR-S9-20 (cost entered later) |
| Read-only cost on an invoiced or paid work order | PR-S9-27 | PR-S9-27 (receipt at existing cost) | — |
| Today's refusal message (S9-R30) | PR-S9-28 | — | PR-S9-28 ("Cancel", nothing saved) |
| "Add to vendor invoice [number]?" (S13-R10) | PR-S9-53, PR-S10-38 | PR-S9-53, PR-S10-38 ("Add to Vendor Invoice") | Story 13 owner (Cancel) |
| "Vendor invoice already exists" block + disabled "Receive Parts" tooltip (S13-R72) | PR-S9-54 | — | PR-S9-54 ("Cancel") |
| "Change vendor?" (S6-R25) with freight entered | PR-S10-37 | PR-S10-37 ("Change Vendor", freight cleared) | PR-S10-37 ("Cancel", freight kept) |
| Save fails toast with "Try Again" (S6-R11) | PR-S10-36 (not by hand) | PR-S10-36 | — |
| "Receive more than is on the order?" (S6-R9) | Story 6 owner | — | — |
| Closed-period date message (S13-R32) | Story 13 owner | — | — |
| Double-click "Receive Parts (N)" | PR-S9-25, PR-S10-35 | — | — |
| Bulk receive page cost edit and notice | PR-S9-22 | PR-S9-22 | — |

## Flow 31 — Edit Vendor Invoice and corrections (Story 9) (Stories 9–11, W4)

| Dialog / menu / message | Opens | Confirms | Cancels / way back |
|---|---|---|---|
| "Edit Vendor Invoice" → "Save Vendor Invoice" (unpaid, open period) | PR-S9-20, PR-S9-39, PR-S9-40, PR-S9-51 | same | — |
| "Edit Vendor Invoice" → "Save Correction" (paid, partly paid, closed period) | PR-S9-37, PR-S9-38, PR-S9-41, PR-S9-42, PR-S9-45 | same | PR-S9-44 (Discard Correction) |
| Vendor Invoices row ⋮ → "Confirm Correction" | PR-S9-43 | PR-S9-43, PR-S9-48 (double-click) | — |
| Vendor Invoices row ⋮ → "Discard Correction" → "Discard this correction? …" | PR-S9-44 | PR-S9-44, PR-S9-49 (double-click) | PR-S9-44 ("Cancel") |
| "The correction could not be confirmed." / "…discarded." with "Try Again" | PR-S9-46, PR-S9-47 (not by hand) | same | — |
| Vendor Invoices row ⋮ → "Continue Receiving" | PR-S9-52, PR-S10-16, PR-S10-07 (held) | same | — |
| Vendor Invoices row ⋮ → "Delete Vendor Invoice" → "Delete vendor invoice [number]? …" | PR-S11-39, PR-S11-40 | PR-S11-39, PR-S11-40 (Needs Freight Review message) | Story 13 owner (Cancel) |

## Flow 32 — Add freight box (Story 10) (Stories 9–11, W4)

| Dialog / menu / message | Opens | Confirms | Cancels / way back |
|---|---|---|---|
| "+ Add Freight" → "Add freight" box (amount, Split evenly / Don't split, Charge freight to customers) | PR-S10-01 and every freight draft | PR-S10-01 ("Add Freight"), PR-S10-34 (double-click) | PR-S10-05 (held question 68), PR-S10-06 ("Cancel") |
| Reopened box with the amount | PR-S10-04 | PR-S10-04 | PR-S10-05 (held) |
| "Enter the freight as a number." | PR-S10-06 | — | PR-S10-06 |
| "Don't split" | PR-S10-08, PR-S10-22 | same | — |
| "Charge freight to customers" under Don't split | PR-S10-09 (held question 71) | — | — |
| Disabled "Charge freight to customers" with tooltip (QuickBooks, no items) | PR-S11-35 | — | — |
| Hidden links without See Financial Data | PR-S10-10 | — | — |

## Flow 33 — Record Carrier Invoice (Story 10) (Stories 9–11, W4)

| Dialog / menu / message | Opens | Confirms | Cancels / way back |
|---|---|---|---|
| "+ Record Carrier Invoice" box on Receive Parts | PR-S10-24, PR-S10-25, PR-S10-26 | PR-S10-25 ("Save Carrier Invoice") | PR-S10-26 ("Cancel"), PR-S10-39 (held question 69) |
| Vendor Invoices → "Record Carrier Invoice" | PR-S10-27, PR-S10-28, PR-S10-29 | PR-S10-27, PR-S10-32 (double-click), PR-S10-33 | PR-S10-28 ("Cancel") |
| "Vendor invoice [number] from [carrier] is already saved. Correct the number." | PR-S10-30 | — | PR-S10-30 ("Cancel") |
| "The carrier invoice could not be saved. Your entries are kept." with "Try Again" | PR-S10-31 (not by hand) | PR-S10-31 | — |
| Hidden "Record Carrier Invoice" without permission | PR-S10-11 | — | — |
| Parts → Vendors → "New Vendor" (carrier) | PR-S10-29 | PR-S10-29 ("Save & Close") | W8 (Vendors page unchanged) |

## Flow 34 — Customer Freight line (Story 11) (Stories 9–11, W4)

| Dialog / menu / message | Opens | Confirms | Cancels / way back |
|---|---|---|---|
| "Freight not added to [job]: it’s invoiced." | PR-S11-06 | — | — |
| Freight row ⋮ → "Edit Freight" (amount, Taxable, Cancel, Save) | PR-S11-10 to PR-S11-13, PR-S11-31, PR-S11-38, PR-S11-44 | PR-S11-10 ("Freight changed to [amount]."), PR-S11-11 ("Freight is now taxable." / "…not taxable."), PR-S11-44 (double-click) | PR-S11-13 ("Cancel", Save with nothing changed) |
| "Enter the freight as an amount greater than $0.00. To remove it, use Delete line." | PR-S11-12 | — | PR-S11-12 ("Cancel") |
| Freight row ⋮ → "Delete line" → "Are you sure you want to delete this line? …" | PR-S11-14 | PR-S11-14 ("Freight line removed."), PR-S11-45 (double) | PR-S11-14 (cancel) |
| No ⋮ (no edit right / invoiced job) | PR-S11-15, PR-S11-16 | — | — |
| Needs Freight Review (deletion message, Audit Log) | PR-S11-39, PR-S11-40 | — | PR-S11-41 (Mark Reviewed, held question 75) |
| Needs Freight Review on Returns › Credits and vendor invoice page | PR-S11-42 (held question 75) | — | — |
| "+ Add Vendor Charge" on Receive Parts | PR-S11-43 | PR-S11-43 | Story 6 owner (delete icon) |
| Customer approval page Price Summary | PR-S11-20 | — | — |

## Flow 35 — Keep one vendor invoice across POs — every Story 13 dialog and menu (Story 13, W5)

| Dialog / menu | Opened by | Confirmed by | Cancelled / way back by |
|---|---|---|---|
| Add to vendor invoice dialog (S13-R10) — Receive Parts, bulk page, Quick Receive | PR-S13-04, PR-S13-07, PR-S13-08, PR-S13-09, PR-S13-10, PR-S13-11, PR-S13-12, PR-S13-13, PR-S13-14, PR-S13-19, PR-S13-24, PR-S13-25, PR-S13-76, PR-S13-134 | PR-S13-07, PR-S13-09, PR-S13-10, PR-S13-13, PR-S13-14, PR-S13-24, PR-S13-25, PR-S13-134 | PR-S13-08 |
| Blocked number message "Vendor invoice already exists" with "Open existing invoice" (S13-R10, S13-R72) | PR-S13-15, PR-S13-16, PR-S13-17 | PR-S13-15 | PR-S13-15 |
| Refresh alert (S13-R11) | PR-S13-23 | PR-S13-23 | — |
| Edit Vendor Invoice form — Save Vendor Invoice / Save Correction / Cancel (S13-R16, S13-R61) | PR-S13-18, PR-S13-23, PR-S13-36, PR-S13-38, PR-S13-39, PR-S13-57, PR-S13-81, PR-S13-82, PR-S13-83, PR-S13-84, PR-S13-85, PR-S13-86, PR-S13-87, PR-S13-88, PR-S13-89, PR-S13-90, PR-S13-91, PR-S13-92, PR-S13-93, PR-S13-94, PR-S13-95, PR-S13-96, PR-S13-97, PR-S13-98, PR-S13-99, PR-S13-101, PR-S13-102, PR-S13-103, PR-S13-104, PR-S13-105, PR-S13-106, PR-S13-107, PR-S13-108, PR-S13-109, PR-S13-114, PR-S13-136 | PR-S13-18, PR-S13-23, PR-S13-36, PR-S13-38, PR-S13-39, PR-S13-57, PR-S13-81, PR-S13-83, PR-S13-84, PR-S13-85, PR-S13-86, PR-S13-87, PR-S13-88, PR-S13-89, PR-S13-90, PR-S13-94, PR-S13-95, PR-S13-96, PR-S13-97, PR-S13-99, PR-S13-101, PR-S13-102, PR-S13-103, PR-S13-104, PR-S13-108, PR-S13-109, PR-S13-114 | PR-S13-82 |
| Row ⋮ menu on Vendor Invoices (S13-R56) | PR-S13-19, PR-S13-20, PR-S13-21, PR-S13-22, PR-S13-53, PR-S13-63, PR-S13-66, PR-S13-67, PR-S13-73, PR-S13-108, PR-S13-110, PR-S13-113, PR-S13-116, PR-S13-117, PR-S13-118, PR-S13-119, PR-S13-120, PR-S13-121, PR-S13-122, PR-S13-123, PR-S13-125, PR-S13-126, PR-S13-127, PR-S13-128, PR-S13-129, PR-S13-130, PR-S13-131, PR-S13-132, PR-S13-133 | PR-S13-19, PR-S13-53, PR-S13-63, PR-S13-73, PR-S13-110, PR-S13-113, PR-S13-116, PR-S13-117, PR-S13-118, PR-S13-122, PR-S13-123, PR-S13-125, PR-S13-127, PR-S13-128, PR-S13-129, PR-S13-130, PR-S13-131, PR-S13-132, PR-S13-133 | — |
| Delete vendor invoice confirmation (S13-R57, S13-R71) | PR-S13-53, PR-S13-73, PR-S13-113, PR-S13-116, PR-S13-117, PR-S13-118, PR-S13-122, PR-S13-123, PR-S13-125, PR-S13-127, PR-S13-128, PR-S13-129, PR-S13-130, PR-S13-131, PR-S13-132, PR-S13-133 | PR-S13-53, PR-S13-113, PR-S13-117, PR-S13-118, PR-S13-122, PR-S13-123, PR-S13-125, PR-S13-127, PR-S13-128, PR-S13-129, PR-S13-130, PR-S13-131, PR-S13-132, PR-S13-133 | PR-S13-116 |
| Confirm Location Share (S13-R42, S13-R47) | PR-S13-32, PR-S13-35, PR-S13-37, PR-S13-40 | PR-S13-32, PR-S13-35, PR-S13-37, PR-S13-40 | — |
| Correct Printed Total → Save Printed Total (S13-R48) | PR-S13-41, PR-S13-42 | PR-S13-41 | PR-S13-42 |
| Correct Number → New invoice number, Save Number / Cancel (S13-R19, S13-R63) | PR-S13-47, PR-S13-48, PR-S13-49, PR-S13-50 | PR-S13-47, PR-S13-48, PR-S13-50 | PR-S13-49 |
| Confirm Separate Documents (S13-R41) | PR-S13-45 | PR-S13-45 | — |
| Not A Separate Vendor Invoice (S13-R44, S13-N4) | PR-S13-51, PR-S13-52, PR-S13-53 | PR-S13-51, PR-S13-52, PR-S13-53 | — |
| Freight box (+ Add Freight, owned by W4 S10-R1) used on shares | PR-S13-09, PR-S13-34 | PR-S13-09, PR-S13-34 | — |
| Vendor charge row with trash icon (S13-R6) | PR-S13-26, PR-S13-27, PR-S13-28, PR-S13-29 | PR-S13-27, PR-S13-28 | PR-S13-29 |
| Quick Receive window (S6-R42, used by S13-R4) | PR-S13-14, PR-S13-80 | PR-S13-14 | — |
| Bulk receive page, Receive Selected (S15-R26, SV-14242) | PR-S13-13, PR-S13-17, PR-S13-56 | PR-S13-13, PR-S13-17, PR-S13-56 | — |


Owned by other workers but reached from Story 13 screens: Discard this correction? dialog and Confirm Correction (S9-R13, W4) — reached from the row ⋮ in PR-S13-108 and PR-S13-110; + Record Carrier Invoice box (S10-R3, W4); Create Return page (S7-R8, W4/W3).

No flow in Story 13 has a dialog without a way back except Confirm Separate Documents and Not A Separate Vendor Invoice, which the PRD gives no confirmation step; their way back is Delete Vendor Invoice or Correct Number (S13-R19).
Note: the Add to vendor invoice row's "Opened by" also lists drafts that check the dialog does **not** open (two vendors with one number, Continue Receiving, a second delivery on its own number).

## Flow 36 — edit a part number (S14-R1) — Tasks Receive tab, Receive Parts, PO detail (Stories 14–15, W6)

| Element | Opens | Confirms / saves | Cancels / leaves |
|---|---|---|---|
| In-place part number field + row "Save" (Tasks, S1-R43) | PR-S14-01, 10, 14, 18, 45 | PR-S14-01, 10, 14, 18, 45 | — (no cancel defined; leaving without Save is S1-R21, W1) |
| Row Save disabled "No changes to save." / failure "Couldn’t save." + Try Again | Owner W1 (S1-R21) | Owner W1 | Owner W1 |
| "Receive Parts" window (part number input, S6-R37) | PR-S14-02, 04, 05, 09, 11, 17, 46 | PR-S14-02, 11, 46 ("Receive Parts (1)") | PR-S14-04, 05, 09, 17 ("Cancel") |
| PO detail part number edit / inventory part picker | PR-S14-03, 12 (held Q2) | PR-S14-03, 12 (held Q2) | — |
| Lock tooltips (6 texts, section 8 order) | PR-S14-04, 05, 06, 08, 09, 13, 16, 17 | — | — |
| Read-only line with no tooltip (S16-R20) | PR-S14-15 | — | — |
| Finance tab reopen of a closed Internal work order | PR-S14-18 | PR-S14-18 | — |

## Flow 37 — Part Numbers dialog (S14-R2, R3, R6, R8, R9) — Parts → Inventory → blue part number (Stories 14–15, W6)

| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| "Part Numbers" dialog ("Current: …", "Last received", Number/Status, "Set as Current", "Add Number", "Close") | PR-S14-21 to 30, 33, 47 | — | "Close": PR-S14-21, 22, 23, 25, 26, 29, 30, 33 |
| Confirmation "Confirm that these numbers identify the same part before saving the reference." (Cancel / Save Link) | PR-S14-21, 22, 24, 25, 33, 47 | "Save Link": PR-S14-21, 24, 25 (double-click), 33, 47 | "Cancel": PR-S14-22 |
| Message "[number] saved as an alternate number. Both numbers find this part; quantities stay as they are." | PR-S14-21 | — | — |
| Message "[number] is already a number for this part." | PR-S14-23 | — | — |
| Conflict text "This part number already exists." + tooltip "Already used by: [part]." | PR-S14-29, 30 (31 held Q4) | — (nothing saves) | — |
| "Set as Current" (and back) | PR-S14-26, 47 | PR-S14-26 | PR-S14-26 sets the old number back |
| No add/set rights | PR-S14-28 | — | — |
| Save Link failure, empty Add Number, removing an alternate | not defined — Q5 | | |

## Flow 38 — duplicate part number checks (S14-R11, R12, N3) (Stories 14–15, W6)

| Element | Opens / triggers | Confirms | Cancels |
|---|---|---|---|
| New Inventory Part form, duplicate "[n] already exists at this location." | PR-S14-36, 37, 38 | PR-S14-36, 38 (period variant saves) | PR-S14-37 ("Close the form") |
| Inactive message "… is inactive. Activate it from the Inactive tab." | PR-S14-39 | PR-S14-39 (period variant saves) | — |
| Edit part (rename) | PR-S14-40 | PR-S14-40 | — |
| Settings → Imports → Inventory | PR-S14-41 | PR-S14-41 | — |
| Tasks "Add Part" row, Destination Inventory, "Added [part] to Inventory." | PR-S14-42 | PR-S14-42 | — ("Which line is this part for?" dialog is for work orders: Owner W1, S1-R48) |
| Receive search (both period variants) | PR-S14-43 | — | — |
| Requested tab match | PR-S14-44 (held Q7) | | |

## Flow 39 — Purchase Orders list (S15-R1, R20, R23, R26, R28, R29) (Stories 14–15, W6)

| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| Row "Receive" → "Purchase Order [number]" window | PR-S15-01, 17, 26, 56; PR-S14-27, 30 | PR-S15-01, 17, 26; PR-S14-27, 30 | PR-S15-56 ("Cancel") |
| Disabled row "Receive" + "Choose a vendor for this PO first." | PR-S15-57 | — | — |
| Row "⋮" (Add Part, History) | PR-S15-33, 56, and every history case | — | — |
| List "⋮" right of "New PO" → "Audit Log" modal | PR-S15-38, 39, 40, 41, 43 | — | closing the modal: not specified beyond "like the work order’s Audit Log" |
| Tick boxes, header checkbox (dash), "Receive Selected" → bulk receive page | PR-S15-44, 45, 46 | PR-S15-44, 46 | PR-S15-45 (untick all); breadcrumb back: PR-S15-44 |
| Disabled "Receive Selected" + "Nothing to receive on the ticked POs." | PR-S15-46 | — | — |
| No tick boxes for view-only | PR-S15-47 | — | — |
| Vendor "+N" tooltip | PR-S15-36 | — | — |

## Flow 40 — PO and vendor invoice history (S15-R3, R4, R9, R11-R14, R19) (Stories 14–15, W6)

| Element | Opens | Notes |
|---|---|---|
| PO History page ("Purchase Orders › History"; Who, Event, Date, Time; Search) | PR-S15-07 to 18, 33, 35; PR-S14-45 | 50 at a time: PR-S15-35 |
| Vendor invoice History page ("Vendor Invoices › History") | PR-S15-34 | |
| Notice "History before release may be incomplete." | PR-S15-S02 | with a no-notice control |
| "PO history could not be loaded." + Try Again | PR-S15-42, 43 (not testable by hand) | empty-history text undefined: Q13 |
| History of a fully received PO | PR-S15-58 (held Q20) | |

## Flow 41 — work order / part sale Audit Log (S15-R18) (Stories 14–15, W6)

Work order "⋮" → "Audit Log": PR-S15-10, 21 to 31. Part sale "⋮" → "Audit Log": PR-S15-32. Dialogs reached on the way:
"Undo Placement" dialog with reason and "No order was given to the vendor for these parts." (PR-S15-22; Owner W2, S5-R16), the delete-part
warning (PR-S15-29; Owner W2, S5-R20), "Delete Vendor Invoice" confirmation (PR-S15-27; S13-R57 owner), "Not A Separate Vendor
Invoice" (PR-S15-28; S13-R44 owner), "+ Add Freight", Freight row ⋮ "Edit Freight" (PR-S15-25; S10/S11 owners), "Receive Later" caret
(PR-S15-31).

## Flow 42 — Delete PO on a PO open on release day (S15-R31; S5-R13 is Owner W2) (Stories 14–15, W6)

| Element | Opens | Confirms | Cancels |
|---|---|---|---|
| PO detail "⋮" (Expand All Rows, Collapse All Rows, Delete PO) | PR-S15-40, S11, S12, S13, S14 | — | — |
| Confirmation "1 unreceived line will be removed. Received lines and their vendor invoices stay." (Cancel / Delete PO) | PR-S15-40, S11, S12, S13, S14 | "Delete PO": PR-S15-40, S11, S12, S13 | "Cancel": PR-S15-S14 |
| Delete failure "The change could not be saved. Your entries are kept." + Try Again; double-click Delete PO | Owner W2 (S5-R10, S5-R13) | | |

## Flow 43 — breadcrumbs (S15-R27); no page offers a "Back" button (Stories 14–15, W6)

| Crumb | Draft | Crumb clicked back |
|---|---|---|
| Tasks › Purchase Orders › [PO number] | PR-S15-48 | "Tasks" |
| Purchase Orders › [PO number] | PR-S15-49 | "Purchase Orders" |
| Vendor Invoices › Delivery: [number] / Receive Parts › Delivery: [number] | PR-S15-50, 51 (held Q10) | — |
| Vendor Invoices › Vendor Invoice [number] › Create Return / Returns › Create Return | PR-S15-52 | "Vendor Invoices", "Returns" |
| … › Create Credit (both) | PR-S15-53 | — |
| Purchase Orders › Receive vendor parts | PR-S15-44 | "Purchase Orders" |
| Purchase Orders › History / Vendor Invoices › History | PR-S15-33, 34 | "Purchase Orders", "Vendor Invoices" |
| Tasks › Work Order [number] | PR-S15-54 | "Tasks" |
| List pages have none | PR-S15-49, 50, 52 | — |
| Vendor invoice from PO History or global search | undefined: Q19 | |

## Flow 44 — PO detail ⋮ (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| PO detail ⋮ | Menu: Expand All Rows, Collapse All Rows, Delete PO (Delete PO only with Vendor and order management › Delete) | PR-S16-01, PR-S16-03, PR-S16-04 | — | — | S5-R13 / S16-R19 |

## Flow 45 — Delete PO (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Delete PO | Confirmation: unreceived lines removed, received lines and vendor invoices stay; Cancel / Delete PO | PR-S16-03 | PR-S16-03 | PR-S16-03 | S5-R13 |

## Flow 46 — Vendor Invoices row ⋮ (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Vendor Invoices row ⋮ | Menu: History, Delete Vendor Invoice (only with Delete, open period, not carrier) | PR-S16-05, PR-S16-06, PR-S16-30, PR-S17-24, PR-S18-21 | — | — | S13-R57 / S15-R19 |

## Flow 47 — Delete Vendor Invoice (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Delete Vendor Invoice | "Delete vendor invoice [number]?" … Cancel / Delete Vendor Invoice | PR-S16-06, PR-S16-30, PR-S17-24, PR-S18-18, PR-S18-20 | PR-S16-30 (refused), PR-S17-24 (refused by QuickBooks), PR-S18-18, PR-S18-20 | PR-S16-06 | S13-R57 |

## Flow 48 — QuickBooks check before delete (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| QuickBooks check before delete | "This vendor invoice is paid in QuickBooks. Remove the payment in QuickBooks first, then try again." | PR-S17-24 | — | — | S13-R64 |

## Flow 49 — Line Cancel (Tasks Receive tab / PO detail) (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Line Cancel (Tasks Receive tab / PO detail) | "Cancel the [N] [part] not yet received?" Keep on Order / Cancel | PR-S16-09 | PR-S16-09 | PR-S16-09 | S5-R5 |

## Flow 50 — PO line removal (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| PO line removal | Remove Item (with Vendor and order management › Delete) | PR-S16-08 | PR-S16-08 | — | S16-R2 |

## Flow 51 — Undo Placement (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Undo Placement | Undo Placement dialog: lists parts by PO and vendor order, reason, "No order was given to the vendor for these parts." | PR-S16-14 | PR-S16-14 | (not covered by W7; S5 owner) | S5-R16 |

## Flow 52 — Tasks Group By (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Tasks Group By | Group By choices (Work Order / Vendor) | PR-S16-11, PR-S16-12, PR-S16-17, PR-S17-16, PR-S18-02 | — | — | S1-R45 |

## Flow 53 — Tasks Drafts (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Tasks Drafts | Drafts window: PO, missing (… Freight Hold …), Open PO, Close | PR-S18-05, PR-S18-09 | — | — | S3-R15 |

## Flow 54 — Quick Receive (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Quick Receive | Disabled with tooltip "Receiving needs Vendor and order management › Create & Edit." | PR-S16-13, PR-S16-23 | — | — | S6-R42 |

## Flow 55 — Receive Parts (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Receive Parts | Receive screen (modal; "Purchase Order [number]" from a PO, "Receive Parts" elsewhere), Save, Cancel/X | PR-S16-02, -11, -12, -18, -19, -29, PR-S17-01..-06, -12, -16, -17, -21, -22, PR-S18-01, -02, -04, -05, -13, -14, -16, PR-S19-10 | same drafts (Save) | (Cancel/X: Story 6 owner) | S6-R25 |

## Flow 56 — Receive Parts: + Add Freight (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Receive Parts: + Add Freight | Freight box: Vendor Freight Amount, Split evenly / Don't split, Charge freight to customers; Cancel / Add Freight | PR-S17-06, PR-S18-02, PR-S18-05 | same | (Story 10 owner) | S10-R1 |

## Flow 57 — Receive Parts: + Vendor charge (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Receive Parts: + Vendor charge | Vendor charge row with name and amount, trash icon | PR-S18-02, -13, -14, -16 | — | (trash: Story 13 owner) | S13-R6 |

## Flow 58 — Receive Parts: + Record Carrier Invoice (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Receive Parts: + Record Carrier Invoice | Carrier box (hidden without See Financial Data + Create & Edit) | PR-S16-18, PR-S16-19 (not shown) | — | — | S10-R3/R17 |

## Flow 59 — Permission denied (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Permission denied | "You do not have permission to perform this action." with breadcrumbs back | PR-S16-29, PR-S16-30 | — | — | S16-R10 |

## Flow 60 — Vendor Invoices Export filter (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Vendor Invoices Export filter | All / Needs Export Review / QB Unexported (QuickBooks clients only) | PR-S17-04, -07, -10, -11, -21, -24, PR-S18-29 | — | — | S13-R23 |

## Flow 61 — Vendor Invoices Status filter (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Vendor Invoices Status filter | All / Pending/Held / Unpaid / Partial / Paid | PR-S17-07 | — | — | S13-R23 |

## Flow 62 — QB Unexported Retry (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| QB Unexported Retry | Status cell badge, reason, Retry → "Vendor invoice [number] was sent to QuickBooks." or "Freight Account Needed. Set the freight account in Administration › Integrations › QuickBooks, then Retry." | PR-S17-08, -09, PR-S18-09, -10, -16; held PR-S17-05, PR-S18-17 | same | — | S17-R4 / S18-R12 / S18-R15 |

## Flow 63 — Held vendor invoice next steps (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Held vendor invoice next steps | Open Accounting Hub settings (→ Accounting settings, breadcrumbs back), Choose Vendor Charges Account, "An accountant clears this hold." | PR-S18-06, PR-S18-08, PR-S18-14; held PR-S18-07, PR-S18-15 | PR-S18-06 (returns) | — | S13-R63 / S18-R5 / S18-R14 |

## Flow 64 — Duplicate number hold (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Duplicate number hold | Confirm Separate Documents; Not A Separate Vendor Invoice | PR-S17-12, PR-S18-19 | PR-S17-12, PR-S18-19 | (Correct Number: Story 13 owner) | S13-R41 / S13-R44 |

## Flow 65 — Edit Vendor Invoice (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Edit Vendor Invoice | Blue alert ("Saving sends the updated vendor invoice to QuickBooks." / "Saving creates additional vendor invoice [number] …"), Save | PR-S16-22, PR-S17-15, -20, -22, PR-S18-24, -27, -28, PR-S19-10 | same | (Story 13 owner) | S13-R16 / S13-R67 |

## Flow 66 — Closed-period correction (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Closed-period correction | Confirm Correction / Discard Correction | PR-S18-24, PR-S18-28 | PR-S18-24, PR-S18-28 | (Discard Correction: Story 9/13 owner) | S9-R13 |

## Flow 67 — Create Credit (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Create Credit | Create Credit page (breadcrumbs Vendor Invoices › Vendor Invoice [number] › Create Credit) | PR-S17-14, PR-S17-19, PR-S18-22, PR-S18-23 | same | — | S13-R16 / S15-R27 |

## Flow 68 — History (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| History | History page: Who, Event, Date, Time, Search; breadcrumbs Purchase Orders › History / Vendor Invoices › History | PR-S16-31, -32, -33 | — | — | S15-R19 |

## Flow 69 — Work order Receive (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Work order Receive | Receive button with arrow → Receive Later (Work orders › Receive later only) | PR-S16-34, PR-S16-35; Tasks held PR-S16-36 | PR-S16-34 | — | S16-R14 / S8-R4 |

## Flow 70 — Vendor copy (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Vendor copy | Download / Send Email / Print | PR-S16-20 | — | — | S3-R7 |

## Flow 71 — Settings → Roles & Permissions (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Settings → Roles & Permissions | Edit Role (pencil), Save | PR-S16-29, PR-S16-30 | same | — | today's screen |

## Flow 72 — Administration › Integrations › QuickBooks (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Administration › Integrations › QuickBooks | Accounts section: Freight account, Other Vendor Charges (after Freight) | PR-S18-10, PR-S18-12, PR-S18-16 | same (save mapping) | — | S18-R13 |

## Flow 73 — Accounting settings (Accounting Hub) (Stories 16–19, W7)

| Flow | Dialog / confirmation / menu (words from the PRD) | Opens it | Confirms it | Cancels / closes it | Owner |
|---|---|---|---|---|---|
| Accounting settings (Accounting Hub) | Freight account and Other Vendor Charges settings | PR-S18-06, PR-S18-11 | — | — | S18-R13 |

## Flow 74 — Delete a part on a placed vendor order (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Delete a part on a placed vendor order | "This part is on PO [number], ordered from [vendor]. Deleting it removes its PO line, and the PO too if nothing else is left on it. Are you sure you want to delete this part?" | S5-R20, §8 | PR-INV-019 | PR-INV-019, PR-INV-019-2 | PR-INV-019-3 |

## Flow 75 — Delete a line with parts on a placed order (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Delete a line with parts on a placed order | "This line has parts on a placed vendor order. Deleting it removes their PO lines, and any PO left with nothing on it. Are you sure you want to delete this line? This cannot be undone." | S5-R20, §8 | PR-INV-019-4 | PR-INV-019-4 | — |

## Flow 76 — Delete a work order (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Delete a work order | Plain delete confirmation | S5-R7 | PR-INV-017, PR-INV-017-2, PR-INV-018 (held) | PR-INV-017, PR-INV-018 (held) | — |

## Flow 77 — Delete a work order with received parts (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Delete a work order with received parts | Refusal message (wording from the "before" screenshot) | INV-17 (silence) | PR-INV-017-2 | — | — |

## Flow 78 — Short receipt (old Delivery status prompt) (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Short receipt (old Delivery status prompt) | Removed; replaced by Cancel | S5-R5, S5-R6 | PR-INV-091 (held, question 122) | — | PR-INV-020, PR-INV-020-2 (Cancel offered instead of Remove Item) |

## Flow 79 — Receive more than ordered (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Receive more than ordered | Confirmation before saving | S6-R9 | PR-INV-087 | PR-INV-087 | — |

## Flow 80 — Receive Later (arrow beside Receive) (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Receive Later (arrow beside Receive) | "Receive Later" menu | S16-R14, S8-R4 | PR-INV-040, PR-INV-041-2 | PR-INV-041-2 | PR-INV-040-2 (not offered), PR-INV-040-3 (setting off) |

## Flow 81 — Complete work order with an unreceived part (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Complete work order with an unreceived part | Completion blocked / completion window | S8-R4 | PR-INV-041, PR-INV-041-3 | PR-INV-041-2 | — |

## Flow 82 — Receive cost change (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Receive cost change | Notice "Updating the cost also updates the sell price to keep the margin." | S9-R1, §8 | PR-INV-043 (held, question 64) | PR-INV-043 | — |

## Flow 83 — Create Return with a restocking fee (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Create Return with a restocking fee | Create Return page totals | S7-R8, review OQ-42 | PR-INV-096 | — | — |

## Flow 84 — Receive on an invoiced work order (two tabs) (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Receive on an invoiced work order (two tabs) | "The cost of part [part number] can't be changed because its work order is invoiced or paid. Reload the page and try again." | S9-R30, §8 | PR-INV-045 | — (nothing saves) | PR-INV-045 |

## Flow 85 — New inventory part with a number already used (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| New inventory part with a number already used | "[number] already exists at this location." | S14-N3, §8 | PR-INV-067 | — | PR-INV-067 |

## Flow 86 — New inventory part matching an inactive part (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| New inventory part matching an inactive part | Inactive-part message (wording from the "before" screenshot) | S14-N3 | PR-INV-067-2 | — | — |

## Flow 87 — Edit Vendor Invoice save (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Edit Vendor Invoice save | "Vendor Invoice [invoice number] saved." | S13-R16, §8 | PR-INV-029-2, PR-INV-029-3, PR-INV-048, PR-INV-048-2, PR-INV-049-2 | same | — |

## Flow 88 — Edit Vendor Invoice on a paid invoice (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Edit Vendor Invoice on a paid invoice | Tooltip "A delivery has already been paid. Delete payment before editing." | S13-R16 | PR-INV-061, PR-INV-061-3 | — | — |

## Flow 89 — Edit Vendor Invoice in a closed period (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Edit Vendor Invoice in a closed period | Tooltip "This transaction is in a closed accounting period." | S13-R16 | PR-INV-061-2 | — | — |

## Flow 90 — Locked part number on Receive Parts (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Locked part number on Receive Parts | Read-only text with a tooltip giving the first reason | S14-R1 | PR-INV-065, PR-INV-065-2 | — | — |

## Flow 91 — PO list Vendor cell (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| PO list Vendor cell | Tooltip listing every vendor ("Napa +1") | S15-R20 | PR-INV-069 | — | — |

## Flow 92 — Remove Item / Delete PO (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Remove Item / Delete PO | Confirmations | S16-R2, S5-R13 | PR-INV-077 (not offered without Vendor and order management › Delete) | — | — |

## Flow 93 — Cancel the rest of a line (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Cancel the rest of a line | Cancel offered instead of Remove Item (its confirmation is in the Story 5 folder) | S5-R5 | PR-INV-020, PR-INV-020-2 | — | — |

## Flow 94 — Vendor payment applying a credit (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Vendor payment applying a credit | Payment window | S13-R16 | PR-INV-060, PR-INV-064-2 | PR-INV-060, PR-INV-064-2 | — |

## Flow 95 — QuickBooks / Accounting Hub posting (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| QuickBooks / Accounting Hub posting | No dialog; automatic post | S18-R1 | PR-INV-078, PR-INV-078-2 | — | PR-INV-081 (bookkeeping off) |

## Flow 96 — Accounting Hub send failure (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Accounting Hub send failure | Unknown (no source) | — | PR-INV-080 (held, question 119) | — | — |

## Flow 97 — New PO "Save as Draft" confirmation / duplicate vendor invoice number (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| New PO "Save as Draft" confirmation / duplicate vendor invoice number | Covered by the Story 3 and 13 folders | S3-R14, S13-R4 | — | — | — |

## Flow 98 — Inventory PO with no vendor (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Inventory PO with no vendor | Tooltip "Choose a vendor for this PO first." | S6-R15 | PR-INV-083 | — | — |

## Flow 99 — Complete the last line with a part still waiting (Require Receiving on) (What must not change, W8)

| Flow | Dialog / message / tooltip | Source | Open | Confirm | Cancel / back out |
|---|---|---|---|---|---|
| Complete the last line with a part still waiting (Require Receiving on) | Completion-blocked message, as before | S8-R4, change log v0.82 | PR-INV-041, PR-INV-093 | — | — |

## Flow 100 — Timing (check 6) and silent failure (check 7) — what must not change (What must not change, W8)

- Act before a save finishes / two tabs: PR-INV-045 (receipt saved after the work order is invoiced in another tab → refused, nothing saved).
- Silent failure: PR-INV-080 (held, question 119, Accounting Hub), PR-INV-081 (nothing sent with bookkeeping off, control: other bills still listed). QuickBooks failure itself is Story 17 (INV-79, INV-82, COVERED-BY-NEW).

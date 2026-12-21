# Path map — W1 (Stories 1 and 2), PO and Receiving, 21 Dec 2026

This is the Rule 147 (18 Dec amendment) map for the flows Stories 1 and 2 change. For each flow it lists every dialog, prompt, toast and message on the way, the way back, and the failure path, each with the draft that covers it. Everything comes from PRD v146; nothing was checked on a build (no QA build exists). (H) = held on a PO question; (NM) = not runnable by hand.

## 1. Open Tasks and find a part

Parts → Supply Chain → Tasks (PR-S1-01) → Requested tab (PR-S1-05) → Search (PR-S1-27, PR-S1-28, PR-S1-29 (H)) → expand a group (PR-S1-65) or use Expand All / Collapse All (PR-S1-69) → page through the list (PR-S1-43, PR-S1-44, PR-S1-45, PR-S1-46).
- Messages: "No parts match your search." with Clear Search (PR-S1-31). Empty Inventory tab sentence (PR-S2-44). Empty message on the other tabs (PR-S1-141 (H)).
- Failure: "Parts could not be loaded." with Try Again, keeping the last data (PR-S1-32 (NM)). Loading state (PR-S1-33 (NM)).
- Leave and return: browser Back keeps everything (PR-S1-66). Opening from the menu starts collapsed (PR-S1-67). Group By from the menu (PR-S1-60 (H)). Location switch (PR-S1-04).

## 2. Edit a part in its row and save

Click a cell (text selected) → type → amber "Unsaved" (PR-S1-12, PR-S1-72) → row Save.
- Requested: Save writes to the work order part and quotes it (PR-S1-70, PR-S1-72, PR-S1-76). Auth To Order: cost edit (PR-S1-12, PR-S1-88), quantity (PR-S1-89), vendor (PR-S1-91, PR-S1-94). Receive: part number, sell price (PR-S1-97), vendor (PR-S1-99 (H)).
- Disabled Save tooltips: "Still needed: Sell Price." (PR-S1-73), "Still needed: Description." (PR-S1-74), "Still needed: Qty." (PR-S1-87), "No changes to save." (PR-S1-87, PR-S1-92), unchanged and incomplete (PR-S1-75 (H)).
- Bar Save (Requested): saves all ticked rows (PR-S1-77). Its tooltips (PR-S1-78 (H)).
- Way back: type back the saved value (PR-S1-106 (H)). Quoted back to Requested (PR-S1-140 (H)).
- Failure: "Couldn’t save." with Try Again, values kept — row (PR-S1-79 (NM)) and bar, all or none (PR-S1-80 (NM)).
- Timing: double-click Save (PR-S1-93), pick twice (PR-S1-94), type during the save (PR-S1-95 (H)).
- Lock: part number after a partial receipt (PR-S1-98).

## 3. Leave with unsaved rows

Switch tab / choose Receive / leave Tasks → prompt "You have unsaved changes on [N] lines." with Keep Editing and Save Changes (PR-S1-100, PR-S1-103, PR-S1-104).
- Keep Editing stays (PR-S1-100). Save Changes saves and continues (PR-S1-101). Rows missing a field: "[N] lines need finishing before they can be saved. Finish them or keep editing." (PR-S1-102).
- Reload, close or location switch: no prompt is defined (PR-S1-105 (H)).
- Failure of Save Changes (PR-S1-107 (NM)).

## 4. Tick parts and use the bar

Tick a row, a group checkbox or select all (PR-S2-50, PR-S2-51, PR-S2-52) → the bar replaces the toolbar (PR-S2-46) → count (PR-S2-53, PR-S2-54 (H)) → tab actions (PR-S2-47).
- Two or more ticked: row Order / Receive disabled, "Use the bar above for the ticked parts." (PR-S2-48, PR-S2-49).
- Way back: X on the bar clears every tick (PR-S2-46). Tab switch clears ticks (PR-S2-45).
- Receive one vendor at a time: Story 6 (S6-R2), not repeated here.

## 5. Order from Auth To Order

Row Order or bar Order → order recorded at once, no review screen (PR-S2-02) → toast at bottom right with Open PO (PR-S2-55, PR-S1-08) → part moves to Receive on Tasks and the work order (PR-S1-08, PR-S1-09).
- Routing: existing work order PO reused (PR-S2-01), one PO per work order (PR-S2-03), job vs inventory PO (PR-S2-05), three POs (PR-S2-06). Toast for several POs (PR-S2-04 (H)).
- Checks that stop the whole Order: Vendor Missing, "Choose a vendor for every ticked part first." (PR-S1-90). Teammate ordered first, "[Part] was ordered by [name] at [time]. Untick it to continue." (PR-S2-07, PR-S2-08 (H)). Over-quantity (PR-S2-13 (H)).
- Order fewer: the rest stays (PR-S1-89).
- Way back: Undo Placement on the Receive bar (PR-S2-47; dialog is Story 5). Cancel of an unreceived rest (PR-S1-40 (H)).
- Failure: "The purchase order could not be saved. Your entries are kept." with Try Again (PR-S2-09 (NM)). Refresh on a changed order (PR-S2-12 (H)).
- Timing: double-click Order (PR-S2-10), tick during Order (PR-S2-11 (H)).

## 6. Order from the Inventory tab

Inventory tab (suggestions: PR-S2-26, PR-S2-27, PR-S2-28, PR-S2-29, PR-S2-15) → edit Order Qty, Vendor or Cost for this order (PR-S2-30, PR-S2-32, PR-S2-33) → Order → a new inventory PO per vendor (PR-S2-30, PR-S2-37) → Receive tab → receiving raises Total Qty (PR-S2-39).
- Vendor Missing: Assign Vendor for this order only; Order disabled until then (PR-S2-35).
- Quantity blank or 0: "Enter an order quantity for [part]." and nothing ordered (PR-S2-42, PR-S2-43).
- Permission: "Ordering needs Vendor and order management › Create & Edit." (PR-S2-41). No See Financial Data (PR-S2-34).
- Unchanged: the vendor's draft PO (PR-S2-36), the Inventory part's own vendor and cost (PR-S2-32, PR-S2-33, PR-S2-35).

## 7. Add Part on Tasks

Page Add Part (PR-S1-111) / group + Add Part (PR-S1-108, PR-S1-109) / Inventory vendor group + Add Part (PR-S1-120) / No Parts Yet + Add Part (PR-S1-142).
- Work order with two or more lines: dialog "Which line is this part for?" with Cancel and Add Part (Add Part disabled until a line is chosen) (PR-S1-112). Cancel adds nothing (PR-S1-113). One line: no dialog (PR-S1-114).
- Inventory destination: "Added [part] to Inventory." (PR-S1-115). No vendor → Vendor Missing (PR-S1-116). Refusals: "[part number] already exists at this location." (PR-S1-117) and "Enter a part number for the Inventory part." (PR-S1-118). Part Library part not stocked here (PR-S1-119 (H)). Permission (PR-S1-122 (H)).
- Way back: Remove on the Inventory row, recorded in the Audit Log (PR-S1-121).

## 8. Add Part on PO detail and the Purchase Orders list

PO detail Add Part (inventory PO: PR-S2-14; work order PO: PR-S2-20; part sale PO: PR-S2-25) or the PO row ⋮ (PR-S2-16) → Draft line → Order beside the vendor order's name → Ordered (PR-S2-14).
- Parts Missing PO: Ordered at once, flag kept, time unchanged (PR-S2-21). After Order Details Complete: Draft (PR-S2-22).
- Disabled: invoiced or paid job, "Parts can’t be added to an invoiced or paid work order or part sale." (PR-S2-23). Fully received inventory PO (PR-S2-19). No Create & Edit: no Order (PR-S2-17). Invoiced destination (PR-S2-24 (H)). Placed part bought again (PR-S2-57 (H)).
- Failure: "Placement could not be confirmed. Check the PO and try again." (PR-S2-18 (NM)).
- A draft is not placed by downloading (PR-S2-58) or confirming (PR-S2-59 (H)).

## 9. Other dialogs and pages on these flows (owned by other stories; reached, not re-tested)

- Drafts modal (S3-R15): reached in PR-S1-22, PR-S1-23. Its Open PO and the Add Part modal over Tasks (S4-R16) belong to Stories 3 and 4.
- Receive Parts (S6-R1): opened in PR-S1-24, PR-S1-38, PR-S2-33, PR-S2-38, PR-S2-39. Its own messages belong to Story 6.
- Cancel confirmation (S5-R5): reached in PR-S1-40. Undo Placement dialog (S5-R16): offered in PR-S2-47.
- Audit Log modal (S15-R23): PR-S1-121, PR-S1-123, PR-S1-132.
- Quick Receive (S6-R42): shown in the toolbar order (PR-S1-124).

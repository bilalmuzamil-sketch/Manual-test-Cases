# Design image transcription — WO Schedule Update design package (2026-12-14)

Source list: `build/wo-schedule-update/sources/design-figures-2026-12-14.json` (106 entries).
Images: `build/wo-schedule-update/sources/design-UzkFwP41/blobs/<id>.png|.jpg` (104 distinct blob files).
Transcribed 2026-12-14 by opening every image with the Read tool (crops/zooms used where text was small).
What is recorded: on-screen words verbatim, look, and differences from the JSON caption. No interpretation against any specification.

Blob reuse and byte-identical files (noted in each affected section):
- blob `0dfae15f1f81229fbaa6886301715f08` is used by entries 1 and 22 (transcribed once, at 1).
- blob `bf3f06cbe9236fa575e6546e1b06739e` is used by entries 4 and 10 (transcribed once, at 4).
- blob `db2c8888e1fb00acb57002c6062dc145` (entry 41) and blob `4066050cf6ab97bdbf717adf6059a0e3` (entry 46) are byte-identical files (same md5).
- blob `06295e308904781d033b528afcdaaaf8` (entry 39) and blob `8809a126ed4f81cad9c5a06de1f6772a` (entry 45) are byte-identical files (same md5).

Common header on app screenshots (light mode, unless stated): logo, "ShopHub" with chevron, top nav "Dashboard", "Work Orders", "Schedule", "Customers", "Parts", "Reports", search box "Search customers, work orders, ..." with "Ctrl K", "Clock In", bell, "Northside Heavy Duty" with avatar "AS". Recorded once here; per image only differences are noted.

---

### 1. Main.dc.html — Production (main @ 5276bd9) — blob 0dfae15f1f81229fbaa6886301715f08
(Also used by entry 22, list-sort-asc.dc.html, Production.)
Caption: List rows have no color and no ⋯ menu.
**Words on screen (verbatim):**
- Header nav "Work Orders" selected (gray pill).
- Tabs: "All", "Estimates", "Work Orders" (selected, blue, underlined), "Completed".
- Toolbar: "Search", "Assigned to me", "Asset on Site" (with chevron), "From maintenance", column-picker icon, three view icons (list selected, person, board), button "Create Work Order".
- Column headers left to right: "On Site", "Status", "Number", "Customer" (sort arrow ▲), "Asset", "Unit", "VIN/Serial #", "Progress", "Service Advisor", "Lead Technician", "Clocked In", "Lines", "Maintenance Schedule", "Tot" (cut off at right edge).
- Rows (Number — Customer — Asset — Unit — VIN — Progress — Service Advisor — Lead Technician — Lines):
  1. S2-19112 — Bear Creek Aggregate Transport — 2023 FORD F-550 — 253017 — 1FDUF5HN5PDA07439 — 21% — Jeffrey Heath — Unassigned — 15 — $5,
  2. S2-19031 — Bear Creek Tree Services — 2024 FORD F-550 — M24007 — 1FDOX5HNORED93941 — 77% — Jean Smith — Louis Wilson — 12 — $2,
  3. S2-16973 — Bear Creek Tree Services — 2020 Freightliner 114sd — H20008 — 3ALAG3DV6LDKU4940 — 27% — Jean Smith — Leah Mcfarland — 3 — $7!
  4. S2-18833 — Bear Creek Tree Services — 1998 Ford Lt9513 — H9725 — 1FDZW96T4WVA37121 — 65% — Jean Smith — Scott Thomas — 5 — $5,
  5. S2-19298 — Bear Creek Tree Services — 2016 Freightliner 114sd — E15002 — 1FVPG3DV4GHHC2202 — 6% — Jean Smith — Carmen Harvey — 18 — $1!
  6. S2-18676 — Bear Creek Tree Services — 2008 Freightliner M2 — E08010 — 1FVHC7CV28HZ89379 — 0% — Jean Smith — Carmen Harvey — 6 — $1,
  7. S2-19247 — Bear Creek Tree Services — 2023 FORD F-550 — M23003 — 1FDOX5HNXPEC52615 — 0% — Jean Smith — Unassigned — 2 — $2(
  8. S2-19311 — Bear Creek Tree Services — 2024 Freightliner 114sd — H23023 — 1FVAG3FM8RHVA1082 — 19% — Jean Smith — Lisa Morales — 4 — $1,
  9. S2-19341 — Bear Creek Tree Services — 2020 Freightliner 114sd — H19026 — 1FVAG3DV0LHKU4913 — 21% — Jean Smith — Lisa Morales — 6 — $1,
  10. S2-18283 — Bear Creek Tree Services — 2010 Peterbilt 367 — E10024 — 1NPTXBEX6AD106692 — 150% — Jean Smith — Unassigned — 3 — $6,
  11. S2-18546 — Bear Creek Tree Services — 2023 Freightliner 114sd — E22007 — 1FVPG3DV4PHUB7960 — 14% — Jean Smith — Louis Wilson — 2 — $5:
  12. S2-18794 — Bear Creek Tree Services — 2017 Freightliner 114sd — H16006 — 1FVAG3DV0HHHX7127 — 82% — Jean Smith — Leah Mcfarland — 14 — $1(
  13. S2-16934 — Bear Creek Tree Services — 2008 Freightliner M2 — E08023 — 1FVHC7CV08HZ89378 — 85% — Jean Smith — Unassigned — 46 — $1(
  14. a 14th row is cut off at the bottom (unreadable).
- Every Status chip reads "Approved", with red/blue count badges (e.g. 5; 1 and 1; 2 and 3; 16 and 4). Footer total at bottom right "$2:" (cut off).
**Look:** Light mode. All rows white, no colored stripe or tint, no ⋯ on any row. On Site column shows green or pale pink map pins. Progress chips blue, 0% gray, 150% red. Table runs past the right edge (Total column cut off).
**Differences from caption:** none.

### 2. Main.dc.html — After: this build — blob 380f64343f7333ebcbd57990707f01a3
Caption: Each row shows its work order color as a left stripe and tint.
**Words on screen (verbatim):**
- Same header, tabs and toolbar as entry 1.
- Column headers: "On Site", "Status", "Number", "Customer" (▲), "Asset", "Unit", "VIN/Serial #", "Progress", "Service Advisor", "Lead Technician", "Clocked In", "Lines", "Maintenance S" (cut off). No "Color" column header. Whole table shifted right by about 36 px versus entry 1 (an empty leading area left of "On Site").
- Same 13 rows and values as entry 1 (S2-19112 … S2-16934), 14th row cut off. No footer total visible.
- "⋯" (three dots) at the far right of row 1 (S2-19112) only.
**Look:** Light mode. Colored left-edge stripe (about 4 px) plus a pale tint of the same hue that fades out to white towards the middle of the row (tint gone by about the Unit / VIN column):
- S2-19112: dark slate/gray stripe, light gray tint (this row also shows the ⋯, looks hovered).
- S2-19031: none. S2-16973: none.
- S2-18833: pink/magenta stripe, pale pink tint.
- S2-19298: amber/dark gold stripe, pale yellow tint.
- S2-18676: purple stripe, pale lavender tint.
- S2-19247: orange stripe, pale peach tint.
- S2-19311: blue stripe, pale blue tint.
- S2-19341: red stripe, pale pink-red tint.
- S2-18283: teal/green stripe, pale mint tint.
- S2-18546: none. S2-18794: none.
- S2-16934: amber/dark gold stripe, pale yellow tint (same as S2-19298).
**Differences from caption:** Not every row has a color: S2-19031, S2-16973, S2-18546 and S2-18794 have no stripe and no tint. Row S2-19112 shows a ⋯ at its right end (no other row does). Total column and footer total not visible (table narrower view).

Note for entries 1–2 and all List images: the VIN font does not clearly separate the letter O from the digit 0; VINs are copied as best read and are data only.

### 3. list-colors-menu.dc.html — After: this build — blob 0e124e1f9730af8e354bd6b7b1121120
Caption: The row ⋯ menu now has Change color.
**Words on screen (verbatim):**
- Same List screen, headers and rows as entry 2 (headers end "Maintenance S").
- "⋯" at the far right of row S2-19031 (lead Louis Wilson); a menu open below it. Menu items, top to bottom:
  1. "Reassign lead technician" (person icon)
  2. "Add technician" (person-plus icon)
  3. "Unassign" (red text, red X icon)
  4. "Change color" (palette icon; this item is highlighted/hovered gray)
**Look:** Light mode. Menu is a white card with shadow, right-aligned under the ⋯, overlapping the Lines / Maintenance area of rows S2-16973 to S2-19298 (row S2-19298's "18" shows just below the menu). Row stripes/tints exactly as entry 2 (S2-19112 slate/gray stripe and gray tint; S2-19031 itself has no color). The ⋯ on S2-19112 is not shown in this shot.
**Differences from caption:** Caption names only Change color; the menu also shows "Reassign lead technician", "Add technician" and a red "Unassign", with Change color last (4th).

### 4. list-colors-menu.dc.html — After: this build — blob bf3f06cbe9236fa575e6546e1b06739e
(Also used by entry 10, color-list-10.dc.html, "Ten colors plus No color".)
Caption: Change color opens the shop color list.
**Words on screen (verbatim):**
- Dialog title: "Change color"; close "×" (blue) top right.
- Sub-title (gray): "S2-19031"
- Body text: "Pick a color. Drag a color by its handle into the order your shop reads them in: sorting work orders by color follows it."
- Color rows, top to bottom (each: drag handle ⋮⋮, colored dot, name):
  1. "Waiting on approval" (blue dot)
  2. "Ready for pickup" (green/teal dot)
  3. "Rush" (red dot)
  4. "Waiting on parts" (amber/dark-yellow dot)
  5. "Warranty" (purple dot)
  6. "Sublet" (orange dot)
  7. "Fleet" (pink/magenta dot)
  8. "On hold" (slate/dark gray dot)
  9. "Road call" (brown dot)
  10. "Light Blue" (light blue/cyan dot)
  11. "No color" (empty gray ring, no handle) with right-side gray text "always last" and a blue check mark "✓"
- Buttons bottom right: "Cancel" (gray fill, white text), "Save" (blue fill, white text).
**Look:** Light mode. Modal centered over the List, page behind dimmed gray. 10 color rows are white boxes with a light border; each starts with a gray six-dot drag handle. "No color" row has a dashed blue outline and pale gray-blue fill (it is the current/selected value, checked) and has no drag handle. No pencil icons visible (nothing hovered). Background list rows keep their colored stripes (dimmed).
**Differences from caption:** Caption does not mention the instruction text about dragging by the handle, the "always last" label, the check on "No color" (current value of S2-19031) or the Cancel/Save buttons.

### 5. list-colors-pick.dc.html — After: this build — blob 0a5b98136df8426bb136e4491693c4ab
Caption: Click Rush to pick it.
**Words on screen (verbatim):**
- Dialog "Change color", sub-title "S2-19031", close "×".
- Body: "Pick a color. Drag a color by its handle into the order your shop reads them in: sorting work orders by color follows it."
- Rows top to bottom: "Waiting on approval", "Ready for pickup", "Rush", "Waiting on parts", "Warranty", "Sublet", "Fleet", "On hold", "Road call", "Light Blue", "No color" with "always last".
- Buttons: "Cancel", "Save".
**Look:** Light mode. The "Rush" row is selected: blue solid outline, pale blue fill, a blue check mark "✓" and a gray pencil icon at its right end (pointer on it). "No color" row now has no outline and no check (only "always last" text). All 10 color rows show the six-dot drag handle; No color has none. Page behind dimmed.
**Differences from caption:** The picked Rush row shows both the check and the pencil icon; the check has moved off "No color".

### 6. list-colors-pick.dc.html — After: this build — blob 9a9b40cda5da72aab470c0d4fcf99e1e
Caption: Save: the row turns red and a toast confirms.
**Words on screen (verbatim):**
- List screen as entry 2.
- Toast at the bottom right: check-circle icon, "Color updated." and on the right "Close".
- "⋯" shown at the right end of rows S2-19031 and S2-16934.
**Look:** Light mode. Row S2-19031 now has a red left stripe and pale red tint fading to the right (same as S2-19341). Toast is solid green with white text, sits bottom right above the page edge, slightly left of the right margin. Row S2-16934 also shows a light gray hover background along with its amber stripe/yellow tint, and its ⋯. Other rows unchanged from entry 2.
**Differences from caption:** Toast text is "Color updated." with a "Close" text button (no Undo). A second ⋯ shows on S2-16934 (hovered row).

### 7. list-colors-tip.dc.html — New, no before exists — blob d09740920c0ebcc2b489442294528208
Caption: Point at or tap a row’s stripe: a color the shop has not renamed reads Work order color: Light Blue.
**Words on screen (verbatim):**
- Toolbar search field filled: "19295" with a clear (⊗) icon; then "Assigned to me", "Asset on Site", "From maintenance", "Create Work Order".
- Column headers: "On Site", "Status", "Number", "Customer" (▲), "Asset", "Unit", "VIN/Serial #", "Progress", "Service Advisor", "Lead Technician", "Clocked In", "Lines", "Maintenance Schedule", "Total Price", "Created On".
- One row: [tooltip covers On Site/Status/start of Number] "…-19295" (the "S2" is hidden under the tooltip), "Pacific Crest Paving", Asset "--", Unit "-", VIN "XXXXXXXXXXXXXXXXX" (masked), Progress "0%", "David Fuentes", "Samantha Butler", Lines "1", Total Price "$109.41", Created On "Nov 14, 2026", "⋯".
- Footer total under Total Price: "$109.41".
- Tooltip: "Work order color: Light Blue"
**Look:** Light mode. The row has a cyan/light-blue left stripe and a pale cyan tint fading out around the Unit column; rest of the row light gray (hovered) with ⋯ at the far right. The tooltip is a dark gray box with white text, placed on the row itself, immediately right of the stripe (same vertical level as the row, not above/below), covering the On Site and Status cells and the "S2" of the number.
**Differences from caption:** The tooltip overlaps the row's On Site, Status and Number cells. The shot is a filtered list (search "19295"), one row only.

### 8. list-colors-tip.dc.html — New, no before exists — blob 08bacdb3dcdc59e2ae6828bf514c4892
Caption: Point at or tap a row’s stripe: a renamed color reads the shop’s name with the color, here Fleet (Pink). The work order does not open.
**Words on screen (verbatim):**
- List as entry 2 (13 rows, headers end "Maintenance S").
- Tooltip on row S2-18833: "Fleet (Pink)"
- "⋯" at the far right of row S2-18833.
**Look:** Light mode. S2-18833 row has the pink/magenta stripe and pink tint, row hovered (light gray at the right) with ⋯. Tooltip is a dark gray box with white text sitting on the row right of the stripe, covering the On Site pin, ending just left of the "Approved" chip. The list stays on screen (no work order opened). Other rows as entry 2.
**Differences from caption:** The tooltip text is only "Fleet (Pink)" — no "Work order color:" prefix (entry 7's unrenamed color has the prefix "Work order color: Light Blue").

### 9. list-colors-tip.dc.html — New, no before exists — blob 5d4046135d820b0d0dd772523dc8c506
Caption: Same on a Board card’s stripe: Rush (Red).
**Words on screen (verbatim):**
- Board View. Toolbar: "Search", "Assigned to me", "Technician" (chevron), "Asset on Site" (chevron), "From maintenance", a sort/columns icon, column-picker icon, view icons (board icon selected), "Create Work Order".
- Column headers (each with drag handle, avatar initials, pin icon, clipboard icon and count): "Unassigned" 30 · "CH Carmen Harv…" 10 · "LM Leah Mcfarla…" 10 · "LM Lisa Morales" 10 · "LW Louis Wilson" 10 · a 6th column cut off ("P…"), and a dashed drop area with "Dra…" cut off at the right edge.
- Cards (number — customer — unit · asset — progress — lead (footer left) — total):
  - Unassigned: S2-19112 — Bear Creek Aggregate Transport — 253017 · 2023 FORD F-550 — 21% — (no name) — $5,042.83; S2-19247 — Bear Creek Tree Services — M23003 · 2023 FORD F-550 — 0% — $260.98; S2-18283 — E10024 · 2010 Peterbilt 367 — 150% — $6,897.72; S2-16934 — E08023 · 2008 Freightliner M2 — 85% — $16,844.16.
  - Carmen Harvey: S2-19298 — E15002 · 2016 Freightliner 114sd — 6% — Carmen Harvey — $19,019.66; S2-18676 — E08010 · 2008 Freightliner M2 — 0% — $1,968.13; S2-18275 — H19026 · 2020 Freightliner 114sd — 71% — $35,869.59; S2-18980 — E13015 · 2014 FREIGHTLINER 114SD — 0% — $13,757.39.
  - Leah Mcfarland: S2-16973 — H20008 · 2020 Freightliner 114sd — 27% — $758.54; S2-18794 — H16006 · 2017 Freightliner 114sd — 82% — $10,758.93; S2-18221 — M15003 · 2015 Ram 5500 — 0% — $516.20; S2-19172 — Lake Erie Seed Co. — 17 · 2013 HINO XJC740 / XFC740 — 109% — $3,900.22.
  - Lisa Morales: S2-19311 — H23023 · 2024 Freightliner 114sd — 19% — $1,196.64; S2-19341 — H19026 · 2020 Freightliner 114sd — 21% — $1,432.83; S2-19267 — Capital Region Property Care — 2023 XCMG XD140VT — 0% — $0.00; S2-16901 — Chilton Site Rentals — 8 · 2017 Freightliner 114sd — 30% — $26,508.83.
  - Louis Wilson: S2-19031 — M2[covered] … ORD F-550 — 77% — $2,029.95; S2-18546 — E22007 · 2023 Freightliner 114sd — 14% — $521.94; S2-19303 — E13015 · 2014 FREIGHTLINER 114SD — 36% — $1,422.44; S2-18744 — E08010 · 2008 Freightliner M2 — (bar) — $1[cut off by minimap].
- Every card: "Approved" chip with count badges, "⋯" at top right.
- Tooltip on card S2-19031: "Rush (Red)"
**Look:** Light mode. Colored cards have a solid left-edge stripe and a pale tint of the same hue that fades diagonally to white towards the right half of the card. Card colors: S2-19112 slate/gray; S2-19247 orange; S2-18283 teal; S2-16934 amber; S2-19298 amber; S2-18676 purple; S2-18275 amber; S2-18980 amber; S2-19311 blue; S2-19341 red; S2-19267 slate/gray; S2-16901 amber; S2-19031 red. No color: S2-16973, S2-18794, S2-18221, S2-19172, S2-18546, S2-19303, S2-18744. Tooltip is a dark gray box with white text inside the S2-19031 card, over the unit/asset line, starting a little right of the stripe (covers "4007 · 2024 F"). S2-19031 card has a hover border/shadow. A minimap scroller widget sits bottom right overlapping the last Louis Wilson card.
**Differences from caption:** Tooltip text is "Rush (Red)" (no "Work order color:" prefix). The tooltip is shown over the card's asset line, not on the stripe itself.

### 10. color-list-10.dc.html — New, no before exists — blob bf3f06cbe9236fa575e6546e1b06739e
(Same image as entry 4 — see entry 4 for the full transcription.)
Caption: 10 colors in the shop order, then No color, always last.
**Words on screen (verbatim):** As entry 4: "Change color", "S2-19031", "Pick a color. Drag a color by its handle into the order your shop reads them in: sorting work orders by color follows it.", rows "Waiting on approval", "Ready for pickup", "Rush", "Waiting on parts", "Warranty", "Sublet", "Fleet", "On hold", "Road call", "Light Blue", then "No color" "always last" ✓; "Cancel", "Save".
**Look:** As entry 4 (No color has dashed blue outline, check, no handle; 10 colors have handles).
**Differences from caption:** none (No color is also the checked current value in this shot).

### 11. color-list-rename.dc.html — New, no before exists — blob 677d1706773e1f84b377a2c5a3720af9
Caption: Hover a color to show its pencil.
**Words on screen (verbatim):** "Change color", "S2-19031", "×", "Pick a color. Drag a color by its handle into the order your shop reads them in: sorting work orders by color follows it.", rows "Waiting on approval", "Ready for pickup", "Rush", "Waiting on parts", "Warranty", "Sublet", "Fleet", "On hold", "Road call", "Light Blue", "No color" "always last"; "Cancel", "Save".
**Look:** Light mode. "Rush" row selected: blue outline, pale blue fill, blue check ✓ and gray pencil at right. "Light Blue" row hovered: gray outline, light gray fill, gray pencil icon at its right end (no check). Other rows plain with handles. No color row plain, no check.
**Differences from caption:** Rush (the picked color) still shows check + pencil in this shot as well; so two pencils are visible (Rush and Light Blue).

### 12. color-list-rename.dc.html — New, no before exists — blob 83f483220841c20deca87fde6bee3e5e
Caption: Click the pencil and type the new name.
**Words on screen (verbatim):** Same dialog text as entry 11. The "Light Blue" row is now an editable text field containing "Comeback", followed by a square blue confirm button with a white check ✓.
**Look:** Light mode. The Light Blue row keeps its handle and light-blue dot; the name field has a blue focus outline; confirm button solid blue square at right. The row container is a little taller than the others. "Rush" row still selected (blue outline, check ✓) but no pencil now. No color row plain. Dialog sits about 3 px higher than in entry 11 (slightly taller content).
**Differences from caption:** A blue check-mark confirm button appears beside the field (caption mentions only typing). The field shows "Comeback" (the typed new name).

### 13. color-list-order.dc.html — New, no before exists — blob 05795810a7e7304b76ae2f9e01689ce9
Caption: Enter saves the name: Light Blue is now Comeback.
**Words on screen (verbatim):** "Change color", "S2-19031", "×", "Pick a color. Drag a color by its handle into the order your shop reads them in: sorting work orders by color follows it.", rows "Waiting on approval", "Ready for pickup", "Rush", "Waiting on parts", "Warranty", "Sublet", "Fleet", "On hold", "Road call", "Comeback", "No color" "always last"; "Cancel", "Save".
**Look:** Light mode. The 10th row now reads "Comeback" with the light-blue/cyan dot, gray outline (hovered), and its pencil icon on a light gray square background at the right. "Rush" still selected (blue outline, check ✓, no pencil). No toast or inline message about the rename.
**Differences from caption:** No confirmation message is shown for the rename; the row simply reads "Comeback". The row shows no color-name suffix (it reads "Comeback", not "Comeback (Light Blue)").

### 14. color-list-order.dc.html — New, no before exists — blob 5fe752e11bcaf4b4272f176a3ed345e3
Caption: Drag a color by its handle to change the order.
**Words on screen (verbatim):** Same dialog text. Rows top to bottom as shown mid-drag: "Waiting on approval", "Rush" (faded, being dragged), "Ready for pickup", "Waiting on parts", "Warranty", "Sublet", "Fleet", "On hold", "Road call", "Comeback", "No color" "always last"; "Cancel", "Save".
**Look:** Light mode. The "Rush" row is semi-transparent (pale red dot, gray text, faint check ✓ and pencil), with a blue outline, sitting in 2nd place between Waiting on approval and Ready for pickup (drag in progress). No "Reset order" link visible yet.
**Differences from caption:** Mid-drag the dragged row shows as a faded ghost in its new slot (2nd), not yet at the top.

### 15. color-list-readonly.dc.html — New, no before exists — blob 26e0d8f7295ab064ade20199138da885
Caption: Rush moves to the top. The Reset order link appears.
**Words on screen (verbatim):** "Change color", "S2-19031", "×", "Pick a color. Drag a color by its handle into the order your shop reads them in: sorting work orders by color follows it.", rows top to bottom: "Rush", "Waiting on approval", "Ready for pickup", "Waiting on parts", "Warranty", "Sublet", "Fleet", "On hold", "Road call", "Comeback", "No color" "always last"; below the list a blue text link "Reset Order"; buttons "Cancel", "Save".
**Look:** Light mode. Rush is first, selected (blue outline, check ✓, pencil). All 10 colors keep drag handles. "Reset Order" sits left-aligned under the No color row, above the buttons. Dialog is taller and moved up (top at about y=75).
**Differences from caption:** The link reads "Reset Order" (capital O) on screen; the caption writes "Reset order".

### 16. color-list-readonly.dc.html — New, no before exists — blob ab0bc76c92207f23e44c9e9001877589
Caption: User without Schedule Create and Edit: the same order, Rush first and Comeback, with no handles and no pencil. The list runs the full width.
**Words on screen (verbatim):**
- Header avatar "KT" (a different user); bell shows a badge "2".
- Dialog: "Change color", sub-title "S2-19341", "×", body text only "Pick a color." Rows: "Rush" (✓), "Waiting on approval", "Ready for pickup", "Waiting on parts", "Warranty", "Sublet", "Fleet", "On hold", "Road call", "Comeback", "No color" "always last". Buttons "Cancel", "Save". No "Reset Order" link.
- List behind (headers visible): "On Site", "Status", "Number", "Customer" (no sort arrow), "A…" (cut), "Progress", "Service Advisor", "Lead Technician", "Clocked In", "Lines".
- Rows behind (Number — Customer — status — lead): S2-19341 Bear Creek Tree Services (Approved, Lisa Morales); S2-19339 Rockland Truck Lines (Approved, lead Louis Wilson, advisor Unassigned); S2-19336 Bear Creek Tree Services (Approved, Unassigned); S2-19335 Edson Milk Transport (bold; "In Progress"; 3467%; lead "Carmen Harvey" bold; Clocked In "Carmen Harvey"); S2-19334 Western Slope Forestry ("Ready For Review"; 93%; Samantha Butler); S2-19333 West Channel Marine Constructi… (45%, Jeffrey Heath, Unassigned); S2-19317 Prairie Rose Oilfield Services (Scott Thomas); S2-19315 Sandhill Tree Nursery (Leah Mcfarland); S2-19313 Griffin Fire Protection (Unassigned); S2-19311 Bear Creek Tree Services (Lisa Morales); S2-19303 Bear Creek Tree Services (Louis Wilson); S2-19301 Redmond Wrecking (Unassigned); S2-19298 Bear Creek Tree Services (Carmen Harvey); a last row cut off (Pacific Crest Paving, David Fuentes, Samantha Butler).
**Look:** Light mode, page dimmed behind the modal. No drag handles and no pencil on any row; the color dot sits where it did before (blank space left of the dot where the handle was). Rush row has the blue outline and check. Row stripes behind: S2-19341 red; S2-19339 none; S2-19336 pink; S2-19335 brown; S2-19334 cyan (light blue); S2-19333 slate/gray; S2-19317 orange; S2-19315 none; S2-19313 purple; S2-19311 blue; S2-19303 none; S2-19301 teal/green; S2-19298 amber; last row cyan.
**Differences from caption:** The instruction text is shortened to "Pick a color." (no drag sentence). The dialog is for S2-19341 (a different work order) and a different signed-in user (KT). "Runs the full width": the row boxes are the same width as in the editable view; only the handle area is blank.

### 17. color-list-default.dc.html — New, no before exists — blob d2b1f182f886e165fe2b7d9089a949d6
Caption: Ready for pickup is renamed to Green, its default name.
**Words on screen (verbatim):** "Change color", "S2-19031", "×", "Pick a color. Drag a color by its handle into the order your shop reads them in: sorting work orders by color follows it." Rows: "Waiting on approval"; 2nd row in edit mode — text field "Green" with blue square confirm button ✓; "Rush", "Waiting on parts", "Warranty", "Sublet", "Fleet", "On hold", "Road call", "Comeback", "No color" "always last" ✓. Buttons "Cancel", "Save".
**Look:** Light mode. The 2nd row (green/teal dot) has a focused text field with blue outline and the blue check button. "No color" row is the checked one (dashed blue outline, pale fill, check). No row selected among colors. Order is the original order (Rush 3rd), with "Comeback" in 10th place. No Reset Order link.
**Differences from caption:** The order shown is the original shop order (not the Rush-first order of entries 15–16). No color is the checked value for S2-19031 in this shot.

### 18. color-list-default.dc.html — New, no before exists — blob 96ab4acdb83668e96eb15ff39f0896bd
Caption: Enter: the row reads Green, the default, not Green (Green).
**Words on screen (verbatim):** Same dialog text; rows: "Waiting on approval", "Green", "Rush", "Waiting on parts", "Warranty", "Sublet", "Fleet", "On hold", "Road call", "Comeback", "No color" "always last" ✓; "Cancel", "Save".
**Look:** Light mode. 2nd row reads plain "Green" (teal dot) with handle, no field, no pencil. No color still checked with dashed blue outline. No toast/message.
**Differences from caption:** none.

### 19. color-list-default.dc.html — New, no before exists — blob 74ed24ee8163cc6526d5f7724eb20b92
Caption: The stripe reads Work order color: Green, as for a color the shop never renamed.
**Words on screen (verbatim):** List as entry 2 (13 rows). Tooltip on row S2-18283: "Work order color: Green". "⋯" at the far right of row S2-18283.
**Look:** Light mode. S2-18283 has the teal/green stripe and mint tint; row hovered (light gray to the right) with ⋯. Tooltip is a dark gray box with white text on the row right of the stripe, covering the On Site pin and most of the "Approved" chip (only "ed" and the "6" badge show). Other rows as entry 2 (S2-19031 has no color in this shot).
**Differences from caption:** none.

### 20. color-list-race.dc.html — New, no before exists — blob eb2a722a6e01ff4b84df1645efa324ec
Caption: Two users name Light Blue for the first time at the same moment. This user’s name, Return visit, is saved first.
**Words on screen (verbatim):** "Change color", sub-title "S2-19112", "×", "Pick a color. Drag a color by its handle into the order your shop reads them in: sorting work orders by color follows it." Rows: "Waiting on approval", "Ready for pickup", "Rush", "Waiting on parts", "Warranty", "Sublet", "Fleet", "On hold" (✓), "Road call", "Return visit", "No color" "always last"; "Cancel", "Save".
**Look:** Light mode. "On hold" row selected (blue outline, pale fill, check). 10th row reads "Return visit" with the light-blue/cyan dot and handle. No message or toast. Behind: S2-19112 row has the slate stripe/gray tint.
**Differences from caption:** The dialog is open on S2-19112 (current color On hold). Nothing on screen marks that this name was "saved first"; the row just reads "Return visit".

### 21. color-list-race.dc.html — New, no before exists — blob cc69fd035789cd73133a7bfc0d4f4e2b
Caption: The other user’s save is refused: Return visit is back in the field, with Someone else just renamed this color. The current name is back in the field. Change it again to keep yours.
**Words on screen (verbatim):**
- Dialog "Change color", sub-title "S2-19031", "×", "Pick a color. Drag a color by its handle into the order your shop reads them in: sorting work orders by color follows it."
- Rows: "Waiting on approval", "Ready for pickup", "Rush", "Waiting on parts", "Warranty", "Sublet", "Fleet", "On hold", "Road call", 10th row in edit mode: field "Return visit" + blue confirm ✓ button; "No color" "always last" ✓.
- Inline message (inside the dialog, under the No color row, above the buttons): "Someone else just renamed this color. The current name is back in the field. Change it again to keep yours."
- Buttons "Cancel", "Save".
- Toast bottom right (red): warning-triangle icon, "Someone else just renamed that color." / "Please try again." / smaller lighter line "Please try to resolve this." and on the right "Close".
**Look:** Light mode. Inline message is orange/brown text on a pale amber background box. The field has the blue focus outline. No color is the checked value (dashed blue outline). Toast is solid red with white text, bottom right of the window, partly overlapping the bottom of the list; it sits below and to the right of the dialog (no overlap with the dialog). Dialog moved up (top about y=70) to fit the message.
**Differences from caption:** Besides the inline message, a red error toast appears with different words: "Someone else just renamed that color." "Please try again." "Please try to resolve this." and "Close" (inline says "this color", toast says "that color"). The dialog is on S2-19031 (current value No color).

### 22. list-sort-asc.dc.html — Production (main @ 5276bd9) — blob 0dfae15f1f81229fbaa6886301715f08
(Same image as entry 1 — see entry 1 for the full transcription.)
Caption: No Color column.
**Words on screen (verbatim):** As entry 1. Column headers: "On Site", "Status", "Number", "Customer" (▲), "Asset", "Unit", "VIN/Serial #", "Progress", "Service Advisor", "Lead Technician", "Clocked In", "Lines", "Maintenance Schedule", "Tot…" (cut).
**Look:** As entry 1: first column is On Site; no color column, no stripes, sorted by Customer ascending (▲ on Customer).
**Differences from caption:** none.

### 23. list-sort-asc.dc.html — After: this build — blob 3d4821cc8e0f481f938ebaacdb6d733a
Caption: Color column at the far left. Header click sorts ascending: Rush first.
**Words on screen (verbatim):**
- Wider window (2048 px). Header, tabs and toolbar as entry 1.
- Column headers: [a narrow first column with NO header text, only a "▲" sort arrow], "On Site", "Status", "Number", "Customer" (no arrow), "Asset", "Unit", "VIN/Serial #", "Progress", "Service Advisor", "Lead Technician", "Clocked In", "Lines", "Maintenance Schedule", "Total Price", "Created On".
- Rows in order (Number — Customer — color seen) :
  1. S2-19341 — Bear Creek Tree Services — red
  2. S2-19031 — Bear Creek Tree Services — red
  3. S2-18868 — Bear Creek Tree Services — red
  4. S2-19292 — Edson Milk Transport — red
  5. S2-18262 — Fertile Valley Irrigation — red
  6. S2-19145 — Newmarket Tree Nursery — red
  7. S2-18565 — Old Trail Fence Company — red
  8. S2-19311 — Bear Creek Tree Services — blue
  9. S2-17699 — Keller Ranch Services — blue
  10. S2-18663 — North Range Brush Control — blue
  11. S2-19048 — Northfield Wallboard Supply — blue
  12. S2-18417 — Northfield Wallboard Supply — blue
  13. S2-19195 — West Channel Marine Constructi… — blue
  14. S2-19187 — Bear Creek Tree Services — teal/green
  15. S2-19030 — Bear Creek Tree Services — teal/green (row bold; "In Progress"; 1373%; Clocked In "Maria Prince"; Lines 21; $4,852.31; Nov 2, 2026)
  16. S2-18283 — Bear Creek Tree Services — teal/green
  17. S2-17325 — Green County School Bus Servic… — teal/green
  18. S2-18659 — Merrimack Valley Transport — teal/green
  19. S2-19301 — Redmond Wrecking — teal/green (last visible)
- Example full rows: S2-19341 — 2020 Freightliner 114sd — H19026 — 21% — Jean Smith — Lisa Morales — 6 — $1,432.83 — Nov 17, 2026; S2-19292 — CW — "-" — STAND-BY REQUEST — 100% (green chip) — $2,502.97 — Nov 13, 2026; S2-19048 — shop heavy — SHOP — 0% — Erik Fuller — Lisa Morales — 2 — "-" — Nov 2, 2026.
- Footer total: "$330,674.00".
**Look:** Light mode. Every visible row has a colored left stripe and a pale tint of the same hue that fades out by about the Asset/Unit columns. Rows are grouped red (7), then blue (6), then teal/green (6+). No ⋯ shown. The empty-label sort column is very narrow, left of On Site; the ▲ sits in its header.
**Differences from caption:** The Color column header shows no text "Color" — only the ▲ sort arrow in an unlabeled narrow column. Sorted order shown is Rush (red) → blue (Waiting on approval) → teal/green (Ready for pickup), i.e. the shop order with Rush first.

### 24. list-sort-desc.dc.html — After: this build — blob c06346868b3fab86b255f8ce47c53b0d
Caption: End of the ascending list: No color last.
**Words on screen (verbatim):**
- Wider window (2048 px). Headers: [unlabeled narrow column with "▲"], "On Site", "Status", "Number", "Customer", "Asset", "Unit", "VIN/Serial #", "Progress", "Service Advisor", "Lead Technician", "Clocked In", "Lines", "Maintenance Schedule", "Total Price", "Created On".
- Rows (scrolled to the end; Number — Customer — Lead Technician):
  S2-19303 Bear Creek Tree Services — Louis Wilson (top row partly scrolled under the header); S2-18794 Bear Creek Tree Services — Leah Mcfarland; S2-18744 Bear Creek Tree Services — Louis Wilson; S2-18546 Bear Creek Tree Services — Louis Wilson; S2-18221 Bear Creek Tree Services — Leah Mcfarland; S2-16973 Bear Creek Tree Services — Leah Mcfarland; S2-16767 Eastern Plains Ag Products — Louis Wilson (Unit "Closed Top Bus"); S2-19172 Lake Erie Seed Co. — Leah Mcfarland (109%); S2-19141 Newmarket Tree Nursery — Louis Wilson; S2-18657 Newmarket Tree Nursery — Leah Mcfarland ("Ready For Review"); S2-18334 Newmarket Tree Nursery — Louis Wilson; S2-19257 Old Trail Fence Company — Louis Wilson; S2-19339 Rockland Truck Lines — Louis Wilson; S2-19315 Sandhill Tree Nursery — Leah Mcfarland; S2-19092 Solid Ground Foundations — Leah Mcfarland; S2-17989 Stonebridge Landscapes — Louis Wilson; S2-15576 Stonebridge Landscapes — Leah Mcfarland; S2-19279 West Channel Marine Constructi… — Leah Mcfarland; S2-18462 Woodbridge Stone & Aggregate — Leah Mcfarland.
- Footer total: "$621,891.24".
**Look:** Light mode. None of the visible rows has a stripe or tint (all "No color"), all white; the first narrow column is empty. Within this no-color block the rows run alphabetically by Customer.
**Differences from caption:** The footer total ($621,891.24) differs from the one shown at the top of the ascending list in entry 23 ($330,674.00). Inside the No color group rows are ordered by Customer A→Z (not stated in caption).

### 25. list-sort-desc.dc.html — After: this build — blob eb886a5a6e204c6e965abd04b9d1b330
Caption: Click again: descending, Comeback first.
**Words on screen (verbatim):**
- Headers as entry 24, but the unlabeled first column shows "▼" (descending arrow).
- Rows in order (Number — Customer — color seen — Lead Technician):
  1. S2-19229 — Bear Creek Tree Services — cyan — Samantha Butler
  2. S2-18536 — Bear Creek Tree Services — cyan — Samantha Butler
  3. S2-19123 — Dryden Logging Ltd. — cyan — Samantha Butler
  4. S2-18877 — Ottawa Valley Transport — cyan — Samantha Butler
  5. S2-19295 — Pacific Crest Paving — cyan — Samantha Butler
  6. S2-17744 — Pacific Crest Paving — cyan — Samantha Butler
  7. S2-16174 — Pacific Crest Paving — cyan — Samantha Butler
  8. S2-18274 — Penrose Tool and Equipment — cyan — Samantha Butler
  9. S2-18667 — Topland Grain Handling — cyan — Samantha Butler
  10. S2-19334 — Western Slope Forestry — cyan — Samantha Butler ("Ready For Review")
  11. S2-18763 — Bear Creek Tree Services — brown — Unassigned
  12. S2-18148 — Bear Creek Tree Services — brown — Unassigned
  13. S2-19335 — Edson Milk Transport — brown — Carmen Harvey (row bold, "In Progress", 3467%, Clocked In "Carmen Harvey", $1,913.84, Nov 17, 2026)
  14. S2-16218 — Merrimack Valley Transport — brown — Carmen Harvey
  15. S2-19139 — Redmond Wrecking — brown — Carmen Harvey
  16. S2-18538 — Stonebridge Landscapes — brown — Carmen Harvey
  17. S2-19276 — Youngblood Freight — brown — Unassigned
  18. S2-19112 — Bear Creek Aggregate Transport — slate/gray — Unassigned
  19. S2-19267 — Capital Region Property Care — slate/gray — Lisa Morales (last visible)
- Footer total: "$130,907.72".
**Look:** Light mode. Cyan (Comeback/Light Blue) block first, then brown (Road call), then slate (On hold); each row has the stripe and a tint fading out by about the Asset/Unit columns. Within each color block rows run alphabetically by Customer.
**Differences from caption:** Footer total shows $130,907.72. The first block's color is cyan; on screen nothing names it "Comeback" (no label text in the column).

### 26. list-sort-desc-end.dc.html — After: this build — blob 4c21c1400cff3d0b4358f932b8226a95
Caption: End of the descending list: No color still last.
**Words on screen (verbatim):**
- Headers as entry 24 but the unlabeled first column shows "▼".
- Rows (scrolled to the end): exactly the same 19 rows in the same order as entry 24: S2-19303, S2-18794, S2-18744, S2-18546, S2-18221, S2-16973, S2-16767, S2-19172, S2-19141, S2-18657, S2-18334, S2-19257, S2-19339, S2-19315, S2-19092, S2-17989, S2-15576, S2-19279, S2-18462 (customers Bear Creek Tree Services … Woodbridge Stone & Aggregate, A→Z).
- Footer total: "$621,891.24".
**Look:** Light mode. All visible rows have no stripe and no tint. Column widths differ slightly from entry 24 (Unit/VIN columns shifted).
**Differences from caption:** The No color rows keep the same internal order (Customer A→Z) in both ascending and descending sorts; the footer total is identical to entry 24 ($621,891.24) while the top-of-list totals differ ($330,674.00 ascending in entry 23, $130,907.72 descending in entry 25).

### 27. board-tech-board.dc.html — Production (main @ 5276bd9) — blob 69ad183a5bf5058ead4e962561daa6b2
Caption: Board cards have no color.
**Words on screen (verbatim):** Board View with the same toolbar, columns and the same 20 cards (same numbers, customers, assets, %, leads, totals) as entry 9: columns "Unassigned" 30, "Carmen Harv…" 10, "Leah Mcfarla…" 10, "Lisa Morales" 10, "Louis Wilson" 10, a cut-off 6th column and a "Dra…" drop area. Every card shows "Approved", count badges and "⋯".
**Look:** Light mode. All cards plain white with a gray border — no stripe and no tint on any card. Minimap scroller bottom right.
**Differences from caption:** none.

### 28. board-tech-board.dc.html — After: this build — blob 4a265a0f72d5c4e8a9891ffa84b8c5e5
Caption: The same cards show their work order color.
**Words on screen (verbatim):** Identical text to entry 27 (same 20 cards). No tooltip.
**Look:** Light mode. Same per-card colors as entry 9: S2-19112 slate/gray; S2-19247 orange; S2-18283 teal; S2-16934 amber; S2-19298 amber; S2-18676 purple; S2-18275 amber; S2-18980 amber; S2-19311 blue; S2-19341 red; S2-19267 slate/gray; S2-16901 amber; S2-19031 red. Uncolored: S2-16973, S2-18794, S2-18221, S2-19172, S2-18546, S2-19303, S2-18744. Each colored card has a solid left stripe (rounded with the card corner) and a pale tint that fades diagonally to white by about the card's middle/right half.
**Differences from caption:** Not every card is colored (7 of 20 have no color).

### 29. board-tech-board-menu.dc.html — Production (main @ 5276bd9) — blob cb1570e411eba3d0683578e600ae0df0
Caption: Card ⋯ menu: Assign lead technician only.
**Words on screen (verbatim):** Board as entry 27 (no colors). The ⋯ on card S2-19112 (Unassigned column) is active (gray square) and a menu shows one item: "Assign lead technician" (person icon).
**Look:** Light mode. Menu is a small white card with shadow opening just below the ⋯, extending left over the card's customer line ("Bear Cr…" visible to its left). Card S2-19112 has a hover shadow. No stripes/tints anywhere.
**Differences from caption:** none.

### 30. board-tech-board-menu.dc.html — After: this build — blob 4d66db662e5b9e6b3c69bcc87e7f13a2
Caption: Card ⋯ menu adds Add technician and Change color.
**Words on screen (verbatim):** Board as entry 28 (with colors). Menu on card S2-19112 (Unassigned column), items top to bottom:
  1. "Assign lead technician" (person icon)
  2. "Add technician" (person-plus icon)
  3. "Change color" (palette icon; highlighted gray)
**Look:** Light mode. Menu opens below the ⋯ and extends left, covering the card's asset line, progress bar and part of the total ("$5,042.83" partly visible below). S2-19112 card keeps its slate stripe/tint. No "Unassign" item (the card has no lead).
**Differences from caption:** none (the card is unassigned, so the first item reads "Assign lead technician").

### 31. board-tech-tech.dc.html — Production (main @ 5276bd9) — blob f8768a6161115cb918b25b8df1d39b44
Caption: Tech View rows have no color.
**Words on screen (verbatim):**
- Toolbar as Board, but the person (Tech View) icon is selected.
- Column headers (small gray): collapse chevron, "Status", "Waiting On Parts", "Number", "Customer", "Unit", "Asset", "Progress", "Service Advisor", "Clocked In", "Lines", "Assignee…" (cut off "Assignec").
- Group header: chevron, person icon, "Unassigned", clipboard icon "30".
- Rows (drag handle ⋮⋮ at left; Status — Waiting On Parts — Number — Customer — Unit — Asset — Progress — Service Advisor — Clocked In — Lines — assignee avatars):
  S2-19112 Approved — "1 Part Waiting" (blue) — Bear Creek Aggregate Transport — 253017 — 2023 FORD F-550 — 21% — JH Jeffrey Heath — 15 — "+1";
  S2-19247 — "—" — Bear Creek Tree Services — M23003 — 2023 FORD F-550 — 0% — Jean Smith — 2 — MP;
  S2-18283 — E10024 — 2010 Peterbilt 367 — 150% — Jean Smith — 3;
  S2-16934 — E08023 — 2008 Freightliner M2 — 85% — Jean Smith — 46 — "+5";
  S2-19336 — E15002 — 2016 Freightliner 114sd — 0% — Unassigned — 6 — KT;
  S2-18148 — E13015 — 2014 FREIGHTLINER 114SD — 1% — Jean Smith — 10 — "+3";
  S2-18763 — L19092 — 2019 Ford F-250 — 0% — Jeffrey Heath — 2;
  S2-18868 — E10024 — 2010 Peterbilt 367 — 62% — Jean Smith — 40 — "+4";
  S2-19030 (bold) — "In Progress" — M16001 — 2016 RAM 5500 — 1376% — Jean Smith — Maria Prince — 21;
  S2-19140 — "Ready For Review" — "-" — 2025 FORD F-550 — 97% — Jean Smith — 2 — KT;
  S2-18519 — Chilton Site Rentals — 7 — 2014 Freightliner 114sd — 67% — Jeffrey Heath — 18;
  S2-18433 — Eastern Plains Ag Products — Closed Top Bus — 2007 Alexander Dennis Limited Closed Top.. — 42% — Jean Smith — 37 — "+2";
  S2-19292 — Edson Milk Transport — "-" — CW — 100% — Jean Smith — 1 — CH;
  S2-18262 Fertile Valley Irrigation (cut off at bottom).
**Look:** Light mode. All rows white; no stripe or tint. No ⋯ visible on rows.
**Differences from caption:** none.

### 32. board-tech-tech.dc.html — After: this build — blob e96516218d4c076793bebd54f6e23214
Caption: Rows show their work order color.
**Words on screen (verbatim):** Same Tech View text as entry 31 (same 13+ rows, same values), except S2-19030 progress reads "1373%" (production shot: "1376%"). Headers shifted right (a stripe gutter added): "Status", "Waiting On Parts", "Number", "Customer", "Unit", "Asset", "Progress", "Service Advisor", "Clocked In", "Lines", "Assi…" (cut).
**Look:** Light mode. Each colored row has a left stripe at the very left edge (left of the drag handle) and a tint that is solid across the left part of the row and fades to white by about the Progress column. Row colors: S2-19112 slate/gray; S2-19247 orange; S2-18283 teal; S2-16934 amber; S2-19336 pink; S2-18148 brown; S2-18763 brown; S2-18868 red; S2-19030 teal; S2-19140 pink; S2-18519 slate/gray; S2-18433 purple; S2-19292 red; S2-18262 red (cut). Every visible row in this group is colored.
**Differences from caption:** Progress for S2-19030 differs between the two shots (1376% production, 1373% after) — data, not part of the change.

### 33. board-tech-tech-menu.dc.html — Production (main @ 5276bd9) — blob 7b9726b72f178d0ac471d203d6d1ef93
Caption: Row ⋯ menu: Assign lead technician only.
**Words on screen (verbatim):** Tech View as entry 31. "⋯" at the right end of row S2-19112 (overlapping its assignee avatars), menu below with one item: "Assign lead technician" (person icon). S2-19030 progress here reads "881%".
**Look:** Light mode. Row S2-19112 hovered (light gray). Menu is a white card with shadow right-aligned at the window edge, covering the Lines/Assignee cells of row S2-19247. No stripes/tints.
**Differences from caption:** S2-19030 progress shows "881%" in this shot (data differs from entries 31/32).

### 34. board-tech-tech-menu.dc.html — After: this build — blob 337d8b581b7e9d78e155855b22eac34e
Caption: Row ⋯ menu adds Add technician and Change color.
**Words on screen (verbatim):** Tech View as entry 32 (with colors). Menu on row S2-19112, items top to bottom:
  1. "Assign lead technician" (person icon)
  2. "Add technician" (person-plus icon)
  3. "Change color" (palette icon)
**Look:** Light mode. Menu right-aligned at the window edge below the ⋯, covering the assignee avatars of rows S2-19247 and S2-18283. No item highlighted. Row stripes/tints as entry 32.
**Differences from caption:** none.

### 35. schedule-sync-options.dc.html — Production (main @ 5276bd9) — blob 18cb712a36b94b892186a76a72da224f
Caption: View options have no color sync setting.
**Words on screen (verbatim):**
- Header nav "Schedule" selected.
- Left mini calendar "November 2026" (26 highlighted light blue, 27 selected blue); weekday headers "M T W T F S S"; "Search work orders" box; "Filters".
- Left work-order cards: "S2-15412" "1 line · 0h / 1.5h Est." "Kingsley Tree Farm" "2024 Peterbilt 389" "CH Carmen Harvey"; "S2-15576" "4 lines · 0.7h / 2.7h Est." "Stonebridge Landscapes" "ST-20" "2023 Ford F-550" "HF Haley Fuller"; "S2-15824" "11 lines · 38h / 43.8h Est." "North Range Brush Control" "Jlg 400S" "ST Scott Thomas"; "S2-15887" "3 lines · 0h / 20.5h Est." "Valley Cross Fence Co." "2004 INTERNATIONAL 7400" "LM Lisa Morales".
- Toolbar: panel icon, "Today", ‹ ›, "Fri, Nov 27", search icon, layout icon, view-options icon (active), "Day" (selected), "Week", "Month".
- Grid: "Department" with an "OT" badge (amber); "SERVICE"; hours "6 AM" … "4 PM".
- Technician rows: "Leah Mcfarland" "HD Technician" "6:00 AM – 5:00 PM"; "Lisa Morales" "HD Shop Foreman" "6:00 AM – 3:00 PM"; "Louis Wilson" "Heavy Duty Technician" "6:00 AM – 5:00 PM"; "Carmen Harvey" "HD Technician" "6:00 AM – 3:00 PM"; "Samantha Butler" "HD Apprentice" "8:00 AM – 5:00 PM"; "Scott Thomas" "Foreman" "Not working"; "Patrick Guerra" "Apprentice" "6:00 AM – 3:00 PM"; "Kathryn Tucker" (cut).
- Shifts: "Bear Creek Tree Services" "H20008"; "Peace Country Freight Lines"; "Chilton Site Rentals" "8"; "Bridgewater Contracting"; "North Range Brush Control"; "Pacific Crest Paving".
- Event bar: calendar icon "School" "6:00 AM – 7:00 AM" "Week 6 of 9".
- Panel "VIEW OPTIONS" with toggles (all on, blue): "Business Hours", "Tech Hours", "Capacity Planning", "Events", "Show Saturday", "Show Sunday".
**Look:** Light mode. Panel drops from the view-options icon at top right, white with shadow, covering 12 PM–2 PM columns. Shifts are pale blue with a blue left border, except "Chilton Site Rentals" pale amber with amber left border. Technician rows show no booked/available hours figure.
**Differences from caption:** none.

### 36. schedule-sync-options.dc.html — After: this build — blob 3d3fa2566d275acd9cb6813e1e08b785
Caption: Sync colors with work orders, off by default.
**Words on screen (verbatim):**
- Mini calendar "December 2026" (3 highlighted light blue, 4 selected); toolbar date "Fri, Dec 4".
- Left cards: S2-15412 Kingsley Tree Farm (as 35, no lead line shown); "S2-15576" "4 lines · 0.7h / 2.7h Est." Stonebridge Landscapes "LM Leah Mcfarland"; "S2-15824" "11 lines · 38h / 43.8h Est." North Range Brush Control "ST Scott Thomas"; "S2-15887" "3 lines · 0h / 20.5h Est." Valley Cross Fence Co. (no lead line); "S2-16174" "1 line" "Pacific Crest Paving" "2023 XCMG XE55U".
- Grid header "Department" (no OT badge), "SERVICE".
- Technician rows now carry a fourth line: Leah Mcfarland "5 / 11h"; Lisa Morales "7 / 9h"; Louis Wilson "8 / 11h"; Carmen Harvey "6 / 9h"; Samantha Butler "5 / 9h"; Scott Thomas "Not working" "0 / 0h"; Patrick Guerra (cut).
- Shifts: "Bear Creek Tree Services" "H20008" (blue); "Peace Country Freight Lines" (blue); "Bear Creek Tree Services" "H19026" (teal/green); "Chilton Site Rentals" "8" (amber); "Highway 41 Recovery" "HT879" (slate/gray); "Old Trail Fence Company" "10126730" (purple); "North Range Brush Control" (orange); "Merrimack Valley Transport" "A1109B" (brown); "Pacific Crest Paving" (cyan); "Keller Construction" "Motorhome" (pink); a blue shift behind the panel on Louis Wilson's row and a pale red shift edge on Leah's row behind the panel.
- Event bar: "School" "6:00 AM – 6:00 AM" (partly cut).
- "VIEW OPTIONS" panel: "Business Hours", "Tech Hours", "Capacity Planning", "Events", "Show Saturday", "Show Sunday" (all on), a divider, then "Sync colors with work orders" with its switch OFF, and helper text "Changing a color on the schedule or on a work order updates the other."
**Look:** Light mode. The new sync switch is off (gray track, dark gray knob on the left); the other six switches are on (blue). Helper text is small gray under the label. Shift cards each have a colored left border and a pale fill of the same color.
**Differences from caption:** The panel also shows helper text "Changing a color on the schedule or on a work order updates the other." Technician rows also gained booked/available figures (e.g. "5 / 11h"), and the "OT" badge next to Department is gone — not mentioned in the caption.

### 37. schedule-sync-on.dc.html — After: this build — blob 735bdce8cd813707e1aeb94191014518
Caption: Toggled on.
**Words on screen (verbatim):** Same Schedule Day view (Fri, Dec 4) and "VIEW OPTIONS" panel as entry 36: "Business Hours", "Tech Hours", "Capacity Planning", "Events", "Show Saturday", "Show Sunday", "Sync colors with work orders", "Changing a color on the schedule or on a work order updates the other." Technician figures "5 / 11h", "7 / 9h", "8 / 11h", "6 / 9h", "5 / 9h", "0 / 0h". Same shifts as entry 36.
**Look:** Light mode. "Sync colors with work orders" switch is ON (blue track, white knob right), same strength as the other six switches. Shift colors unchanged from entry 36 at this moment.
**Differences from caption:** none.

### 38. schedule-sync-on.dc.html — After: this build — blob 8ecd49e2dc70db4a318ab596899f1402
Caption: User without Settings access: switch disabled, Set by your manager.
**Words on screen (verbatim):** Header avatar "KT" and bell badge "2". Same Schedule and panel text as entry 37, plus a third line under the sync helper text: "Set by your manager".
**Look:** Light mode. The sync switch is ON but faded (lighter blue track — disabled look); its label "Sync colors with work orders" is grayer than the other labels. The other six switches (Business Hours … Show Sunday) look normal/enabled for this user. Panel is taller to fit "Set by your manager".
**Differences from caption:** Only the sync switch looks disabled; the other six view-option switches remain enabled-looking for this user.

### 39. schedule-sync-recolor.dc.html — After: this build — blob 06295e308904781d033b528afcdaaaf8
(Byte-identical to blob 8809a126ed4f81cad9c5a06de1f6772a used by entry 45.)
Caption: Open the North Range Brush Control shift (S2-15824).
**Words on screen (verbatim):**
- Schedule Day view, "Fri, Dec 4"; hours "6 AM" … "4 PM" (12 PM, 1 PM, 2 PM visible now).
- Shift popover (opened from Carmen Harvey's "North Range Brush Control" shift):
  - Title "North Range Brush Control"; trash icon; close "×".
  - "S2-15824" (blue link) " · Jlg 400S"; "0300106435".
  - "SCHEDULED" "Fri, Dec 4, 2026"; "TIME" "06:00 AM" – "10:00 AM" (two time fields).
  - "TECHNICIAN" "CH Carmen Harvey".
  - "Work Order Lines" "0" and a blue pill "0 lines"; "No work-order lines are covered by this shift."
  - Color dropdown showing orange dot "Sublet" with chevron "⌄".
  - "Notes"; "+ Add Note" (blue).
- Grid behind: same rows/figures as entry 36 ("5 / 11h", "7 / 9h", "8 / 11h", "6 / 9h", "5 / 9h", "0 / 0h"); Carmen Harvey's "North Range Brush Control" shift is orange (Sublet) with a raised/selected shadow.
**Look:** Light mode. Popover is a white card with shadow to the right of the shift, covering 10 AM–3 PM columns from Leah's row down to Samantha's row. No View options panel open.
**Differences from caption:** none.

### 40. schedule-sync-recolor.dc.html — After: this build — blob af361d099853327987ffecbbe3178d81
Caption: The color menu stays fully inside the window, in the shop order with Rush first. Pick Rush.
**Words on screen (verbatim):** Same popover; the color dropdown is open (chevron now "⌃"), list opening upward above the field. Items top to bottom:
  1. "No color" (empty ring)
  2. "Rush" (red)
  3. "Waiting on approval" (blue)
  4. "Ready for pickup" (teal)
  5. "Waiting on parts" (amber)
  6. "Warranty" (purple)
  7. "Sublet" (orange) — with a gray pencil icon and a blue check ✓ (current)
  8. "Fleet" (pink)
  9. "On hold" (slate)
  10. a further row cut off at the bottom of the list (only its top border visible; Road call and Comeback/Light Blue not visible — the list scrolls).
**Look:** Light mode. The list opens upward from the dropdown, its top at about y=65 (just under the header bar, covering the toolbar's search/layout icons and the 11 AM–2 PM hour labels); it stays inside the window. Field "Sublet" has a blue focus ring. Rows are white separated by thin lines; the Sublet row has a light gray background (current).
**Differences from caption:** "No color" is the FIRST item in this menu (above Rush) — unlike the Change color dialog where No color is last. The pencil (rename) icon also appears in this schedule menu on the current color. Not all colors are visible without scrolling (Road call and the 10th color are below the fold of the list).

### 41. schedule-sync-follow.dc.html — After: this build — blob db2c8888e1fb00acb57002c6062dc145
(Byte-identical to blob 4066050cf6ab97bdbf717adf6059a0e3 used by entry 46.)
Caption: Before the recolor: Monday holds another S2-15824 shift, in Sublet orange.
**Words on screen (verbatim):**
- Schedule Day view "Mon, Dec 7" (mini calendar: 7 selected, 3 highlighted).
- Technician rows and figures: Leah Mcfarland "6:00 AM – 5:00 PM" "0 / 11h"; Lisa Morales "6:00 AM – 3:00 PM" "0 / 9h"; Louis Wilson "6:00 AM – 5:00 PM" "0 / 11h"; Carmen Harvey "6:00 AM – 3:00 PM" "0 / 9h"; Samantha Butler "8:00 AM – 5:00 PM" "0 / 9h"; Scott Thomas "Foreman" "6:00 AM – 6:00 PM" "7 / 12h"; Patrick Guerra (cut).
- Scott Thomas's shifts left to right: "North Rang…" (orange, 7 AM), "Green Coun…" (teal), "Rockland Tr…" (pink), "Bear Creek …" "E08015" (orange), "Merrimack …" "A1312B" (teal), "Bear Creek Tree Services" "H9725" (pink, 1 PM–3 PM).
- Event bar "School" (partly cut).
**Look:** Light mode. Only Scott Thomas has shifts this day. The "North Rang…" shift is orange (Sublet) with orange left border; text truncated with "…". Samantha's row is grayed before 8 AM (outside hours).
**Differences from caption:** The shift label is truncated "North Rang…"; the work-order number S2-15824 is not visible on the shift itself.

### 42. schedule-sync-follow.dc.html — After: this build — blob f2e55e628041a35bd261b8cef66bab2c
Caption: After: Friday’s shift is Rush red.
**Words on screen (verbatim):** Schedule Day view "Fri, Dec 4". Same rows/figures as entry 36. Shifts: Leah — "Bear Creek Tree Services" "H20008" (blue), "Old Trail Fence Company" "10123073" (red, 1 PM–3 PM); Lisa — "Peace Country Freight Lines" (blue), "Bear Creek Tree Services" "H19026" (teal), "Chilton Site Rentals" "8" (amber); Louis — "Highway 41 Recovery" "HT879" (slate), "Old Trail Fence Company" "10126730" (purple), "Bridgewater Contracting" (blue); Carmen — "North Range Brush Control" (red), "Merrimack Valley Transport" "A1109B" (brown); Samantha — "Pacific Crest Paving" (cyan), "Keller Construction" "Motorhome" (pink); Scott Thomas "Not working" "0 / 0h".
**Look:** Light mode. Carmen's "North Range Brush Control" shift now pale red fill, red left border, red title text. No popover, no toast visible.
**Differences from caption:** No confirmation toast is visible in this shot.

### 43. schedule-sync-follow.dc.html — After: this build — blob b65ecc9aa09931bfb7c10f85cc5b2980
Caption: After: Monday’s S2-15824 shift repaints Rush red too, from today on.
**Words on screen (verbatim):** Schedule Day view "Mon, Dec 7"; same rows/figures as entry 41 (Scott Thomas "6:00 AM – 6:00 PM" "7 / 12h", others "0 / …"). Scott's shifts: "North Rang…" (now red), "Green Coun…" (teal), "Rockland Tr…" (pink), "Bear Creek …" "E08015" (orange), "Merrimack …" "A1312B" (teal), "Bear Creek Tree Services" "H9725" (pink).
**Look:** Light mode. Only the "North Rang…" shift changed: pale red fill, red left border, red text. The other orange shift ("Bear Creek …" E08015) stays orange.
**Differences from caption:** Nothing on screen shows "from today on"; only the Monday shift itself is visible.

### 44. schedule-sync-undo.dc.html — After: this build — blob e4ece3d070d79c529bd825203aa40180
Caption: Before Undo, Sync on: the North Range Brush Control shift (S2-15824) is now Rush. The toast reads Shift color updated. with Undo.
**Words on screen (verbatim):**
- Shift popover as entry 39 ("North Range Brush Control", "S2-15824 · Jlg 400S", "0300106435", "SCHEDULED" "Fri, Dec 4, 2026", "TIME" "06:00 AM" – "10:00 AM", "TECHNICIAN" "CH Carmen Harvey", "Work Order Lines" "0", "0 lines", "No work-order lines are covered by this shift.", "Notes", "+ Add Note"), color dropdown now red dot "Rush".
- Toast bottom right: green check-circle icon, "Shift color updated.", an outlined blue button "Undo", and a blue "×" close at the top right of the toast.
**Look:** Light mode. Carmen's shift behind is red (Rush) with a raised shadow. The toast is a white card with shadow (not a solid green bar), bottom right, overlapping the lower-right of the grid (Scott Thomas row area / School bar). Toast does not overlap the popover.
**Differences from caption:** The toast also has an "×" close. Its style (white card with Undo button) differs from the solid green "Color updated." toast on the List (entry 6).

### 45. schedule-sync-undo.dc.html — After: this build — blob 8809a126ed4f81cad9c5a06de1f6772a
(Byte-identical to blob 06295e308904781d033b528afcdaaaf8, entry 39; opened and confirmed same content.)
Caption: After Undo: the toast is gone and the shift card reads Sublet again. It matches the first shot on Recolor a shift, taken before the recolor, because Undo restores that exact state.
**Words on screen (verbatim):** As entry 39: popover "North Range Brush Control", "S2-15824 · Jlg 400S", "0300106435", "SCHEDULED" "Fri, Dec 4, 2026", "TIME" "06:00 AM" – "10:00 AM", "TECHNICIAN" "CH Carmen Harvey", "Work Order Lines" "0", "0 lines", "No work-order lines are covered by this shift.", dropdown "Sublet", "Notes", "+ Add Note".
**Look:** Light mode. Carmen's shift orange (Sublet). No toast.
**Differences from caption:** none (the file is the same file as entry 39).

### 46. schedule-sync-undo.dc.html — After: this build — blob 4066050cf6ab97bdbf717adf6059a0e3
(Byte-identical to blob db2c8888e1fb00acb57002c6062dc145, entry 41; opened and confirmed same content.)
Caption: After Undo: Monday’s S2-15824 shift is Sublet orange again. It matches the Before the recolor shot on the follow board because Undo restores that exact state.
**Words on screen (verbatim):** As entry 41: "Mon, Dec 7"; Scott Thomas "6:00 AM – 6:00 PM" "7 / 12h"; shifts "North Rang…", "Green Coun…", "Rockland Tr…", "Bear Creek …" "E08015", "Merrimack …" "A1312B", "Bear Creek Tree Services" "H9725".
**Look:** Light mode. "North Rang…" shift orange again. No toast.
**Differences from caption:** none (same file as entry 41).

### 47. schedule-sync-undo.dc.html — After: this build — blob c479be72778cad46731f0a3d0efff080
Caption: After Undo: work order S2-15824 is Sublet orange again on the List.
**Words on screen (verbatim):**
- Work Orders List, search field "15824" with clear ⊗.
- Headers: "On Site", "Status", "Number", "Customer" (▲), "Asset", "Unit", "VIN/Serial #", "Progress", "Service Advisor", "Lead Technician", "Clocked In", "Lines", "Maintenance Schedule", "Total Price", "Created On".
- Row: "Approved" (badges 1, 3) — "S2-15824" — "North Range Brush Control" — "Jlg 400S" — "-" — "0300106435" — "80%" — "Jeffrey Heath" — "Scott Thomas" — "14" — "$15,999.77" — "Jun 10, 2026".
- Footer total "$15,999.77".
**Look:** Light mode. The row has an orange left stripe and a pale peach tint fading out by about the Unit column. No toast.
**Differences from caption:** The List shows the work order's lead technician as Scott Thomas, while the schedule shift for it is on Carmen Harvey (data, noted only).

### 48. lead-tech-drop.dc.html — Production (main @ 5276bd9) — blob 2cde8ed2d115d552713107db980ddfe4
Caption: A drop books the shift right away. No lead question.
**Words on screen (verbatim):**
- Schedule Day view "Fri, Nov 27" (November 2026 calendar). "Department" with "OT" badge.
- Technician rows without booked figures (as entry 35).
- Shifts: "Bear Creek Tree Services" "H20008"; "Peace Country Freight Lines"; "Chilton Site Rentals" "8"; "Bridgewater Contracting"; "North Range Brush Control"; new on Carmen Harvey's row 11 AM–12:30 PM: "Kingsley Tree Farm" "Replace - Mirror rever…"; "Pacific Crest Paving".
- Event "School" "6:00 AM – 7:00 AM" "Week 6 of 9".
- Left card "S2-15412" "1 line · 0h / 1.5h Est." "Kingsley Tree Farm" "2024 Peterbilt 389" "CH Carmen Harvey".
- Toast bottom right: green check-circle, "Shift scheduled.", outlined "Undo" button, blue "×".
**Look:** Light mode. All shifts pale blue except Chilton (amber). No dialog. Toast is a white card with shadow, bottom right, overlapping the School bar's right end.
**Differences from caption:** The toast "Shift scheduled." with Undo and × is shown; the left card already lists Carmen Harvey as S2-15412's lead.

### 49. lead-tech-drop.dc.html — After: this build — blob 253116a04f5dfef9a026798f846defb2
Caption: S2-15412, lead Scott Thomas, dropped on Carmen Harvey: Schedule work order asks first, Schedule shift only or Schedule.
**Words on screen (verbatim):**
- Dialog title "Schedule work order"; close "×" (gray).
- Sub-title: "S2-15412 · Kingsley Tree Farm"
- Question: "Schedule this work order on **Carmen Harvey** on **Fri, Dec 4**?" (name and date bold)
- Note (gray, smaller): "Schedule also makes Carmen Harvey the work order’s lead technician."
- Buttons left to right: "Cancel" (blue text link), "Schedule shift only" (blue outlined), "Schedule" (solid blue).
- Behind: toolbar "Fri, Dec 4" with an amber chip "⚠ 1 conflict"; "Department" with "OT" badge; left card "S2-15412" "1 line · 0h / 1.5h Est." "Kingsley Tree Farm" "2024 Peterbilt 389" "ST Scott Thomas"; S2-15887 card now shows "SB Samantha Butler".
- Technician figures: Leah "7 / 11h"; Lisa "7 / 9h"; Louis "8 / 11h"; Carmen "6 / 9h"; Samantha "8 / 9h"; Scott Thomas "Foreman" "Not working" "1.5 / 0h · +1.5h" (orange text).
- Shifts behind include "Stonebridge Landscapes" "ST-20" "4 Lines" (gray card, Leah), "Old Trail Fence Company" "10123073" (red), "Valley Cross Fence Co." "3 Lines" (gray, with "›"), "Kingsley Tree Farm ⚠" "Replace - Mirror rever…" (purple, on Scott Thomas's row 7 AM–8:30 AM).
**Look:** Light mode, page dimmed. Dialog centered, white, rounded. The Kingsley Tree Farm shift on Scott Thomas's row has a warning-triangle icon. Scott Thomas's hours line is orange.
**Differences from caption:** The dialog's note line ("Schedule also makes Carmen Harvey the work order’s lead technician.") and a "Cancel" link are present. A "1 conflict" chip shows in the toolbar.

### 50. lead-tech-current.dc.html — After: this build — blob 41dc0007aed8870ccac20ab227614a34
Caption: The sidebar shows S2-15576’s real lead, Leah Mcfarland. Dropped on Leah: no lead question, straight to the drop window.
**Words on screen (verbatim):**
- Drop window: title "S2-15576 · Stonebridge Landscapes", sub-line "Leah Mcfarland", close "×".
- Tabs: "Entire work order" (selected, blue underline), "Choose lines".
- Field "Start Time" with value "11:00 AM" and a dropdown caret.
- "Hours" with "−" button, value "2h", "+" button.
- Summary row: calendar icon, "1 shift · 2h", "Dec 4 to Dec 4 · Mon–Sat, per tech hours", chevron "⌄".
- Buttons: "Cancel" (outlined), "Create 1 shift" (solid blue, wide).
- Left card "S2-15576" "4 lines · 0.7h / 2.7h Est." "Stonebridge Landscapes" "ST-20" "2023 Ford F-550" "LM Leah Mcfarland".
- Grid behind: "Fri, Dec 4"; figures "5 / 11h", "7 / 9h", "8 / 11h", "6 / 9h", "5 / 9h", "0 / 0h"; "Department" (no OT badge).
**Look:** Light mode (page not dimmed). The drop window is a white card with shadow floating over the grid between 7 AM and 11 AM columns, Leah's to Samantha's rows. No "Schedule work order" dialog.
**Differences from caption:** none.

### 51. lead-tech-menu.dc.html — After: this build — blob a5f930e29d6ec216898fe4d625163b44
Caption: After Schedule on Carmen Harvey, the toasts stack without overlap: Shift scheduled. with Undo, then Carmen Harvey is now the lead technician.
**Words on screen (verbatim):**
- Toolbar "Fri, Dec 4" with "⚠ 1 conflict" chip; "Department" "OT".
- Shift popover: title "Kingsley Tree Farm", trash, "×"; "S2-15412 · 2024 Peterbilt 389"; "1XPXD49X5RD669444"; "TIME LOGGED" "0m logged / 1h 30m est." (with a gray progress bar); "SCHEDULED" "Fri, Dec 4, 2026"; "TIME" "11:00 AM" – "12:30 PM"; "TECHNICIAN" "CH Carmen Harvey"; "Work Order Lines" "1" and purple pill "Single line · Est. 1h 30m"; line row "1" "Replace - Mirror rever…" "0h / 1.5h" "Authorized" (blue outlined pill); color dropdown purple dot "Warranty"; "Notes"; "+ Add Note".
- Technician figures: Leah "7 / 11h"; Lisa "7 / 9h"; Louis "8 / 11h"; Carmen "7.5 / 9h"; Samantha "8 / 9h"; Scott Thomas "Not working" "1.5 / 0h · +1.5h".
- Left card S2-15412 still shows "ST Scott Thomas"; S2-15887 shows "SB Samantha Butler".
- Toasts bottom right, stacked top to bottom:
  1. green check, "Shift scheduled.", outlined "Undo" button, blue "×"
  2. green check, "Carmen Harvey is now the lead technician." (wraps to two lines), blue "×" (no Undo)
**Look:** Light mode. Two white toast cards with shadow, right-aligned, the second directly below the first with a small gap — no overlap. A new "Kingsley Tree Farm" "Replace - Mirror rever…" shift (purple/lavender) on Carmen's row 11 AM–12:30 PM, raised. Scott Thomas's row still has the "Kingsley Tree Farm ⚠" shift at 7 AM and his figure "1.5 / 0h · +1.5h" (orange).
**Differences from caption:** The left sidebar card for S2-15412 still shows "ST Scott Thomas" as lead after the toast says Carmen Harvey is now the lead technician. The second toast has no Undo. The popover is also open.

### 52. lead-tech-menu.dc.html — After: this build — blob 4f20f96295d8d8db1911eafa2e87b969
Caption: Board card ⋯ menu: Reassign lead technician.
**Words on screen (verbatim):**
- Board View. Column counts: "Unassigned" 28, "Carmen Harv…" 11, "Leah Mcfarla…" 10, "Lisa Morales" 10, "Louis Wilson" 10.
- Lisa Morales column (scrolled): "Lisa Morales" "$0.00" (card end); "S2-18417" "Northfield Wallboard Supply" "shop heavy" 0% "Lisa Morales" "$0.00"; "S2-18565" "Old Trail Fence Company" "10123073 · Cummin Power Generator DFEK-5865893" 21% "Lisa Morales" "$111,196.47"; "S2-16901" "Chilt…" (covered by menu).
- Menu on card S2-16901, items top to bottom:
  1. "Reassign lead technician" (person icon; highlighted)
  2. "Add technician" (person-plus icon)
  3. "Unassign" (red, red X)
  4. "Change color" (palette icon)
- Other columns' cards as entry 28.
**Look:** Light mode. Menu is a white card with shadow opening below-right of the ⋯ and overhanging the column edge, covering most of card S2-16901. S2-18417 has a blue stripe/tint, S2-18565 red, S2-16901 amber.
**Differences from caption:** The menu also lists "Add technician", red "Unassign" and "Change color". Column counts changed (Unassigned 28, Carmen Harvey 11) compared with entry 28.

### 53. lead-tech-pick.dc.html — After: this build — blob 916fafdcf0fa65391ed4420cf0b2eb3f
Caption: Pick the new lead.
**Words on screen (verbatim):**
- Dialog "Reassign lead technician"; close "×" (blue).
- Sub-title "S2-16901 · Chilton Site Rentals".
- Search field placeholder "Search technicians" (blue focus outline, magnifier icon).
- List (avatar initials, name, second line):
  - "CH" "Carmen Harvey" "11 open"
  - "LM" "Leah Mcfarland" "10 open"
  - "LM" "Lisa Morales" "Current · 10 open" — selected, pale blue background, blue check ✓
  - "LW" "Louis Wilson" "10 open"
  - "PG" "Patrick Guerra" "0 open"
  - "SB" "Samantha Butler" "11 open"
  - "ST" "Scott Thomas" "10 open"
- Button: "Cancel" (gray fill, white text) only.
- Behind: Board filtered by search "16901"; empty columns read "Drag a work order here to assign it"; counts Unassigned 0, Lisa Morales 1, Louis Wilson 0.
**Look:** Light mode, page dimmed. No confirm/save button — only Cancel. Current lead row highlighted with check.
**Differences from caption:** The list shows open counts per technician and marks the current lead "Current · 10 open"; the dialog has only a Cancel button (picking a name is the action).

### 54. lead-tech-shifts.dc.html — Production (main @ 5276bd9) — blob 6abdbce9c49de39ed3f42c1f29654d9d
Caption: Production asks to clear the old lead’s shifts: Keep or Clear only.
**Words on screen (verbatim):**
- Front dialog title (two lines): "Clear Lisa Morales's scheduled shifts?"; close "×" (blue).
- Body: "Lisa Morales has shifts scheduled for this whole work order. Clearing removes shifts that haven't started and ends one that's under way now. Shifts on individual lines and recorded time don't change."
- Buttons: "Cancel" (blue text), "Keep Shifts" (blue outlined), "Clear Shifts" (solid red).
- Behind it, dimmed: the "Reassign lead technician" dialog ("S2-16901 · Chilton Site Rentals", "Search technicians", "Carmen Harvey", … "Samantha Butler" "10 open", "Scott Thomas" "10 open", "Cancel").
- Board behind with counts "Unassigned" 30, "Louis Wilson" 10, "…orales" 10.
**Look:** Light mode, two stacked modals; the front one is white, the one behind is faded. Apostrophes in "Morales's", "haven't", "that's", "don't" appear as straight apostrophes (') in this font.
**Differences from caption:** Production also offers "Cancel" besides "Keep Shifts" and "Clear Shifts" (three buttons, not two).

### 55. lead-tech-shifts.dc.html — After: this build — blob 2291bbda4d6e6b49114942726b67a94f
Caption: Move upcoming shifts to Louis Wilson? Move Shifts, Keep Shifts, or clear instead.
**Words on screen (verbatim):**
- Front dialog title (two lines): "Move upcoming shifts to Louis Wilson?"; close "×" (blue).
- Body: "Lisa Morales has 1 upcoming shift on this work order."
- Red underlined link: "Clear shifts instead"
- Buttons left to right: "Cancel" (blue text), "Keep Shifts" (blue outlined), "Move Shifts" (solid blue).
- Behind, dimmed: "Reassign lead technician" dialog ("S2-16901 · Chilton Site Rentals", "Search technicians", "Carmen Harvey" "11 open", … "Samantha Butler" "11 open", "Scott Thomas" "10 open", "Cancel"); Board filtered "16901" (Unassigned 0, Louis Wilson 0, Lisa Morales 1; "Drag a work order here to assign it").
**Look:** Light mode, stacked modals. Primary action is blue "Move Shifts" at the far right; "Clear shifts instead" is a red text link under the body, left-aligned.
**Differences from caption:** A "Cancel" button is also present; "clear instead" is the link "Clear shifts instead" (lower-case "shifts").

### 56. lead-tech-toast.dc.html — After: this build — blob aa71e96740e193b7a1682cb43f1a0f2e
Caption: Board, after Move Shifts: S2-16901 sits in Louis Wilson’s column, with Moved 1 upcoming shift to Louis Wilson. above the lead card. Undo stays visible.
**Words on screen (verbatim):**
- Board filtered by "16901". Column headers/counts: "Unassigned" 0, "Carmen Harvey" 0, "Leah Mcfarland" 0, "Lisa Morales" 0, "Louis Wilson" 1, a cut-off 6th column ("Dra…"). Empty columns: "Drag a work order here to assign it".
- Card in Louis Wilson: "S2-16901" "Approved" (8, 6) "⋯" "Chilton Site Rentals" "8 · 2017 Freightliner 114sd" "30%" "Louis Wilson" "$26,508.83".
- Toasts bottom right, top to bottom:
  1. Solid green: check icon, "Moved 1 upcoming shift to Louis Wilson." and "Close" (no Undo, no ×).
  2. White card: green check in a pale green circle, bold "S2-16901 lead technician set to Louis Wilson" (no final period), "×" (gray) top right, and an outlined "Undo" button.
**Look:** Light mode. The two toasts use different styles (green bar vs white card). The green toast sits above the white lead toast, offset to the left; they do not overlap each other. The white toast overlaps the bottom-right minimap area. Card S2-16901 has an amber stripe/tint.
**Differences from caption:** The lead toast reads "S2-16901 lead technician set to Louis Wilson" (with an Undo button and ×); the "Moved…" toast has only "Close". The two toasts have different visual styles.

### 57. lead-tech-list.dc.html — After: this build — blob 362450a241829483dbdaa7cd9377f30b
Caption: List row ⋯ menu: Reassign lead technician.
**Words on screen (verbatim):**
- Work Orders List, search "16901". Headers: "On Site", "Status", "Number", "Customer" (▲), "Asset", "Unit", "VIN/Serial #", "Progress", "Service Advisor", "Lead Technician", "Clocked In", "Lines", "Maintenance Schedule", "Total Price".
- Row: "Approved" (8, 6) "S2-16901" "Chilton Site Rentals" "2017 Freightliner 114sd" "8" "1FVPG3DV6HHHM1551" "30%" "Jeffrey Heath" "Lisa Morales" "47" "$26,508.83" "⋯".
- Menu below the ⋯, top to bottom: "Reassign lead technician" (highlighted), "Add technician", "Unassign" (red, X icon), "Change color".
**Look:** Light mode. Row has amber stripe and pale yellow tint fading by about the Unit column. Menu is right-aligned under the ⋯.
**Differences from caption:** The menu also shows "Add technician", "Unassign" (red) and "Change color".

### 58. lead-tech-list.dc.html — After: this build — blob a4788159638b07a991c7038d70a21b06
Caption: Move upcoming shifts to Louis Wilson? Cancel, Keep Shifts or Move Shifts.
**Words on screen (verbatim):**
- Front dialog title (two lines): "Move upcoming shifts to Louis Wilson?"; close "×" (blue).
- Body: "Lisa Morales has 1 upcoming shift on the Schedule for this work order. Shifts that have started or ended stay with Lisa Morales."
- Buttons: "Cancel" (blue text), "Keep Shifts" (blue outlined), "Move Shifts" (solid blue).
- Behind, dimmed: "Reassign lead technician" dialog ("S2-16901 · Chilton Site Rentals", "Search technicians", "Carmen Harvey" "11 open", "Samantha Butler" "11 open", "Scott Thomas" "10 open", "Cancel"); List filtered "16901" with row S2-16901 (… "47" "$26,508.83" "Jul 29,") and total "$26,508.83".
**Look:** Light mode, stacked modals over the List.
**Differences from caption:** This List version has NO "Clear shifts instead" link, and its body text differs from the Board version (entry 55): "…1 upcoming shift on the Schedule for this work order. Shifts that have started or ended stay with Lisa Morales." vs Board "…1 upcoming shift on this work order." + "Clear shifts instead".

### 59. lead-tech-list.dc.html — After: this build — blob 4df56319b5c4cec74f4fd16d1d63002c
Caption: After Move Shifts: Lead technician changed, then Moved 1 upcoming shift to Louis Wilson.
**Words on screen (verbatim):**
- List filtered "16901"; row S2-16901 now shows Lead Technician "Louis Wilson" (… "Jeffrey Heath" "Louis Wilson" "47" "$26,508.83" "⋯"); total "$26,508.83".
- Toasts bottom right, stacked top to bottom (both solid green):
  1. check icon, "Lead technician changed." — "Close"
  2. check icon, "Moved 1 upcoming shift to Louis Wilson." (wraps) — "Close"
**Look:** Light mode. Two green toasts, same width, stacked with a small gap, no overlap. Neither has an Undo button. Row keeps its amber stripe/tint and shows ⋯.
**Differences from caption:** No Undo is offered on the List (both toasts only have "Close"), unlike the Board's white lead toast with Undo (entry 56). The List lead toast text is "Lead technician changed." whereas the Board's is "S2-16901 lead technician set to Louis Wilson".

### 60. lead-tech-unassign.dc.html — After: this build — blob 0d6ae3bd287a19fe48b50cc9a6f8fbe8
Caption: List row ⋯ menu: Unassign, on S2-16901, whose lead Lisa Morales has an upcoming shift.
**Words on screen (verbatim):** List filtered "16901"; row S2-16901 (Lead Technician "Lisa Morales", "47", "$26,508.83", "⋯"). Menu top to bottom: "Reassign lead technician", "Add technician", "Unassign" (red; this item highlighted with a pale red/pink background), "Change color".
**Look:** Light mode. Hover state of "Unassign" is a pale pink band. Row amber stripe/tint.
**Differences from caption:** Nothing on screen shows that Lisa Morales has an upcoming shift (that is only stated in the caption).

### 61. lead-tech-unassign.dc.html — After: this build — blob ef348063fd05528c2214fb4ca9feb711
Caption: Unassign asks Board View’s question: Clear Lisa Morales’s scheduled shifts? Cancel, Keep Shifts or Clear Shifts.
**Words on screen (verbatim):**
- Dialog title (two lines): "Clear Lisa Morales’s scheduled shifts?" (curly ’); close "×" (blue).
- Body: "Lisa Morales has shifts scheduled for this whole work order. Clearing removes shifts that haven’t started and ends one that’s under way now. Shifts on individual lines and recorded time don’t change." (curly ’ throughout)
- Buttons: "Cancel" (blue text), "Keep Shifts" (blue outlined), "Clear Shifts" (solid red).
- Behind (dimmed): List row S2-16901 (Lead "Lisa Morales", "47", "$26,508.83", "Jul 29,") and total "$26,508.83".
**Look:** Light mode, single modal over the dimmed List.
**Differences from caption:** Same words as the production Board dialog (entry 54) except the apostrophes: here curly (’) — Morales’s, haven’t, that’s, don’t — while entry 54 (production) shows straight ('). Verified by side-by-side zoom.

### 62. lead-tech-move-lead.dc.html — After: this build — blob 83b6943d965f84b9098c41f476e754d7
Caption: S2-15576’s shift, booked on Carmen Harvey, dragged onto Leah Mcfarland, the work order’s lead.
**Words on screen (verbatim):**
- Schedule Day "Fri, Dec 4". Department row: "SERVICE" "2h unassigned" with a gray-bordered shift "Bear Creek Tree Services" "E13015" (9 AM–11 AM).
- Figures: Leah "5 / 11h"; Lisa "7 / 9h"; Louis "8 / 11h"; Carmen "8 / 9h"; Samantha "5 / 9h"; Scott Thomas "Not working" "0 / 0h".
- Dragged ghost card on Leah's row: "Stonebridge Landscapes" "ST-20" "10:30 AM - 12:30 PM" (faded) inside a dashed blue drop outline (10 AM–12 PM).
- Other shifts as entry 42, Carmen's row: "North Range Brush Control" (orange), "Merrimack Valley Transport" "A1109B".
- Left card S2-15576 "LM Leah Mcfarland".
**Look:** Light mode. Drag in progress: blue dashed rectangle marks the drop slot; the ghost card is semi-transparent white. Carmen's row no longer shows the Stonebridge shift (it is being dragged).
**Differences from caption:** none.

### 63. lead-tech-move-lead.dc.html — After: this build — blob 58e2342b6262f5fa17350d64259148df
Caption: Reassign shift confirms the new time only: Cancel or Reassign. Nothing is asked about the lead.
**Words on screen (verbatim):**
- Dialog title "Reassign shift"; close "×" (gray).
- Sub-title "S2-15576 · Stonebridge Landscapes".
- Question: "Move this shift to **Leah Mcfarland** on **Fri, Dec 4**?"
- Note (gray): "The shift’s time changes from **10:00 AM – 12:00 PM** to **10:30 AM – 12:30 PM**." (times bold)
- Buttons: "Cancel" (white outlined, dark text), "Reassign" (solid blue).
- Behind: Carmen's row shows "Stonebridge Landscapes" "ST-20" (gray-bordered) at 10 AM–12 PM.
**Look:** Light mode, page dimmed. The Cancel button here is a dark-text outlined button (other dialogs in this package show Cancel as blue text).
**Differences from caption:** The dialog also states the time change "10:00 AM – 12:00 PM to 10:30 AM – 12:30 PM".

### 64. lead-tech-reassign-shift.dc.html — After: this build — blob 624b9ae6a349d3744df50adfdfce7a66
Caption: North Range Brush Control, lead Scott Thomas, dragged onto Louis Wilson: Reassign shift, with Reassign also makes Louis Wilson the work order’s lead technician. Cancel, Reassign shift only or Reassign.
**Words on screen (verbatim):**
- Dialog title "Reassign shift"; close "×" (gray).
- Sub-title "S2-15824 · North Range Brush Control".
- Question: "Move this shift to **Louis Wilson** on **Fri, Dec 4**?"
- Note 1 (gray): "The shift’s time changes from **6:00 AM – 10:00 AM** to **5:45 AM – 9:45 AM**."
- Note 2 (gray): "Reassign also makes Louis Wilson the work order’s lead technician."
- Buttons: "Cancel" (blue text), "Reassign shift only" (blue outlined), "Reassign" (solid blue).
- Behind: "Fri, Dec 4"; "SERVICE" "2h unassigned" with "Bear Creek Tree Services" "E13015"; Carmen's row still shows "North Range Brush Control" (orange) and "Stonebridge Landscapes" "ST-20"; figures Leah "5 / 11h", Lisa "7 / 9h", Louis "8 / 11h", Carmen "8 / 9h", Samantha "5 / 9h", Scott "0 / 0h"; left card S2-15824 "ST Scott Thomas".
**Look:** Light mode, dimmed page. The time grid behind is shifted right compared with entry 63 (6 AM label at about x=588 instead of 532; the grid has an extra margin, likely an earlier-time slot).
**Differences from caption:** The dialog also states the time change "6:00 AM – 10:00 AM to 5:45 AM – 9:45 AM".

### 65. lead-tech-reassign-shift.dc.html — After: this build — blob 39eef2567ecdc06b7b3f026eaa043be3
Caption: Week view: the Valley Cross Fence Co. series banner dragged onto Carmen Harvey opens Reassign series: Move this recurring job to Carmen Harvey? Every day moves with it. Cancel, Reassign shift only or Reassign.
**Words on screen (verbatim):**
- Dialog title "Reassign series"; close "×" (gray).
- Sub-title "S2-15887 · Valley Cross Fence Co."
- Question: "Move this recurring job to **Carmen Harvey**?"
- Note 1 (gray): "Every day of this job moves with it, including days outside this week. The days themselves do not change."
- Note 2 (gray): "Reassign also makes Carmen Harvey the work order’s lead technician."
- Buttons: "Cancel" (blue text), "Reassign shift only" (blue outlined), "Reassign" (solid blue).
- Behind: Week view, toolbar "Dec 7 – 13, 2026", "Week" selected; day headers "Monday Dec 7", "Tuesday Dec 8", "Wednesday Dec 9", "Thursday Dec 10", "Friday Dec 11", "Saturday Dec 12", "Sunday Dec 13" (each with a small capacity bar); mini calendar 10 selected.
- Technician weekly figures: Leah Mcfarland "0 / 64h"; Lisa Morales "0 / 45h"; Louis Wilson "0 / 64h"; Carmen Harvey "0 / 45h"; Samantha Butler "17.5 / 45h"; Scott Thomas "7 / 48h".
- Series banner on Samantha's row (Mon–Tue): "‹" "Valley Cross Fence Co." "3 Lines" "Week 2 of 2".
- Scott Thomas Monday: "Bear Creek Tree Ser…" "E08015" (orange), "Bear Creek Tree Ser…" "H9725" (pink), "Green County Scho…" (teal), "+3 more".
- "School" event bar at the bottom.
- Left card S2-15887 "SB Samantha Butler".
**Look:** Light mode, dimmed page; dialog centered.
**Differences from caption:** On screen the note reads "Every day of this job moves with it, including days outside this week. The days themselves do not change." (caption shortens to "Every day moves with it"). The button is "Reassign shift only" even though the dialog is about a series. A second note "Reassign also makes Carmen Harvey the work order’s lead technician." is present.

### 66. lead-tech-locked.dc.html — New, no before exists — blob 0b71b4f57d055d29f5dcd5b36838695a
Caption: List row ⋯ menu on Invoiced S2-9473: the lead items and Add technician are locked, Invoiced · can’t be reassigned.
**Words on screen (verbatim):**
- Work Orders List, tab "All" selected; search box contains "9473" with a clear (⊗) icon; filters "Status", "Assigned to me", "Asset on Site", "From maintenance"; "Create Work Order" button below the tabs.
- Column headers: "On Site", "Status", "Number", "Customer ▲", "Asset", "Unit", "VIN/Serial #", "Progress", "Service Advisor", "Lead Technician", "Clocked In", "Lines", "Maint…" (cut off).
- One row: pin icon (pink), "Invoiced" (green outlined chip), "S2-9473", "Algonquin Passenger Transport", "Cummins", "LAKE LOUISE PUMPHOUSE/WATER TREATMENT PLANT", "B190512631" (copy icon), "53%" (blue badge), "Jeffrey Heath", "Lisa Morales".
- Dark tooltip above the ⋯: "Invoiced · can’t be reassigned".
- Open menu, in order: "Reassign lead technician" (gray, disabled look), "Add technician" (gray, disabled look), "Unassign" (lighter gray, disabled look), "Change color" (normal black, enabled).
**Look:** Light mode. The first three menu items are grayed; only "Change color" is in normal dark text. The tooltip covers the Clocked In / Lines cells of the row. The row has no colour stripe visible.
**Differences from caption:** Caption says "the lead items and Add technician are locked"; on screen "Unassign" is also grayed out. "Change color" stays enabled (not mentioned in caption).

### 67. add-tech-window.dc.html — New, no before exists — blob 6d7bd242d1d94ededa87aac97871181c
Caption: Card ⋯ menu: Add technician.
**Words on screen (verbatim):**
- Board view, tab "Work Orders" selected; toolbar "Search", "Assigned to me", "Technician ⌄", "Asset on Site ⌄", "From maintenance", "Create Work Order".
- Columns with counts: "Unassigned" 28, "Carmen Harv…" 11, "Leah Mcfarla…" 10, "Lisa Morales" 9, "Louis Wilson" 11, a sixth column cut off ("Pa…"/"Dra…" placeholder).
- Card menu open on S2-19303 (Louis Wilson column), in order: "Reassign lead technician", "Add technician" (hover-highlighted gray), "Unassign" (red, with red ×), "Change color".
- Cards visible include S2-19112 "Bear Creek Aggregate Transport" "253017 · 2023 FORD F-550" 21% $5,042.83; S2-19298 "Bear Creek Tree Services" "E15002 · 2016 Freightliner 114sd" 6% "Carmen Harvey" $19,019.66; S2-16973 27% $758.54; S2-19311 19% $1,196.64; S2-19031 77% $2,029.95; S2-19247 0% $260.98; S2-18676 0% $1,968.13; S2-18794 82% $10,758.93; S2-19341 21% $1,432.83; S2-18546 14% $521.94; S2-18283 150% $6,897.72; S2-18275 71% $35,869.59; S2-18221 0% $516.20; S2-19267 "Capital Region Property Care" "2023 XCMG XD140VT" 0% $0.00; S2-16934 85% $16,844.16; S2-18980 "E13015 · 2014 FREIGHTLINER 114SD" 0% $13,757.39; S2-19172 "Lake Erie Seed Co." "17 · 2013 HINO XJC740 / XFC740" 109% $3,900.22; S2-18093 "Highway 41 Recovery" "HT879 · 2006 Kenworth T8 Series" 0% $1,043.89; S2-18744 "E08010 · 2008 Freightliner M2" "Louis Wilson" "$1(…)" (cut off by minimap).
- All cards show status "Approved".
**Look:** Light mode. Cards carry a coloured left stripe with a matching faded tint (gray, orange, teal, amber, purple, red, blue). Red and blue round count badges sit on the Approved chip. A minimap (scroll thumbnails) sits at the bottom right over the last column.
**Differences from caption:** none

### 68. add-tech-window.dc.html — New, no before exists — blob d3719a936f1c367d7ea2d2455a84dcf2
Caption: Lead and On all lines rows are disabled. Everyone else can be checked.
**Words on screen (verbatim):**
- Dialog title "Add technician"; close "×" (blue).
- Sub-title "S2-19303 · Bear Creek Tree Services".
- Search field (blue focus border) with placeholder "Search technicians".
- Technician rows (avatar initials, name, second line), in order:
  - "CH" "Carmen Harvey" / "11 open"
  - "LM" "Leah Mcfarland" / "On all lines" (gray)
  - "LM" "Lisa Morales" / "On all lines" (gray)
  - "LW" "Louis Wilson" / "Lead" (gray)
  - "PG" "Patrick Guerra" / "0 open"
  - "SB" "Samantha Butler" / "On all lines" (gray)
  - "ST" "Scott Thomas" / "10 open"
- Buttons: "Cancel" (solid gray), "Add Technicians" (pale blue, looks disabled).
- Behind: Board; S2-19303 card now shows "E13015 · 2014 FREIGHTLINER 114SD" 36% "Louis Wilson" "$1,422.44".
**Look:** Light mode, dimmed board. Disabled rows have gray names and gray second lines; enabled rows have black names. No checkboxes are drawn; the selection is shown with a tick on the right when chosen (see 69).
**Differences from caption:** none (the disabled rows are Lead and the three "On all lines" technicians).

### 69. add-tech-confirm.dc.html — New, no before exists — blob 1ea7b272f3c2571c49b97dca9b9b436b
Caption: Two checked. The button reads Add 2 Technicians.
**Words on screen (verbatim):**
- Same dialog as entry 68: "Add technician", "S2-19303 · Bear Creek Tree Services", "Search technicians".
- "Carmen Harvey" / "11 open" — selected (light blue row background, blue ✓ on the right).
- "Leah Mcfarland" / "On all lines", "Lisa Morales" / "On all lines", "Louis Wilson" / "Lead", "Patrick Guerra" / "0 open", "Samantha Butler" / "On all lines".
- "Scott Thomas" / "10 open" — selected (light blue row, blue ✓).
- Buttons: "Cancel" (gray), "Add 2 Technicians" (solid blue, enabled).
**Look:** Light mode. Search field is no longer focused (gray border). Selected rows are tinted light blue with a check mark at the right edge.
**Differences from caption:** none

### 70. add-tech-confirm.dc.html — New, no before exists — blob ae73fc40fbb38bb8aeff18f1392cc28b
Caption: One save: Added Carmen Harvey and Scott Thomas to 2 lines.
**Words on screen (verbatim):**
- Green toast, bottom right, with a check-circle icon: "Added Carmen Harvey and Scott Thomas to 2 lines." and "Close".
- Board behind unchanged from entry 67 (column counts Unassigned 28, Carmen 11, Leah 10, Lisa 9, Louis 11); S2-19303 "E13015 · 2014 FREIGHTLINER 114SD" 36% $1,422.44.
**Look:** Light mode. The toast wraps onto two lines and sits over the bottom of the Lisa Morales and Louis Wilson columns. No Undo on the toast.
**Differences from caption:** none

### 71. add-tech-list-states.dc.html — New, no before exists — blob 069e97ccfabc98ec21f4b93206727f53
Caption: While technicians load, the list shows a spinner. Shown by holding the request in the test browser.
**Words on screen (verbatim):**
- Dialog "Add technician", "S2-19303 · Bear Creek Tree Services", search field "Search technicians" (blue focus border).
- A small spinner in the list area (no text).
- Buttons: "Cancel" (gray), "Add Technicians" (pale blue, disabled look).
- Behind: column counts now "Unassigned" 30, "Carmen Harv…" 10, "Leah Mcfarla…" 10, "Lisa Morales" 10, "Louis Wilson" 10; Lisa's fourth card is "S2-16901" "Chilton Site Rentals" "8 · 2017 Freightliner 114sd" 30% "$26,508.83" with badges 8 and 6.
**Look:** Light mode, dimmed board; the dialog is shorter because the list is empty while loading.
**Differences from caption:** none. Note: the board's column counts and Lisa Morales's fourth card differ from entries 67–70 (different demo data state).

### 72. add-tech-list-states.dc.html — New, no before exists — blob 8110e84ed754c6ed27410e1322990ea0
Caption: A search with no match: No technicians match “zzz”.
**Words on screen (verbatim):**
- Dialog "Add technician", "S2-19303 · Bear Creek Tree Services"; search field contains "zzz".
- Message (gray, centered): "No technicians match “zzz”" (curly quotes, no full stop).
- Buttons: "Cancel" (gray), "Add Technicians" (pale blue, disabled look).
**Look:** Light mode, dimmed board (same counts as entry 71).
**Differences from caption:** none

### 73. add-tech-list-states.dc.html — New, no before exists — blob 8509f779259824d0a3d1597d7c92f9f9
Caption: No technician to offer: No technicians to assign. Shown by returning an empty list in the test browser.
**Words on screen (verbatim):**
- Dialog "Add technician", "S2-19303 · Bear Creek Tree Services"; search field placeholder "Search technicians" (blue focus border).
- Message (gray, centered): "No technicians to assign."
- Buttons: "Cancel" (gray), "Add Technicians" (pale blue, disabled look).
**Look:** Light mode, dimmed board (same counts as entry 71). The search field is still shown even though there is nobody to list.
**Differences from caption:** none

### 74. add-tech-errors.dc.html — New, no before exists — blob d4caf15ec566b36e54e5feecd276a905
Caption: Technicians fail to load: Couldn’t load technicians. with Retry, beside the standard error toast. Shown by failing the request in the test browser.
**Words on screen (verbatim):**
- Dialog "Add technician", "S2-19303 · Bear Creek Tree Services"; search field "Search technicians".
- Message (gray): "Couldn’t load technicians."
- Outlined blue button "Retry".
- Buttons: "Cancel" (gray), "Add Technicians" (pale blue, disabled look).
- Red toast bottom right with warning-triangle icon: "Oooops! An error occurred" and "Close"; a small red counter badge "2" at the toast's top-left corner.
**Look:** Light mode, dimmed board (same counts as entry 71). The red toast is the app's standard error toast.
**Differences from caption:** The toast shows a counter "2" (two errors stacked), not mentioned in the caption. The toast text itself is "Oooops! An error occurred" (four o's, no full stop).

### 75. add-tech-errors.dc.html — New, no before exists — blob 12c73f08341b31185e28cb67d455a5f7
Caption: S2-18980 has no open lines: This work order has no open lines to add a technician to. Nothing changes.
**Words on screen (verbatim):**
- Green toast bottom right with a check-circle icon: "This work order has no open lines to add a technician to." and "Close".
- Board behind (counts Unassigned 30, Carmen 10, Leah 10, Lisa 10, Louis 10); S2-18980 card in the Carmen column: "Bear Creek Tree Services", "E13015 · 2014 FREIGHTLINER 114SD", 0%, "Carmen Harvey", "$13,757.39". No dialog is open.
**Look:** Light mode. The message uses the green success toast style (check icon), not an error or info style.
**Differences from caption:** The screen does not show which card was used (no menu or dialog visible); S2-18980 is named only by the caption. The message appears as a green success-style toast.

### 76. schedule-fixes-hours.dc.html — Production (main @ 5276bd9) — blob b174fb0ec0594731a3b558918b525a24
Caption: Technician rows show working hours only.
**Words on screen (verbatim):**
- Schedule Day view; mini calendar "November 2026" with 27 selected (26 lightly highlighted); toolbar "Today", "Fri, Nov 27", "Day" (selected), "Week", "Month".
- "Department" header with an "OT" badge; "SERVICE" group row.
- Technician rows (name / role / hours): "Leah Mcfarland" "HD Technician" "6:00 AM – 5:00 PM"; "Lisa Morales" "HD Shop Foreman" "6:00 AM – 3:00 PM"; "Louis Wilson" "Heavy Duty Technician" "6:00 AM – 5:00 PM"; "Carmen Harvey" "HD Technician" "6:00 AM – 3:00 PM"; "Samantha Butler" "HD Apprentice" "8:00 AM – 5:00 PM"; "Scott Thomas" "Foreman" "Not working"; "Patrick Guerra" "Apprentice" "6:00 AM – 3:00 PM"; "Kathryn Tucker" (cut off).
- Shifts: "Bear Creek Tree Services" "H20008" (Leah, 7–10 AM); "Peace Country Freight Lines" (Lisa, 6–8 AM); "Chilton Site Rentals" "8" (Lisa, 10 AM–1 PM, amber); "Bridgewater Contracting" (Louis, 1–4 PM); "North Range Brush Control" (Carmen, 6–10 AM); "Pacific Crest Paving" (Samantha, 9 AM–12 PM).
- Event: "School" "6:00 AM – 7:00 AM" "Week 6 of 9".
- Sidebar: "Search work orders", "Filters"; cards "S2-15412" "1 line · 0h / 1.5h Est." "Kingsley Tree Farm" "2024 Peterbilt 389" "CH Carmen Harvey"; "S2-15576" "4 lines · 0.7h / 2.7h Est." "Stonebridge Landscapes" "ST-20" "2023 Ford F-550" "HF Haley Fuller"; "S2-15824" "11 lines · 38h / 43.8h Est." "North Range Brush Control" "Jlg 400S" "ST Scott Thomas"; "S2-15887" "3 lines · 0h / 20.5h Est." "Valley Cross Fence Co." "2004 INTERNATIONAL 7400" "LM Lisa Morales".
**Look:** Light mode. Technician rows have three text lines (name, role, working hours) and no booked/available figure. Shift blocks are light blue except Chilton (amber).
**Differences from caption:** none

### 77. schedule-fixes-hours.dc.html — After: this build — blob 8b429dfa1dec7f45ccde273601491795
Caption: Each row adds booked / available hours. Over-booked reads orange: Scott Thomas 1.5 / 0h, +1.5h.
**Words on screen (verbatim):**
- Day view "Fri, Dec 4"; mini calendar "December 2026" with 4 selected, 3 highlighted; toolbar chip "⚠ 1 conflict" (amber).
- "Department" header with "OT" badge.
- Technician rows with a fourth line: Leah Mcfarland "7 / 11h"; Lisa Morales "7 / 9h"; Louis Wilson "8 / 11h"; Carmen Harvey "6 / 9h"; Samantha Butler "8 / 9h"; Scott Thomas "Not working" then "1.5 / 0h · +1.5h" (orange).
- Shifts: Leah — "Bear Creek Tree Services" "H20008", "Stonebridge Landscapes" "ST-20" "4 Lines" (white block, dark border), "Old Trail Fence Company" "10123073" (red); Lisa — "Peace Country Freight Lines", "Bear Creek Tree Services" "H19026" (teal), "Chilton Site Rentals" "8" (amber); Louis — "Highway 41 Recovery" "HT879" (slate), "Old Trail Fence Company" "10126730" (purple), "Bridgewater Contracting"; Carmen — "North Range Brush Control" (red), "Merrimack Valley Transport" "A1109B" (brown); Samantha — "Pacific Crest Paving" (cyan), "Keller Construction" "Motorhome" (pink), "Valley Cross Fence Co." "3 Lines" with "›" (slate banner); Scott — "Kingsley Tree Farm" with ⚠ icon, "Replace - Mirror rever…" (purple).
- Toast (white, green check circle): "Scott Thomas is now the lead technician." with blue "×".
- Sidebar: S2-15412 "Kingsley Tree Farm" "2024 Peterbilt 389" (no technician line); S2-15576 "LM Leah Mcfarland"; S2-15824 "ST Scott Thomas"; S2-15887 "SB Samantha Butler"; "S2-16174" "1 line" "Pacific Crest Paving" (cut off).
- "School" event "6:00 AM – 6:00 AM" (partly cut off at bottom).
**Look:** Light mode. The over-booked figure is orange, with a middle dot "·" before "+1.5h". Shift blocks carry many tints (blue, teal, amber, red, slate, purple, brown, cyan, pink).
**Differences from caption:** Caption writes "1.5 / 0h, +1.5h" with a comma; screen shows "1.5 / 0h · +1.5h" (middle dot). The S2-15412 sidebar card shows no technician although the toast says Scott Thomas is now the lead.

### 78. schedule-fixes-capacity.dc.html — After: this build — blob 30670b5ada63d27d2df20853f2849d50
Caption: Capacity tooltip, Monday: 7h assigned / 99h capacity, Scott 7h / 12h, the same as his row.
**Words on screen (verbatim):**
- Day view "Mon, Dec 7"; mini calendar 7 selected.
- Tooltip (white card under the Department capacity bar): "Monday, Dec 7" / "7h assigned / 99h capacity" / divider / "Scott" "7h / 12h".
- "Department" header has no OT badge here.
- Rows: Leah "HD Technician" "6:00 AM – 5:00 PM" "0 / 11h"; Lisa "0 / 9h"; Louis "0 / 11h"; Carmen "0 / 9h"; Samantha "8:00 AM – 5:00 PM" "0 / 9h"; Scott Thomas "Foreman" "6:00 AM – 6:00 PM" "7 / 12h".
- Scott's shifts: "North Rang…" (orange), "Green Coun…" (teal), "Rockland Tr…" (pink), "Bear Creek …" "E08015" (orange), "Merrimack …" "A1312B" (teal), "Bear Creek Tree Services" "H9725" (pink).
- Sidebar: S2-15412 (no technician line), S2-15576 "LM Leah Mcfarland", S2-15824 "ST Scott Thomas", S2-15887 (no technician line), "S2-16174" "1 line" "Pacific Crest Paving" "2023 XCMG XE55U".
- "School" event row at bottom.
**Look:** Light mode. The tooltip lists only technicians with booked time (only Scott).
**Differences from caption:** none. Note: no "OT" badge on the Department header in this shot.

### 79. schedule-fixes-capacity.dc.html — After: this build — blob 750ceaa5ebe336cd7c7485dc39444956
Caption: Capacity card, same moment: 7h assigned / 99h capacity, Scott T. 7h / 12h. Shifts only; the School event does not count.
**Words on screen (verbatim):**
- Card (modal, close ×): "Monday, Dec 7" / "7h assigned / 99h capacity" / progress bar / "7% utilized" / "TECHNICIANS (11)".
- Rows: "Kathryn" "0h / 11h"; "Leah" "0h / 11h"; "Lisa" "0h / 9h"; "Louis" "0h / 11h"; "Maria" "0h / 9h"; "Patrick" "0h / 9h"; "Samantha" "0h / 9h"; "Scott M." "0h / 9h"; "Scott T." "7h / 12h".
- Behind: same Day view as entry 78.
**Look:** Light mode, dimmed page. Names are first names only, with a last initial where two share a first name.
**Differences from caption:** The card heading says "TECHNICIANS (11)" but only 9 rows are visible (no Carmen row and one more missing); the list may scroll. The words "Shifts only; the School event does not count" are not on screen.

### 80. schedule-fixes-over.dc.html — Production (main @ 5276bd9) — blob 4c8dd05f17a316580bae32a918e5d63f
Caption: No Start Time. Hours stop at what is left: + is disabled.
**Words on screen (verbatim):**
- Week view "Nov 30 – Dec 6, 2026"; "Week" selected; day headers "Monday Nov 30", "Tuesday Dec 1", "Wednesday Dec 2", "Thursday Dec 3", "Friday Dec 4", "Saturday Dec 5", "Sunday Dec 6", each with an "OT" badge and capacity bar.
- Drop window: "S2-15576 · Stonebridge Landscapes" / "Leah Mcfarland"; tabs "Entire work order" (selected), "Choose lines"; "Hours" with "−" "2h" "+" (+ grayed); summary "1 shift · 2h" / "Dec 1 to Dec 1 · Mon–Sat, per tech hours" with ⌄; buttons "Cancel", "Create 1 shift".
- Technician rows show name and role only (no hours lines).
- Scott Thomas Monday: "Bear C…" "E0801…", "Bear Creek Tree Ser…" "H9725", "Green County Scho…", "+3 more".
- Event "School" "6:00 AM – 7:00 AM" "Week 7 of 9".
- Sidebar: S2-15412 "CH Carmen Harvey"; S2-15576 "HF Haley Fuller"; S2-15824 "ST Scott Thomas"; S2-15887 "LM Lisa Morales".
**Look:** Light mode. No Start Time field in the window. The "+" button is light gray (disabled).
**Differences from caption:** none

### 81. schedule-fixes-over.dc.html — After: this build — blob 73dfcfa05760cad2eb049ff1c769d74e
Caption: Hours + can go past: 0.5h over what’s left to schedule.
**Words on screen (verbatim):**
- Week view "Dec 7 – 13, 2026"; day headers "Monday Dec 7" … "Sunday Dec 13" (no OT badges); mini calendar 10 selected.
- Drop window: "S2-15576 · Stonebridge Landscapes" / "Leah Mcfarland"; tabs "Entire work order", "Choose lines"; "Start Time" "6:00 AM" (dropdown); "Hours" "−" "2.5h" "+" (+ dark, enabled); helper text "0.5h over what’s left to schedule"; summary "1 shift · 2.5h" / "Dec 8 to Dec 8 · Mon–Sat, per tech hours"; buttons "Cancel", "Create 1 shift".
- Rows with weekly figures: Leah "0 / 64h"; Lisa "0 / 45h"; Louis "0 / 64h"; Carmen "0 / 45h"; Samantha "17.5 / 45h"; Scott "7 / 48h".
- Scott Monday: "Bear Creek Tree Ser…" "E08015", "Bear Creek Tree Ser…" "H9725", "Green County Scho…", "+3 more"; partial banner "Val…" "3 Li…" "We…" with "‹" on Samantha's row.
**Look:** Light mode. The over-amount helper is gray text, not red or orange.
**Differences from caption:** none

### 82. schedule-fixes-carry.dc.html — After: this build — blob 5532dd7745461662c37f0246c04353d4
Caption: Dropped at 2 PM: Start Time 2:00 PM, shifts across working days.
**Words on screen (verbatim):**
- Day view "Fri, Dec 4".
- Drop window: "S2-15887 · Valley Cross Fence Co." / "Samantha Butler"; tabs "Entire work order", "Choose lines"; "Start Time" "2:00 PM"; checkbox (unticked) "Book it all on this day (past the end of the day)"; "Schedule" dropdown "Full estimate (20.5h)"; summary "3 shifts · 20.5h" / "Dec 4 to Dec 8 · Mon, Tue, Fri, per tech hours"; buttons "Cancel", "Create 3 shifts".
- Rows: Leah "7 / 11h", Lisa "7 / 9h", Louis "8 / 11h", Carmen "6 / 9h", Samantha "5 / 9h", Scott "Not working" "0 / 0h".
**Look:** Light mode, dimmed page; the window is wider than the 2h windows and has no Hours stepper (Schedule dropdown instead).
**Differences from caption:** none. Note: the summary lists the days as "Mon, Tue, Fri".

### 83. schedule-fixes-carry.dc.html — After: this build — blob 38a224236bde69db78321e35f4f674bb
Caption: The first shift starts at 2 PM Friday. Toasts stack without overlap.
**Words on screen (verbatim):**
- Shift drawer: "Valley Cross Fence Co." (trash icon, ×); "S2-15887 · 2004 INTERNATIONAL 7400"; "1HTWGADR34J094639"; "TIME LOGGED" "0m logged / 20h 30m est."; "SCHEDULED" "Fri, Dec 4, 2026"; "TIME" "02:00 PM" – "05:00 PM"; "Part of a 2-week job · Week 1 of 2"; "TECHNICIAN" "SB Samantha Butler"; "Work Order Lines" "3" with chip "3 lines · Est. 20h 30m"; lines "1 Replace - Rear main s…" "0h / 18h" "Authorized"; "2 Replace - Front crank…" "0h / 2.5h" "Authorized"; "3 Quality control check …" "0h / —" "Authorized"; status dropdown "● On hold"; "Notes"; "+ Add Note".
- Toast 1 (white): "Series scheduled." with outlined "Undo" button and blue "×".
- Toast 2 (white, below): "Samantha Butler is now the lead technician." with blue "×".
- Rows: Samantha "8 / 9h"; banner "Valley Cross Fence Co." "3 Lines" "›" on her row from 2 PM.
**Look:** Light mode. Two toasts stack at the bottom right with a gap, not overlapping. Drawer covers the middle of the grid.
**Differences from caption:** The first toast reads "Series scheduled." (not mentioned in caption).

### 84. schedule-fixes-carry-mon.dc.html — After: this build — blob 9cd0445be41edb4f746b8cef3332c4b6
Caption: The rest carries to Monday, the next working day.
**Words on screen (verbatim):**
- Day view "Mon, Dec 7"; mini calendar 7 selected.
- Rows: Leah "0 / 11h"; Lisa "0 / 9h"; Louis "0 / 11h"; Carmen "0 / 9h"; Samantha Butler "8:00 AM – 5:00 PM" "9 / 9h"; Scott Thomas "6:00 AM – 6:00 PM" "7 / 12h".
- Samantha's row: banner "‹" "Valley Cross Fence Co." "3 Lines" "›" from 8 AM to the right edge.
- Scott's row: "North Rang…", "Green Coun…", "Rockland Tr…", "Bear Creek …" "E08015", "Merrimack …" "A1312B", "Bear Creek Tree Services" "H9725".
- Sidebar S2-15887 "SB Samantha Butler".
**Look:** Light mode. The banner is slate gray with arrows at both ends meaning it continues from the previous day and to the next.
**Differences from caption:** none

### 85. schedule-fixes-more.dc.html — Production (main @ 5276bd9) — blob 3a273f8f351fac856e53f6c257c7c667
Caption: Rows in +N more can’t be dragged out.
**Words on screen (verbatim):**
- Week view "Nov 30 – Dec 6, 2026" (days with "OT" badges); mini calendar 3 selected.
- Scott Thomas Monday: "Bear Creek Tree Ser…" "E08015" (blue), "Bear Creek Tree Ser…" "H9725" (pink), "Green County Scho…" (teal), "+3 more".
- Open "+3 more" popover: "S2-18659 · Merrimack Valley Tr…" (teal), "S2-15824 · North Range Brush …" (blue), "S2-18224 · Rockland Truck Lines" (pink).
- "School" event row behind the popover.
**Look:** Light mode. The popover lists the hidden shifts as one-line chips with coloured left borders. Nothing shows that a drag is blocked; the screenshot is static.
**Differences from caption:** The "can’t be dragged out" behaviour is not visible on screen.

### 86. schedule-fixes-more.dc.html — After: this build — blob 96328bad6c0b1e5a548edcf894abde98
Caption: Drag a shift out of +N more.
**Words on screen (verbatim):**
- Week view "Dec 7 – 13, 2026" (no OT badges); mini calendar 10 selected.
- Rows: Leah "0 / 64h"; Lisa "0 / 45h"; Louis "0 / 64h"; Carmen "0 / 45h"; Samantha "17.5 / 45h"; Scott "7 / 48h".
- Samantha Monday: banner "‹" "Valley Cross Fence Co." "3 Lines" "Week 2 of 2".
- Scott Monday: "Bear Creek Tree Ser…" "E08015", "Bear Creek Tree Ser…" "H9725", "Green County Scho…", "+3 more".
- Drag in progress: a faded chip "Rockland Truck Lines" inside a dashed blue drop outline over Scott's Tuesday cell.
**Look:** Light mode. The drop target is a dashed blue rectangle with a pale blue fill; the dragged chip is semi-transparent pink text.
**Differences from caption:** none

### 87. schedule-fixes-more-after.dc.html — After: this build — blob efdf70e24425ab85ed16a82b4d389275
Caption: Dropped on Tuesday. Toast: Shift moved to Tue, Dec 8.
**Words on screen (verbatim):**
- Same week as entry 86. Scott Tuesday now shows "Rockland Truck Lines" (pink chip). Scott Monday shows "+2 more" (was "+3 more").
- Toast (white, green check circle): "Shift moved to Tue, Dec 8." with outlined "Undo" button and blue "×".
- Scott still "7 / 48h".
**Look:** Light mode. Toast at bottom right.
**Differences from caption:** none

### 88. schedule-fixes-note-typing.dc.html — After: this build — blob dcfaebde54dbc8df3b306d8250769ec3
Caption: A long note on the Bear Creek Tree Services shift (E08015): the field scrolls and Save and discard stay pinned under it.
**Words on screen (verbatim):**
- Shift drawer: "Bear Creek Tree Services" (trash, ×); "S2-18508 · E08015 · 2008 Freightliner M2"; "1FVHC7CV98HZ89377"; "SCHEDULED" "Mon, Dec 7, 2026"; "TIME" "10:00 AM" – "11:00 AM"; "TECHNICIAN" "ST Scott Thomas"; "Work Order Lines" "0" with chip "0 lines"; "No work-order lines are covered by this shift."; colour dropdown "● Sublet" (orange dot); "Notes".
- Note field (blue focus border, scrolled down, top line partly cut): "Check the hitch for wear and send photos." / "Customer approved up to 2 hours of diagnosis." / "Parts are on the shelf marked E08015." / "Leave the trailer in bay 3 when done."
- Under the field: two icon buttons, outlined "×" (discard) and solid blue "✓" (save). No text labels.
- Behind: week Dec 7 – 13, 2026, Scott "7 / 48h", "+2 more".
**Look:** Light mode. The note field has a resize grip at the bottom right. The save/discard buttons sit in a footer bar below the field, separated by a line.
**Differences from caption:** Save and discard are icon-only buttons (✓ and ×); the words "Save" and "discard" do not appear on screen.

### 89. schedule-fixes-note.dc.html — Production (main @ 5276bd9) — blob 24e43a24f06c6156599e55d1e9c9b1d3
Caption: Production: the saved note on the open card.
**Words on screen (verbatim):**
- Shift drawer (cropped image 800x520): "Chilton Site Rentals" (trash, ×); "S2-16901 · 8 · 2017 Freightliner 114sd"; "1FVPG3DV6HHHM1551"; "SCHEDULED" "Fri, Nov 27, 2026"; "TIME" "10:00 AM" – "01:00 PM"; "TECHNICIAN" "LM Lisa Morales"; "Work Order Lines" "0" with amber chip "0 lines"; "No work-order lines are covered by this shift."; colour dropdown "● Amber" (amber dot); "Notes"; saved note row "Customer drops the trailer at 7." with pencil and trash icons.
- Behind (left): "Leah Mcfarland" "HD Technician" "6:00 AM – 5:00 PM"; "Lisa Morales" "HD Shop Foreman" "6:00 AM – 3:00 PM"; "Louis Wilson" "Heavy Duty Techn…"; "Carmen Harvey"; "Samantha Butler" "HD Apprentice" "8:00 AM – 5:00 P…"; "Scott Thomas". Grid shows "Chilton Site Rentals" "8", "Kingsley Tree…" "Replace - Mirro…", "…Paving".
**Look:** Light mode. Cropped screenshot. The saved note shows on one line in a bordered box. The colour dropdown shows a colour name ("Amber").
**Differences from caption:** The production shot is a different shift (Chilton Site Rentals, S2-16901, Fri Nov 27) from the after shot in entry 90 (Bear Creek Tree Services, S2-18508). The colour list label here is "Amber" (a plain colour name) while the after shots show named statuses (e.g. "Sublet").

### 90. schedule-fixes-note.dc.html — After: this build — blob 6d52bcd909eea61c35b04627dd036941
Caption: The same shift: the saved note shows on the open card right away, with Note saved.
**Words on screen (verbatim):**
- Shift drawer as in entry 88 (S2-18508, Mon, Dec 7, 2026, 10:00 AM – 11:00 AM, Scott Thomas, "0 lines", "No work-order lines are covered by this shift.", "● Sublet", "Notes").
- Saved note box, seven lines: "Customer drops the trailer at 7." / "Keys are in the lockbox by the side door." / "Call before starting: 555-0142." / "Check the hitch for wear and send photos." / "Customer approved up to 2 hours of diagnosis." / "Parts are on the shelf marked E08015." / "Leave the trailer in bay 3 when done." with pencil and trash icons.
- Toast (white, green check): "Note saved." with outlined "Undo" button and blue "×".
**Look:** Light mode. The full note shows wrapped line by line inside the box; the edit and delete icons are vertically centred on the right.
**Differences from caption:** "The same shift" is the same as entry 88's shift, not the production shift shown in entry 89.

### 91. schedule-fixes-nothing-free.dc.html — New, no before exists — blob d78b1f20cd73e80e8bcd633941e65b1d
Caption: Week view, dropped on Scott Thomas’s fully booked Monday: Nothing is free that day. Starts Tue, Dec 8.
**Words on screen (verbatim):**
- Week view "Dec 7 – 13, 2026"; mini calendar 10 selected.
- Drop window: "S2-15412 · Kingsley Tree Farm" / "Scott Thomas"; no tabs; "Start Time" "6:00 AM"; helper text "Nothing is free that day. Starts Tue, Dec 8."; "Hours" "−" "1.5h" "+"; summary "1 shift · 1.5h" / "Dec 8 to Dec 8 · Mon–Thu, per tech hours"; buttons "Cancel", "Create 1 shift".
- Rows: Leah "0 / 64h"; Lisa "0 / 45h"; Louis "0 / 64h"; Carmen "0 / 45h"; Samantha "0 / 45h"; Scott "12 / 48h".
- Scott Monday: "Bear Creek Tree Ser…" "E08015", "Bear Creek Tree Ser…" "H9725", "Green County Scho…", "+6 more".
**Look:** Light mode, dimmed page. The helper text is gray. This window has no "Entire work order / Choose lines" tabs (single-line work order).
**Differences from caption:** none. Note: the day range reads "Mon–Thu" here while other windows read "Mon–Sat".

### 92. schedule-fixes-figures.dc.html — New, no before exists — blob d30bc612759bb4bb2e8bf22c08328f3f
Caption: With no business hours set, technicians with no working hours show booked only: Leah Mcfarland 5h, Louis Wilson 8h.
**Words on screen (verbatim):**
- Day view "Fri, Dec 4"; time header runs "AM" (cut off), "4 AM", "5 AM", "6 AM" … "11 PM".
- Rows: Leah Mcfarland "HD Technician" "5h" (no working-hours line); Lisa Morales "HD Shop Foreman" "6:00 AM – 3:00 PM" "7 / 9h"; Louis Wilson "Heavy Duty Technician" "8h" (no working-hours line); Carmen Harvey "6:00 AM – 3:00 PM" "6 / 9h"; Samantha Butler "8:00 AM – 5:00 PM" "5 / 9h"; Scott Thomas "Foreman" "Not working" "0 / 0h"; Patrick Guerra "Apprentice" "6:00 AM – 3:00 PM".
- Shifts (narrow, truncated): "Bear Creek Tree Servi…" "H20008", "Old Trail Fen…" "10123073"; "Peace Countr…", "Bear Creek T…" "H19026", "Chilton Site Rentals" "8"; "Highway 41 Recovery" "HT879", "Old Trail Fen…" "10126730", "Bridgewater Contracti…"; "North Range Brush Control", "Merrimack V…" "A1109B"; "Pacific Crest Paving", "Keller Constr…" "Motorhome".
- Event "School" "6:00 AM – 6:00 AM" "Week 7 of 9".
**Look:** Light mode. The grid spans the whole day so blocks are narrow and truncated with "…". Grid columns are not shaded for off-hours.
**Differences from caption:** none

### 93. schedule-fixes-figures.dc.html — New, no before exists — blob 20eb47a587f656a4a827b60c2a6360a8
Caption: Time booked to the Service department with no technician: 2h unassigned. It never adds to a technician’s figure.
**Words on screen (verbatim):**
- Day view "Fri, Dec 4".
- Department row: "SERVICE" / "2h unassigned"; block in that row 9–11 AM "Bear Creek Tree Services" "E13015" (white, dark border).
- Rows: Leah "6:00 AM – 5:00 PM" "5 / 11h"; Lisa "7 / 9h"; Louis "8 / 11h"; Carmen "8 / 9h"; Samantha "5 / 9h"; Scott "Not working" "0 / 0h".
- Shifts: Leah "Bear Creek Tree Services" "H20008", "Old Trail Fence Company" "10123073"; Lisa "Peace Country Freight Lines", "Bear Creek Tree Services" "H19026", "Chilton Site Rentals" "8"; Louis "Highway 41 Recovery" "HT879", "Old Trail Fence Company" "10126730", "Bridgewater Contracting"; Carmen "North Range Brush Control", "Stonebridge Landscapes" "ST-20" (white), "Merrimack Valley Transport" "A1109B"; Samantha "Pacific Crest Paving", "Keller Construction" "Motorhome".
**Look:** Light mode. The SERVICE row is taller to hold the unassigned block. Blocks with no colour are white with a dark gray left border.
**Differences from caption:** "It never adds to a technician’s figure" is not on screen (behaviour claim).

### 94. outside-module-menu.dc.html — Production (main @ 5276bd9) — blob 3e35ba1b0f1d0432ea7ca689b3d4a479 (.jpg)
Caption: The ShopHub and AccountingHub icon tiles on the old pale blue.
**Words on screen (verbatim):**
- Header: "ShopHub ⌄", "Dashboard", "Work Orders" (selected pill), "Schedule", "Customers".
- Open module menu:
  - Wrench icon tile, "ShopHub" with blue "✓" (row highlighted light gray), sub-text "Work orders, schedule, customers, parts and shop reporting."
  - Bank icon tile, "AccountingHub" with a blue "New" pill, sub-text "Invoicing, A/R and A/P, banking, fixed assets, the general ledger."
  - Divider, then footer "Switch module" with a key chip "⌘M".
- Behind: Board view, tab "All", "Search"; cards "S2-1496…" "Ackerman Road Construction" "2009 Freightliner M2" 0% "$1,102.24"; "Paid" card "Algonquin Passenger Transport" "Saskechewan Crossing" 96% "Carmen Harvey" "$6,191.92"; column count "224"; column "CL C…"; "S2-16674" "Bear Creek" "JWILK RENTA…" "Christian Leb…"; "S2-6088 🔒" "Paid"; "S2-7628 🔒" "Paid"; "S2-16252".
**Look:** Light mode, zoomed crop (1440x840). Icon tiles are pale blue; sampled colour RGB(233, 246, 255).
**Differences from caption:** none

### 95. outside-module-menu.dc.html — After: this build — blob 0e371844ae47ceb55f782a295c304ad6 (.jpg)
Caption: The icon tiles draw a step deeper. The menu is the same on every screen, AccountingHub included.
**Words on screen (verbatim):**
- Same menu text as entry 94: "ShopHub" ✓ / "Work orders, schedule, customers, parts and shop reporting."; "AccountingHub" "New" / "Invoicing, A/R and A/P, banking, fixed assets, the general ledger."; "Switch module" "⌘M".
- Header "ShopHub ⌄", "Dashboard", "Work Orders", "Schedule", "Customers"; page behind shows only "All" and "Search" (board content not loaded/visible).
**Look:** Light mode, zoomed crop. Icon tiles are a slightly deeper blue; sampled RGB(221, 238, 254) versus RGB(233, 246, 255) in production. Menu row highlight and key chip colours unchanged.
**Differences from caption:** "The menu is the same on every screen, AccountingHub included" cannot be seen in this single shot (only a ShopHub Work Orders screen is shown). The page behind is empty, unlike entry 94.

### 96. outside-explore.dc.html — Production (main @ 5276bd9) — blob f23006eee92b3faf59a228d937de2bfb (.jpg)
Caption: The selected item in the side menu (Dashboard) on the old pale blue.
**Words on screen (verbatim):**
- Side menu: "OVERVIEW" "Dashboard" (selected); "SALES" "Customers", "Invoices", "Payments", "Deposits"; "PURCHASES" "Vendors", "Bills"; "BANKING" "Transactions", "Reconciliations".
- Page "Dashboard"; tiles "CASH ON HAND" "$10,435.20"; "ACCOUNTS PAYABLE" "$18,477.00" "6 overdue · $852.00"; "NET INCOME (THIS MONTH)" "$34,243.00" (green) "revenue $34,779.00 · expenses $536.00".
- Chart card "Revenue, profit & cash" "REVENUE" "$34,779" "NET" "$34,243"; bars for "Jun", "Jul", "Aug".
- Card "Revenue mix": "Labor" "$38,490.00" "89.6%"; "Parts" "$640.00" "1.5%"; "Other" "$3,849.00" "9.0%".
**Look:** Light mode; the whole page is drawn as a tilted marketing-style picture (perspective, drop shadow) of 1672x912. Selected "Dashboard" item has a pale blue background; sampled RGB(233, 246, 255). Bars: light blue/green/orange for Jun and Jul, solid blue/green/orange for Aug.
**Differences from caption:** none. Note: the Revenue mix amounts add up to $42,979.00, which is not the $34,779 revenue shown beside it.

### 97. outside-explore.dc.html — After: this build — blob e3f263970801031de23f5022c06e2af4 (.jpg)
Caption: The selected item draws a step deeper.
**Words on screen (verbatim):**
- Identical text to entry 96 (side menu, "Dashboard", all tile and chart figures).
**Look:** Same tilted picture. Selected "Dashboard" background is a slightly deeper blue; sampled RGB(221, 238, 254) versus RGB(233, 246, 255) in production. Everything else unchanged.
**Differences from caption:** none

### 98. outside-sync-chip.dc.html — Production (main @ 5276bd9) — blob 38bda190e81e33d6621f560ec2419115
Caption: The Won’t sync to ShopView chip on the old light gray.
**Words on screen (verbatim):**
- "‹ Back to bills" (blue link).
- Page title "New bill" followed by a gray chip with an info icon: "Won't sync to ShopView".
- Side menu partly visible: "OVERVIEW", "Dashboard".
**Look:** Light mode, a thin strip (1240x172). Chip background sampled about RGB(240, 241, 246).
**Differences from caption:** On screen the apostrophe in "Won't" is straight ('), the caption uses a curly one (’).

### 99. outside-sync-chip.dc.html — After: this build — blob 6ad7b302bcaa2b0b42dfa5f4c67fc7f2
Caption: The chip’s gray background draws a step deeper.
**Words on screen (verbatim):**
- Same as entry 98: "‹ Back to bills", "New bill", chip "Won't sync to ShopView" (straight apostrophe), "OVERVIEW", "Dashboard".
**Look:** Light mode strip. Chip background sampled about RGB(235, 236, 241), slightly deeper than RGB(240, 241, 246) in production.
**Differences from caption:** none

### 100. dark-mode-list.dc.html — After: this build, dark mode — blob 53b036508df5c4a8a4f0751cca66808e
Caption: List with colors.
**Words on screen (verbatim):**
- Work Orders List, tab "Work Orders"; toolbar "Search", "Assigned to me", "Asset on Site ⌄", "From maintenance", "Create Work Order".
- Column headers: (unlabeled sort column with "▾") "On Site", "Status", "Number", "Customer", "Asset", "Unit", "VIN/Serial #", "Progress", "Service Advisor", "Lead Technician", "Clocked In", then an unlabeled column of numbers (Lines).
- Rows: "S2-18763" "Bear Creek Tree Services" "2019 Ford F-250" "L19092" "1FT7W2B60KEF06914" "0%" "Jeffrey Heath" "Unassigned" "2"; "S2-18148" (badges 4, 1) "Bear Creek Tree Services" "2014 FREIGHTLINER 114SD" "E13015" "1FVHG3DV1EHFM7462" "1%" "Jean Smith" "Unassigned" "10"; "S2-19335" "In Progress" (bold row) "Edson Milk Transport" "CW" "-" "STAND-BY REQUEST" "2211%" (red) "Jean Smith" "Carmen Harvey" "Carmen Harvey" "1"; "S2-16218" (1, 4) "Merrimack Valley Transport" "2011 Freightliner Coronado" "A1109B" "1FVPGNDVXBDBB4602" "83%" "Jeffrey Heath" "Carmen Harvey" "30"; "S2-19139" "Redmond Wrecking" "2019 TROUT RIVER INDUSTRIES" "15041" "2S9PA6363KW134517" "0%" "Jeffrey Heath" "Carmen Harvey" "6"; "S2-18538" (1) "Stonebridge Landscapes" "2023 Ford F-550" "ST-25" "1FD0X5HT5PEE01396" "0%" "Michael Ross" "Carmen Harvey" "3"; "S2-19276" (6, 8) "Youngblood Freight" "ISUZU" "197898" "197898" "49%" "Jean Smith" "Unassigned" "12"; "S2-19112" (5) "Bear Creek Aggregate Transport" "2023 FORD F-550" "253017" "1FDUF5HN5PDA07439" "21%" "Jeffrey Heath" "Unassigned" "15"; "S2-19267" "Capital Region Property Care" "2023 XCMG XD140VT" "-" "XUG01407CPJE03004" "0%" "Jean Smith" "Lisa Morales" "1"; "S2-18519" "Chilton Site Rentals" "2014 Freightliner 114sd" "7" "1FVPG3DV4EHFP3565" "67%" "Jeffrey Heath" "Unassigned" "18"; "S2-18093" (2, 8) "Highway 41 Recovery" "2006 Kenworth T8 Series" "HT879" "3BKDL40XX6F986599" "0%" "Susan Flores" "Lisa Morales" "4"; "S2-18745" (4) "Keller Ranch Services" "2022 International" "711" "3HAEUMMP6NL291280" "52%" "Jeffrey Heath" "Lisa Morales" "16"; "S2-15887" (1, 2) "Valley Cross Fence Co." "2004 INTERNATIONAL 7400" "-" "1HTWGADR34J094639" "0%" "Jeffrey Heath" "Samantha Butler" "4"; one more row cut off at the bottom.
- All status chips "Approved" except "In Progress".
**Look:** Dark mode (near-black background, light text). First seven rows have a tan left stripe (sampled RGB(201, 169, 139)) and a dark brown row tint (RGB(44, 35, 28)); the next rows have a gray stripe (RGB(154, 163, 178)) with a dark slate tint (RGB(38, 42, 49)). On-site pins are dark red (off site) or green (on site). Progress badges are blue/gray; 2211% is red.
**Differences from caption:** none

### 101. dark-mode-list.dc.html — After: this build, dark mode — blob 84454e5ddae5970402f9f02ffce51778
Caption: Change color open.
**Words on screen (verbatim):**
- Dialog title "Change color" (blue ×); sub-title "S2-18148".
- Body: "Pick a color. Drag a color by its handle into the order your shop reads them in: sorting work orders by color follows it."
- List (each with a drag handle ⠿ and coloured dot), in order: "Rush" (red), "Waiting on approval" (blue), "Ready for pickup" (teal), "Waiting on parts" (yellow), "Warranty" (purple), "Sublet" (orange), "Fleet" (pink), "On hold" (gray), "Road call" (tan, selected, blue border, ✓), "Comeback" (cyan), then "No color" (empty circle, no handle) with "always last".
- Link "Reset Order".
- Buttons "Cancel" (gray), "Save" (light blue).
- Behind: dark List as in entry 100.
**Look:** Dark mode. Dialog is dark gray with darker rows; the selected row has a blue outline. The No color row is on a dotted/dimmer background with no handle.
**Differences from caption:** none. Note: this order (Rush first, "Comeback" in tenth place, no "Light Blue") differs from the light-mode Change color list in earlier entries (Waiting on approval first, Light Blue in tenth place); the presence of "Reset Order" shows the order was changed from the default.

### 102. dark-mode-board.dc.html — After: this build, dark mode — blob 8be3b96e43ea093cf7500d697fcee46a
Caption: Board with colors and the ⋯ menu.
**Words on screen (verbatim):**
- Board view, tab "Work Orders"; toolbar "Search", "Assigned to me", "Technician ⌄", "Asset on Site ⌄", "From maintenance", "Create Work Order".
- Columns: "Unassigned" 28, "CH Carmen Harv…" 11, "LM Leah Mcfarla…" 10, "LM Lisa Morales" 9, "LW Louis Wilson" 11, sixth cut off ("Dra…").
- Card menu open on S2-19112 (Unassigned), in order: "Assign lead technician", "Add technician", "Change color".
- Cards and figures as in entry 67 (e.g. S2-19112 "253017" "$5,042.83"; S2-19298 "$19,019.66"; S2-19031 "$2,029.95"; S2-19267 "Capital Region Property Care" "$0.00"; S2-18744 "$1(…)").
**Look:** Dark mode. Cards are dark gray with coloured left stripes and a faint matching tint (gray, amber, purple, teal, red, blue, orange, yellow). Count badges red/blue. Minimap at bottom right.
**Differences from caption:** none

### 103. dark-mode-board.dc.html — After: this build, dark mode — blob 80c9a4245277769918122cb939570cff
Caption: Tech View with colors.
**Words on screen (verbatim):**
- Tech View (person icon selected in the view switcher). Column headers: (collapse ⌄) "Status", "Waiting On Parts", "Number", "Customer", "Unit", "Asset", "Progress", "Service Advisor", "Clocked In", "Lines", "Assi…" (cut off).
- Group row: "⌄" "Unassigned" "28".
- Rows (drag handle ⠿, status, waiting on parts, number, customer, unit, asset, progress, advisor, clocked in, lines, avatars): "Approved" "1 Part Waiting" "S2-19112" "Bear Creek Aggregate Transport" "253017" "2023 FORD F-550" "21%" "JH Jeffrey Heath" "15"; "S2-19247" "—" "M23003" "2023 FORD F-550" "0%" "JS Jean Smith" "2" "MP"; "S2-18283" "E10024" "2010 Peterbilt 367" "150%" "Jean Smith" "3"; "S2-16934" "E08023" "2008 Freightliner M2" "85%" "Jean Smith" "46"; "S2-19336" "E15002" "2016 Freightliner 114sd" "0%" "Unassigned" "6" "KT"; "S2-18148" "E13015" "2014 FREIGHTLINER 114SD" "1%" "Jean Smith" "10"; "S2-18763" "L19092" "2019 Ford F-250" "0%" "Jeffrey Heath" "2"; "S2-18868" "E10024" "2010 Peterbilt 367" "62%" "Jean Smith" "40"; "S2-19030" "In Progress" (bold row) "M16001" "2016 RAM 5500" "883%" "Jean Smith" "Maria Prince" "21"; "S2-19140" "Ready For Review" (yellow chip) "-" "2025 FORD F-550" "97%" "Jean Smith" "2" "KT"; "S2-18519" "Chilton Site Rentals" "7" "2014 Freightliner 114sd" "67%" "Jeffrey Heath" "18"; "S2-18433" (12, 54) "Eastern Plains Ag Products" "Closed Top Bus" "2007 Alexander Dennis Limited Closed Top…" "42%" "Jean Smith" "37"; "S2-19292" "Edson Milk Transport" "-" "CW" "100%" "Jean Smith" "1" "CH"; a further row "S2-18262" "Fertile Valley Irrigation" "73" "2025 PETERBILT 567" (cut off).
**Look:** Dark mode. Each row has a coloured left stripe and a dark tint of the same hue (gray, orange, teal, yellow, pink, tan, red, purple). Avatar stacks at the far right are cut off.
**Differences from caption:** none. Note: S2-19030's progress reads "883%" here (other shots showed different values for this work order).

### 104. dark-mode-schedule.dc.html — After: this build, dark mode — blob 803877b74f86184eff5bba7d272acba2
Caption: Schedule with synced colors.
**Words on screen (verbatim):**
- Day view "Fri, Nov 27"; mini calendar "November 2026" 27 selected; "Department" with "OT" badge; "SERVICE".
- Rows: Leah "6:00 AM – 5:00 PM" "3 / 11h"; Lisa "6:00 AM – 3:00 PM" "2 / 9h"; Louis "6:00 AM – 5:00 PM" "6 / 11h"; Carmen "6:00 AM – 3:00 PM" "5.5 / 9h"; Samantha "8:00 AM – 5:00 PM" "6 / 9h"; Scott "Not working" "0 / 0h".
- Shifts: "Bear Creek Tree Services" "H20008" (Leah, navy); "Peace Country Freight Lines" (Lisa, navy); "Chilton Site Rentals" "8" (Louis, dark red), "Bridgewater Contracting" (Louis, navy); "North Range Brush Control" (Carmen, dark orange/brown), "Kingsley Tree Farm" "Replace - Mirror rever…" (Carmen, dark purple); "Pacific Crest Paving" (Samantha, navy), "Valley Cross Fence Co." "3 Lines" "›" (Samantha, slate).
- Sidebar: S2-15412 "CH Carmen Harvey"; S2-15576 "HF Haley Fuller"; S2-15824 "ST Scott Thomas"; S2-15887 "LM Lisa Morales".
- "School" event row at the bottom.
**Look:** Dark mode. Shift blocks use dark tints with a bright left border of the same hue.
**Differences from caption:** none. Note: Chilton Site Rentals sits on Louis Wilson's row here and is dark red; in entry 106 it is dark amber.

### 105. dark-mode-schedule.dc.html — After: this build, dark mode — blob 622ecdd82f31976899736a2f6be811ce
Caption: View options with Sync colors on.
**Words on screen (verbatim):**
- Panel "VIEW OPTIONS": "Business Hours", "Tech Hours", "Capacity Planning", "Events", "Show Saturday", "Show Sunday" — all toggles on (blue); divider; "Sync colors with work orders" toggle on, helper text "Changing a color on the schedule or on a work order updates the other."
- Behind: same Day view as entry 104.
**Look:** Dark mode. The panel is dark gray with white labels and blue toggles; it covers the 12 PM–2 PM columns.
**Differences from caption:** none

### 106. dark-mode-schedule.dc.html — After: this build, dark mode — blob 98ccf1a3adb804c5606569b3684d8adf
Caption: Over-booked row in the warning tone: Scott Thomas 1.5 / 0h, +1.5h.
**Words on screen (verbatim):**
- Day view "Fri, Nov 27"; chip "⚠ 1 conflict" (amber outline); "Department" "OT".
- Rows: Leah "5 / 11h"; Lisa "2 / 9h"; Louis "6 / 11h"; Carmen "4 / 9h"; Samantha "6 / 9h"; Scott Thomas "Foreman" "Not working" "1.5 / 0h · +1.5h" (amber/orange).
- Shifts: Leah "Bear Creek Tree Services" "H20008", "Stonebridge Landscapes" "ST-20" "4 Lines" (dark gray, light border); Lisa "Peace Country Freight Lines"; Louis "Chilton Site Rentals" "8" (dark amber), "Bridgewater Contracting"; Carmen "North Range Brush Control"; Samantha "Pacific Crest Paving", "Valley Cross Fence Co." "3 Lines" "›"; Scott "Kingsley Tree Farm" ⚠ "Replace - Mirror rever…" (dark gray, light border).
- Sidebar: S2-15412 "CH Carmen Harvey".
**Look:** Dark mode. Over-booked text sampled RGB(227, 157, 59) (amber-orange). Blocks with no colour are dark gray with a light gray border.
**Differences from caption:** Caption writes "1.5 / 0h, +1.5h" with a comma; screen shows "1.5 / 0h · +1.5h". The S2-15412 (Kingsley Tree Farm) sidebar card still shows Carmen Harvey while the shift is on Scott Thomas's row.

## Coverage

- Images listed in the JSON: **106** entries.
- Distinct blob files referenced: **104** (blob `0dfae15f…` is used by entries 1 and 22; blob `bf3f06cb…` by entries 4 and 10). Each of the 106 entries has its own section above.
- Byte-identical files (different names, same image): `db2c8888…` = `4066050c…` (entries 41 and 46); `06295e30…` = `8809a126…` (entries 39 and 45).
- Images transcribed: **106 of 106** entries (all 104 distinct files opened with the Read tool; small text checked with zoomed crops).
- Images that failed to open: **0**.
- Nothing was skipped. No real person's email address appears in this file.

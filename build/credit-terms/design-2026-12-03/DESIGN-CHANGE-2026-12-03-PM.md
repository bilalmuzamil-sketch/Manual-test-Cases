# Credit Terms design — change found 3 Dec 2026 (afternoon)

Canvas "Default Credit Terms" (https://claude.ai/artifact/2erYxWz2ffDNcoXzEfu6wf) moved from version 1796276064-42b2 to **1796303444-b88a**.
sha256 against our 23 Oct copy (`../design-2026-10-23/files/project/`): **changed** Default.dc.html, Empty.dc.html, Main.dc.html,
NewTerm.dc.html (saved to `files/project/`, read in full by diff); **unchanged** Inactive, Invoice, NewCustomer, OverCredit, Vendor boards,
canvas.json, the design-system css/json and all 25 shots (the 4 Inter fonts, not in our 23 Oct copy, were fetched to `files/` for rendering).

What changed (every changed line):
1. Every board: the Due on Receipt info icon's text is now "Payment is due on the invoice date. You can charge the invoice to the customer's
   account instead of taking payment." (was "…, but you can create the invoice without taking payment."), and Main page 1 figure 2 draws that
   tooltip and its caption with the new words (answer 1).
2. Empty board figure 3: no table and no column headings, only the line "No inactive terms"; caption "With nothing inactive there is no table
   and no column headings, only the line "No inactive terms" (S1, empty Inactive tab)." (answer 2).
3. Default board figure 5 caption: "Invoices already created keep their term and due date. Nothing is sent to QuickBooks by the move itself;
   each moved customer's next invoice sync updates its QuickBooks term (S8-R6)." (answer 11).
4. NewTerm board: only the Due on Receipt icon text (item 1); its validation caption still says "No sentence shows while a field is invalid."
   and "Errors show only after a field is touched or Create is pressed" (answers 3 and 4 chose the PRD; not fixed in the canvas).

Pictures re-rendered from the new boards into `images/` (62, same names as `../design-2026-10-23/images/`) with `render_v12.js` (our render.js
with the icon-font cache replaced by live font loading; log `render/render-log.json`). Pixel comparison (`cmp.js`): three pictures changed —
ct-p1-02-info-tooltip-due-on-receipt.png, ct-p4-03-a-new-shop-inactive-tab-empty.png, ct-p2-05-moved.png (each read in full); every other drawn
picture differs only by 20 pixels in one header icon (font loading), not a design change. Cases that attach the three changed pictures:
ct-p1-02 → 723877, 723878 · ct-p4-03 → 723887, 724095, 724164 · ct-p2-05 → 723972, 723974, 724159.
- The unchanged re-renders (59 pictures identical to the 23 Oct set but for a 20-pixel icon-font difference) and the working canvas copy project-full/ were moved out of the repo (duplicates of design-2026-10-23); only the 3 redrawn pictures are kept here.

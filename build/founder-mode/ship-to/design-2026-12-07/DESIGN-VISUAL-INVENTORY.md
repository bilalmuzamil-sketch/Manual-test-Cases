# Ship To design visual inventory (7 Dec 2026)

Built by hand from the 120 pictures (the boards are screenshot frames with empty scripts, so `design_visual_inventory.py` has nothing to
render; same situation as Bill To, 9 Nov 2026). Sources: `work/transcript.md` (every picture), `files/project/about-tokens.dc.html`
(colours and exact strings). Every row is COVERED by a design case (ST-D-nn in `../DRAFTS-DESIGN-2026-12-07.json`) or classified.
Unclassified rows: **0**. Unsent design questions: **2** (Q-B1, Q-B2; the coordinator sends).

## A. Screens and states (checklist line 1)

| Row | Screen / state | Board, figure | What it looks like | Class |
|---|---|---|---|---|
| A01 | Customer page card with default | customer-page 2 | bold "Ship To" after IBS; "name · street · city, Province postal" (full province name); blue "Change" (#2276DA) after last word; wraps over 3 lines | COVERED ST-D-01; line count SPEC-CONFLICT Q-B2, held ST-D-77 |
| A02 | Customer page, no default | rd-customer 2 | card unchanged, no Ship To line | COVERED ST-D-02 |
| A03 | Customer page, no Customers C&E | customer-change 3 | line shows, no Change, no card edit icon | COVERED ST-D-03 |
| A04 | "Ship To" window | customer-change 1, 2 | title, blue X, help line above field, field, Cancel grey / Save blue; list opens below, runs past window bottom | COVERED ST-D-04, ST-D-05 |
| A05 | New Customer | customer-new 2 | Ship To after Bill Invoices To, before Notes; no help line | COVERED ST-D-06 |
| A06 | New Customer > Add Address, US | customer-new 3 | Country starts "United States" | COVERED ST-D-78 |
| A07 | Edit Customer | customer-edit 2 | Ship To between Bill Invoices To and Sales Representative; grey help line | COVERED ST-D-07 |
| A08 | Edit Customer list open | customer-list 1 | opens upward; customer row + "This customer"; saved A to Z; check, light-blue band, blue text; pencils; divider; "+ Add Address" | COVERED ST-D-08 |
| A09 | Suggestions under Name | customer-other 1, wo-other 1 | "FROM OTHER CUSTOMERS" grey caps; bold line 1, " · name" normal; grey line 2 "street, city, ST · Tax: ..." | COVERED ST-D-10, ST-D-35 |
| A10 | After pick | customer-other 2, wo-other 2 | grey "Copied from **X**. Edit anything; X won't change." under Name; fields filled incl. tax | COVERED ST-D-11, ST-D-35 |
| A11 | Held copy in list | customer-other 3 | listed last before divider | COVERED ST-D-12 (SETTLED S04) |
| A12 | Counter Sale Edit Customer | customer-counter 1 | Ship To greyed "This customer", help line still shown | COVERED ST-D-09 |
| A13 | Add Address empty | address-add 1 | Name *, Address 1 * +, City * / ZIP *, State * / Country, Contact Phone, Taxes; Cancel grey, Save blue | COVERED ST-D-13 |
| A14 | Address 2 shown, State search | address-fields 1 | Address 2 with grey x; "alb" → "Alberta" | COVERED ST-D-13, ST-D-14 |
| A15 | Country list | address-fields 2 | Canada (checked), United States, divider, A to Z; opens upward above the window | COVERED ST-D-14 |
| A16 | Taxes list | address-tax 1, 2 | "Default Tax Settings" first (blue), taxes A to Z "name (rate%)" | COVERED ST-D-15 |
| A17 | Taxes disabled | address-tax 3 | greyed "Default Tax Settings" | COVERED ST-D-16 |
| A18 | Used-before hint | address-tax-notes 1 | small grey line under Taxes | COVERED ST-D-17 |
| A19 | Required errors | address-errors 1 | red border, red label, red round "!" (not on State), red "Required" | COVERED ST-D-18 |
| A20 | Postal / ZIP errors | address-errors 2, 3 | red field + "Enter a valid postal code" / "Enter a valid ZIP code" | COVERED ST-D-19, ST-D-20 |
| A21 | Duplicate | address-errors 4 | red Address 1 + "Already saved as ..." | COVERED ST-D-21 |
| A22 | Own-address step | address-own 1 | title stays "Add Address"; Keep This Address grey, Use This Customer blue | COVERED ST-D-22 |
| A23 | Close confirmation | address-close 1 | "Confirmation" heading (larger), text, Cancel grey, Close blue | COVERED ST-D-23, ST-D-05 |
| A24 | Edit Address saved | address-edit 1 | solid red Delete (#C10015, white text) bottom left; Cancel/Save right | COVERED ST-D-24 |
| A25 | Delete confirmation | address-edit 2 | Cancel grey, Delete red | COVERED ST-D-25 |
| A26 | Edit Address one-off | address-edit-oneoff 1 | no Delete, no checkbox | COVERED ST-D-26 |
| A27 | Open-documents step | address-open-docs 1, 2 | text, bullets, grey "Invoiced documents never change.", Just The Saved Address grey / Update All blue; limited: grey notes, no Update All | COVERED ST-D-27, ST-D-28 |
| A28 | Phone 390 px | address-phone 1 | list inside screen; one-column form; Cancel above Save full width | COVERED ST-D-29 |
| A29 | WO card | wo-card 1, 2 | Bill To then Ship To; small grey labels; grey smaller hint "street, city" | COVERED ST-D-30 |
| A30 | WO card This customer | wo-oneoff 1, rd-wo 2, wo-change-customer 1 | no hint line | COVERED ST-D-31 |
| A31 | WO card view-only | wo-card 3 | read-only card style, Ship To plain text; Bill To hidden | COVERED ST-D-39 |
| A32 | WO list | wo-list 1 | 320 px, wider than card, opens upward over Lines | COVERED ST-D-32, ST-D-73 |
| A33 | Add Address on a document | wo-add 1 | ticked checkbox "Save to this customer's Ship To addresses" | COVERED ST-D-34 |
| A34 | One-off | wo-oneoff 2, 3 | card name + hint; green toast; one-off row 2nd with pencil | COVERED ST-D-36 |
| A35 | Limited (work orders only) | wo-limited 1, 2 | no pencils; Add Address without checkbox | COVERED ST-D-37, ST-D-38 |
| A36 | Pick + toast | wo-pick 1 | green toast, white check icon, "Close" right, bottom right | COVERED ST-D-40 |
| A37 | Finance tab estimate | wo-pick 2, tax-manual 1 | plain blocks, Ship To centred | COVERED ST-D-67; postal split SPEC-CONFLICT Q-B1, held ST-D-76 |
| A38 | Work Order Log | wo-log 1, wo-change-customer 2 | Event/User/Line/Details/Date/Time; bold "Ship To:", "Taxes:", "Rate:"; customer names as blue links | COVERED ST-D-41, ST-D-42 |
| A39 | Invoiced tooltip / toast | wo-invoiced 1, 2 | dark grey tooltip under field (its left end at the window edge); red toast with warning icon + Close | COVERED ST-D-43, ST-D-44 (position: tests readability, not pixel place) |
| A40 | Tax pages | tax-on 1, 2; tax-hand; tax-this-customer; tax-manual 2; tax-exempt | totals rows, tax line names "HST BC (12%)", "GST (5%)", no tax line when exempt | COVERED ST-D-45..ST-D-48 |
| A41 | Part sale card/list | ps-card 1, 2; ps-list | list opens downward | COVERED ST-D-49 |
| A42 | Counter Sale part sale | ps-counter 1, 2 | customer row only; no checkbox | COVERED ST-D-50 |
| A43 | Asset page | asset-page 1, 2 | bold "Ship To:" after Drivetrain, wraps | COVERED ST-D-51 |
| A44 | Edit / New Asset | asset-edit 2, asset-new 1 | full-width field above Notes with help line | COVERED ST-D-52, ST-D-53 |
| A45 | Asset list | asset-list 1 | customer row "This customer · default"; no pencils; as wide as field | COVERED ST-D-54 |
| A46 | Held address in asset | asset-add 1-3 | no checkbox in Add Address; held row last, checked, pencil; "Fort Smith, NT" (no tax part) | COVERED ST-D-55 (SETTLED S04) |
| A47 | Asset hidden / pick-only | asset-hidden 1, asset-pick-only 1 | no field; list with no divider, no Add Address, no pencils | COVERED ST-D-56, ST-D-57 |
| A48 | Modern invoice / estimate / part sale | doc-modern-* | three white rounded boxes, thin grey border, grey caps headings, bold name | COVERED ST-D-58, 60, 61; postal split Q-B1 |
| A49 | Legacy invoice / estimate / part sale | doc-legacy-* | Ship To centred middle; "Remit Payment To" (from Bill To) | COVERED ST-D-58, 60, 61 |
| A50 | Four-block banner | doc-modern-four 3, doc-legacy-four 3 | full-width rounded box under row; modern one line; legacy wraps to 2 lines | COVERED ST-D-59 |
| A51 | Batch | doc-batch 2 | Ship To beside Bill To, left aligned | COVERED ST-D-62 |
| A52 | Credits | doc-modern-credit, doc-legacy-credit, doc-partsale-credit | Credit To | Ship To | COVERED ST-D-63, ST-D-64 |
| A53 | Print Work Order | doc-print-wo 2 | "Ship To:" row after Company, wraps beside label | COVERED ST-D-65 |
| A54 | Sales Tax Collected | report-sales-tax 1, 2 | "Ship To" column after Customer, "Calgary, Alberta", blanks | COVERED ST-D-68, ST-D-75 |
| A55 | Release day | rd-* | Edit Customer both fields on This customer; documents unchanged | COVERED ST-D-69, ST-D-70, ST-D-02, ST-D-31 |
| A56 | Dark mode | dark-lists 1, 2; dark-window 1, 2 | dark surfaces, light text, blue current row, bold light-grey name in Copied from | COVERED ST-D-71, ST-D-72 |
| A57 | Not drawn: loading, server error, history mode, long text, tooltips on + / x | - | - | DESIGN-SILENT, register ST-B-N01..N14; stress cases ST-D-33, 66, 74, 75 follow the PRD |

## B. Windows, lists, messages and toasts listed by hand against the PRD (checklist line 2, Rule 130 by hand)

| Element | Design: title / rows / buttons in order | PRD | Result |
|---|---|---|---|
| Ship To list (customer, document) | customer row + "This customer"; one-off (if any); saved A to Z (pencil each, C&E only); divider; "+ Add Address" | S6-R1, S5-R6, S5-R8 | same (order of saved rows not in PRD: SETTLED S04) |
| Ship To list (asset) | customer row "This customer · default"; saved (no pencil); held (pencil); divider; Add Address | S7-R3, S7-R6 | same |
| Add Address | "Add Address", X; Name *, Address 1 * (+), City * / ZIP *, State * / Country, Contact Phone, Taxes, [checkbox on documents]; Cancel, Save | S3-R1, S3-R2, S3-R14, S5-R4 | same |
| Edit Address | "Edit Address", X; same fields; Delete (left, saved/held only); Cancel, Save | S3-R1, S3-R14, S3-N5 | same |
| Delete confirmation | "Confirmation", X; text; Cancel, Delete | S3-R15 (text only) | same text; buttons not in PRD (SETTLED S04) |
| Close confirmation | "Confirmation", X; "Are you sure you want to close this dialog?"; Cancel, Close | S3-R16, section 8 | same |
| Own-address step | in the window; text; Keep This Address, Use This Customer | S3-R17, S3-R18 | same |
| Open-documents step (M2) | in the window; text; bullets "Work order / Estimate [number]"; "Invoiced documents never change."; Just The Saved Address, Update All | S10-R1..R4, M2, M3 | same (part sale and singular wordings DESIGN-SILENT N10) |
| Ship To window | "Ship To", X; help line above; field; Cancel, Save | S2-R2..R4, S2-R7 | same (SETTLED S01) |
| Suggestions | "FROM OTHER CUSTOMERS"; up to 5 rows, 2 lines; nothing highlighted | S6-R4..R8, S6-R13 | same |
| Tax toast | green, check icon, text, Close | S9-R4, section 8 | same (Close: SETTLED S02) |
| Invoiced tooltip / toast | dark tooltip; red toast, warning icon, Close | S5-N3, M1 | same |
| Field errors | red border, label, "!", message under field | S3-N1..N3, section 8 | same |
| Printed Ship To block | heading; name, street, [Address 2], city line, [phone] | S11-R2 | **city line splits the postal code: ST-B-D01, Q-B1** |
| Customer page line | label; one joined run; Change | S2-R1 | **runs over 3 lines: ST-B-D02, Q-B2** |

## C. Labels letter for letter (checklist line 3)
Compared every quoted PRD label with the pictures: "Ship To", "This customer", "Add Address", "Edit Address", "Bill Invoices To", "Name *",
"Address 1 *", "City *", "ZIP/Postal Code *", "State/Province *", "Country", "Contact Phone", "Taxes", "Default Tax Settings", "Save to this
customer's Ship To addresses", "Change", "Just The Saved Address", "Update All", "Keep This Address", "Use This Customer", "Ship To changed",
"From other customers" (drawn in capitals by style, about-tokens), "Invoiced documents never change.", "Required", "Enter a valid ZIP code",
"Enter a valid postal code". `spec_to_design_check.py`: 0 letter-case-only differences. Printed headings render "SHIP TO" in capitals on the
modern design (style, like "BILL TO"); legacy prints "Ship To".

## D. Sizes, colours, widths, overlap (checklist line 6)
| Row | Item | Design value | Class |
|---|---|---|---|
| V-COL1 | Help lines, "Used before in", "Copied from" | grey #757575, 12px | COVERED ST-D-07, 11, 17 (eye comparison) |
| V-COL2 | Bold name in "Copied from" | #424242 light / #EEEEEE dark | COVERED ST-D-11, ST-D-72 |
| V-COL3 | Card hint, list row captions | black 54% / white 70-80% in dark | COVERED ST-D-30, ST-D-71 |
| V-COL4 | Suggestion heading and line 2 | #697586 | COVERED ST-D-10 |
| V-COL5 | Selected row | #3874FF | COVERED ST-D-08 |
| V-COL6 | Change link | #2276DA | COVERED ST-D-01 |
| V-COL7 | Delete in Edit Address | #C10015, white text | COVERED ST-D-24 |
| V-COL8 | "no new color" (tokens board) | existing styles only | COVERED by the eye comparisons above |
| V-W1 | Card list width | 320 px, line 2 wraps | COVERED ST-D-32, ST-D-33 |
| V-W2 | 1536 px | no wrap/overlap on New Customer and customer card | COVERED ST-D-01, ST-D-06, ST-D-75 |
| V-W3 | 390 px phone | one column, stacked buttons | COVERED ST-D-29 |
| V-OV1 | Lists opening upward over the page top / past a window edge (Country list, Ship To window list, asset list) | drawn so | OUT-OF-SCOPE: app's standard select behaviour, not set by the PRD (no Ship To requirement); cases check rows stay readable |
| V-OV2 | Invoiced tooltip starts at the window's left edge | drawn so | COVERED ST-D-43 checks it is under the value and readable; exact position not set by the PRD |
| V-LIB | Design-library always/never sentences | the canvas uses no design system (`designSystems: []`); the tool's own reference files hold no ShopView rules | OUT-OF-SCOPE (nothing to check) |

## E. Layout stays put (checklist line 10)
Compared the design's own pictures of the same screen in two states: Edit Customer closed vs list open (customer-edit 2 / customer-list:
Ship To field at the same place, y 575-615); work order card closed vs list open (wo-card 2 / wo-list: labels, hint and asset card in place);
Edit Asset closed vs open (asset-edit 2 / asset-list); report production vs after (columns after Customer shift right by the new column, as
the PRD adds it; Total unchanged). Nothing moves within a screen. Cases: ST-D-73 (card list open/close), ST-D-68 (sort keeps columns),
ST-D-10 (suggestion list does not move Name), ST-D-32.

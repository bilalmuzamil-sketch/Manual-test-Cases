# Ship To design: multi-step flows (7 Dec 2026)

The boards are screenshot frames (no scripts, no links): the one-click sweep (`tools/render.js`, served locally with each `/_blob/<id>`
picture mapped to its downloaded file) hovered and clicked all 844 visible elements of the 66 board files from a fresh load each time:
0 reacted (no element has a handler, a link, a title tooltip or a pointer cursor; `work/render-log.json`). Every board and figure was also
screenshotted (`shots/boards/`, `shots/st-*.png`). There is no theme switch or width switch in the canvas; dark mode and phone width are
drawn as their own boards (page 11 Dark mode, address-phone). So each flow below was "clicked through" by reading its pictures in the
order the board draws them, two to three screens deep, and recording the labels and the order of the screens.

| Flow | Screens in order (board, figure) | Labels recorded | Finished |
|---|---|---|---|
| F1 Set a default on the customer page | customer-page 2 → customer-change 1 → customer-change 2 | "Change" → window "Ship To" (help line above, Cancel/Save) → list | yes |
| F2 Pick a default in Edit Customer | customer-edit 2 → customer-list 1 | field + help line → list rows, check, pencils, Add Address | yes |
| F3 Copy another customer's address (customer) | customer-list → address-add (empty) → customer-other 1 → 2 → 3 | Add Address → "abb" suggestions → pick → "Copied from" → Save → held row last in list | yes |
| F4 Copy another customer's address (work order) | wo-list → wo-add → wo-other 1 → 2 | Add Address with ticked checkbox → suggestions → filled with tax | yes |
| F5 Add a one-off on a work order | wo-oneoff 1 → 2 → 3 | unticked checkbox → card + green toast → one-off row second | yes |
| F6 Fix a one-off | wo-oneoff 3 → address-edit-oneoff | pencil → Edit Address with no Delete | yes |
| F7 Validation | address-add → address-errors 1 → 2 → 3 → 4 | Required ×5 → postal → ZIP → Already saved as | yes |
| F8 Own address | address-add → address-own | step "This is the customer's own address..." Keep This Address / Use This Customer | yes (the screen after either button is not drawn) |
| F9 Close with changes | address-tax-notes → address-close | "Confirmation" Cancel / Close (the screen after either is not drawn) | yes |
| F10 Edit and delete a saved address | customer-list → address-edit 1 → 2 | pencil → Edit Address with red Delete → Confirmation Cancel / Delete | yes (after Delete not drawn) |
| F11 Edit an address documents use | address-edit 1 → address-open-docs 1 (and 2 limited) | Save → M2 step with list → Just The Saved Address / Update All | partly: the result after "Update All" (documents changed, log entries) is not drawn; covered by library cases (S10-R4..R6) |
| F12 Tax follows the Ship To | tax-on 1 → 2 → tax-hand → tax-this-customer | default HST BC $2.40 → pick Calgary GST $1.00 → This customer, toast GST | yes |
| F13 Hand-changed tax and exempt | tax-manual 1 → 2; tax-exempt | GST stays, no toast; no tax line | yes |
| F14 Ship To change and the log | wo-pick 1 → wo-log; wo-change-customer 1 → 2 | toast → log rows "Ship To changed", "Tax overridden", "Customer changed" | yes |
| F15 Invoiced | wo-invoiced 1 → 2 | hover tooltip → click red toast | yes |
| F16 Part sale and Counter Sale | ps-card 2 → ps-list; ps-counter 1 → 2 | list → Counter Sale list → Add Address without checkbox | yes |
| F17 Asset Ship To | asset-page 2 → asset-edit 2 → asset-list → asset-add 1 → 2 → 3 | details line → field + help → list → Add Address (no checkbox) → held field → held row with pencil | yes (after Edit Asset Save not drawn) |
| F18 Limited roles | customer-change 3, address-tax 3, address-open-docs 2, wo-card 3, wo-limited 1-2, asset-hidden, asset-pick-only | no Change; Taxes disabled; grey notes; read-only; no pencils; no checkbox; no field; no Add Address | yes |
| F19 Printed documents | doc-* before → after for each kind; rd-docs | Bill To / Ship To / Remit; banner; credits; Print Work Order | yes |
| F20 Report | report-sales-tax 1 → 2 | column after Customer | partly: sorting by Ship To is not drawn (ST-D-68 follows S12-R4) |

Drags: the design defines none. Flows not finished: none skipped; F8-F11 and F17 end where the design's pictures end (named above).

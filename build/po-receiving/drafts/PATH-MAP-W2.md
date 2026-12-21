# Path map — W2 (Stories 3, 4 and 5), PO and Receiving

Every dialog, confirmation, menu and window on each flow Stories 3-5 change (from PRD v146 and `design-2026-12-21/FLOWS.md` boards 2.1-2.10, 3.9, 8.1-8.10,
9.2-9.11, 17.11, 19.1-19.12), and the W2 drafts that open, confirm and cancel/close each one. "held" = waiting on a W2 question.

| Flow | Dialog / confirmation / menu / window (on-screen words) | Opened by | Confirmed by | Cancelled / closed by |
|---|---|---|---|---|
| New PO | "New Purchase Order" window (Destination box per line) | PR-S3-01…11, PR-S3-20, PR-S3-21, PR-S3-51, PR-S3-52 (held), PR-S4-28 (held) | Save & Close placed: PR-S3-02, PR-S3-03, PR-S3-06, PR-S3-07, PR-S3-09, PR-S3-10, PR-S3-11 (held) | closed without saving: PR-S3-22 (held), PR-S3-52 (held) |
| New PO | Destination search list ("Inventory" first, then jobs) | PR-S3-05, PR-S3-06, PR-S3-07, PR-S3-39, PR-S3-42, PR-S3-43 | choice made: PR-S3-06 (twice), PR-S3-07, PR-S3-09, PR-S3-10 | cleared: PR-S3-05, PR-S3-04 (held) |
| New PO / Draft reopened | "Save now and add the details later?" — Cancel, Save as Draft | PR-S3-01, PR-S3-02, PR-S3-20 (held), PR-S3-21, PR-S3-23, PR-S3-31, PR-S3-36, PR-S3-51, PR-S3-04 (held) | Save as Draft: PR-S3-01, PR-S3-21, PR-S3-23, PR-S3-31, PR-S3-36, PR-S3-51 | Cancel: PR-S3-02 |
| New PO / Add Part | "Which line is this part for?" — Cancel, Add Part | PR-S3-07, PR-S3-08, PR-S3-42 | Add Part: PR-S3-07, PR-S3-42 | Cancel: PR-S3-08 |
| Tasks | Drafts window (table, Open PO, Close) | PR-S3-31…38, PR-S3-40, PR-S3-45 (held), PR-S4-12, PR-S4-16…20, PR-S4-29 (held) | Open PO → New Purchase Order: PR-S3-34, PR-S3-35, PR-S3-36; → PO detail (Freight Hold): PR-S3-37; → Add Part window: PR-S4-17…20 | Close: PR-S3-32 (button checked) |
| Tasks / PO detail | Add Part window for a Parts Missing PO (vendor, Ordered, Parts Missing, "Phoned in at …, recorded … by …", "Open PO [number]", Order Details Complete, Save & Close) | PR-S4-17, PR-S4-18, PR-S4-19, PR-S4-20, PR-S4-29 (held) | Order Details Complete: PR-S4-19, PR-S4-20; Open PO link: PR-S4-18 | closed without saving: PR-S4-17 |
| PO detail | Vendor copy: Download, Print, Send Email (email window) | PR-S3-15, PR-S3-16, PR-S3-17, PR-S3-18, PR-S3-19 | email sent: PR-S3-18, PR-S3-19 (after Try Again) | print window closed: PR-S3-16 |
| PO detail (Draft) | "Choose a vendor" list; "Phoned in at"; Order (disabled with "Choose a vendor before ordering this PO.") | PR-S3-50, PR-S4-12, PR-S4-13 | Order: PR-S3-50, PR-S4-12 | — (disabled Order clicked: PR-S4-13) |
| PO detail | Order beside a vendor order with Draft lines | PR-S4-21, PR-S4-22 | PR-S4-21, PR-S4-22 (after failure) | — |
| PO detail | Add Part row (Destination starts at Inventory) | PR-S3-41, PR-S3-42, PR-S3-43, PR-S3-44, PR-S3-47, PR-S4-13, PR-S4-14, PR-S4-15 | saved: same drafts | removed unsaved row: PR-S4-20 |
| PO detail | Order Details Complete | PR-S4-15, PR-S4-27 (held) | PR-S4-15 | way back: W2-Q8 (no case yet) |
| PO detail / Tasks Receive bar | Undo Placement dialog ("Reason", "No order was given to the vendor for these parts.") | PR-S5-01, PR-S5-02, PR-S5-43…49, PR-S5-55 | PR-S5-01, PR-S5-43…49, PR-S5-55 (after Try Again) | closed: PR-S5-02; disabled with tooltips: PR-S5-50…54 |
| PO detail (Draft) | Discard Draft dialog ("I confirm nothing was actually ordered or received") | PR-S5-06, PR-S3-23, PR-S3-31, PR-S5-57 | PR-S5-06, PR-S3-23, PR-S3-31, PR-S5-57 | not offered: PR-S5-07, PR-S5-08 |
| PO detail / Receive tab | Cancel confirmation "Cancel the [N] [part] not yet received?" — Keep on Order, Cancel; tick box "The job still needs these [N]" | PR-S5-09…14, PR-S5-16, PR-S5-56, PR-S5-59, PR-S5-60, PR-S5-18 (held) | PR-S5-09, PR-S5-11…14, PR-S5-16, PR-S5-59, PR-S5-60 | Keep on Order: PR-S5-10 |
| Receive Parts | short receipt (no Delivery status question) | PR-S5-17 | PR-S5-17 | — |
| PO detail | Remove Item confirmation "Remove this item from the PO?" — Remove Item, Keep | PR-S5-05, PR-S5-20…25, PR-S5-27, PR-S5-58, PR-S5-63 (held) | PR-S5-05, PR-S5-20…24, PR-S5-27, PR-S5-58 | Keep: PR-S5-25; not offered: PR-S5-19, PR-S5-26 |
| PO detail | ⋮ menu: Expand All Rows, Collapse All Rows, Delete PO | PR-S5-34, PR-S5-35, PR-S5-07, PR-S5-08, PR-S5-36…42, PR-S3-24 | — | Delete PO absent: PR-S5-08, PR-S5-35 |
| PO detail | Delete PO confirmation "[N] unreceived lines will be removed. …" — Cancel, Delete PO (red) | PR-S5-36…42, PR-S3-24 | PR-S5-36, PR-S5-37, PR-S5-38, PR-S5-41, PR-S5-42, PR-S3-24, PR-S5-40 (after Try Again) | Cancel: PR-S5-39 |
| Work order / part sale | Delete part warning "This part is on PO [number], ordered from [vendor]. …" — Cancel, Delete | PR-S5-29, PR-S5-30, PR-S5-31 | PR-S5-29, PR-S5-30 | Cancel: PR-S5-31 |
| Work order | Delete line warning "This line has parts on a placed vendor order. … This cannot be undone." — Cancel, Delete (+ inspection sentence) | PR-S5-32, PR-S5-33 | PR-S5-32 | Cancel: W8 (INV-19) |
| Work order | Delete work order (today's confirmation) | PR-S5-28 | PR-S5-28 | W8 (INV-17) |
| Purchase Orders list | ⋮ right of New PO → Audit Log | PR-S5-06, PR-S5-37, PR-S5-41 | — | — |
| Work order | ⋮ → Audit Log | PR-S5-30, PR-S5-37 | — | — |
| Settings → Work Orders | "Alternate purchase order numbering" switch | PR-S3-25, PR-S3-28, PR-S3-29, PR-S3-30 (held) | on: PR-S3-28; off: PR-S3-29 | failure: PR-S3-30 (held, W2-Q9) |

# SV-14000 — Keep receiving usable when the invoice date is cleared — QA PASSED

Ticket: https://shopview.atlassian.net/browse/SV-14000 (Bug, assignee Stefan Mitrovic, parent SV-11137). Fix PR #4901, merge 2bf8a3f1e0 (12 Dec). API mode, no recording, no technical section. Checklist = ticket Acceptance + PR #4901 test plan + Stefan comment 83530.
Posted: comment **84008** (green PASSED, 6/6) → label QAcomplete, QA assignee Bilal, **Ready for Production**. Read back OK; attachment 66322 (433,573 B = local).

Builds: Staging v26.50.3-4c1633a (all 7 staging runs; marker in every log). Production v26.50.3-108db2b (fix not included) = before.

How the date was cleared (the reported path): click `date_icon_invoice_date_<id>`, pick day 15, reopen the calendar, click the selected day 15 again (QDate deselect → null).

| # | Screen | Staging (fixed) | Production (before) |
|---|---|---|---|
| 1 | PO receive `/order/{PO}?receive=1&workOrderId=` (S4-45871) | value "", invoice # kept, `button_receive_po_*` disabled, after blur "Invoice date is a required field", 0 receive requests, 0 page errors | page → "Something went wrong loading this section" + Retry (S-2030) |
| 2 | PO receive, 2 vendors on 1 PO (S4-45875) | same | — |
| 3 | Bulk receive `/bulk-receive?ids={PO}` (expand `button_toggle_po_*`, tick `checkbox_po_*`) | enabled with date → disabled after clear (both PO + Receive Selected); required msg; # kept | same crash (S-2031) |
| 4 | WO Parts tab (`/workorders/{id}/part-requests`) → Receive → "Receive parts" window (tick `checkbox_receive_part_*`) | `button_receive_vendor_*` enabled → disabled; required msg; # kept | same crash (S-2032; needs a 1900px window — Receive is off-screen at 1440 on this build) |
| 5 | Re-pick a date → receive | `/api/orders/receive-requested-parts` 200 on PO page, Bulk, WO window | — |

Own-data note (not a defect): one Bulk run got 400 "There is already invoice with number: ZZ14000-INV" because I reused my invoice number for the same vendor; re-run with a unique number → 200.
Production: no uncaught page error was captured — the app's error boundary showed the crash screen; the exact `.trim()` message was not observed, so the comment says "page breaks" only.

Test data (left in place): Staging US Location S-45871, S-45875, S-45876 (received); Production Truck Hill 1 S-2030, S-2031, S-2032 (not received; pages crashed).
Pre-post gate: staging marker 4c1633a at post time = all runs; ticket unchanged; read-back OK. Learning: WO "Parts" tab route is `/workorders/{id}/part-requests` (not `/parts`); Bulk receive rows start collapsed and unticked (button disabled before any test) — tick first or the disabled-state check proves nothing.

## Picture replaced, 18 Dec 2026 (Rule 131)
The first posted picture used box positions estimated by eye (boxes overlapping buttons/values, badges on text). Re-captured live at 2x with each element's measured position saved beside the screenshot, drawn with `build/testing-tools/annotate_exact.py` (all its checks passed: box lines on blank pixels only, no crossing boxes, badges with 8 px clear space, captions outside the screen, crop edges with no text or shape cut). Every mark's full-size review crop (`ev2/review/`) was opened and is clean. Builds at capture: production v26.50.3-108db2b, staging v26.50.3-4c1633a. Fresh test data was seeded for the re-capture (named in the picture's captions).

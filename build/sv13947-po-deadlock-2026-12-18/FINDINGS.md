# SV-13947 — Concurrent part requests deadlock on the vendor purchase order — QA PASSED

Ticket: https://shopview.atlassian.net/browse/SV-13947 (Bug, Backend, assignee Stefan Mitrovic). Fix PR #4882, merge 88a2a1ae86 (12 Dec): per-work-order advisory lock `po-add:<woId>` (5 s) around find-or-create → reload → add → save; timeout = 409 WorkOrderPurchaseOrderBusyError.
API mode, no recording, no technical section. Checklist = Stefan comment 83529 + ticket Acceptance (the MySQL race test itself is dev-side, PR test plan).
Posted: comment **84009** (green PASSED 4/4), edited once in place (05:06 UTC-5) to say which totals were checked on screen. Label QAcomplete added (Backend kept), QA assignee Bilal, **Ready for Production**. Attachment 66323 (342,412 B = local).

Setup: auto-ordering needs org `requireOrderingParts=false` (true on staging and production). Toggled off, run, restored from saved JSON both envs; restore verified 0 differing fields each time.
Script `scripts/race13947.mjs <env> <rounds>`: per round A = new WO + 1 part, then 5 parts via Promise.all; B = new WO, 5 at once; plus C single part. Checked POs via `POST /api/inventory/orders/receive-view {workOrderId}` + `GET /api/inventory/orders/{id}` (items, total vs sum).

| | Staging v26.50.3-4c1633a | Production v26.50.3-108db2b |
|---|---|---|
| A bursts (8) | 8/8: all 201, 1 PO, 6 items, $75 = sum (S4-45884,86,88,92,94,96,98,900) | 7/8 ok; **S1-2035: total $60.00 vs items $75.00** |
| B bursts (8) | 8/8: all 201, 1 PO, 5 items, $115 = sum | 8/8 ok |
| C single (2) | $30 ok | $30 ok |
| deadlock 500 / 2nd PO | 0 | 0 (not reproduced in 16 bursts) |

On screen: Parts > Orders list total + order page lines for S1-2035 ($60 vs 6 lines = $75) and S4-45900 ($75). Other bursts checked from PO records (stated in the comment).
Not tested (question for QA lead): the 409 "busy" path (a queued request waiting > 5 s) — needs a very large burst; not in Stefan's QA note.
Learning: Jira on this site shows −0500 in December; write edit notes as "(UTC-5)", read from the comment's `updated` field, not guessed.

## Picture replaced, 18 Dec 2026 (Rule 131)
The first posted picture used box positions estimated by eye (boxes overlapping buttons/values, badges on text). Re-captured live at 2x with each element's measured position saved beside the screenshot, drawn with `build/testing-tools/annotate_exact.py` (all its checks passed: box lines on blank pixels only, no crossing boxes, badges with 8 px clear space, captions outside the screen, crop edges with no text or shape cut). Every mark's full-size review crop (`ev2/review/`) was opened and is clean. Builds at capture: production v26.50.3-108db2b, staging v26.50.3-4c1633a. Fresh test data was seeded for the re-capture (named in the picture's captions).

# SV-14053 — Keep the work-order lines refresh scoped after navigation — QA PASSED

Ticket: https://shopview.atlassian.net/browse/SV-14053 (Bug, assignee Stefan Mitrovic, parent SV-11137). Fix PR #4903, merge a98760ffe4 (11 Dec).
Mode: API mode (QA lead, 18 Dec), no recording, no technical section. No Powertools plan; checklist = ticket Expected + PR #4903 test plan + Stefan's QA note (comment 83492).
Result posted: comment **84003** (green PASSED, 7/7). Then label QAcomplete, QA assignee Bilal, transition **Ready for Production** (QA Complete not offered). Read back: all three set; attachments 66320 (676,959 B) + 66321 (687,993 B).

## Builds
- Staging started on v26.50.3-d33536d; **redeployed mid-pass to v26.50.3-4c1633a** (last-modified Fri 18 Dec 2026 09:08:19 GMT, etag a2099cfb…). Fix a98760ffe4 is in both; WorkOrder.vue +55 lines between them → checks 1, 2/5, 3 **re-run on 4c1633a** (S-45860/61/62/63). Comment cites 4c1633a only.
- Production v26.50.3-108db2b (fix NOT included) = the before.

## Results
| # | Check | Staging (fixed) | Production (before) |
|---|---|---|---|
| 1 | Mark Reviewed → Work Orders board, normal speed | 0 empty-id requests; refresh of reviewed WO (S-45832 on d33536d, S-45860 on 4c1633a) | `GET /api/work-orders/lines/` → **404** + console error (S-2029) |
| 2 | same, status reply held 4 s (comparison only) | 0 (S-45831, S-45835, S-45843, S-45861) | 404 (S-2028) |
| 3 | review A, open empty B while saving (held 8 s) | B empty, no A line (S-45834→S-45836; S-45862→S-45863) | not run (regression guard from PR) |
| 4 | move to other WO and back | A shows Complete + own line (S-45853→S-45836→back, 4c1633a) | — |
| 5 | New Work Order dialog after review settles | X → "Are you sure…?" → Close → closed (d33536d + 4c1633a) | closes too |
| 6 | 409 conflict refresh kept | S-45857 invoiced in another session → "Someone else just changed this work order, so it could not be finished." + page reload | — |

Setup: staging org `requireReview` was **false** (Mark Reviewed never appears; finishing the last line auto-completes). Turned on for the test, restored from saved copy `org-settings-before.json` after each batch; restore verified field-by-field (0 differences) every time. Production already had it on. Production WOs needed a contact before Mark Reviewed is enabled ("Contact must be selected for this work order before review").

## Observations NOT in the comment (outside the ticket)
- Board row stale right after review: S4-45860 still showed "Ready For Review" on the board loaded ~0.2 s before the review saved (API: complete). Not checked on production yet. Raised to QA lead as a question.
- Stale-page 400 (WO completed elsewhere, not invoiced): Mark Reviewed shows "Complete work order cannot change its status again. Please try to resolve this." and the page keeps its old "Review" badge (no reload). Only the 409 path reloads. Not checked on production yet. Raised as a question.

## Test data (left in place, ZZAUTOTEST)
Staging US Location, customer BT-S10-10 Original 73506: S-45829…S-45863 (lines "ZZAUTOTEST SV-14053 line"); S-45840 left in Ready For Review (aborted run). Production Truck Hill 1, customer Ahsan: S-2028, S-2029 (now complete).

Pre-post gate: marker re-read (moved → re-ran), ticket state re-read (TESTING STAGE, no new comments), media read back, text scan clean. Learning: a staging redeploy can land mid-pass — read the marker at every run start (done in logs) and compare before posting.

## Picture replaced, 18 Dec 2026 (Rule 131)
The first posted picture used box positions estimated by eye (boxes overlapping buttons/values, badges on text). Re-captured live at 2x with each element's measured position saved beside the screenshot, drawn with `build/testing-tools/annotate_exact.py` (all its checks passed: box lines on blank pixels only, no crossing boxes, badges with 8 px clear space, captions outside the screen, crop edges with no text or shape cut). Every mark's full-size review crop (`ev2/review/`) was opened and is clean. Builds at capture: production v26.50.3-108db2b, staging v26.50.3-4c1633a. Fresh test data was seeded for the re-capture (named in the picture's captions).

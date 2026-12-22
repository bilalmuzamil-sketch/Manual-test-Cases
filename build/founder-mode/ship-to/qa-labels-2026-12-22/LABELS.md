# Ship To (FM): two screen labels read on the Ship To QA environment, 22 Dec 2026 (look only)

- **Environment:** https://sv13430.qa.shopview.com (API sv13430api.qa.shopview.com). Build marker read just before and during the run: **v26.50.3-2d2209a**.
- **Signed in as:** the branch's Admin quick-login (role template "administrator", 60 permissions), using our recipe `build/testing-tools/qa-branch-boot.mjs` with the sv_sso_session cookie only. Location shown: **Fort Worth Fleet Center**.
- **What I did:** read and photographed only. Nothing was saved and no email was sent. The only clicks were: a History row; ticking line checkboxes, which saves nothing; and opening the lines bar's More menu without pressing anything in it.
- **Times:** 13:11 to 13:16 UTC. Browser: headless Chrome, 1600 × 1000.
- **Rule 57:** the labels below come from the screen. Expected behaviour still comes only from the PRD.

## 1. The History version saved when the invoice was emailed

| What | Seen on screen |
|---|---|
| Where | Work order **S3-19706** (Invoiced; customer Castle Hill Relocation) → its **History** tab (`/workorders/<id>/history`) |
| Columns | Staff · Date · Time · **Event** · Work Order Total · Customer Contacts |
| **Label of the emailed version** | **"Invoice emailed"** in the **Event** column. The work order has two such rows: Dec 1, 2026 01:00 PM and 09:15 AM, Frederick Thomas, $262.02, Customer Contacts "Kayla Ramos, …". Other rows: "Invoice created", "Reviewed", "Created". |
| Picture | `01-history-tab-invoice-emailed.png` (13:11:32 UTC) |
| Clicking the row | The address changed to the **Finance** tab with the version's history id (`/finance?historyId=…`). About a second later it went back to the normal **Lines** tab, with no history-mode sign on screen. Pictures: `02b-…` (about 1 s after the click, Lines tab loading) and `02-…` (final). |
| Control | Clicking the **"Invoice created"** row did exactly the same (Finance tab with its history id, then Lines). So this fallback is not specific to the emailed version. **The cause is not established.** It may be this headless session or this branch. History mode itself could not be seen, so Build Verification should open a version by hand. |

The app's own source (14 Dec copy, `WorkOrderHistory.vue`) maps event 105 to "Invoice emailed" and opens invoice events on the Finance tab. That agrees with the screen.

## 2. The Create Invoice button on the bar above the work order lines

| What | Seen on screen |
|---|---|
| When the bar shows | Only after at least one line is ticked. It shows "N selected", then the action buttons, **More**, and a close X. |
| Work order **S3-19823** (In Progress, 2 Approved lines, both ticked) | Bar: **"Complete All Lines"**, **"More"**. More menu: "Authorization required (2)", "Split work order", "Decline (2)". **No Create invoice.** Pictures: `03-…`, `04-lines-bar-with-lines-selected.png`, `04b-lines-bar-more-menu.png`. |
| Work order **S3-19657** (Complete, 4 Complete lines, all ticked) | Bar: **"More"** only. **No Create invoice.** Picture: `05-lines-bar-all-lines-complete.png`. |
| **Label** | **Not seen on screen.** The source's label is **"Create invoice"** (small "i"; test id `button_bulk_create_invoice`). The source hides it when the work order needs review, already has an invoice, or has nothing to bill. This location has work orders in "Ready for review", so it probably requires review. A location without review is needed to see the button. I did not change any setting or location (look only). |

## Comparison with test case C10007813 ("The History version of an emailed invoice shows the Ship To it printed")

- **Case step 1:** "Open work order ST-TP-11 in history mode on the version saved when its invoice was emailed."
  - The screen names that version **"Invoice emailed"** in the **Event** column of the work order's **History** tab.
  - The case does not name the tab, the column or the label. That is not a conflict, but it is a missing anchor. A tester-friendly wording would be: click the **History** tab, then the row whose Event is **"Invoice emailed"**.
- **Case step 2:** "Open that version's invoice."
  - The app sends an invoice-event row straight to the version's **Finance** tab, so step 2 may be one click fewer than the case expects. This is not confirmed: the version fell back to the Lines tab here.
- **The tech-plan check's note** said the history entry's name "is not in the 14 Dec repository copy". The 14 Dec copy does contain it ("Invoice emailed", event 105), and the screen shows the same words.
- **No case names the lines bar's button.** The tech-plan check drafted no case for it. Its label stays unconfirmed (see section 2).

Files: `observations.json` (everything read, with times and addresses), `scripts/` (the look-only drivers p3 to p6).

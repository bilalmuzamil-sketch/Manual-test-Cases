# Ship To: bulk work orders for PRD v36 (500-document limit and "Show all"), 22 Dec 2026

Ship To feature squad.

**Why these records exist.** PRD version 36 adds two rules to the question "N open estimates use <address>. Update them too?". That question appears when a saved Ship To address is edited while open documents still use it. The two new rules are:
- the window lists only the first 10 documents, with a blue **"Show all"**;
- above 500 documents, the update is refused with a message.

Testing those rules needs a customer whose saved address is used by 25, 500 and 501 open documents. Such numbers cannot be made by hand.

**Where:** https://sv13430.qa.shopview.com (API sv13430api.qa.shopview.com), version **v26.50.3-2d2209a**, location **South Dallas Service Center** (id b3c8c820-f815-4cf1-8938-10956c5ee71a), signed in as Admin through the branch quick-login. Every work order is an **Estimate** with no lines, unit "<key> Unit" and Ship To = "<key> Yard".

## The records (left in place)

| Key | Customer | Saved Ship To address | Open estimates | First (<key>-1) | Last (<key>-N) |
|---|---|---|---|---|---|
| ST-V36-2 | ST-V36-2 Shop | **ST-V36-2 Yard**, 3602 Richter Street, Kelowna, British Columbia V1Y 3T7, Canada | 25 | S13430-19875 | S13430-19899 |
| ST-V36-4 | ST-V36-4 Shop | **ST-V36-4 Yard**, 3604 Richter Street, Kelowna, British Columbia V1Y 3T9, Canada | **501** | S13430-19900 | S13430-20400 |
| ST-V36-5 | ST-V36-5 Shop | **ST-V36-5 Yard**, 3605 Richter Street, Kelowna, British Columbia V1Y 3V1, Canada | **500** | S13430-20401 | S13430-20900 |

- The numbers run on without gaps in each set.
- Every id is in `results/<key>.json`. Each work order's line there has its id, number, status "Estimate", Ship To "<key> Yard" and its label <key>-n.

**Each customer's own address is now different from its yard (changed 22 Dec 2026, 17:57–17:59 UTC).**
- All three customers (ST-V36-2 Shop, ST-V36-4 Shop, ST-V36-5 Shop) now have their own address at **1000 KLO Road, Kelowna, British Columbia V1Y 4X8, Canada**.
- How: Customers → the customer → **Edit Customer** (pencil) → Address 1 "1000 KLO Road", ZIP/Postal Code "V1Y 4X8" → **Save**. City, province and country were already Kelowna, British Columbia, Canada and were not touched. Nothing else in the window changed.
- Why: before this, the own address and the yard were the same street. Saving an edit to the yard then asked "This is the customer's own address. Use This customer instead?" before the "Update them too?" question. Testers will no longer meet that extra question; the yard edit goes straight to "Update them too?".
- Checked afterwards (read back from the app at 17:59 UTC, and again at 18:25 UTC on v26.50.3-2d2209a; the second read-back is in `results/own-address-change-2026-12-22.json`, and every first and last estimate still has the same saved-address id as its yard):

| Customer | Own address after | Saved Ship To (unchanged) | First estimate's Ship To | Last estimate's Ship To |
|---|---|---|---|---|
| ST-V36-2 Shop | 1000 KLO Road, Kelowna, British Columbia V1Y 4X8 | ST-V36-2 Yard, 3602 Richter Street, V1Y 3T7 | S13430-19875: ST-V36-2 Yard, 3602 Richter Street | S13430-19899: ST-V36-2 Yard, 3602 Richter Street |
| ST-V36-4 Shop | 1000 KLO Road, Kelowna, British Columbia V1Y 4X8 | ST-V36-4 Yard, 3604 Richter Street, V1Y 3T9 | S13430-19900: ST-V36-4 Yard, 3604 Richter Street | S13430-20400: ST-V36-4 Yard, 3604 Richter Street |
| ST-V36-5 Shop | 1000 KLO Road, Kelowna, British Columbia V1Y 4X8 | ST-V36-5 Yard, 3605 Richter Street, V1Y 3V1 | S13430-20401: ST-V36-5 Yard, 3605 Richter Street | S13430-20900: ST-V36-5 Yard, 3605 Richter Street |

- So changing the customer's own address did not move any estimate off its yard. Each estimate still names the saved yard address (same saved-address id as in `results/<key>.json`).
- The script that made the change is `change_bulk_own_address.mjs` (Edit Customer → Save in the browser, one customer at a time).
- The script gives new customers this own address by default (`--shop-street`, `--shop-postal`), so a rebuilt set needs no change.
- The pictures `bulk-st-v36-*-own-address-question.png` below were taken BEFORE this change, when the extra question still appeared.

## Look only: is the PRD v36 behaviour on the branch yet? **No**, on v26.50.3-2d2209a at 17:50–17:56 UTC

Path for each customer:
1. Customers → the customer → Edit Customer (pencil).
2. Open the **Ship To** dropdown.
3. Press the **edit** pencil beside "<key> Yard". The "Edit Address" window opens.
4. Type a Contact Phone (2505550136) and press **Save**.
5. (Only before 22 Dec 17:57 UTC, when the own address was the yard:) press **Keep This Address**. The "Update them too?" question appears. Now Save goes straight to it.

| Customer | What the question shows | "Show all" | Message refusing more than 500 | Buttons |
|---|---|---|---|---|
| ST-V36-2 (25) | "25 open estimates use ST-V36-2 Yard. Update them too?" and **all 25** estimates listed, then "Invoiced documents never change." | none | none | Just The Saved Address, Update All |
| ST-V36-5 (500) | "500 open estimates use ST-V36-5 Yard. Update them too?" and **all 500** listed | none | none | both, enabled |
| ST-V36-4 (501) | "501 open estimates use ST-V36-4 Yard. Update them too?" and **all 501** listed | none | **none**: Update All is offered and enabled | both, enabled |

**So the branch still has the earlier behaviour: every document is listed, there is no "Show all", and nothing refuses 501.**
- The branch's code also has no "Show all" in its Ship To windows.
- After each look, I pressed **Cancel** in the address window and closed Edit Customer without saving. **Update All was never pressed**, nor Just The Saved Address.
- Read back afterwards, each saved address is unchanged (phone still empty, same street). The estimates still use it.

Pictures (ShopView, signed in as Admin, location South Dallas Service Center, browser time zone UTC):
- `bulk-st-v36-2-own-address-question.png`, `bulk-st-v36-4-own-address-question.png`, `bulk-st-v36-5-own-address-question.png`: the "This is the customer's own address" question.
- `bulk-st-v36-2-update-them-too.png`, `bulk-st-v36-4-update-them-too.png`, `bulk-st-v36-5-update-them-too.png`: the "Update them too?" question.
- `…-update-them-too-bottom.png`: the same window scrolled to its buttons.

## For the test cases (when the branch gets the PRD v36 change)

- **Show all:** use ST-V36-2 (25 estimates).
- **Exactly at the limit (500):** use ST-V36-5.
- **Over the limit:** use ST-V36-4 (501).
- **Do not press Update All on ST-V36-4 or ST-V36-5** unless the case says to. It changes hundreds of estimates, and the record is then used up. If a case needs it, make a fresh set with a new key using the script.
- A redeploy that resets the branch's data removes these records. Run the script again with the same keys to rebuild them; the numbers will differ.

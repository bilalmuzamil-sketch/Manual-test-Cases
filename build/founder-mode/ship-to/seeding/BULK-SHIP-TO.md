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

**Each customer's own address is the same as its yard.** For example, ST-V36-4 Shop is at 3604 Richter Street.
- So when a tester edits the yard and presses Save, the app first asks "This is the customer's own address. Use This customer instead?".
- Press **Keep This Address** to reach the "Update them too?" question.
- The script now gives new customers a different own address by default (1000 KLO Road, V1Y 4X8), so later runs do not get this extra question.

## How it was made

Script: `bulk_ship_to_orders.mjs`, in this folder. It uses only the app's own API, signed in the way a tester's browser is.

| Run | Started (UTC) | Finished (UTC) | Median call time | Pauses for a slow site |
|---|---|---|---|---|
| ST-V36-2, 25 | 17:31:35 | 17:32:02 | 668 ms | 0 |
| ST-V36-4, 501 | 17:32:40 | 17:40:12 | 634 ms | 0 |
| ST-V36-5, 500 | 17:40:30 | 17:48:02 | 604 ms | 0 |

- 3 at a time; no failures.
- The site's home page answered in about 0.4 s throughout.

**What the script does:**
1. Customer "<key> Shop", contact "<key> Contact" and unit "<key> Unit".
2. The saved address, with the same call the Customer page makes: `customers/{customer}/ship-to-addresses`, which answered 201.
3. Each work order: create, then set its Ship To with the same call the work order's Customer card makes: `work-orders/{id}/ship-to`, mode "saved". **Work-order create has no Ship To field**, so Ship To is always set right after create.
4. It reads each work order back and records its number, status and Ship To name.

Running it again with the same key carries on where it stopped; nothing is made twice.

```
source build/testing-tools/ensure_bridge.sh
CHROME_BIN=/usr/bin/google-chrome node build/founder-mode/ship-to/seeding/bulk_ship_to_orders.mjs \
  --app https://sv13430.qa.shopview.com --api sv13430api.qa.shopview.com --sso /tmp/cln-qa13430/sso.txt \
  --location b3c8c820-f815-4cf1-8938-10956c5ee71a --key ST-V36-4 --count 501 \
  --street "3604 Richter Street" --city Kelowna --province "British Columbia" --postal "V1Y 3T9" --parallel 3
```

The sign-in file stays in /tmp and is never written to the results.

## Look only: is the PRD v36 behaviour on the branch yet? **No**, on v26.50.3-2d2209a at 17:50–17:56 UTC

Path for each customer:
1. Customers → the customer → Edit Customer (pencil).
2. Open the **Ship To** dropdown.
3. Press the **edit** pencil beside "<key> Yard". The "Edit Address" window opens.
4. Type a Contact Phone (2505550136) and press **Save**.
5. Press **Keep This Address**. The question appears.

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

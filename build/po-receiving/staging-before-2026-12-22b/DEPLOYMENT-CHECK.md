# PO and Receiving — is the feature on staging yet? (22 Dec 2026, second batch)

**Result: NOT deployed. The "before" side can still be taken.**

- Checked: 22 Dec 2026, 06:53–06:54 UTC (11:53 Asia/Karachi; 21 Dec 23:53 America/Edmonton), before any role or picture work for this batch.
- Staging app version marker (`<meta name="app-version">` on https://app.staging.shopview.com/): **v26.50.3-b388dda** (same as the 04:59 UTC check this morning; every picture in this batch carries the same version).
- Signed in through the dev quick-login as Admin (template_slug `administrator`, 113 permissions), location **Staging Heavy Duty - 9919**.
- Same three markers as the 21 Dec and 22 Dec morning checks (PRD "Fast, Flexible Purchase Orders and Receiving").

| # | Marker that exists only once the feature is deployed | What staging shows | Picture |
|---|---|---|---|
| 1 | A Tasks page under Supply Chain in the Parts left navigation (`/parts/tasks`) | SUPPLY CHAIN: Returns, Purchase Orders, Vendor Invoices, Vendors. **No Tasks entry.** `/parts/tasks` shows the app's "Page not found" page ("This URL is in the shop... indefinitely", Back To Work Orders). | `_deployment-check/01-parts.png`, `_deployment-check/02-parts-tasks-route.png` |
| 2 | New PO can save a Draft | New PO opens the old "New Purchase Order" dialog; its only save button is **"Save & Close"**; no Draft choice and no Draft status on the Purchase Orders list. | `_deployment-check/03-purchase-orders.png`, `_deployment-check/04-new-po.png` |
| 3 | "Receive Selected" shows once a PO is ticked | With one PO ticked the page shows "1 selected" and a close (X) button only; **no "Receive Selected" button**. | `_deployment-check/05-one-po-ticked.png` |

Pictures taken at 1600×1000, deviceScaleFactor 2, browser time zone America/Edmonton, as Admin Shopview.

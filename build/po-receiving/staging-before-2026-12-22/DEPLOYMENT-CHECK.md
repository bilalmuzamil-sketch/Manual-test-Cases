# PO and Receiving — is the feature on staging yet? (22 Dec 2026)

**Result: NOT deployed. The "before" side can still be taken.**

- Checked: 22 Dec 2026, 04:59–05:03 UTC (09:59–10:03 Asia/Karachi; 21 Dec 21:59 America/Edmonton).
- Staging app version marker (`<meta name="app-version">` on https://app.staging.shopview.com/): **v26.50.3-b388dda** (yesterday's check was on v26.50.3-f7114a1, so staging was redeployed overnight; the feature is still absent).
- Signed in through the dev quick-login as Admin (template_slug `administrator`, 113 permissions), location **Staging Heavy Duty - 9919**.
- Markers are the same three the 21 Dec check used (PRD "Fast, Flexible Purchase Orders and Receiving").

| # | Marker that exists only once the feature is deployed | What staging shows today | Picture |
|---|---|---|---|
| 1 | A Tasks page under Supply Chain in the Parts left navigation (`/parts/tasks`) | Parts left navigation, SUPPLY CHAIN: Returns, Purchase Orders, Vendor Invoices, Vendors. **No Tasks entry.** `/parts/tasks` shows the app's "Page not found" page. | `_deployment-check/01-parts.png`, `_deployment-check/02-parts-tasks-route.png` |
| 2 | New PO can save a Draft | The New PO button opens the old "New Purchase Order" dialog; its only save button is **"Save & Close"**; no Draft choice. No Draft status on the Purchase Orders list. | `_deployment-check/03-purchase-orders.png`, `_deployment-check/04-new-po.png` |
| 3 | "Receive Selected" shows once a PO is ticked | The Purchase Orders list has tick boxes. With one PO ticked the page shows "1 selected" and a close (X) button only; **no "Receive Selected" button**. Each row keeps its own "Receive" button. | `_deployment-check/05-one-po-ticked.png` |

Correction to the 21 Dec check: it said the Purchase Orders list had no tick boxes. Its own picture (`staging-before-2026-12-21/_deployment-check/03-purchase-orders.png`) shows tick boxes on that day too; they are not a sign of the feature. Ticking one PO today showed no "Receive Selected", so the marker still says NOT deployed.

Pictures taken at 1600×1000, deviceScaleFactor 2, browser time zone America/Edmonton, as Admin Shopview.

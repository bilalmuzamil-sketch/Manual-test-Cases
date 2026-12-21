# PO and Receiving — is the feature on staging yet? (21 Dec 2026)

**Result: NOT deployed. The "before" side can be taken.**

- Checked: 21 Dec 2026, 15:03–15:10 UTC (20:03–20:10 Asia/Karachi).
- Staging app version marker (`<meta name="app-version">` on https://app.staging.shopview.com/): **v26.50.3-f7114a1**.
- Signed in through the dev quick-login as Admin (template_slug `administrator`), location **Staging Heavy Duty - 9919**.
- Source for the markers: PRD "Fast, Flexible Purchase Orders and Receiving", Confluence 943128585 v146 (read 21 Dec 2026).

| # | Marker that exists only once the feature is deployed (PRD) | What staging shows today | Picture |
|---|---|---|---|
| 1 | S1-R41 / line 190: "Tasks sits under Supply Chain in the Parts left navigation"; "A blue New pill shows next to Tasks in the Parts left navigation for one working week from release day." | Parts left navigation, SUPPLY CHAIN section: Returns, Purchase Orders, Vendor Invoices, Vendors. **No Tasks entry and no New pill.** | `_deployment-check/01-parts.png` |
| 2 | S1-R2: "Show four tabs in the Tasks workspace, in this order: Requested, Auth To Order, Inventory and Receive." | Opening `/parts/tasks` shows "Looks like this page took a coffee break... permanently ☕" (the app's not-found page). The routes `/parts/supply-chain/tasks`, `/supply-chain/tasks` and `/tasks` show the same page. **No Tasks page, so no tabs.** | `_deployment-check/02-parts-tasks-route.png` |
| 3 | Line 97 / S2-R9: "New PO can save a Draft"; Draft lines "show Draft as its status". | Purchase Orders list: no row has the status Draft (statuses seen: Ordered, Partial Delivery). The New PO button opens the old "New Purchase Order" dialog, whose only save button is **"Save & Close"**; there is no Draft choice. | `_deployment-check/03-purchase-orders.png`, `_deployment-check/04-new-po.png` |
| 4 | S15-R26: "Receive Selected shows once a PO is ticked" (with tick boxes on the Purchase Orders list). | Purchase Orders list has no tick boxes and no "Receive Selected" button; each row has its own "Receive" button only. | `_deployment-check/03-purchase-orders.png` |

The "Order parts" permission was not used as a marker: the PRD says it exists "as today" (S16-R20), so it does not show whether the feature is deployed.

Pictures taken at 1600×1000, deviceScaleFactor 2, browser time zone America/Edmonton.

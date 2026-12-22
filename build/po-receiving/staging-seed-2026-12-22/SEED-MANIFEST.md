# Staging data — PO and Receiving, 22 Dec 2026

Task (QA lead, 22 Dec 2026): *"Set up the staging data for those cases"*. Staging only. Version **v26.50.3-b388dda**; feature **not deployed** (checked 2026-12-22T09:47:39.900Z: no Tasks under Supply Chain, /parts/tasks gives the 404 page).

Location **Staging Heavy Duty - 9919**, time zone America/Edmonton (Mountain Time); browser time zone America/Edmonton; pictures 1600x1000 at 2x. **No shared setting was changed** (Require Ordering Parts on, Require Receiving Parts Before Completion off, read back 2026-12-22T10:08:23.589Z). Nothing was left on purpose.

| Case | TMS | Status | Records (real numbers) | Pictures |
|---|---|---|---|---|
| PR-S15-S11 | [C10007425](https://shopview.testrail.io/index.php?/cases/view/10007425) | DONE (records from 21 Dec 2026 re-used, checked still open today; per-case user made today) | workOrder: S2-48307<br>po: the work order's PO, shown as S2-48307 on the Purchase Orders list (S-48307 inside the app)<br>part: PR-S15-S11-A, quantity 2, cost $10.00, ordered from PR-S15-S11 Vendor, nothing received, line approved | 2 |
| PR-S15-S12 | [C10007426](https://shopview.testrail.io/index.php?/cases/view/10007426) | DONE (records from 21 Dec 2026 re-used, checked still open today; per-case user made today) | partSale: P2-3106 (Approved)<br>po: shown as P2-3106 (P-3106 inside the app)<br>part: PR-S15-S12-A, quantity 2, cost $10.00, ordered, nothing received | 2 |
| PR-S15-S13 | [C10007427](https://shopview.testrail.io/index.php?/cases/view/10007427) | DONE (record from 21 Dec 2026 re-used, checked still open today; per-case user made today) | po: inventory PO I2-1684 (I-1684 inside the app)<br>line: PR-S15-S13-A, quantity 2, cost $10.00, ordered, nothing received | 1 |
| PR-S5-42 | [C10006895](https://shopview.testrail.io/index.php?/cases/view/10006895) | DONE (records from 21 Dec 2026 re-used, checked still open today; per-case user made today) - one name in the case differs | workOrder: S2-48295<br>po: shown as S2-48295 (S-48295 inside the app), status Partial delivery<br>parts: PR-S5-42 Radiator (PR-S5-42-RAD), quantity 1, cost $300.00, received on vendor invoice PR-S5-42-1; PR-S5-42 Hose (PR-S5-42-HOSE), quantity 1, cost $20.00, ordered, not received | 2 |
| PR-S15-S19 | [C10007790](https://shopview.testrail.io/index.php?/cases/view/10007790) | DONE (made today) | po: inventory PO I2-1719 (I-1719 inside the app)<br>line: PR-S15-S19-A, quantity 3, cost $10.00<br>receipt: 1 received on vendor invoice PR-S15-S19-INV ($10.00) with "Receive As Order Fulfilled"; the PO is Fulfilled with 2 never received | 3 |
| PR-S15-S20 | [C10007791](https://shopview.testrail.io/index.php?/cases/view/10007791) | BLOCKED - the required state cannot be made on today's staging | workOrder: S2-48459<br>po: S2-48459 (S-48459 inside the app), Ordered<br>part: PR-S15-S20-A, quantity 3, cost $10.00, ordered, nothing received (left as it is) | 1 |
| PR-S15-S21 | [C10007792](https://shopview.testrail.io/index.php?/cases/view/10007792) | PARTLY DONE - records made; "Require Ordering Parts" NOT turned off (needs the QA lead's decision) | workOrder: S2-48460<br>part: PR-S15-S21-A, quantity 1, cost $25.00, sell $37.50, vendor PR-S15-S21 Vendor, line approved, not ordered: status "Auth To Order" read back from the app; the case user (no Order parts right) sees the "Auth To Order" pill and no Order button (picture 01). The Order button for a user with Order parts was not checked today | 1 |
| PR-S15-S22 | [C10007793](https://shopview.testrail.io/index.php?/cases/view/10007793) | PARTLY DONE - records made; "Require Ordering Parts" NOT turned off (needs the QA lead's decision) | workOrder: S2-48461<br>part: PR-S15-S22-A, quantity 1, cost $25.00, sell $37.50, vendor PR-S15-S22 Vendor, line approved, not ordered: status "Auth To Order" read back from the app; the case user (no Order parts right) sees the "Auth To Order" pill and no Order button (picture 01). The Order button for a user with Order parts was not checked today | 1 |
| PR-S14-48 | [C10007787](https://shopview.testrail.io/index.php?/cases/view/10007787) | DONE WITH A FINDING - "before" pictures taken as PR-S14-48b Tester, because PR-S14-48 Tester cannot reach Save | part: inventory part PR-S14-48-AB12 "PR-S14-48 Seal" at Staging Heavy Duty - 9919 (cost $10.00, sell $15.00, quantity 0), made 2026-12-22 09:50:17 UTC | 7 |
| PR-S15-S18 | [C10007789](https://shopview.testrail.io/index.php?/cases/view/10007789) | BLOCKED - a work order with two open POs for one vendor cannot be made on today's staging | workOrder: S2-48462<br>po: S2-48462 (S-48462 inside the app) for PR-S15-S18 Napa, Ordered<br>partA: PR-S15-S18-A, quantity 1, cost $30.00, ordered | 2 |
| PR-INV-097 | [C10007779](https://shopview.testrail.io/index.php?/cases/view/10007779) | READY ON THE SHOPVIEW SIDE - received and sent 22 Dec 2026 11:10 UTC; the QuickBooks picture of the bill is still to be taken | po: IGOKU-1 for PR-INV-97 Vendor: 3 x $40.00 = $120.00, was Ordered, now fully received<br>part: PRINV97-BRK "PR-INV-97 Brake Pad", cost $40.00<br>receipt: vendor invoice PRINV97-1, Qty 3, Tax $6.00, Total $126.00, received 11:10:25 UTC by PR-INV-97 Tester | 13 |
| PR-S19-12 | [C10007796](https://shopview.testrail.io/index.php?/cases/view/10007796) | LOOK ONLY - Open API is on for the staging organisation | — | 1 |

## Per case

### PR-S15-S11 — Deleting a release-day PO sends its work-order part back to Auth To Order

TMS [C10007425](https://shopview.testrail.io/index.php?/cases/view/10007425) · **DONE (records from 21 Dec 2026 re-used, checked still open today; per-case user made today)**

- **User:** PR-S15-S11 Tester · role **PR-S15-S11 Role** · rights read back: perms, crossToggles, viewMode

- **Records:** {"madeOn": "2026-12-21 15:23 UTC (staging-before-2026-12-21)", "vendor": "PR-S15-S11 Vendor", "customer": "PR-S15-S11 Customer", "workOrder": "S2-48307", "po": "the work order's PO, shown as S2-48307 on the Purchase Orders list (S-48307 inside the app)", "part": "PR-S15-S11-A, quantity 2, cost $10.00, ordered from PR-S15-S11 Vendor, nothing received, line approved"}

- **Sentences for the case text (Rule 151), for TMS once the QA lead agrees:**
  - Sign in as "PR-S15-S11 Tester" (role "PR-S15-S11 Role").
  - Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).
  - On staging, before the feature was deployed there, work order S2-48307 was made for customer "PR-S15-S11 Customer" with one approved line holding vendor part "PR-S15-S11-A", quantity 2, cost $10.00, ordered from "PR-S15-S11 Vendor" on PO S2-48307, nothing received.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `PR-S15-S11/01-po-detail.png` | PO S-48307 (work order S2-48307) for PR-S15-S11 Vendor: PR-S15-S11-A, quantity 2 at $10.00, ordered, nothing received - open | PR-S15-S11 Tester | 2026-12-22T10:02:03 |
| `PR-S15-S11/02-work-order-parts.png` | Work order S2-48307 for PR-S15-S11 Customer, Parts tab: PR-S15-S11-A Awaiting | PR-S15-S11 Tester | 2026-12-22T10:02:15 |

### PR-S15-S12 — Deleting a release-day PO sends its part-sale part back to Auth To Order

TMS [C10007426](https://shopview.testrail.io/index.php?/cases/view/10007426) · **DONE (records from 21 Dec 2026 re-used, checked still open today; per-case user made today)**

- **User:** PR-S15-S12 Tester · role **PR-S15-S12 Role** · rights read back: perms, crossToggles, viewMode · *The app added "Part sales → View" with "Part sales → Create & Edit" (not asked).*

- **Records:** {"madeOn": "2026-12-21 15:38 UTC", "vendor": "PR-S15-S12 Vendor", "customer": "PR-S15-S12 Customer", "partSale": "P2-3106 (Approved)", "po": "shown as P2-3106 (P-3106 inside the app)", "part": "PR-S15-S12-A, quantity 2, cost $10.00, ordered, nothing received"}

- **Sentences for the case text (Rule 151), for TMS once the QA lead agrees:**
  - Sign in as "PR-S15-S12 Tester" (role "PR-S15-S12 Role").
  - Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).
  - On staging, before the feature was deployed there, part sale P2-3106 was made for customer "PR-S15-S12 Customer", authorized, with vendor part "PR-S15-S12-A", quantity 2, cost $10.00, ordered from "PR-S15-S12 Vendor" on PO P2-3106, nothing received.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `PR-S15-S12/01-po-detail.png` | PO P-3106 (part sale P2-3106) for PR-S15-S12 Vendor: PR-S15-S12-A, quantity 2 at $10.00, ordered, nothing received - open | PR-S15-S12 Tester | 2026-12-22T10:02:54 |
| `PR-S15-S12/02-part-sale.png` | Part sale P2-3106 for PR-S15-S12 Customer (Approved) with PR-S15-S12-A Awaiting | PR-S15-S12 Tester | 2026-12-22T10:03:03 |

### PR-S15-S13 — Deleting a release-day PO with an inventory line puts nothing on Tasks

TMS [C10007427](https://shopview.testrail.io/index.php?/cases/view/10007427) · **DONE (record from 21 Dec 2026 re-used, checked still open today; per-case user made today)**

- **User:** PR-S15-S13 Tester · role **PR-S15-S13 Role** · rights read back: perms, crossToggles, viewMode

- **Records:** {"madeOn": "2026-12-21 15:23 UTC", "vendor": "PR-S15-S13 Vendor", "po": "inventory PO I2-1684 (I-1684 inside the app)", "line": "PR-S15-S13-A, quantity 2, cost $10.00, ordered, nothing received", "minQuantity": "no inventory part \"PR-S15-S13-A\" exists at the location, so no Min quantity is set"}

- **Sentences for the case text (Rule 151), for TMS once the QA lead agrees:**
  - Sign in as "PR-S15-S13 Tester" (role "PR-S15-S13 Role").
  - Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).
  - On staging, before the feature was deployed there, inventory PO I2-1684 was made for "PR-S15-S13 Vendor" with one line "PR-S15-S13-A", quantity 2, cost $10.00, ordered, nothing received. No inventory part "PR-S15-S13-A" exists at the location, so it has no Min quantity.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `PR-S15-S13/01-po-detail.png` | Inventory PO I2-1684 for PR-S15-S13 Vendor: PR-S15-S13-A, quantity 2 at $10.00, ordered, nothing received - open | PR-S15-S13 Tester | 2026-12-22T10:03:42 |

### PR-S5-42 — Release-day PO: Delete PO keeps the received part, rest goes to Auth To Order

TMS [C10006895](https://shopview.testrail.io/index.php?/cases/view/10006895) · **DONE (records from 21 Dec 2026 re-used, checked still open today; per-case user made today) - one name in the case differs**

- **User:** PR-S5-42 Tester · role **PR-S5-42 Role** · rights read back: perms, crossToggles, viewMode · *The app added "Vendor and order management → Create & Edit" when the role was saved with "Delete" (the case names View + Delete only). Work orders → View also brings the full view mode and Stats rights; See Financial Data brings labor financials (app behaviour, not asked).*

- **Records:** {"madeOn": "2026-12-21 15:58 UTC", "vendor": "PR-S5-42 Vendor", "customer": "PR-S5-42 Customer", "workOrder": "S2-48295", "po": "shown as S2-48295 (S-48295 inside the app), status Partial delivery", "parts": ["PR-S5-42 Radiator (PR-S5-42-RAD), quantity 1, cost $300.00, received on vendor invoice PR-S5-42-1", "PR-S5-42 Hose (PR-S5-42-HOSE), quantity 1, cost $20.00, ordered, not received"]}

- **Could not set up / finding:** The case names the vendor invoice "PR-S5-42-INV"; the radiator was received on 21 Dec 2026 on vendor invoice "PR-S5-42-1". No step checks the invoice number, so the sentence below names PR-S5-42-1 rather than making a second work order (a second "PR-S5-42 Hose" on the Receive tab would make step 6 fail). The role also carries Vendor and order management → Create & Edit, which the app adds whenever Delete is on.

- **Sentences for the case text (Rule 151), for TMS once the QA lead agrees:**
  - Sign in as "PR-S5-42 Tester" (role "PR-S5-42 Role"; the app also gives it "Vendor and order management → Create & Edit", which it adds with "Delete").
  - Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).
  - On staging, before the feature was deployed there, work order S2-48295 was made for customer "PR-S5-42 Customer" with one approved line whose PO S2-48295 holds "PR-S5-42 Radiator" (received on vendor invoice "PR-S5-42-1") and "PR-S5-42 Hose" (ordered, not received) from "PR-S5-42 Vendor"; the PO is still open.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `PR-S5-42/01-po-detail.png` | PO S-48295 (work order S2-48295) for PR-S5-42 Vendor: PR-S5-42 Radiator received on vendor invoice PR-S5-42-1, PR-S5-42 Hose ordered and not received - open (partial delivery) | PR-S5-42 Tester | 2026-12-22T10:04:23 |
| `PR-S5-42/02-work-order-parts.png` | Work order S2-48295 for PR-S5-42 Customer, Parts tab: Radiator received, Hose Awaiting | PR-S5-42 Tester | 2026-12-22T10:04:34 |

### PR-S15-S19 — A PO closed short as fulfilled stays off Tasks and never turns Overdue

TMS [C10007790](https://shopview.testrail.io/index.php?/cases/view/10007790) · **DONE (made today)**

- **User:** PR-S15-S19 Tester · role **PR-S15-S19 Role** · rights read back: perms, crossToggles, viewMode

- **Records:** {"madeAt": "PO made 2026-12-22 09:49:47 UTC; 1 of 3 received through the Receive Parts screen at 09:52 UTC", "vendor": "PR-S15-S19 Vendor", "po": "inventory PO I2-1719 (I-1719 inside the app)", "line": "PR-S15-S19-A, quantity 3, cost $10.00", "receipt": "1 received on vendor invoice PR-S15-S19-INV ($10.00) with \"Receive As Order Fulfilled\"; the PO is Fulfilled with 2 never received", "receiveScreen": {"questionShown": "Delivery status close Delivered quantities of one or more order items are less than expected Receive As Order Fulfilled Receive As Partial Delivery", "saveAnswer": 201}}

- **Sentences for the case text (Rule 151), for TMS once the QA lead agrees:**
  - Sign in as "PR-S15-S19 Tester" (role "PR-S15-S19 Role").
  - Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).
  - On staging, before the feature was deployed there (22 Dec 2026), inventory PO I2-1719 was made for "PR-S15-S19 Vendor" with one line "PR-S15-S19-A", quantity 3, cost $10.00; 1 was received on vendor invoice "PR-S15-S19-INV" with "Receive As Order Fulfilled", so the PO closed with 2 never received. The PO number is I2-1719.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `PR-S15-S19/01-receive-parts-filled.png` | Receive Parts for inventory PO I2-1719: Qty Received 1 of 3, Vendor Invoice # "PR-S15-S19-INV", before clicking the receive button (set-up step, as Admin) | Admin Shopview | 2026-12-22T09:52:02 |
| `PR-S15-S19/02-order-status-question.png` | The "Delivery status" question after clicking receive: "Delivered quantities of one or more order items are less than expected" with "Receive As Order Fulfilled" and "Receive As Partial Delivery"; "Receive As Order Fulfilled" was clicked (set-up step, as Admin) | Admin Shopview | 2026-12-22T09:52:05 |
| `PR-S15-S19/03-po-detail.png` | Inventory PO I2-1719 for PR-S15-S19 Vendor after receiving 1 of 3 PR-S15-S19-A on PR-S15-S19-INV with "Receive as order fulfilled": closed, 2 never received | PR-S15-S19 Tester | 2026-12-22T10:05:13 |

### PR-S15-S20 — A job part still Awaiting on a PO closed as fulfilled shows on the Receive tab

TMS [C10007791](https://shopview.testrail.io/index.php?/cases/view/10007791) · **BLOCKED - the required state cannot be made on today's staging**

- **User:** PR-S15-S20 Tester · role **PR-S15-S20 Role** · rights read back: perms, crossToggles, viewMode

- **Records:** {"madeAt": "2026-12-22 09:49:52 UTC (ordered 09:49:54)", "vendor": "PR-S15-S20 Vendor", "customer": "PR-S15-S20 Customer", "workOrder": "S2-48459", "po": "S2-48459 (S-48459 inside the app), Ordered", "part": "PR-S15-S20-A, quantity 3, cost $10.00, ordered, nothing received (left as it is)"}

- **Could not set up / finding:** Today's app offers "Receive As Order Fulfilled" only on an inventory PO: the Receive Parts screen asks the fulfilled/partial question only when the PO has no work order (app code useReceiveView needsDeliveryStatusConfirm = no work order and short-received; seen on screen for PR-S15-S19). A work-order PO is received through a different save with no fulfilled choice. Two tries to close PO S2-48459 as fulfilled through the receive save the inventory screen uses answered 500 and changed nothing (read back: still Ordered, 0 received); the same 500 happened for PR-S5-42 on 21 Dec. The old "Accept Delivery" page (/accept-delivery/<id>) opens empty for this PO, and its fulfilled button would mark every part Received, not Awaiting. So no screen today leaves a job part "Awaiting" on a PO closed as fulfilled, and no "before" picture of that state could be taken. Second finding: the sign-in line (Vendor and order management → View, Work orders → View, See Financial Data) gives no "Parts" tab on the work order (picture 01): the Parts tab needs "Work orders → Order parts" too, so step 2 cannot be done as written.

- **Sentences for the case text:** none yet; the case is blocked (see above).

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `PR-S15-S20/01-work-order-no-parts-tab.png` | Work order S2-48459: this user has no Parts tab: PR-S15-S20-A, quantity 3, ordered on PO S-48459, nothing received. NOT the case's required state (the PO could not be closed as "order fulfilled") | PR-S15-S20 Tester | 2026-12-22T10:05:53 |

### PR-S15-S21 — With ordering off, a part left at Auth To Order before release is on Receive

TMS [C10007792](https://shopview.testrail.io/index.php?/cases/view/10007792) · **PARTLY DONE - records made; "Require Ordering Parts" NOT turned off (needs the QA lead's decision)**

- **User:** PR-S15-S21 Tester · role **PR-S15-S21 Role** · rights read back: perms, crossToggles, viewMode

- **Records:** {"madeAt": "2026-12-22 09:49:59 UTC", "vendor": "PR-S15-S21 Vendor", "customer": "PR-S15-S21 Customer", "workOrder": "S2-48460", "part": "PR-S15-S21-A, quantity 1, cost $25.00, sell $37.50, vendor PR-S15-S21 Vendor, line approved, not ordered: status \"Auth To Order\" read back from the app; the case user (no Order parts right) sees the \"Auth To Order\" pill and no Order button (picture 01). The Order button for a user with Order parts was not checked today"}

- **Could not set up / finding:** The case needs Require Ordering Parts turned off before the deployment and still off when it runs (the release-day move of S15-R32 reads the setting at deployment). On staging this setting belongs to the whole organisation (Foothills Group Inc.: Settings → Work Orders, one value for every location), so it cannot be turned off "at a location used only by these cases". Turning it off now, until an unknown deployment day, would change ordering for every staging user and every other case (most need it on). It was left ON and nothing was toggled. Options for the QA lead: (a, recommended) turn it off just before the deployment, once the deployment time is known, and keep it off until PR-S15-S21 and, 11 days later, PR-S15-S22 have run, telling the other testers; (b) turn it off now and leave it off until then; (c) use a second staging organisation (we have no sign-in for one).

- **Sentences for the case text (Rule 151), for TMS once the QA lead agrees:**
  - Sign in as "PR-S15-S21 Tester" (role "PR-S15-S21 Role").
  - Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).
  - On staging, before the feature was deployed there, with 'Require Ordering Parts' on, work order S2-48460 was made for customer "PR-S15-S21 Customer" with one approved line holding vendor part "PR-S15-S21-A" (quantity 1, cost $25.00, vendor "PR-S15-S21 Vendor"), not ordered (status "Auth To Order"); then 'Require Ordering Parts' was turned off on [date and time], still before the deployment.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `PR-S15-S21/01-work-order-lines.png` | Work order S2-48460 for PR-S15-S21 Customer: approved line with PR-S15-S21-A, quantity 1 at $25.00, vendor PR-S15-S21 Vendor, not ordered (Require Ordering Parts on) | PR-S15-S21 Tester | 2026-12-22T10:06:33 |

### PR-S15-S22 — With ordering off, a part left at Auth To Order turns Overdue after release

TMS [C10007793](https://shopview.testrail.io/index.php?/cases/view/10007793) · **PARTLY DONE - records made; "Require Ordering Parts" NOT turned off (needs the QA lead's decision)**

- **User:** PR-S15-S22 Tester · role **PR-S15-S22 Role** · rights read back: perms, crossToggles, viewMode

- **Records:** {"madeAt": "2026-12-22 09:50:07 UTC", "vendor": "PR-S15-S22 Vendor", "customer": "PR-S15-S22 Customer", "workOrder": "S2-48461", "part": "PR-S15-S22-A, quantity 1, cost $25.00, sell $37.50, vendor PR-S15-S22 Vendor, line approved, not ordered: status \"Auth To Order\" read back from the app; the case user (no Order parts right) sees the \"Auth To Order\" pill and no Order button (picture 01). The Order button for a user with Order parts was not checked today"}

- **Could not set up / finding:** The case needs Require Ordering Parts turned off before the deployment and still off when it runs (the release-day move of S15-R32 reads the setting at deployment). On staging this setting belongs to the whole organisation (Foothills Group Inc.: Settings → Work Orders, one value for every location), so it cannot be turned off "at a location used only by these cases". Turning it off now, until an unknown deployment day, would change ordering for every staging user and every other case (most need it on). It was left ON and nothing was toggled. Options for the QA lead: (a, recommended) turn it off just before the deployment, once the deployment time is known, and keep it off until PR-S15-S21 and, 11 days later, PR-S15-S22 have run, telling the other testers; (b) turn it off now and leave it off until then; (c) use a second staging organisation (we have no sign-in for one).

- **Sentences for the case text (Rule 151), for TMS once the QA lead agrees:**
  - Sign in as "PR-S15-S22 Tester" (role "PR-S15-S22 Role").
  - Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).
  - On staging, before the feature was deployed there, with 'Require Ordering Parts' on, work order S2-48461 was made for customer "PR-S15-S22 Customer" with one approved line holding vendor part "PR-S15-S22-A" (quantity 1, cost $25.00, vendor "PR-S15-S22 Vendor"), not ordered (status "Auth To Order"); then 'Require Ordering Parts' was turned off on [date and time], still before the deployment.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `PR-S15-S22/01-work-order-lines.png` | Work order S2-48461 for PR-S15-S22 Customer: approved line with PR-S15-S22-A, quantity 1 at $25.00, vendor PR-S15-S22 Vendor, not ordered (Require Ordering Parts on) | PR-S15-S22 Tester | 2026-12-22T10:07:13 |

### PR-S14-48 — The duplicate part number message reads as before the release

TMS [C10007787](https://shopview.testrail.io/index.php?/cases/view/10007787) · **DONE WITH A FINDING - "before" pictures taken as PR-S14-48b Tester, because PR-S14-48 Tester cannot reach Save**

- **User:** PR-S14-48 Tester · role **PR-S14-48 Role** · rights read back: perms, crossToggles, viewMode

- **Records:** {"part": "inventory part PR-S14-48-AB12 \"PR-S14-48 Seal\" at Staging Heavy Duty - 9919 (cost $10.00, sell $15.00, quantity 0), made 2026-12-22 09:50:17 UTC", "afterSaveCheck": "still exactly one PR-S14-48 part at the location (the refused save made nothing)"}

- **Could not set up / finding:** The before/after comparison must use the same user on both sides (Rule 141). PR-S14-48 Tester (exactly the two rights the case names) hits "Access restricted" after typing the part number, so the "before" duplicate message was captured as PR-S14-48b Tester (the same two rights plus Work orders → View). Decision for the QA lead: (recommended) change the case to sign in as "PR-S14-48b Tester" and add Work orders → View to its sign-in line, so the after side matches these pictures; or keep the case as it is, knowing it cannot reach step 5 on today's staging. Today's message reads "PR-S14-48-AB12 already exists at this location." with "Please try to resolve this." below it, at the bottom right; it names the stored number in capitals with dashes, not the typed "pr-s14-48 ab*12".

- **Sentences for the case text (Rule 151), for TMS once the QA lead agrees:**
  - Sign in as the user "PR-S14-48b Tester" whose role has 'Part Library and Inventory → View', 'Part Library and Inventory → Create & Edit' and 'Work orders → View'.
  - Use the staging site for both sides, at Staging Heavy Duty - 9919, signed in as "PR-S14-48b Tester" as when the "before" screenshots were taken (22 Dec 2026), with the app time zone of the location (America/Edmonton, Mountain Time) and the browser and computer time zone America/Edmonton.
  - The inventory part "PR-S14-48-AB12", description "PR-S14-48 Seal", was made on staging at Staging Heavy Duty - 9919 on 22 Dec 2026, before the deployment.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `PR-S14-48/01-inventory-list.png` | Inventory list opened from "Inventory" in the Parts left navigation (signed in as PR-S14-48 Tester) | PR-S14-48 Tester | 2026-12-22T09:58:31 |
| `PR-S14-48/02-new-inventory-part-form.png` | The empty "New Inventory Part" form | PR-S14-48 Tester | 2026-12-22T09:58:35 |
| `PR-S14-48/03-form-filled.png` | After typing "pr-s14-48 ab*12" in Part Number, the app looked the number up (that lookup was refused for this user) and opened the "Access restricted" page instead of the form. Today PR-S14-48 Tester, with only the two Part Library and Inventory rights the case names, cannot reach Save. | PR-S14-48 Tester | 2026-12-22T09:58:38 |
| `PR-S14-48b/01-inventory-list.png` | Inventory list opened from "Inventory" in the Parts left navigation (signed in as PR-S14-48b Tester) | PR-S14-48b Tester | 2026-12-22T10:00:42 |
| `PR-S14-48b/02-new-inventory-part-form.png` | The empty "New Inventory Part" form | PR-S14-48b Tester | 2026-12-22T10:00:46 |
| `PR-S14-48b/03-form-filled.png` | Part number "pr-s14-48 ab*12" and description "PR-S14-48 Seal Copy" typed, before saving | PR-S14-48b Tester | 2026-12-22T10:00:50 |
| `PR-S14-48b/04-duplicate-message.png` | "Before" picture: after Save, a red message at the bottom right reads "PR-S14-48-AB12 already exists at this location. Please try to resolve this." and the form stays open (nothing saved). The message names the stored number PR-S14-48-AB12 in capitals with dashes, not the typed "pr-s14-48 ab*12". | PR-S14-48b Tester | 2026-12-22T10:00:52 |

### PR-S15-S18 — A second vendor's part goes on the newest PO of a work order with several

TMS [C10007789](https://shopview.testrail.io/index.php?/cases/view/10007789) · **BLOCKED - a work order with two open POs for one vendor cannot be made on today's staging**

- **User:** PR-S15-S18 Tester · role **PR-S15-S18 Role** · rights read back: perms, crossToggles, viewMode · *The app added "Vendor and order management → View" with "Create & Edit" (not asked).*

- **Records:** {"madeAt": "2026-12-22 09:50:23 UTC (A ordered 09:50:25)", "vendors": ["PR-S15-S18 Napa", "PR-S15-S18 Valley"], "customer": "PR-S15-S18 Customer", "workOrder": "S2-48462", "po": "S2-48462 (S-48462 inside the app) for PR-S15-S18 Napa, Ordered", "partA": "PR-S15-S18-A, quantity 1, cost $30.00, ordered", "partB": "not made"}

- **Could not set up / finding:** Today every part ordered on a work order goes on that work order's one open PO (proven on 21 Dec 2026 for PR-S15-S17: ordering the second part put it on the older PO S2-48309). Today's New PO cannot send a line to a work order. So "an older and a newer PO for PR-S15-S18 Napa, both ordered" cannot exist before the deployment, and part B was not ordered (it would only join PO S2-48462). Way round for the QA lead: receive PR-S15-S18-A in full so S2-48462 closes, then order PR-S15-S18-B onto a new PO. But then the older PO is received, not ordered, and a fully received PO leaves the Purchase Orders list, so step 5 ("Only the two noted POs are listed") would change. Recommended: hold the case with PR-S15-S17 as a PO question ("can a work order have two open POs for one vendor before the release?"), not the way round. If the QA lead chooses the way round, it must be done before the deployment.

- **Sentences for the case text:** none yet; the case is blocked (see above).

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `PR-S15-S18/01-work-order-parts.png` | Work order S2-48462 for PR-S15-S18 Customer, Parts tab: PR-S15-S18-A (PR-S15-S18 Napa) ordered on the work order's only PO; the second Napa PO could not be made | PR-S15-S18 Tester | 2026-12-22T10:07:56 |
| `PR-S15-S18/02-po-detail.png` | The work order's PO S-48462 for PR-S15-S18 Napa holding PR-S15-S18-A, quantity 1 at $30.00, ordered | PR-S15-S18 Tester | 2026-12-22T10:08:04 |

### PR-INV-097 — A US QuickBooks company gets its bill with no tax from ShopView

TMS [C10007779](https://shopview.testrail.io/index.php?/cases/view/10007779) · **READY ON THE SHOPVIEW SIDE - received and sent 22 Dec 2026 11:10 UTC; the QuickBooks picture of the bill is still to be taken**

- **Records:** {"location": "Las Goku (US, America/Detroit) - the only US staging location connected to QuickBooks", "vendor": "PR-INV-97 Vendor (tax Exempt)", "part": "PRINV97-BRK \"PR-INV-97 Brake Pad\", cost $40.00", "po": "IGOKU-1 for PR-INV-97 Vendor: 3 x $40.00 = $120.00, was Ordered, now fully received", "receipt": "vendor invoice PRINV97-1, Qty 3, Tax $6.00, Total $126.00, received 11:10:25 UTC by PR-INV-97 Tester", "user": "PR-INV-97 Tester, role PR-INV-97 Role", "detailFile": "PR-INV-097/pr-inv-097-staging-snapshot-2026-12-22.json"}

- **Look only:** {"quickBooksSide": {"status": "NOT SEEN YET", "what": "At 11:12 UTC the QA lead's sandbox session opened https://sandbox.qbo.intuit.com and switched to \"Sandbox Company US f5a8\" (company id 9341457694439760). The session was not saved after that first browser run, so the next run landed on Intuit's \"Let's get you in to QuickBooks\" sign-in page; stopped there, no password typed. The bill was not found yet, so which company holds it is NOT proved (playbook §T guessed \"QA 2 US\" for Las Goku from customer names only).", "lookFor": "At https://sandbox.qbo.intuit.com, in each US sandbox company (start with \"Sandbox Company US f5a8\", then \"QA 2 US\"): Expenses > Vendors > PR-INV-97 Vendor (QuickBooks vendor id 200000021) > the Bill with Bill no. PRINV97-1, bill date 12/22/2026, due 01/21/2027; one line \"PR-INV-97 Brake Pad\" (PRINV97-BRK) for $120.00 on the Inventory Asset account; total $120.00, NOT $126.00; no tax amount and no tax line from ShopView. The company that holds it is the proof (record + amount), never the company name alone.", "needs": "A fresh QuickBooks sandbox session export from the QA lead; the next run keeps one browser for the whole check and saves the session back."}, "feature": {"answer": "no", "checkedAt": "2026-12-22T11:09:46.397Z", "how": "Parts menu has no Tasks; /parts/tasks is a not-found page; the Purchase Orders list has no Draft status and no Receive Selected button", "note": "Staging moved from v26.50.3-b388dda (09:47 UTC) to v26.50.4-9ad9

- **Could not set up / finding:** The QuickBooks picture of bill PRINV97-1 is not taken yet: the QA lead's QuickBooks sandbox session worked for one browser run (it opened "Sandbox Company US f5a8"), but it was not saved back after that run, so the next run met Intuit's sign-in page and stopped (no password typed). Needs a fresh sandbox session export. What to look for is in lookOnly.quickBooksSide.lookFor. ShopView itself shows no QuickBooks status for a vendor invoice; the evidence that the bill went out is that Unexported Items stayed empty and PR-INV-97 Vendor appeared in QuickBooks (id 200000021) after the receive.

- **Sentences for the case text (Rule 151), for TMS once the QA lead agrees:**
  - Work at a US location connected to QuickBooks (Settings > QuickBooks shows it connected, and every row in its Accounts section is mapped). On staging the snapshot used Las Goku, whose mapping was left on purpose for this test on 22 Dec 2026.
  - Sign in as the user "PR-INV-97 Tester" whose role has 'Vendor and order management > View', 'Vendor and order management > Create & Edit' and 'See Financial Data'.
  - Use the staging site for both sides, at the same US location, signed in as "PR-INV-97 Tester", with the location's time zone and the same browser time zone, as when the "before" pictures were taken (22 Dec 2026).
  - The "before" side was taken on staging on 22 Dec 2026 before the deployment: purchase order IGOKU-1 for "PR-INV-97 Vendor" (3 "PR-INV-97 Brake Pad" at $40.00) was received as vendor invoice PRINV97-1 with Tax 6.00 at 11:10 UTC; its QuickBooks bill is in the QuickBooks company that location is connected to.
  - For the "after" side, create a new vendor invoice the same way after the deployment (a new PO for "PR-INV-97 Vendor" with 3 "PR-INV-97 Brake Pad" at $40.00, a new Vendor Invoice # such as PRINV97-2), and open its bill in the QuickBooks company your US location is connected to.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `PR-INV-097/01-quickbooks-staging-heavy-duty-9919.png` | Earlier look (Canadian location, for comparison only): Settings > QuickBooks at Staging Heavy Duty - 9919, as Admin | Admin Shopview | 2026-12-22T10:10:10 |
| `PR-INV-097/02-las-goku-quickbooks-accounts-before.png` | Las Goku, Settings > QuickBooks BEFORE mapping: Accounts rows show "Select Account" (unmapped), as Admin | Admin Shopview | 2026-12-22T11:02:17 |
| `PR-INV-097/03-las-goku-quickbooks-accounts-after.png` | Las Goku, Settings > QuickBooks AFTER mapping (left on purpose): every Accounts row mapped, Taxes row Exempt mapped, as Admin | Admin Shopview | 2026-12-22T11:16:51 |
| `PR-INV-097/04-step1-purchase-orders-list.png` | Step 1: Parts › Purchase Orders as PR-INV-97 Tester at Las Goku; the row IGOKU-1 for PR-INV-97 Vendor, Ordered, $120.00, with its Receive button | PR-INV-97 Tester (Account Access Mode) | 2026-12-22T11:10:13 |
| `PR-INV-097/05-step2-receive-screen.png` | Step 2: after clicking Receive on the IGOKU-1 row: the receive screen for PR-INV-97 Vendor with 3 PR-INV-97 Brake Pad at $40.00 | PR-INV-97 Tester (Account Access Mode) | 2026-12-22T11:10:21 |
| `PR-INV-097/06-step3-vendor-invoice-number.png` | Step 3: Vendor invoice # typed as PRINV97-1 | PR-INV-97 Tester (Account Access Mode) | 2026-12-22T11:10:22 |
| `PR-INV-097/07-step4-qty-received-3.png` | Step 4: Qty received 3 | PR-INV-97 Tester (Account Access Mode) | 2026-12-22T11:10:22 |
| `PR-INV-097/08-step5-tax-field-selected.png` | Step 5: the Tax field under Subtotal clicked | PR-INV-97 Tester (Account Access Mode) | 2026-12-22T11:10:23 |
| `PR-INV-097/09-step6-tax-6-00.png` | Step 6: Tax 6.00 typed; Subtotal $120.00, Total shown | PR-INV-97 Tester (Account Access Mode) | 2026-12-22T11:10:24 |
| `PR-INV-097/11-step7-after-receive-parts.png` | Step 7: after clicking Receive parts (1): the screen ShopView shows once the 3 brake pads are received | PR-INV-97 Tester (Account Access Mode) | 2026-12-22T11:10:33 |
| `PR-INV-097/12-vendor-invoices-list.png` | Parts › Vendor Invoices as PR-INV-97 Tester: the row for vendor invoice PRINV97-1, PR-INV-97 Vendor | PR-INV-97 Tester (Account Access Mode) | 2026-12-22T11:10:43 |
| `PR-INV-097/13-vendor-invoice-PRINV97-1.png` | The vendor invoice PRINV97-1 opened as PR-INV-97 Tester | PR-INV-97 Tester (Account Access Mode) | 2026-12-22T11:10:51 |
| `PR-INV-097/14-unexported-items-report-admin.png` | Reports > Unexported Items at Las Goku after the receive: Customers (0), Vendors (0), Journal Entries (0), as Admin | Admin Shopview | 2026-12-22T11:11:06 |

### PR-S19-12 — API: vendor invoice total is the amount owed, with freight and each charge

TMS [C10007796](https://shopview.testrail.io/index.php?/cases/view/10007796) · **LOOK ONLY - Open API is on for the staging organisation**

- **Look only:** {"where": "Settings (Administration) left menu → \"Open API\" (route /administration/open-api), tabs API Keys / Activity Log, link API Documentation, button Create API Key", "orgFeature": "organisation feature \"openapi\" is on", "existingKeys": 35, "note": "The picture blurs the Key Prefix column. No key was made or changed. A tester needs their own key from Create API Key (or an existing one from its owner), and the vendor invoice PRS19-12-INV still has to be made (not asked in this task).", "checkedAt": "2026-12-22T10:10:25.863Z"}

- **Sentences for the case text (Rule 151), for TMS once the QA lead agrees:**
  - Have Open API access for the test company: on staging, Settings → "Open API" → "Create API Key" (Open API is on for the staging organisation).

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `PR-S19-12/01-open-api-page.png` | Settings → Open API page (API Keys tab) at Staging Heavy Duty - 9919, as Admin; the Key Prefix column is blurred | Admin Shopview | 2026-12-22T10:10:25 |

## Users and roles made today

| User | Role | Rights read back from the app |
|---|---|---|
| PR-S5-42 Tester | PR-S5-42 Role | perms, crossToggles, viewMode |
| PR-S15-S11 Tester | PR-S15-S11 Role | perms, crossToggles, viewMode |
| PR-S15-S12 Tester | PR-S15-S12 Role | perms, crossToggles, viewMode |
| PR-S15-S13 Tester | PR-S15-S13 Role | perms, crossToggles, viewMode |
| PR-S15-S18 Tester | PR-S15-S18 Role | perms, crossToggles, viewMode |
| PR-S15-S19 Tester | PR-S15-S19 Role | perms, crossToggles, viewMode |
| PR-S15-S20 Tester | PR-S15-S20 Role | perms, crossToggles, viewMode |
| PR-S15-S21 Tester | PR-S15-S21 Role | perms, crossToggles, viewMode |
| PR-S15-S22 Tester | PR-S15-S22 Role | perms, crossToggles, viewMode |
| PR-S14-48 Tester | PR-S14-48 Role | perms, crossToggles, viewMode |
| PR-S14-48b Tester | PR-S14-48b Role | catalogInventoryCreateAndEdit, catalogInventoryView, woFullViewMode, woViewStats, workOrdersView |

Deployment check pictures: `_deployment-check/01..03`.

## PR-INV-097 — QuickBooks "before" picture (22 Dec 2026, ~11:45 UTC)
- Test case PR-INV-097 (TMS C10007779), "A US QuickBooks company gets its bill with no tax from ShopView".
- At https://sandbox.qbo.intuit.com the bill sent from the US staging location Las Goku is in company **QA 2 US** (9341457600987037). Proved by the record itself: vendor "PR-INV-97 Vendor", Bill #PRINV97-1, 12/22/2026, found only there; not found in "STAGING Canada" or "Sandbox Company US f5a8" (pictures 17, 18).
- The bill (picture 16): one line "PRINV97-BRK-PR-INV-97 Brake Pad", Inventory Asset, $120.00, Tax box unticked; Total $120.00; Balance due $120.00. ShopView's receipt showed Tax $6.00 and Total $126.00, so the $6.00 tax was not sent to QuickBooks.
- Vendor page (picture 15): one Bill PRINV97-1, $120.00, open balance $120.00.
- The test case stays general ("the QuickBooks company your US location is connected to"); the company name is recorded here only as a fact of today's snapshot.

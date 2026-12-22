# Ship To — labels read on the QA site, 22 Dec 2026 (second visit)

- **Site:** https://sv13430.qa.shopview.com (the Ship To branch), version marker `v26.50.3-2d2209a`, signed in through the branch quick-login as Admin.
- **Location:** South Dallas Service Center (the ZZAUTOTEST work orders below belong to it; another sign-in on the same back end had moved the shared Admin to Fort Worth Fleet Center at about 15:06 UTC, so I switched back to South Dallas at 15:10 UTC).
- **Look-only purpose.** Labels, clicks and "can a tester do this by hand". Nothing here is an expected result: expected results come from the PRD only (Rule 57).
- **Not done:** no email sent, no invoice created (Cancel was pressed in the discount window every time; invoices for both work orders: 0), no TMS write.

## Records I made (all ZZAUTOTEST, at South Dallas Service Center)

| Record | What it is |
|---|---|
| Customer **ZZAUTOTEST ST22b Shop** | contact ZZAUTOTEST ST22b, unit ZZAUTOTEST ST22b, saved Ship To addresses **ZZAUTOTEST ST22b Yard** (2311 Water Street, Kelowna, BC V1Y 9R8) and **ZZAUTOTEST ST22b North** (2313 Water Street, Kelowna, BC V1Y 9S2) |
| Work order **S13430-19861** | line 1 "ZZAUTOTEST fixed price line" Complete, $100 fixed price; line 2 "Service - Detail interior and exterior" Approved (not finished). Left Approved |
| Work order **S13430-19862** | one Complete $100 fixed-price line and a $500 work order discount ("ZZAUTOTEST discount larger than subtotal"). Marked reviewed, so it is now **Complete, not invoiced** |
| Customer **ZZAUTOTEST ST22b NoAddress** | made through Customers → New Customer with only the name, for item (g) |

## The review setting (changed and put back, with pictures)

"Require Review Before Completion" is one setting for the whole organization (Settings → Work Orders tab), not per location, so switching location could not help. I turned it off, read the labels, and turned it straight back on, three times:

| Turned off (UTC) | Turned back on (UTC) | Proof |
|---|---|---|
| 14:49:02 | 14:51:37 | server value read back `true` |
| 14:56:07 | 14:58:58 | `r9-review-restored-3-after-reload.png`: the switch is on after a page reload, server value `true` |
| 15:03:38 | 15:05:28 | `r3x-review-restored-3-after-reload.png`: the switch is on after a page reload, server value `true` |

Final value at the end of the visit: **on** (`true`). The confirmation windows read *"Turn off Require Review Before Completion? … Cancel / Turn Off"* and *"Turn on Require Review Before Completion? … Cancel / Turn On"*. In my automated runs the server still had the old value 15 s after Turn Off or Turn On was pressed, so each change was finished through the same settings save the page uses. **Not proved to be a product problem**: it may be my automation. A manual tester should re-check it by hand once.

## Main goal and (a) — "Create Invoice" on the bar above the lines

- **Label:** **Create Invoice** (capital I) on the dark bar above the lines. The bar reads `2 selected | Create Invoice | Complete Line | More ▾ | ✕` (`a4`, `a5`).
- **Clicks:** Work Orders → open the work order → Lines tab. Point at a line row: a tick box appears at the left of the row (it is hidden until you point at the row). Tick the box, or use the tick box in the column header to tick every line (`c1` was taken that way).
- **When it shows (seen with review off):**
  - Only the unfinished line (line 2) ticked → **Create Invoice** shows (`a2`).
  - Only the completed line (line 1) ticked, while line 2 is still open → **no Create Invoice**; the bar shows only `More ▾` and `✕` (`a3`).
  - Both lines ticked → **Create Invoice** (`a4`).
  - With review on, the bar never showed Create Invoice (first visit, same day).
- A tester **can** do this by hand. It needs review turned off for the organization (the setting is org-wide).

## (b) — Ship To on the same page

- The Customer card on the left of the work order shows **Bill To** and **Ship To**. Clicking Ship To opens a list: `<customer name> This customer`, each saved address (`ZZAUTOTEST ST22b North Kelowna, BC ✓ ✎`), and `+ Add Address` (`b1`).
- With both lines still ticked I picked "ZZAUTOTEST ST22b Yard": it saved, the lines stayed ticked and the bar still showed **Create Invoice** (`b2`).
- **A tester can pick a Ship To and then click Create Invoice on the lines bar without leaving the page.**

## (c) — Slowing the Ship To save to 5 s (route delay on the save only)

The save is one request per pick. While it was running:

| What | During the save | Picture |
|---|---|---|
| Ship To field | greyed out (cannot be clicked), with a spinning circle; shows the previous address | `c1`, `c3`, `c4` |
| Lines bar **Create Invoice** | **greyed out with a spinner** (cannot be clicked); normal again when the save ends (`c1b`) | `c1` |
| Top **Create Invoice** (work order ready to invoice, S13430-19862) | **greyed out with a spinner** | `c4` |
| "⋮" menu (top right) on S13430-19861 | **Print Work Order greyed out**; **Create invoice still clickable** | `c2` |
| "⋮" menu on S13430-19862 (Complete) | Print Work Order greyed out; no Create invoice item (the top button is the way in) | `c5` |
| Finance tab **Create Invoice** | shows a spinner (busy) during the save | `c3` |
| **Edit Address** (pencil beside a saved address → change → Save) | Save first asks *"1 open work order uses ZZAUTOTEST ST22b North. Update it too? Work order S13430-19862 Invoiced documents never change."* with **Just The Saved Address** / **Update All** (`c6b`). After choosing, both buttons and the ✕ are greyed out with a spinner until the save ends; the window then closes (`c6c`, `c6d`) | `c6a`–`c6d` |

The "⋮" menu with Create invoice still clickable during a save is a label observation only; whether that is right is for the PRD and its cases.

## (d) — How long a real save takes, and slowing it without browser tools

- Real Ship To saves measured: **245, 250, 252 and 269 ms** (picking a saved address or "This customer"); adding a new address saved in **249 and 342 ms**.
- That is too short to click anything "during the save" by hand. I saw **no way inside the app** to make it longer. Without Chrome's developer tools (network throttling), a manual tester cannot reliably hit the saving moment; the offline check in (e) is the nearest thing a tester can do by hand (it keeps the save waiting).

## (e) — "Discount exceeds subtotal" window (S13430-19862: $100 line, $500 discount)

- **Getting there:** the work order needed a contact first (with no contact, **Mark Reviewed** and **Create Invoice** are greyed out). Then **Mark Reviewed** (top right) → the work order turns Complete → **Create Invoice** (top right).
- **Clicking Create Invoice** switches the page to the **Finance** tab and opens **"Discount exceeds subtotal"**: *"The total discount exceeds this work order's subtotal. The subtotal will be reduced to $0.00, but any tax on the taxable base is still owed. The remaining $389.50 will be carried as a customer credit. Continue?"* with **Continue**, **Cancel** and **✕** (`e2`). I pressed **Cancel** each time; the work order stayed Complete and no invoice was made.
- **(1) In the moment before the window covers the page:** the Ship To field was **greyed out** straight after the click and could not be opened within 1.5 s (`e1`). **A tester cannot pick a Ship To in that moment.**
- **(2) While the window is open:** the window covers the page; the Ship To field **cannot be clicked** (`e3`). **A tester cannot pick a Ship To while it is open.**
- **Offline, pick first:** with the browser offline, picking a Ship To leaves the field greyed out with a spinner and the top **Create Invoice greyed out with a spinner**; still the same after 4 s; **no message appeared** (`e4`, `e4b`). Create Invoice could not be clicked (`e5`).
- **Offline, Create Invoice first:** the button turned **greyed out with a spinner** and the Ship To field greyed out; **the discount window did not open** within 3 s and **no message appeared** (`e6`).
- A tester **can** do the offline checks by hand (Chrome's "Offline" switch, or unplugging the network/turning Wi-Fi off) — that switch is in DevTools, so "turn Wi-Fi off" is the DevTools-free way.

## (f) — "⋮" menu on a work order with an unfinished line, review off

S13430-19861 (one Complete line, one Approved line): Work Orders → open the work order → **⋮** (top right, beside New Line). Items: **Audit Log**, **Timesheets (0)**, **Add Work Order Fee / Discount**, **Print Work Order**, **Create invoice** (small i), **Delete Work Order** (`f1`).

## (g) — New Customer with no address

Customers → **New Customer**. Fields: **Name \*** (the only one marked required), Phone, Address 1, Address 2, City, ZIP/Postal code, State/Province, Country (Canada), Credit Terms (COD), Credit Limit, Bill Invoices To (This Customer), Ship To, Sales Representative, Notes, Website, IBS (`g1`).
With only the name typed, **Save worked**: customer "ZZAUTOTEST ST22b NoAddress" was created with no address, and a **New Contact** window opened next (left unsaved) (`g2`, `g3`). **A tester can save a customer with no address.**

## (h) — Part sale delete

Parts → **Part Sales** → open a part sale (P2-430, Estimate) → **⋮** (top right). Items: **Audit Log**, **Add Part Sale Fee / Discount**, **Set Status ▸**, **Delete Part Sale** (`h2`). Nothing was pressed.

## Pictures

All in this folder; `observations.json` lists each with its time, address and the version marker. `scripts/` holds the browser scripts (the sign-in cookie is read from `/tmp` and is not in this repository).

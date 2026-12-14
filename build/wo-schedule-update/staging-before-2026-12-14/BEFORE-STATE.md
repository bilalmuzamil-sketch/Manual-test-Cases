# WO/Schedule Update: staging "before" state and screenshots (14 Dec 2026)

Feature squad: **WO/Schedule Update**. Cases S10-01, S10-02, S10-03, S10-04, S10-06 and S10-08 (keys in
`build/wo-schedule-update/authoring/cases_s10.py`). These pictures were taken on staging before the feature was deployed there.
No test case, TMS/TestRail record, Jira ticket or Slack message was touched.

## Conditions (the same for the "after" pictures)

| Item | Value |
|---|---|
| Environment | Staging, https://app.staging.shopview.com (API api.staging.shopview.com) |
| Build marker | `v26.50.1-d05a5e0`, checked at 15:05 UTC (start), 15:56 UTC and 15:58 UTC (end). The feature was **not** on staging at any point: the colour list read Blue, Teal, Violet, Pink, Cyan, Amber, Grey (no "No color", no "Green") |
| User | DEV MODE quick-login **"Admin"**, display name **Admin Shopview** (admin@shopview.com) |
| Location (S10-01, -02, -03, -06, -08) | **Staging Lethbridge - 4310** (`f8a8b802…`). Header showed "Staging Lethbridge - 4310" and `localStorage.location` = that id on every ShopHub picture (checked by the script before each picture) |
| Location (S10-04 only) | **DVI Test** (`39522bc6…`). Header showed "DVI Test", `localStorage.location` = that id |
| App time-zone setting | Settings > Locations, "Timezone" column: Staging Lethbridge - 4310 = **America/Edmonton**; DVI Test = **Pacific/Fiji**. Settings > Settings has no time-zone field. Note: staging and the browser both treat America/Edmonton as UTC-6 in Dec 2026 / Jan 2027 (a 12:00 shift is stored as 18:00 UTC) |
| Browser time zone | Playwright `timezoneId` **America/Edmonton** (Lethbridge pictures); **Pacific/Fiji** (S10-04) |
| Window | 1600 x 1000, deviceScaleFactor 2 (pictures are 3200 x 2000), headless Chromium 158 |
| Mode | Light (app setting `localStorage.mode` = "light", body class `body--light`, checked before each picture) |
| Locale | en-US |

How a location was chosen: profile menu > Change Location (the tester's way), which writes `localStorage.location`. Each
script then re-read `localStorage.location` and the header before every picture. AccountingHub pages have **no location
name in their header** (only the avatar), so for those pictures only `localStorage.location` was checked.

## Are colour names per location or per organization?

**Per location.** `GET /api/schedule/color-labels` read at all 9 locations the Admin user reaches: before the rename, only
Staging Heavy Duty - 9919 had a renamed colour (Grey = "Did not arrive", not ours). After renaming Teal at DVI Test, DVI Test
shows Teal = "WSR-S10-4 Ready" and every other location, Staging Lethbridge - 4310 included, still has no renamed colour
(`labels-after-rename.txt`). The app's own rename request is `PUT /api/schedule/color-labels {"labels":[{"color":"teal","label":"WSR-S10-4 Ready"}]}`,
sent with the current location. So **no S10-03 / S10-04 conflict**: S10-03 is at Lethbridge (no renamed colour there, before
or after), S10-04 at DVI Test. Staging Heavy Duty - 9919 was not used for S10-03 because a colour is already renamed there.
"Nobody has ever renamed a colour" can only be checked as "no colour is renamed now" (`isCustom` false for all 7).

## Records created (all tagged WSR-S10-n; nothing else was changed except the S10-04 rename)

Every technician: active, Role **Technician**, Time Clock on, Technician on, department Service, email
`zz.wsr.s10-n.techa@staging.shopview.local` (invitation never accepted). Every customer has one contact
"WSR-S10-n Contact" and one asset, Unit "WSR-S10-n Unit". Every work order: **Approved**, 1 line **Approved/Authorized**,
Lead Technician = that case's Tech A (the line's labor is assigned to Tech A too), created 14 Dec 2026. Each shift is 60 minutes,
12:00 PM to 1:00 PM local time.

| Case | Location | Technician | Customer | Work order | Line | Shifts (Jan 2027, 12:00 PM) and colours |
|---|---|---|---|---|---|---|
| S10-01 | Staging Lethbridge - 4310 | WSR-S10-1 Tech A | WSR-S10-1 Customer | **S3-43753** | WSR-S10-1 Line 1 | Mon 11 Blue · Tue 12 Teal · Wed 13 Amber · Thu 14 Violet · Fri 15 Grey (week Jan 11 – 17) |
| S10-02 | Staging Lethbridge - 4310 | WSR-S10-2 Tech A | WSR-S10-2 Customer | **S3-43754** | WSR-S10-2 Line 1 | Mon 18 Blue · Tue 19 Teal · Wed 20 Amber · Thu 21 Violet · Fri 22 Pink · Sat 23 Grey · Sun 24 Cyan (week Jan 18 – 24) |
| S10-03 | Staging Lethbridge - 4310 | WSR-S10-3 Tech A | WSR-S10-3 Customer | **S3-43755** | WSR-S10-3 Line 1 | Tue 12 (Blue, the default) |
| S10-04 | DVI Test | WSR-S10-4 Tech A | WSR-S10-4 Customer | **S1-43757** (number 43757 from the API; S1- is DVI Test's prefix, as on its other work orders) | WSR-S10-4 Line 1 | Tue 12, 12:00 PM Fiji time (Blue, the default). **Teal renamed to "WSR-S10-4 Ready" at DVI Test** at about 15:55 UTC |
| S10-06 | Staging Lethbridge - 4310 | WSR-S10-6 Tech A | WSR-S10-6 Customer | **S3-43756** | WSR-S10-6 Line 1 | Wed 13 **Violet** |
| S10-08 | Staging Lethbridge - 4310 | none needed | none | none | none | none |

Line names: the lines were created from canned lines ("Mount, balance, and install 6 new tires" at Lethbridge, "Test DVI Line" at
DVI Test) and then renamed in the app's Edit Line dialog. That dialog also saved the tech story text "Tech story missing." (the
app's own value; not typed by us).

Shift colours were set with the app's own request (captured from the shift card's colour list on WSR-S10-1's Tue 12 shift):
`PATCH /api/schedule/shifts/{id} {"reassign":false,"changeNote":false,"scope":"shift","color":"<hex>"}`. The shift blocks'
classes in the S10-01 and S10-02 pictures read blue, teal, amber, violet, (pink,) grey, (cyan) in that order.

Shift ids (for the "after" session): S10-01 aeb03317, 8f8feea2, 43831f85, 0f6d5052, 4dca94f1 · S10-02 7b4822a2, 444443a7, 52fb06c1,
db5ced0a, f8c54808, f1bcf432, 9f42c098 · S10-03 c6a92e31 · S10-04 be710e2d · S10-06 6600be61 (first 8 characters).

## Screenshots

All taken as Admin Shopview, light mode, 1600 x 1000 at deviceScaleFactor 2.

| File | Case | What it shows | Location shown | Browser TZ | UTC time |
|---|---|---|---|---|---|
| `S10-01-before-schedule-week-view.png` | S10-01 | Schedule > Week, Jan 11 – 17, 2027, scrolled so the WSR-S10-1 Tech A row is in view; its five shifts Blue, Teal, Amber, Violet, Grey | Staging Lethbridge - 4310 | America/Edmonton | 2026-12-14T15:45:33Z |
| `S10-02-before-schedule-week-view.png` | S10-02 | Schedule > Week, Jan 18 – 24, 2027, WSR-S10-2 Tech A row in view; seven shifts Blue, Teal, Amber, Violet, Pink, Grey, Cyan | Staging Lethbridge - 4310 | America/Edmonton | 2026-12-14T15:45:39Z |
| `S10-03-before-shift-color-list.png` | S10-03 | Week Jan 11 – 17, WSR-S10-3 shift (Tue Jan 12) opened, colour list open: Blue, Teal, Violet, Pink, Cyan, Amber, Grey | Staging Lethbridge - 4310 | America/Edmonton | 2026-12-14T15:45:48Z |
| `S10-04-before-shift-color-list.png` | S10-04 | Week Jan 11 – 17, WSR-S10-4 shift (Tue Jan 12) opened, colour list open after the rename: Blue, **WSR-S10-4 Ready**, Violet, Pink, Cyan, Amber, Grey | DVI Test | Pacific/Fiji | 2026-12-14T15:55:53Z |
| `S10-06-before-work-orders-list-row.png` | S10-06 | Work Orders > All > List, searched "WSR-S10-6 Customer": one row, S3-43756, Approved, no colour column | Staging Lethbridge - 4310 | America/Edmonton | 2026-12-14T15:46:12Z |
| `S10-08-before-module-menu-shophub.png` | S10-08 | Module menu opened from ShopHub (Work Orders behind): ShopHub and AccountingHub icon tiles | Staging Lethbridge - 4310 | America/Edmonton | 2026-12-14T15:46:14Z |
| `S10-08-before-module-menu-accountinghub.png` | S10-08 | The same module menu opened from AccountingHub (Dashboard behind) | AccountingHub (no location in header; `localStorage.location` = Lethbridge) | America/Edmonton | 2026-12-14T15:46:24Z |
| `S10-08-before-accountinghub-dashboard-selected-item.png` | S10-08 | AccountingHub Dashboard with "Dashboard" selected in the side menu (the selected-item colour the design compares) | as above | America/Edmonton | 2026-12-14T15:46:25Z |
| `S10-08-before-new-bill-sync-chip.png` | S10-08 | AccountingHub > Bills > New bill (opened, **not saved**) with the "Won't sync to ShopView" chip beside the title (the record the design's own picture uses) | as above | America/Edmonton | 2026-12-14T15:46:46Z |
| `S10-08-before-explore-accountinghub-TECH-USER-supplementary.png` | S10-08 (supplementary) | The Explore AccountingHub page, seen as the **DEV MODE "Tech" user (Tech ShopView)**, not the Admin user | Staging Heavy Duty - 9919 (the Tech user's location; AccountingHub header shows none) | America/Edmonton | 2026-12-14T15:57:54Z |

Notes on how each picture was reached (the "after" tester should do the same):
- S10-01 / S10-02: the Week view lists about 90 people, so the case's technician row is below the fold; the picture is the window
  after scrolling that row to the middle. Week reached from "Today" (Dec 14 – 20, 2026) by pressing the next-week arrow 4 times
  (S10-01) or 5 times (S10-02).
- S10-06: the Work Orders page opened with the user's saved "Assigned to me" chip already on; it was left on and the row still shows.
  The URL in the picture is `/workorders?assigned_to_me=1&search=WSR-S10-6+Customer`.
- S10-08: no record was saved in AccountingHub.

## Not done, and why

- **S10-08, Explore AccountingHub as the Admin user: not possible.** The app sends `/explore-accounting` straight back to the
  AccountingHub Dashboard for anyone whose organization has AccountingHub and who holds Accounting view (route guard in the app's
  own code; tried at 15:46:34 UTC: redirected to `/accounting`). The Admin user has both, so no Admin picture of that page can
  exist, before or after. A supplementary picture was taken as the Tech user, who does reach it; it is **not** under the same
  user. The case needs a decision: use the Tech user for that step (and say so in the case), or drop the Explore page and use the
  AccountingHub Dashboard picture (its selected side-menu item is the colour the design's "outside-explore" picture compares).
- Everything else is done.

## Clean-up and side effects

- The S10-04 rename (Teal = "WSR-S10-4 Ready" at DVI Test) stays; the "after" check needs it.
- The scripts moved the Admin user's server-side location while probing; it was put back on its default, Staging Heavy Duty - 9919,
  at 15:58 UTC (`restore_admin_location.mjs`). The browser's location is set by the browser itself, as above.
- Nothing created by anyone else was changed.

## Scripts in this folder (no secrets; cookies are read at run time from `/tmp`)

`boot.mjs` (sign-in with the fixed conditions, location switch, pickers) · `lib.mjs` · `create_staff_ui.mjs` (first technician
through the New Staff Member dialog; captured `POST /api/iam/create`) · `create_staff_api.mjs` · `tech_toggle_ui.mjs` /
`tech_toggle_api.mjs` (Technician on; captured `POST /api/staff/{staff_id}/change`) · `seed_wo.mjs` (customer, contact, asset,
work order, canned line, lead technician via `POST /api/work-orders/change-lead-technician`) · `rename_line_ui.mjs` · `create_shifts.mjs` ·
`color_ui.mjs` / `set_color.mjs` · `shoot_lethbridge.mjs` · `shoot_dvi.mjs` (rename + S10-04 picture) · `read_tz_setting.mjs` ·
`check_color_labels_per_location.mjs` · `find_staff.mjs` · `restore_admin_location.mjs`. Logs: `shots-lethbridge.json`,
`shots-dvi.json`, `shots-tech.json`, `labels-after-rename.txt`.

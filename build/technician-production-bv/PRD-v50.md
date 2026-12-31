|  |  |
| --- | --- |
| **Epic** | [SV-12778](https://shopview.atlassian.net/browse/SV-12778) |
| **Owner** | @Chris Ward |
| **Status** | Draft - 2026-12-31 |
| **Design** | [Technician Production (design canvas)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf) |
| **Technical plan** | [Technician Production (technical implementation plan)](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=1102970919) |
| **Design authority** | @Chris Ward |

## 1. Business Case

Shops that pay technicians flat rate, or that track what each technician brings in, have no ShopView report that shows hours and dollars per technician. Technician Efficiency shows hours but no dollars; Sales, Sales By Customer and Sales By Representative show dollars but never by technician. Customers ask for this directly and often: "Flat-Rate Technician Pay Report Based on Completed Line Hours" (#22482), "Flat-Rate Technician Compensation Report Based on Billed Hours" (#80492), "Flat-Rate Technician Compensation Report by Completed Labor Hours" (#80557), "Per-Technician Revenue Report Including Parts and Labor" (#3805), "Technician Revenue Report by Parts and Labor Per Week" (#22024), "Provide Billed Hours and Revenue by Technician Report" (#222571). How often the gap costs a shop, and how much, is not measured.

This PRD adds a new report, Technician Production, under Reports. It shows each technician's hours and labor and parts dollars for finished or invoiced work orders, with every line behind those figures. It also adds a summary card to My Timesheets, so a technician sees their own clocked, completed and invoiced hours without asking a manager for the report. Both are read only: they change no work order, invoice, timesheet or pay setting. From release, a technician who has finished work can no longer be deleted, only deactivated (S4-E5). No other report changes, except that the Reports menu groups the technician reports together.

### Workarounds

- Flat-rate payroll worked out by hand in a spreadsheet: "Manual Spreadsheet Workaround for Flat-Rate Technician Payroll" (#10921) and "Flat-Rate Technician Pay Is Hard to Manage in Current System" (#7082). Who does it and how often: the shop's payroll owner, each pay period. Time it costs: not measured.
- A spreadsheet export per labor rate to pay by service type: "Tiered Labor Rate Spreadsheet Export for Flat-Rate Pay" (#74530). Frequency and cost: not measured.

## 2. Feature Overview

**Core Technician Production**

- A new report, "Technician Production", in the Reports menu's Performance group, directly after Technician Efficiency, with its own icon. Technician Utilization moves up to follow it, so the three technician reports sit together.
- One row per technician, plus an "Unassigned" row pinned at the top, a "Deleted technician" row right after it when deleted staff have work in range, and a Totals row.
- Each technician row expands to the work order lines behind it.
- Two tabs choose what is counted: Completed (default, finished work, invoiced or not) and Invoiced (invoiced work, by invoice date).
- Work orders only. Part sales, internal and no-charge work orders, and declined lines are not counted.
- Shared lines split between technicians by clocked time. Lines nobody clocked go to the line's assigned technicians, split evenly, tagged "Not clocked"; with nobody assigned, they go to Unassigned.
- Labor is what each line billed, so the Invoiced tab's labor and parts equal Sales By Customer's to the cent, with the known differences in S4-R20.
- Filters: Date, Hours, Lines, Technician, Labor Rate, Location.
- Summary and Expanded exports, each as PDF and CSV, with the same columns and figures as the screen (S8-R3).

**My Timesheets summary**

- My Timesheets gains one summary card: Clocked Hours (WO Hours), Completed Hours and Invoiced Hours, for the page's date range and the signed-in location.
- Completed and Invoiced Hours are the user's own figures from this report's Completed and Invoiced tabs, for the same dates at the signed-in location (S11-R6).
- The rows follow the user's work order view mode: Tech view shows Tech Time; Full View shows Tech Time and Estimated Time.
- The table's Totals row now shows the whole date range, not only the rows loaded so far, so its WO Hours always equals the card's WO Hours.

**Two deliberate exceptions to the Sales report family**

Sales, Sales By Customer and Sales By Representative count non-void invoices, and under the locked credits rule show Invoiced, Credits and Net. Technician Production differs on purpose in two ways (§4):

- The Completed tab counts finished work whether or not it is invoiced, in "Labor Earned" and "Parts Earned" columns.
- Credits are not included on either tab.

**How this report relates to other reports**

These differences are by design. QA should not file them as defects.

- **Sales By Customer:** on the Invoiced tab, labor and parts equal Sales By Customer's for the same dates and locations, to the cent, once its part sales are left out, with the known differences in S4-R20. Labor Delta has the same definition (billed hours minus clocked hours).
- **Technician Efficiency:** this report defaults to Estimated time, includes lines nobody clocked, and shows no efficiency percentage. Choosing "Hours: Tech time" and "Lines: Clocked lines only" matches Technician Efficiency's hours per technician to within 0.01 h per line, except a line with under 0.01 h clocked in total (S4-R4), and except that Technician Efficiency's default also counts internal and no-charge work orders, which this report leaves out (S3-N6).
- **Sales:** Sales subtracts credit memos and its Subtotal includes shop supplies and adjustments. This report excludes credits, and its Subtotal is labor plus parts only.
- **Service Advisor Analysis:** ELR has the same definition (labor per clocked hour). Service Advisor Analysis leaves out work orders with no advisor, so its totals are lower.
- **Shop Billing Efficiency and Technician Utilization:** they count clock time by the day it was clocked, including shop time. This report counts only time clocked on lines, dated by invoice or completion date.
- **Estimated Hrs** come from the same work order line estimate as Sales, Sales By Customer, Technician Efficiency, Service Advisor Analysis and Shop Billing Efficiency.

**AccountingHub and integrations**

- No impact. The report only reads existing data. Nothing it does is sent to AccountingHub or QuickBooks, and it changes nothing that is.

**Rollout**

- Released behind two switches set per shop, one for the report and one for the My Timesheets card, both off at release (Story 0). A few pilot shops use them for one pay period first, then every shop gets them. Where the report's switch is on, every user with 'Page Access → Reports' can open the report.
- Nothing to migrate: the report reads existing data only.

**Out of Scope**

- An efficiency percentage. Technician Efficiency is the efficiency report.
- Credits (credit memos), on either tab (§4).
- Shop supplies and adjustments in Subtotal. Subtotal is labor plus parts only.
- Pay calculation: commission percentage, guaranteed hours, amount paid and payroll. The report shows the inputs; it computes no pay.
- Warranty comebacks (re-crediting or charging back a technician for returned work).
- Internal shop time (time clocked outside work order lines), on this report and on the My Timesheets card.
- Internal and no-charge work orders, on either tab, as on Sales By Customer (S3-N6).
- A pay-period lock. The report shows current data (S9-E1).
- Filtering by type of labor other than the Labor Rate filter.
- Proficiency (hours billed per hour at work, from the day clock). A possible follow-up report figure, not part of this PRD.
- A phone layout. The report is desktop only by rule (Story 10).
- Changes to the filter chips, report header icons and export failure wording that every report shares. They are handled across the reports suite, not in this report.
- Renaming the hours column (for example to "Completed Hrs"). It keeps the work order line's own names, "Estimated Hrs" and "Tech Hrs" (§4).
- On My Timesheets: dollars, other people's figures, other locations, and the page's wider redesign. The card shows the signed-in user's own hours at the signed-in location only.

## 3. Jobs to be Done / Goals

> **When** I pay my technicians flat rate, **I want to** see the hours each technician earned on finished work for a pay period, **so I can** pay them without rebuilding it in a spreadsheet.

> **When** I review my shop's performance, **I want to** see the labor and parts dollars each technician produced, **so I can** see who drives revenue.

> **When** a technician questions a figure, **I want to** open that technician's lines, **so I can** show which work orders make up the number.

**Goals**

- A shop owner can read hours, labor and parts per technician for any period up to one year and up to 4,000 work orders (S9-N4), with no setup.
- The Invoiced tab's Labor and Parts totals equal Sales By Customer's for the same dates and locations, to the cent, once its part sales are left out, with the known differences in S4-R20.
- Every dollar of labor and parts and every hour on a counted line is credited exactly once, across the technician, Deleted technician and Unassigned rows.
- A pay period can be exported to CSV or PDF in one click.

## 4. Key Decisions

- **Name: "Technician Production".** **Rationale:** the report shows what each technician produced, hours and labor and parts dollars, which is what shop owners call a technician's production; it sits with the other Technician reports in the Reports menu. **Rejected:** "Technician Productivity" (shop software uses productivity for a rate, so it would read as a third rate report beside Technician Efficiency and Technician Utilization); "Production By Technician" (separates it from the other Technician reports in the menu); "Sales By Technician" and "Revenue By Technician" (earlier working names); "Technician Pay" (the report computes no pay). *Basis:* owning PM decision (Chris Ward, 2026-12-09).
- **Exception 1: the Completed tab counts finished work, invoiced or not, and is the default.** **Rationale:** flat-rate technicians are paid while long work orders stay open for weeks; heavy-duty work orders run long. Its money columns read "Labor Earned" and "Parts Earned", the Work In Progress word. **Rejected:** counting invoiced work only, like the rest of the Sales family. *Basis:* owning PM, 2026-11-26.
- **Exception 2: credits are not included, on either tab.** This is a deliberate exception to the locked rule that every sales report shows Invoiced, Credits and Net. **Rationale:** a credit memo is issued against an invoice or a customer, not a line, so it cannot be fairly taken off one technician's sales or hours. **Rejected:** Invoiced, Credits and Net columns as on the other sales reports. *Basis:* owning PM, 2026-12-02.
- **No efficiency percentage.** **Rationale:** Technician Efficiency is the efficiency report. A per-line percentage cannot be computed when nothing was clocked, and a second efficiency figure per technician that differs from Technician Efficiency's would confuse. Labor Delta, Estimated Hrs and Clocked Hrs already show the same story. **Rejected:** an efficiency percentage beside Labor Delta. *Basis:* owning PM, 2026-12-02.
- **Labor Delta counts every line, including lines nobody clocked.** A line's Labor Delta is its billed hours minus its clocked hours, so a 1.00-hour line nobody clocked shows +1.00. **Rationale:** it matches Sales By Customer's Labor Delta, except for time clocked on no-charge lines (S4-R21), and lines roll up exactly to technician rows and Totals. **Rejected:** counting clocked lines only, which hides billed time nobody clocked. *Basis:* owning PM, 2026-12-02.
- **ELR is labor per clocked hour (hours worked).** **Rationale:** it is the ShopView definition used by Service Advisor Analysis and the Dashboard's billing tiles. **Rejected:** labor per billed hour, which only restates the billed labor rate. *Basis:* owning PM, 2026-12-02.
- **Estimated Hrs come from the work order line's own estimate.** **Rationale:** every other report that shows estimated hours reads the same figure (§2). **Rejected:** the hours printed on the invoice, which differ on fixed-price lines and lines with no labor rate. *Basis:* owning PM, 2026-12-02.
- **Declined lines count toward nothing, on either tab.** A declined line is not billed, so it adds no hours, no clocked time and no dollars, even on an invoiced work order and even when someone clocked it. **Rationale:** the same ruling applies to Technician Efficiency. **Rejected:** showing a clocked declined line with $0.00. *Basis:* owning PM, 2026-10-29 (Technician Efficiency declined-lines ruling, SV-11931).
- **Part sales are not in this report.** **Rationale:** a part sale has no technician, no line labor and no clocked time. Sales and Sales By Customer still show part sales. **Rejected:** a part-sales row or crediting part sales to Unassigned. *Basis:* owning PM, 2026-12-02.
- **Internal and no-charge work orders are not in this report.** **Rationale:** they are not sales, and Sales By Customer leaves them out too, so the Invoiced tab still equals it to the cent. **Rejected:** counting their hours at $0.00. *Basis:* owning PM, 2026-12-09.
- **A no-charge line on a billable work order counts 0 billed hours.** Its clocked time still counts, so its Labor Delta is negative by the clocked time. **Rationale:** Technician Efficiency counts it the same way on its Invoiced tab; the shop billed nothing for it. **Rejected:** counting its estimated hours as billed. *Basis:* owning PM, 2026-12-09.
- **Invoiced and Completed are tabs, not a filter chip.** **Rationale:** the choice changes what the report counts, and Technician Efficiency already offers the same Invoiced and Completed choice as tabs. The tabs sit at the left of the filter row, as on Work Orders: they change what is counted, which outranks the filters that narrow it. When the chips do not all fit beside the tabs, they wrap under them instead of scrolling (Chris Ward, 2026-12-03). **Rejected:** a filter chip, which reads as narrowing the rows rather than changing what is counted; and chips that scroll behind an arrow, which hides filters from view. *Basis:* `d-reuse-existing-pattern`.
- **The tab is remembered per browser; the other filters stay in the link only.** The report reopens on the tab last shown, like the column choice and sort. The other filters stay in the link only, as on the Sales reports. *Basis:* owning PM, 2026-12-10.
- **The page uses the reports' shared flat layout.** **Rationale:** it matches Sales By Customer and Sales By Representative, the closest reports. **Rejected:** the white Technician Efficiency theme, which would make this one Sales report look different from its siblings. *Basis:* owning PM decision (Chris Ward, 2026-12-03).
- **Labor is what the line billed.** **Rationale:** the report must agree with Sales By Customer to the cent, including fixed-price lines and labor-line fees and discounts. **Rejected:** hours times the line's labor rate, which ignores fixed prices, fees and discounts. *Basis:* owning PM, 2026-11-26.
- **A labor-line fee or discount lands on the line it was put on.** Amounts that cannot be tied to a line are spread across the work order's lines by labor price. **Rationale:** a discount on one work order line should not move another technician's pay. **Rejected:** spreading every fee and discount across the work order by price. *Basis:* owning PM, 2026-11-26.
- **A line not yet invoiced carries the part discounts already on the work order.** **Rationale:** a line's Parts Earned must not change when the work order is invoiced. **Rejected:** current sell price times quantity with no discount. *Basis:* owning PM, 2026-12-02.
- **Negative parts are kept.** A work order whose parts net below $0.00 (for example, a credited part) shows the negative amount. **Rationale:** parts must add back to Sales By Customer to the cent. **Rejected:** showing $0.00 instead of a negative amount. *Basis:* owning PM, 2026-12-02.
- **Invoice numbers carry the location prefix ("S2-12305").** **Rationale:** Sales, Service Advisor Analysis and Technician Efficiency show it, and two locations can share an invoice number. **Rejected:** the number without its prefix. *Basis:* owning PM, 2026-12-02.
- **The Completed tab shows the work order number; the Invoiced tab shows the invoice number.** The column is headed "Work Order" on Completed and "Invoice" on Invoiced. **Rationale:** Technician Efficiency does the same, and every finished line has a work order, while a line not yet invoiced has no invoice. **Rejected:** the invoice number on both tabs, which left a dash on every line not yet invoiced. *Basis:* owning PM, 2026-12-10.
- **Lines nobody clocked are credited to the line's assigned technicians.** **Rationale:** many flat-rate shops do not clock every line; dropping those lines under-credits the technicians who did the work. **Rejected:** counting clocked lines only (still available as "Clocked lines only"). *Basis:* owning PM, 2026-11-26.
- **Hours come from the work order line, picked by the Hours chip.** Estimated time is the default; Tech time is offered only to roles that see Tech time on the line. **Rationale:** the column header names the line figure it reads, so a figure can be checked against the work order. *Basis:* `d-inherit-nearest-permission`.
- **The hours column keeps the names "Estimated Hrs" and "Tech Hrs" on both tabs.** **Rationale:** they are the work order line's own field names, which the Hours chip and every other report use, so a figure reads the same everywhere in ShopView. **Rejected:** "Completed Hrs" / "Invoiced Hrs", which would name one figure two ways across ShopView. *Basis:* owning PM, 2026-12-12.
- **The technician reports sit together in the Reports menu:** Technician Efficiency, Technician Production, Technician Utilization, right after Sales. **Rationale:** a shop owner looking at technicians finds all three in one place. **Rejected:** Technician Production at the end of the group, after Internal Work Orders. *Basis:* owning PM, 2026-12-11.
- **The Customer column grows first when there is room.** It starts at today's width and takes spare width before WO Line does, up to about 28 characters; the table's minimum width does not change. **Rationale:** long customer names were cut off while WO Line had spare room. **Rejected:** a wider fixed Customer column, which would make the table scroll sideways on more windows. *Basis:* owning PM, 2026-12-11.
- **My Timesheets shows the technician's own production hours.** **Rationale:** a technician should see their own numbers without asking a manager to print this report. Completed and Invoiced Hours are worked out the same way as this report's (S11-R6). **Rejected:** dollars (Tech view already hides prices), and separate tiles per figure, which left Tech Time and Estimated Time unclear in Full View. *Basis:* owning PM, 2026-12-11.
- **The My Timesheets card covers the signed-in location only, like the table under it.** **Rationale:** one card, one scope: its WO Hours must equal WO Hours in the table's Totals, and the table shows the signed-in location. **Rejected:** Completed and Invoiced Hours across every location beside WO Hours at one location. *Basis:* owning PM, 2026-12-13.
- **On My Timesheets, Tech view users see their own Tech Time.** The rows follow the user's work order view mode, the same figure the work order line shows them. **Rationale:** a technician's own Tech Time is already on their lines. This differs from the report, where Tech time is a Full View option (S9-N1), because the report shows every technician. *Basis:* owning PM, 2026-12-11.
- **My Timesheets Totals count what Timesheet Activities counts.** Totals hold only the hours inside the date range and leave out forgotten clock-outs, which changes the totals the page shows today; the rows are marked so the technician sees why (S11-R5, S11-E1). **Rationale:** both pages then give the same hours. **Rejected:** adding up every row in full. *Basis:* owning PM, 2026-12-25.
- **A forgotten clock-out counts in full on this report and is marked.** The line shows the "Forgotten" tag (S4-E2, S6-R14a). **Rationale:** the hours keep matching Technician Efficiency, and a manager sees which clock entry to correct before using the figures. **Rejected:** counting it as zero. *Basis:* owning PM, 2026-12-25.
- **The My Timesheets Totals row shows the whole date range.** It no longer adds up only the rows loaded so far, as on Timesheet Activities. **Rationale:** the card's WO Hours must equal that row's WO Hours at every scroll position. *Basis:* owning PM, 2026-12-13.
- **Unassigned is treated like a technician, pinned at the top.** It is a Technician filter option, selected by default, counted in Totals, and its name is not a link. **Rationale:** same treatment as Sales By Representative's Unassigned row; every counted dollar lands on a row. *Basis:* `d-reuse-existing-pattern`.
- **A deleted technician's clocked or finished work stays in the report, on one "Deleted technician" row.** Every technician whose staff record was deleted is merged into that row, pinned right after Unassigned. Deactivated technicians keep their own names. From release this covers past deletions only, because a technician who has finished work can no longer be deleted (S4-E5). **Rationale:** every counted dollar lands on a row, and the work was assigned, so it is not Unassigned. **Rejected:** dropping the work, or moving finished work to Unassigned just because the technician was deleted. *Basis:* owning PM, 2026-12-02.
- **An unfinished line that nobody clocks goes to whoever is still assigned when its technician is deleted.** With nobody left, it goes to Unassigned (S4-E5a). **Rationale:** the report then matches the work order, and a manager sees that the line needs someone. **Rejected:** crediting "Deleted technician" for a line the work order shows as unassigned. *Basis:* owning PM, 2026-12-26.
- **A technician who has finished work cannot be deleted, only deactivated.** ShopView already blocks the delete once a staff member has any clock record, on a line or shop time; this adds finished lines a technician was assigned to and never clocked (S4-E5). A declined line is not finished work: being assigned to one does not block the delete, but any clock record for that technician on it still does, even if the clock is still running. **Rationale:** the work stays under the technician's own name, and a reopened line needs no special rules. **Rejected:** allowing the delete and keeping their share on the "Deleted technician" row until a manager took them off. *Basis:* owning PM, 2026-12-29.
- **The report and the My Timesheets card each have a switch per shop.** **Rationale:** pay figures can be turned off for one shop right away, without a new release, and pilot shops check them over one pay period first. **Rejected:** on for every shop on release day. *Basis:* owning PM, 2026-12-29.
- **One report covers at most 4,000 work orders.** **Rationale:** it keeps very large reports from running too long. Only 6 shops go over it, and only for a full year. **Rejected:** no limit. *Basis:* owning PM, 2026-12-29.
- **Expand all opens every technician at once, then loads the lines.** Opening takes 1 second. Within 10 seconds, every line is there up to 10,000 lines; above that, the first lines of each technician on screen (S6-R18 to S6-R18c). **Rationale:** a year of lines takes seconds to read, and the user sees the report respond right away. The 10 seconds is checked on staging, the site closest to production in size. **Rejected:** all lines within 1 second or within 5 seconds. *Basis:* owning PM, 2026-12-26.
- **Clock time counts on the work order's location.** A line belongs to its work order's location, and every clock record on it counts for the technician who clocked it, whatever location of the organization they clocked in at. A clock record with no location, or with another organization's location, is not counted. **Rationale:** every other report places a line by its work order's location, and no line drops out of the report. **Rejected:** counting a clock record only at the location it was clocked in at. *Basis:* owning PM, 2026-12-02.
- **Each line counts on its own location’s day.** A line is dated in the time zone of its work order’s location, whatever location the reader is signed into. **Rationale:** the same line lands on the same day and month for every reader, the rule every report follows once a shop runs several locations. **Rejected:** the signed-in location’s time zone, which put a late-evening job at one location on a different day for a reader signed into a location in another time zone. *Basis:* owning PM, 2026-12-14.
- **A Labor Rate filter.** **Rationale:** shops pay different flat rates by type of service, and the labor rate is how a line records its type of service. *Basis:* owning PM, 2026-11-26.
- **Billed Labor Rate and Jobs start hidden; Labor Delta starts shown.** **Rationale:** Technician Efficiency, Sales By Customer and Sales By Representative show Labor Delta by default; Billed Labor Rate and Jobs are secondary figures. Both stay in Column Selection. **Rejected:** every column shown by default, which no longer fits a 1600px window. *Basis:* owning PM, 2026-12-02.
- **Sorting follows the reports' default sorting standard** (the A/R and A/P reports' name order: capitals and accents ignored, except between names that differ only in an accent (S7-R19), names in character order, so "(" and "\*" come before digits and letters and "(2025) rate" lists before "\*\*\*old rate"; dates by the day shown). *Basis:* `d-follow-incumbent-convention`.
- **The title keeps its info icon.** **Rationale:** A/R and A/P aging, Parts Velocity and Technician Utilization already carry one, and the report's crediting rules need a definition on screen. *Basis:* `d-number-carries-definition`.
- **Permissions.** Viewing and exporting the report is governed by 'Page Access → Reports'. The "Tech time" hours option is governed by 'Work Orders → View mode → Full View'. Labor, parts, rates and Subtotal show to every user who can open the report, as on Sales By Customer; 'See Financial Data' and 'Invoicing & Payments → View' govern only the invoice link (S6-R15); 'Work Orders → View' governs only the invoice and work order links (S6-R15, S6-R15a). My Timesheets needs no role permission: it opens for every user whose staff record has the "Time Clock" toggle on, as today. Its Completed and Invoiced rows follow 'Work Orders → View mode' ("Full View" or "Tech view"). No new permission is introduced. Once multi-location is switched on, labor, parts, rates, ELR and Subtotal need 'See Financial Data' (Multi-location, 7-R23).

## 5. Terminology

- **Vocabulary.** This PRD uses the app's words: *location* and *customer*.
- **Line.** A work order line. Every figure on a technician row is the sum of that technician's share of lines.
- **Clocked.** A technician clocked into a line through the time clock. A line with any clock record that S4-R8 counts, even one still running, counts as clocked; a running clock adds 0.00 hours until it is clocked out. Clocked Hrs is the time between clock-in and clock-out.
- **Estimated time / Tech time.** The two hours figures on a work order line. The Hours chip picks one; the hours column header names it ("Estimated Hrs" or "Tech Hrs").
- **Split floor.** 0.01 hours (36 seconds). A clocked line whose total clocked time is below it splits evenly (S4-R4).
- **Job.** A work order. The Jobs column counts distinct work orders.
- **Empty-value dash.** The long dash character (Unicode U+2014) the reports show in a cell that has no value.

## 6. Assumptions

- A year of a two-location shop holds about 30,000 billed hours and 3,800 work orders; one of its locations alone shows about 8,600 rows with every technician expanded.
- A line can carry several technicians; a shop may clock every line, some lines, or none.

## 7. Requirements

### Story 0: Switches for the report and the My Timesheets card

As ShopView, we want to turn the report and the My Timesheets card on or off for one shop so that pay figures can be checked with a few shops first and turned off quickly if something is wrong.

**Design:** no new screens

**Jira:** [SV-13754](https://shopview.atlassian.net/browse/SV-13754) (report), [SV-14146](https://shopview.atlassian.net/browse/SV-14146) (My Timesheets card)

**Requirements:**

- **S0-R1:** There are two switches, set per shop: one for the Technician Production report and one for the My Timesheets card. Both are off for every shop at release. Each works on its own. ShopView turns them on and off; shops have no setting for them.
- **S0-R2:** With the report's switch off, Technician Production is not in the Reports menu, the other reports keep their order from before this release, the report's link opens the app's error page, and its data and exports are refused.
- **S0-R3:** With the card's switch off, My Timesheets has no summary card, does not mark forgotten clock-outs (S11-E1a), and its Totals row adds up only the rows loaded so far, as before this release. The card's data is refused too. The rest of the page is the same with the switch on or off.
- **S0-R4:** Turning a switch on or off needs no new release and changes no data.
- **S0-R5:** A few pilot shops have both switches on for one pay period before every shop gets them. The switches are removed once both are on for every shop.

### Story 1: Find the report

As a shop owner or manager, I want to open Technician Production from the Reports menu so that I can see technician sales without a custom request.

**Design:** [Technician Production design canvas, page 1 (Find the report)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#page-find-report)

**Jira:** [SV-13754](https://shopview.atlassian.net/browse/SV-13754)

**Form factor:** Desktop only by rule: a detailed report.

**Prerequisites:**

- The report's switch is on for the shop (S0-R1).
- User must have 'Page Access → Reports' setting enabled.

**Requirements:**

- **S1-R1:** The Reports menu's Performance group lists, in this order: "Sales", "Technician Efficiency", "Technician Production", "Technician Utilization", "Advisor Analysis", "Shop Efficiency", "Work In Progress", "Sales By Customer", "Sales By Representative", "Internal Work Orders". When Internal Work Orders is not listed, the others keep this order. The order is the same in the phone menu.
- **S1-R2:** Its menu icon is the "work\_history" icon (a briefcase with a clock), used by no other report.
- **S1-R3:** Selecting it opens the report with the title "Technician Production".
- **S1-R4:** The browser tab reads "Technician Production - Report | ShopView".
- **S1-R5:** An info icon beside the title shows, on hover: "Hours and sales per technician. Shared lines split by clocked time. Lines nobody clocked go to the assigned technician. Credits not included."

**Negative cases:**

- **S1-N1:** Without 'Page Access → Reports', the user cannot open Reports, so this report and its exports cannot be reached.

### Story 2: Report at a glance

As a shop owner, I want one row per technician with their hours and dollars, and a Totals row, so that I can compare technicians at a glance.

**Design:** [Technician Production design canvas, page 2 (Report at a glance)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#page-overview)

**Jira:** [SV-13755](https://shopview.atlassian.net/browse/SV-13755)

**Form factor:** Desktop only by rule: a detailed report.

**Prerequisites:**

- User must have 'Page Access → Reports' setting enabled.

**Requirements:**

- **S2-R1:** Opened from the Reports menu, the report shows the tab this browser last showed (Completed the first time), Date "This month", Hours "Estimated time", Lines "All lines", every technician and labor rate selected, and the active location.
- **S2-R2:** Each technician credited with at least one counted line gets one row; the name is bold.
- **S2-R3:** An "Unassigned" row holds counted lines nobody clocked and nobody is assigned to. It always sits first, whatever the sort. It also holds the share worked by another organization's staff (S4-E7).
- **S2-R4:** Work credited to technicians whose staff record was deleted shows on one row named "Deleted technician", which merges all of them.
- **S2-R5:** The "Deleted technician" row sits right after Unassigned, whatever the sort.
- **S2-R6:** The "Unassigned" and "Deleted technician" names are bold, like every technician name.
- **S2-R7:** A deactivated technician shows under their own name, like any other technician.
- **S2-R8:** Technician row figures are defined in the table below. Hours and money are the sums of that technician's line shares (Story 4).
- **S2-R9:** A Totals row closes the table, labeled "Totals", all figures bold.
- **S2-R10:** Totals hours and money columns are the sums of the shown rows.
- **S2-R11:** Totals Labor Delta is Totals hours minus Totals Clocked Hrs; Totals ELR is Totals labor ÷ Totals Clocked Hrs, or the empty-value dash when Totals Clocked Hrs is 0.00.
- **S2-R12:** Totals Jobs counts distinct work orders across the shown rows; a work order worked by two technicians counts once.
- **S2-R13:** A year at one location (about 8,600 lines, section 6) loads within 5 seconds.

| Column | Definition on a technician row | Format |
| --- | --- | --- |
| Estimated Hrs / Tech Hrs | The technician's share of the lines' hours, from the figure the Hours chip picks | 2 decimals, no thousands separator, e.g. 1234.50 |
| Clocked Hrs | Time the technician clocked on the lines | 2 decimals, no thousands separator |
| Labor Delta | The row's hours minus its Clocked Hrs, over every line including "Not clocked" lines | Suite Labor Delta format: +1.50, -1.50, 0.00; green above zero, red below, default color at 0.00 |
| ELR | The row's labor ÷ its Clocked Hrs | $123.45/hr; negatives (-$45.00)/hr; empty-value dash when Clocked Hrs is 0.00 |
| Jobs | Distinct work orders among the technician's lines | Whole number |
| Labor Earned / Labor Invoiced | The technician's share of the lines' billed labor | Money, e.g. $1,234.56; negatives (-$45.00) |
| Parts Earned / Parts Invoiced | The technician's share of the lines' parts | Money |
| Subtotal | Labor plus Parts | Money |

**Negative cases:**

- **S2-N1:** A technician with no counted line in the current filters has no row.
- **S2-N2:** When nothing is counted, there are no rows and no Totals row (empty state, S9-R1).

**Edge cases:**

- **S2-E1:** A technician who only has lines nobody clocked shows Clocked Hrs 0.00, Labor Delta equal to their hours (e.g. +3.00), and the empty-value dash in ELR.

### Story 3: Invoiced and Completed tabs

As a shop owner, I want to choose between finished work and invoiced work so that I can pay on completion or report on invoices.

**Design:** [Technician Production design canvas, page 3 (Invoiced and Completed)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#page-tabs)

**Jira:** [SV-13756](https://shopview.atlassian.net/browse/SV-13756)

**Form factor:** Desktop only by rule: a detailed report.

**Prerequisites:**

- User must have 'Page Access → Reports' setting enabled.

**Requirements:**

- **S3-R1:** Two tabs, "Invoiced" then "Completed", sit at the left end of the filter row, under the title and above the table. The tab last shown in this browser is selected; Completed the first time, or when the remembered tab cannot be read.
- **S3-R2:** The tabs match Work Orders': no capitals, and the active tab's label in blue (#2276DA) with a 2px blue underline as wide as the label.
- **S3-R3:** Invoiced counts the lines of work orders whose status is Invoiced or Paid, dated by the invoice date.
- **S3-R4:** Completed counts a line marked Complete on its completion date, invoiced or not.
- **S3-R5:** Completed also counts every other line of an Invoiced or Paid work order on its invoice date. This covers lines never marked Complete and Complete lines with no completion date.
- **S3-R6:** On Completed, each line counts once, on one date.
- **S3-R7:** On Invoiced the money columns read "Labor Invoiced" and "Parts Invoiced"; on Completed, "Labor Earned" and "Parts Earned".
- **S3-R8:** Subtotal and the hours column keep the same header on both tabs.
- **S3-R9:** The selected tab is part of the page link, so a shared link opens on the same tab. A tab in the link wins over the remembered tab. A link that carries other filters but no tab opens on Completed, because the link leaves Completed out.
- **S3-R9a:** Switching tabs is remembered in this browser at once; so is the tab a link opens on, including Completed for a link that carries other filters but no tab (S3-R9).
- **S3-R10:** Credits are not included on either tab.
- **S3-R11:** Only a work order's latest non-void invoice by invoice date counts, on either tab: that invoice's date and amounts. On Completed, a completed line keeps its completion date (S3-R4).
- **S3-R12:** A void invoice never counts; a work order whose only invoice is void is not on the Invoiced tab; on Completed, only its lines marked Complete with a completion date count.

**Negative cases:**

- **S3-N1:** A declined line never counts on either tab: no hours, no clocked time, no labor and no parts, even on an invoiced work order and even when someone clocked it.
- **S3-N2:** A part sale never counts on either tab.
- **S3-N3:** A line that is neither marked Complete nor on an Invoiced or Paid work order is not counted on Completed.
- **S3-N4:** A work order whose status is not Invoiced or Paid is not counted on Invoiced.
- **S3-N5:** A line marked Complete with no completion date is not counted on Completed until its work order is invoiced; it then counts on the invoice date (S3-R5).
- **S3-N6:** An internal or no-charge work order never counts on either tab, even when its lines are marked Complete.

**Edge cases:**

- **S3-E1:** On Completed, a Complete line with a completion date on a work order invoiced later counts on its completion date, not its invoice date.

### Story 4: How a line is credited

As a shop owner, I want each line's hours and dollars split fairly between the technicians on it so that every technician is paid for their share and nothing is counted twice.

**Design:** [Technician Production design canvas, page 5 (Technician lines)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#page-expand): [A shared line, split by clocked time](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#artboard-expand-shared); [A line nobody clocked](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#artboard-expand-unclocked); [Negative parts are kept](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#artboard-expand-negative)

**Jira:** [SV-13757](https://shopview.atlassian.net/browse/SV-13757)

**Form factor:** Desktop only by rule: a detailed report.

**Prerequisites:**

- The line is counted on the selected tab (Story 3).

**Requirements:**

- **S4-R1:** A clocked line splits its hours, labor and parts between the technicians who clocked it, by each one's share of its clocked time. Once Technician Time Allocation ships, a split saved by hand replaces this automatic split (its S7-R1 and S7-R2).
- **S4-R2:** A line nobody clocked goes to the technicians assigned to it, split evenly, and shows the "Not clocked" tag.
- **S4-R3:** A line nobody clocked and nobody is assigned to goes to Unassigned, with the "Not clocked" tag.
- **S4-R4:** A line whose total clocked time is below the split floor splits evenly between the technicians who clocked it, without the "Not clocked" tag.
- **S4-R5:** Hours "Estimated time" reads the work order line's Estimated time, on both tabs.
- **S4-R6:** Hours "Tech time" reads the line's current Tech time, on both tabs. A blank Tech time counts as 0.00, never as the Estimated time.
- **S4-R7:** Clocked Hrs on a line is the time that technician clocked on it, from clock-in to clock-out.
- **S4-R8:** A line belongs to its work order's location. Every clock record on it counts for the technician who clocked it, whatever location of the organization they clocked in at. A clock record with no location, or with another organization's location, is not counted.
- **S4-R9:** A clock record that S4-R8 counts goes to the line it was clocked on, even when it is recorded against a different work order.
- **S4-R10:** Labor on an invoiced line is its labor price on the invoice plus the labor-line fees and discounts put on that line.
- **S4-R11:** Labor-line fees and discounts that cannot be tied to a line are spread across the work order's lines by labor price.
- **S4-R12:** If every line on the work order has a $0.00 labor price, those amounts are spread evenly across its lines.
- **S4-R13:** A line not yet invoiced gets the labor it would bill if invoiced now, by the same rules.
- **S4-R14:** Whole-invoice fees and discounts, shop supplies and adjustments are neither labor nor parts and are left out, as on Sales By Customer.
- **S4-R15:** Parts on an invoiced line are its share of the invoice's parts before part-line fees and discounts, by its share of the work order's parts price, plus the part-line fees and discounts on that line's own parts.
- **S4-R16:** Parts on a line not yet invoiced are its parts' current sell price times quantity, plus the part fees and less the part discounts already on the work order.
- **S4-R17:** Each part-line fee or discount stays on the line its part is on, as on an invoiced work order (S4-R15), so a line's Parts Earned does not change when it is invoiced.
- **S4-R18:** A work order whose parts net below $0.00 keeps the negative amount, split by the same rules.
- **S4-R19:** Hours round to 0.01 and labor and parts to the cent so each work order's shares add back exactly to its total (1.00 hour split three ways shows 0.34, 0.33 and 0.33).
- **S4-R20:** On the Invoiced tab, with all lines, technicians and labor rates selected, Labor Invoiced and Parts Invoiced totals equal Sales By Customer's Labor and Parts for the same dates and locations, to the cent, once its part sales are left out. There are three known differences. A work order with more than one non-void invoice counts only its latest invoice here (S3-R11). A work order reopened while it still has a non-void invoice (today's app does not reopen an invoiced work order; this covers records already in that state) is left out here while it is reopened, as on Technician Efficiency, and counts again once it is re-invoiced; Sales By Customer keeps counting that invoice. When a location shown is in a different time zone from the signed-in location, this report counts each line on its own location's day (S5-R3), while Sales By Customer uses the signed-in location's day until Multi-location ships (its 7-R32).
- **S4-R21:** A no-charge line on a billable work order counts 0.00 hours on either Hours option. Its Clocked Hrs still count, so its Labor Delta is minus its Clocked Hrs.

**Scenario 1 (shared clocked line).** "Replace brake pads" bills 3.00 Estimated hours, $360.00 labor and $200.00 parts. Ana clocked 2.00 hours and Ben 1.00 hour. Ana gets 2.00 hrs, $240.00 labor, $133.33 parts; Ben gets 1.00 hr, $120.00 labor, $66.67 parts.

**Scenario 2 (line nobody clocked).** "Oil service" bills 1.00 hour and $120.00 labor, assigned to Ana and Ben, never clocked. Each gets 0.50 hrs, $60.00 labor, Clocked Hrs 0.00, Labor Delta +0.50 and the empty-value dash in ELR, tagged "Not clocked".

**Scenario 3 (line-level discount).** A work order has line A ($300.00 labor) and line B ($100.00 labor). A $50.00 labor discount is put on line A. Line A counts $250.00 and line B $100.00.

**Scenario 4 (negative parts).** A work order's parts net -$17.61 after a credited part. Its one technician shows Parts Invoiced (-$17.61).

**Negative cases:**

- **S4-N1:** Clocked time outside a work order line (internal shop time) is not counted.

**Edge cases:**

- **S4-E1:** A clock-in still running counts 0.00 clocked hours until the technician clocks out.
- **S4-E2:** A clock-in flagged as a forgotten clock-out counts in full, from clock-in to the recorded clock-out. Timesheet Activities leaves these entries out; this report counts them and marks the line (S6-R14a). ShopView flags a clock-in that is clocked out 24 hours or more after it started. Times typed in or corrected by hand are never flagged, and neither are entries closed before ShopView kept the flag.
- **S4-E3:** A line clocked by one technician but assigned to another goes by the clock: the technician who clocked it gets it.
- **S4-E4:** A line clocked by a deleted and a living technician splits by clocked time as usual; the deleted technician's share goes to "Deleted technician".
- **S4-E5:** A technician who has finished work cannot be deleted, at any shop, whatever its switches (Story 0). Finished work is a line the technician is assigned to right now that is Complete, or whose work order is Complete, Invoiced or Paid. A declined line is not finished work, even on one of those work orders. Being on the line from a shift on the Schedule counts the same as being picked in Edit Line. A line they are taken off, or one that is reopened, does not count until it is finished again with them on it. A staff member with any clock record cannot be deleted either, as today, technician or not. That includes shop time and time on any line, declined or not, even if the clock is still running. In both cases Delete is greyed out in the staff window, with the tooltip "This person can't be deleted because they have work history. Deactivate the account instead." It replaces today's tooltip. The "Deactivate account" button stays beside it, as today. If either becomes true after the window was opened, the delete is refused with the same text in an error toast.
- **S4-E5a:** A technician who can still be deleted (S4-E5) is taken off every line they are assigned to, including declined lines on finished work orders. If such a line counts in the report and nobody clocks it, the technicians still assigned share it evenly (S4-R2); with nobody left, it goes to Unassigned (S4-R3).
- **S4-E5b:** For a technician deleted before this report was released, a line nobody clocked goes to the other technicians still assigned, shared evenly (S4-R2), finished or not. If only the deleted technician is still recorded on the line, it goes to "Deleted technician"; if nobody is, it goes to Unassigned. Clocked time always follows S4-R1 and S4-E4.
- **S4-E7:** Work whose clock record or assignment names a staff member of another organization goes to Unassigned; on a shared line, only that person's share does. Its hours and dollars still count, and that person's name and id never show, on screen or in exports.
- **S4-E8:** A line added to a work order after it was invoiced, and so not on that invoice, gets $0.00 Labor Invoiced and Parts Invoiced from it, except in the last case in S4-E11. The invoice's parts are shared only among the lines on it (S4-R15), or as S4-E11 says.
- **S4-E9:** A part-line fee or discount stays on its own line only: with $300.00 of parts on Line A, $100.00 on Line B and a $40.00 discount on Line A's part, Line A gets $260.00 and Line B $100.00 (S4-R15).
- **S4-E10:** On the Completed tab, a work order whose lines were completed on different days and share a fee or discount is split within each date range on its own, so separate daily reports can add up to a few cents more or less than one report over the whole period (S4-R19 holds within each report).
- **S4-E11:** An invoice that names none of its work order’s current billable lines (for example, its only line was later deleted) is shared among the billable lines that existed when it was created, so Invoiced still equals Sales By Customer (S4-R20); a line added afterward gets $0.00 from it (S4-E8). If no billable line existed at that time either, it is shared among the current billable lines.

### Story 5: Filters

As a shop owner, I want to filter by date, hours source, lines, technician, labor rate and location so that I can match the report to a pay period and a pay rule.

**Design:** [Technician Production design canvas, page 4 (Filters)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#page-filters)

**Jira:** [SV-13758](https://shopview.atlassian.net/browse/SV-13758)

**Form factor:** Desktop only by rule: a detailed report.

**Prerequisites:**

- User must have 'Page Access → Reports' setting enabled.

**Requirements:**

- **S5-R1:** Filter chips sit on the same row as the tabs, at its right end (S5-E3 covers when they do not fit), in this order: Date, Hours, Lines, Technician, Labor Rate, Location. They look and behave like the filter chips on every other report.
- **S5-R2:** Date offers Today, Yesterday, This week, Last week, This month, Last month, This quarter, Last quarter, This year and Last year. Default: This month.
- **S5-R2a:** Picking dates on the calendar in the same panel and clicking "Apply" makes a Custom range: two dates give every day from the first to the last, and one date gives that one day. There is no "Custom" entry in the list.
- **S5-R3:** Each line is dated in the time zone of its work order’s location, so it counts on the same day whoever runs the report and whatever location they are signed into. The Date range’s start and end are read in each location’s own time zone. Presets such as "Today" and "This month" take their dates from the location the user is signed into, and every location reads those same dates on its own clock.
- **S5-R4:** A Custom range is at most 366 days.
- **S5-R5:** Hours offers "Estimated time" (default) and, for users with Full View (S5-N1), "Tech time".
- **S5-R6:** Lines offers "All lines" (default) and "Clocked lines only".
- **S5-R7:** "Clocked lines only" drops every line nobody clocked, so no "Not clocked" line and no Unassigned row for unclocked work appear. A line clocked only by another organization's staff stays, in the Unassigned row (S4-E7).
- **S5-R8:** Technician lists "Unassigned" first, then "Deleted technician", then the technicians A to Z. All are selected by default. As on every report's filter panels, the top row reads "Select all" with a grey count of the selected values on the right (for example "13 selected"), and a "Clear selection" link sits at the bottom of the panel; Labor Rate and Location work the same way. When a panel with only some values selected is opened again, the selected values list first.
- **S5-R8a:** "Clear selection" deselects every option in that panel, so the report shows the empty state until one is selected (S5-N5). "Clear all filters" restores Lines, Technician, Labor Rate and Location to their defaults, and keeps Date, the tab and Hours (S9-R3).
- **S5-R9:** "Deleted technician" is an option only when it has work in the selected range and locations.
- **S5-R10:** Technician lists only technicians with work in the selected date range and locations (for the current tab, Hours and Lines), whatever the Labor Rate filter keeps.
- **S5-R11:** Deselecting a technician hides that row and removes its figures from Totals. Other technicians' shares do not change.
- **S5-R12:** Labor Rate lists "No labor rate" first, then, A to Z, the labor rates of locations the user can access and the labor rates S5-R14 and S5-R14a add. All are selected by default; "Select all" selects them all.
- **S5-R13:** Labor rates that share a name (capitals and spaces ignored) are one option.
- **S5-R14:** A deleted labor rate is listed under its old name, and only while a counted line uses it. Every labor rate with no location follows the same rule.
- **S5-R14a:** A labor rate that a counted line uses but whose record no longer exists is listed as "Deleted labor rate".
- **S5-R15:** The Labor Rate filter keeps or drops whole lines by the line's labor rate: hours, labor and parts go with the line.
- **S5-R16:** A technician left with no counted line under the Labor Rate filter has no row.
- **S5-R17:** Each labor rate alone adds back to the all-rates report, to the cent, except lines covered by S5-E5.
- **S5-R18:** Location lists only the locations the user can access; "Select all" selects them all. Default: the active location.
- **S5-R19:** Several locations can be selected at once; the report then covers all of them.
- **S5-R20:** Technician, Labor Rate and Location get a search box when they have more than 8 options ("Search technicians", "Search labor rates", "Search locations").
- **S5-R21:** Every filter value is part of the page link, so a shared link opens the same view, except as S5-N2, S5-N6 and S5-E2 say. The link always names the locations, also when the Location filter is at its default. With every location deselected, the link opens the same empty view (S5-N5).

**Negative cases:**

- **S5-N1:** Without 'Work Orders → View mode → Full View', Hours offers only "Estimated time".
- **S5-N2:** A link carrying "Tech time" opens on "Estimated time" for a user without 'Work Orders → View mode → Full View'.
- **S5-N3:** A user with access to one location does not see the Location chip.
- **S5-N4:** A Custom range over 366 days is not applied; the panel shows "Range: N days (max 366)", where N is the picked range's day count.
- **S5-N5:** Deselecting every technician, every labor rate or every location shows the empty state (S9-R1). With every location deselected, the Location chip reads "No locations".
- **S5-N6:** A link that names a location the user cannot access opens the report on the default location (S5-R18), with the line "A location in this link is not available to you."

**Edge cases:**

- **S5-E1:** When the Technician filter is narrowed, a technician who was not listed when the user last changed that filter comes in deselected after a date, Location, tab, Hours or Lines change, even if listed earlier. A technician the user left selected stays selected when listed again. Unassigned and Deleted technician follow the same rule.
- **S5-E1a:** A link opened with a narrowed Technician filter treats the technicians listed when it opens as that last change, until the user changes the filter.
- **S5-E2:** A link narrowed before a labor rate existed opens with that labor rate selected.
- **S5-E3:** At 1,024px wide or more, when the chips do not all fit beside the tabs, they move to their own line under the tabs, left-aligned with the title, and wrap onto more lines. No chip is hidden behind a scroll arrow.
- **S5-E4:** A counted line whose labor rate belongs to a location the user cannot access is never labeled "Deleted labor rate", and that rate is not a Labor Rate option (S5-R12).
- **S5-E5:** Such a line counts while every labor rate is selected and drops out when the Labor Rate filter is narrowed, so S5-R17 holds for every labor rate the filter lists.

### Story 6: Technician lines

As a shop owner, I want to open a technician's row to see each line behind it so that I can check or explain a figure.

**Design:** [Technician Production design canvas, page 5 (Technician lines)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#page-expand): [Technician name stays pinned while scrolling](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#artboard-expand-pinned); [Expand all](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#artboard-expand-all); [Lines loading](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#artboard-expand-lines-loading); [Lines that cannot load](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#artboard-expand-lines-failed)

**Jira:** [SV-13759](https://shopview.atlassian.net/browse/SV-13759)

**Form factor:** Desktop only by rule: a detailed report.

**Prerequisites:**

- User must have 'Page Access → Reports' setting enabled.

**Requirements:**

- **S6-R1:** Each technician row has a chevron that shows or hides that technician's lines.
- **S6-R2:** The chevron in the header expands or collapses every technician.
- **S6-R2a:** Opening one technician loads their first 500 lines; scrolling to the end loads the next 500.
- **S6-R2b:** When the technician rows have up to 10,000 lines in all under the current filters (a line shared by two technicians counts twice), Expand all loads every line together. Above that, it loads the technicians at the top of the report first and the others as they come on screen, with no message.
- **S6-R3:** While the user scrolls an expanded technician's lines, that technician's row stays pinned under the column headers, as on the A/R and A/P aging reports. The pinned row shows the chevron and the technician's name in bold, with no figures.
- **S6-R4:** The next technician's row pushes the pinned row off when it reaches the column headers.
- **S6-R5:** The pinned row's chevron collapses that technician.
- **S6-R6:** Lines show newest first by default.
- **S6-R7:** A line shows Date, Work Order (Completed) or Invoice (Invoiced), Customer, WO Line, Location (when shown), its hours, Clocked Hrs, Labor Delta, ELR, Billed Labor Rate, labor, parts and Subtotal, for the shown columns.
- **S6-R8:** Date is the date the line counts on (S3-R3 to S3-R5), as "Oct 27 2025", in the time zone of the line’s location (S5-R3).
- **S6-R9:** On Invoiced, Invoice shows the invoice number with its location prefix, e.g. "S2-12305".
- **S6-R9a:** On Completed, Work Order shows the work order number with its location prefix, as the work order shows it, e.g. "S2-12305", on every line, invoiced or not. A work order or invoice saved without a prefixed number shows the number as it was saved, on either tab and in the exports.
- **S6-R10:** Labor Delta on a line is its hours minus its Clocked Hrs, on every line: a 1.00-hour line nobody clocked shows +1.00.
- **S6-R11:** ELR on a line is its labor ÷ its Clocked Hrs.
- **S6-R12:** Billed Labor Rate is the line's labor rate per hour, as money. A line with no hourly rate shows the empty-value dash: a fixed-price line, or a line with neither a labor rate nor a rate amount. A labor rate of $0.00 shows $0.00.
- **S6-R13:** Jobs is blank on a line; Billed Labor Rate is blank on a technician row.
- **S6-R14:** A line nobody clocked shows the "Not clocked" tag in its Technician cell.
- **S6-R14a:** A line with a clock-in flagged as a forgotten clock-out (S4-E2) shows the "Forgotten" tag in its Technician cell, styled as on Timesheet Activities. On a shared line, only a technician with such a clock-in has the tag. Its tooltip reads "Forgotten clock-out: open more than 24 hours, counted in full. Edit the timesheet to fix it."
- **S6-R15:** On Invoiced, Invoice links to the work order's Finance page when the user has 'See Financial Data', 'Invoicing & Payments → View' and 'Work Orders → View', and the line is at the signed-in location.
- **S6-R15a:** On Completed, Work Order links to the work order's Lines page when the user has 'Work Orders → View' and the line is at the signed-in location.
- **S6-R16:** Customer links to the customer when the user has 'Customers → View'.
- **S6-R17:** Technician, Customer, WO Line and Location stay on one line with an ellipsis; the full text shows on hover.
- **S6-R18:** Expand all on a year at one location opens every technician within 1 second of the click. A loading indicator shows under a technician until their lines arrive.
- **S6-R18a:** With up to 10,000 lines in all, every line is loaded within 10 seconds of the click.
- **S6-R18b:** With more than 10,000 lines, each technician row on screen right after the click, before any lines arrive, shows its first 500 lines, or all of them if fewer, within 10 seconds of the click. A technician over 50,000 lines shows the message under Error handling instead.
- **S6-R18c:** The 10-second limits are checked on the staging site before release, not on the QA site. The 1 second in S6-R18 applies on both.

**Negative cases:**

- **S6-N1a:** On Completed, Work Order shows the empty-value dash only when the work order has no number, with no link.
- **S6-N2:** Without any one of 'See Financial Data', 'Invoicing & Payments → View' or 'Work Orders → View', the invoice number is plain text.
- **S6-N3:** A line at a location other than the one the user is signed into shows its invoice or work order number as plain text; its customer link still follows S6-R16.
- **S6-N3a:** Without 'Work Orders → View', the work order number is plain text.
- **S6-N4:** Without 'Customers → View', the customer name is plain text.
- **S6-N5:** A line where the technician clocked under 0.01 hours shows the empty-value dash in ELR.
- **S6-N6:** A work order with no customer shows "(No company)" in Customer, as plain text.

**Edge cases:**

- **S6-E1:** Changing the date, tab, Hours, Lines, Labor Rate or Location collapses every technician. Sorting does not.

**Error handling:**

- If one technician has more than 50,000 lines in the current filters, "Too many lines to show. Narrow the date range or filters." shows under that technician with a "Retry" button. The other technicians still open.
- If a technician's lines cannot load for any other reason, "Something went wrong loading these lines." shows under that technician with a "Retry" button. Lines already loaded stay. After a server error, the app’s standard error toast shows too (Story 9).

### Story 7: Columns and sorting

As a shop owner, I want to pick the columns I see and sort by any of them so that I can read the report the way I pay.

**Design:** [Technician Production design canvas, page 6 (Columns and sorting)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#page-columns-sort): [Every column on: Subtotal stays pinned](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#artboard-columns-pinned); [Location column with two locations](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#artboard-columns-location); [Customer column grows first (1920px window)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#artboard-columns-customer-width)

**Jira:** [SV-13760](https://shopview.atlassian.net/browse/SV-13760)

**Form factor:** Desktop only by rule: a detailed report.

**Prerequisites:**

- User must have 'Page Access → Reports' setting enabled.

**Requirements:**

- **S7-R1:** Columns, left to right: Technician, Date, Work Order (Completed) or Invoice (Invoiced), Customer, WO Line, Location, Jobs, hours, Clocked Hrs, Labor Delta, ELR, Billed Labor Rate, labor, parts, Subtotal.
- **S7-R2:** Technician always shows and is not in Column Selection.
- **S7-R3:** Location shows only when more than one location is selected, and is not in Column Selection.
- **S7-R4:** Every other column is in Column Selection, under the header the current tab and Hours chip give it: "Work Order" on Completed and "Invoice" on Invoiced for the number column.
- **S7-R5:** Billed Labor Rate and Jobs start hidden; every other column starts shown, with Location as S7-R3 says.
- **S7-R6:** Showing or hiding a column never changes the column order.
- **S7-R7:** The last shown labor, parts or Subtotal column (Subtotal when shown) is pinned at the right and bold in the header, every row and Totals.
- **S7-R8:** When the table scrolls sideways, the other columns pass under the pinned column.
- **S7-R9:** Only the labor, parts and Subtotal columns can be pinned. With all three hidden, no column is pinned, even when ELR or Billed Labor Rate shows.
- **S7-R10:** No column header wraps onto a second line.
- **S7-R11:** Every column has a fixed width, except that Customer and WO Line use spare width (S7-R23 to S7-R25); expanding, sorting, filtering or a long value never shifts a column.
- **S7-R12:** Every heading and value reads in full, except that Technician, Customer, WO Line and Location follow S6-R17. With the sidebar open and one location selected, the default columns need a window about 1,640px wide; on a narrower window the table scrolls sideways, with Subtotal pinned at the right.
- **S7-R13:** Clicking a header sorts by it. Text, dates, and invoice and work order numbers start ascending; figures start descending. A second click reverses.
- **S7-R14:** Default sort: Technician A to Z.
- **S7-R15:** Unassigned stays first and "Deleted technician" second, whatever the sort.
- **S7-R16:** Technician-row figures (hours, Clocked Hrs, Labor Delta, ELR, Jobs, money) sort the technicians.
- **S7-R17:** Line columns (Date, Work Order or Invoice, Customer, WO Line, Location, Billed Labor Rate) sort lines inside each technician; technicians stay A to Z.
- **S7-R18:** Figure columns a line also shows sort its lines too.
- **S7-R19:** Names ignore capitals and accents; two names that differ only in an accent sort by spelling, the plain letter first from A to Z. Dates sort by the day shown.
- **S7-R20:** Invoice (Invoiced) and Work Order (Completed) sort by the number after the location prefix, in number order ("S2-99" before "S2-100"); the prefix does not change the order.
- **S7-R21:** Empty values sort last in both directions. "(No company)" is not an empty value: it sorts as its text (S7-R19). Ties fall back to technician name, or for lines to the invoice number (Invoiced) or work order number (Completed), then the default line order.
- **S7-R22:** The column choice, sort and tab are remembered in the browser. The other filters are not; they live in the page link only.
- **S7-R23:** Customer is never narrower than 98px. When the window is wider than the table needs, the spare width goes to Customer first, until Customer is 190px wide (about 28 characters); only then does WO Line grow.
- **S7-R24:** The Customer column's growth never changes the window width at which the table starts to scroll sideways (S7-R12).
- **S7-R25:** With WO Line hidden, Customer keeps its 98px width and the spare width spreads as before.

**Negative cases:**

- **S7-N1:** A window narrower than about 1,640px with the sidebar open, an optional column turned on, or the Location column scrolls the table sideways; the pinned column stays in view.

### Story 8: Exports

As a shop owner, I want to download the report as PDF or CSV so that I can run payroll or keep a record.

**Design:** [Technician Production design canvas, page 7 (Exports)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#page-exports)

**Jira:** [SV-13761](https://shopview.atlassian.net/browse/SV-13761)

**Form factor:** Desktop only by rule: a detailed report.

**Prerequisites:**

- User must have 'Page Access → Reports' setting enabled.

**Requirements:**

- **S8-R1:** The export menu (three dots, top right) offers "Download Summary (PDF)", "Download Expanded View (PDF)", "Download Summary (CSV)" and "Download Expanded View (CSV)".
- **S8-R2:** Summary holds technician rows and Totals. Expanded also holds every line under its technician.
- **S8-R3:** An export carries the screen's tab, filters, sort and shown columns, and the same figures for the same data. If the data changed after the report was loaded, the export has the newer rows and figures, and the screen shows them once it loads fresh data (S9-E1).
- **S8-R4:** Export columns use the screen's order, headers and rules, except as S8-R4a to S8-R6 say. Expanded's number column is "Work Order" with the location-prefixed work order number on Completed, and "Invoice" with the location-prefixed invoice number on Invoiced. In the CSV, text that starts with =, +, - or @ once trimmed (S8-R17) has an apostrophe in front, as in ShopView's other report exports. Numbers, money and the PDF are not changed.
- **S8-R4a:** In the Expanded CSV, every line row repeats the name on its technician row in Technician, "Unassigned" and "Deleted technician" included. A "Clock Status" column follows it, holding "Not clocked", "Forgotten" or an empty cell.
- **S8-R5:** Summary leaves out the line-only columns: Date, Work Order or Invoice, Customer, WO Line, Location and Billed Labor Rate.
- **S8-R6:** Location is included in the Expanded export when more than one location is selected.
- **S8-R7:** When the screen shows them, Unassigned is the first row in every export, then "Deleted technician", with the same labels as the screen.
- **S8-R8:** The PDF title reads "Technician Production Report".
- **S8-R9:** Header lines, in order: "Date Range: Jan 1, 2026 - Jan 31, 2026", "Tab: Completed" or "Tab: Invoiced", "Hours: Estimated time" or "Hours: Tech time", "Lines: All lines" or "Lines: Clocked lines only".
- **S8-R10:** When the Technician filter is narrowed, a "Technicians:" line follows, listing the shown rows (Unassigned first, then Deleted technician, then A to Z).
- **S8-R11:** When the Labor Rate filter is narrowed, a "Labor Rates:" line follows, listing the kept options ("No labor rate" first, then A to Z).
- **S8-R12:** The last header line is "Locations: All locations" or "Locations:" with the covered location names. "All locations" means every location the user can access.
- **S8-R13:** The CSV repeats the same header lines, word for word, above its table.
- **S8-R14:** The PDF reads like the screen: landscape (portrait when it has seven columns or fewer), the pinned column bold, technician rows bold, Labor Delta green (#21ba45) or red (#c10015), ELR as "$123.45/hr". The "Not clocked" and "Forgotten" tags print as plain text.
- **S8-R15:** The CSV holds plain numbers (no "$", "/hr" or thousands separators) and no color; Labor Delta keeps its sign (+1.50, -1.50, 0.00).
- **S8-R16:** In the CSV, a figure with no value is an empty cell.
- **S8-R17:** Exports trim spaces before and after each text value, as the screen shows it.
- **S8-R18:** File names: "technician-production-summary-\<range\>" or "technician-production-expanded-\<range\>", with ".pdf" or ".csv". For a preset, \<range\> is its name, e.g. technician-production-summary-last\_year.pdf; for a Custom range, its start and end dates, e.g. technician-production-expanded-2026-02-01\_2026-02-28.csv.
- **S8-R19:** On success, a toast shows "Success" with "Data exported successfully." and fades after 5 seconds.
- **S8-R20:** While an export runs, its menu item shows a spinner and cannot be clicked again.

**Negative cases:**

- **S8-N1:** With no rows on screen, no file is made; a warning toast shows "Empty export" with "Export didn't yield any results" and fades after 5 seconds.
- **S8-N2:** A PDF over 1,000 rows (technician plus line rows; Totals not counted) is refused with a red error toast that fades after 5 seconds: "This report is too large for PDF. Export it as CSV, or narrow the filters, then try again."
- **S8-N3:** A CSV over 50,000 rows is refused: "This report is too large to export. Narrow the date range or filters, then try again."

**Error handling:**

- If too many of these reports are already running (S9-N3), an error toast shows "Too many reports are running at once. Please wait for one to finish and try again." and fades after 5 seconds.
- If the export covers more than 4,000 work orders (S9-N4), an error toast shows "This report covers more than 4,000 work orders. Pick a shorter date range or fewer locations." and fades after 5 seconds. This message wins over "Empty export" (S8-N1) and the row limits (S8-N2, S8-N3).
- If an export fails for any other reason, a toast shows the reports' shared wording "This report is too large to export. Narrow the date range or filters, then try again." and fades after 5 seconds.

### Story 9: Edge and permission states

As a shop owner, I want clear behavior when there is nothing to show or something is not allowed so that I can trust what I see.

**Design:** [Technician Production design canvas, page 8 (Edge and permission states)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#page-edge-states): [The report cannot load](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#artboard-edge-load-failed); [Too many reports running at once](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#artboard-edge-too-many-reports)

**Jira:** [SV-13762](https://shopview.atlassian.net/browse/SV-13762)

**Form factor:** Desktop only by rule: a detailed report.

**Prerequisites:**

- User must have 'Page Access → Reports' setting enabled.

**Requirements:**

- **S9-R1:** With no rows, the table shows "No record matches these filters" and "Try changing filters to widen your results."
- **S9-R2:** The empty state shows "Clear all filters" when Lines, Technician, Labor Rate or Location differs from its default.
- **S9-R3:** "Clear all filters" restores Lines, Technician, Labor Rate and Location to their defaults, and keeps Date, the tab and Hours.
- **S9-R4:** The report only shows lines at locations the user can access, on screen and in exports.
- **S9-R5:** A top-right location switch keeps the tab, every filter and the Location selection.
- **S9-R6:** After a location switch, a technician the user deselected stays deselected whenever listed again; the switch never changes which listed technicians are selected.
- **S9-R7:** While the report loads, the previous rows stay on screen until the new ones arrive. If the load fails, see Error handling.

**Negative cases:**

- **S9-N1:** A request for "Tech time" from a user without 'Work Orders → View mode → Full View' is refused with "Access denied.", on screen data and exports alike.
- **S9-N2:** A date range over 366 days (S5-R4) is refused with "Date range cannot be over one year."
- **S9-N3:** One user can have 4 requests of this report running at once, and one organization 8. Loading the report, each load of lines and each export count as one request. A request over either limit is refused with "Too many reports are running at once. Please wait for one to finish and try again.". The My Timesheets card has its own limit (S11-N5).
- **S9-N4:** A report covers at most 4,000 work orders. The count is every work order with a counted line on the open tab for the chosen dates and locations, before the Lines, Technician and Labor Rate filters. When every technician or every labor rate is deselected, the empty state shows instead (S5-N5). Over 4,000, the report and its exports are refused with "This report covers more than 4,000 work orders. Pick a shorter date range or fewer locations." The My Timesheets card does not have this limit.

**Edge cases:**

- **S9-E1:** The report shows current data; opened again within 30 seconds, it may still show the figures it had before. A line reopened and completed again moves to its new completion date.
- **S9-E2:** A work order whose customer belongs to another organization still counts: its lines show "(No company)" in Customer, as plain text, so Labor and Parts match Sales By Customer to the cent. The other organization's customer name and id never show, on screen or in exports.

**Error handling:**

- If the report cannot load because of a server error, the app's standard error toast shows "Ooooops! An error occurred" with "Contact support for more information". Above the table, "Something went wrong loading this report. Please try again." shows with a "Retry" button. If the connection is lost instead, the same text and "Retry" button show above the table. After a failed load the table is empty, without the empty state (S9-R1). If the same tab, filters and dates were only being refreshed, the rows may stay.
- If the report or its lines are refused under S9-N3, a warning toast shows that message and fades after 10 seconds, in addition to the text and "Retry" button shown above the table or under the technician.
- If the report is refused under S9-N4, that message shows above the table with the "Retry" button. The table is empty, without the empty state (S9-R1). Changing the dates or locations loads the report again.

### Story 10: Layout and dark mode

As a shop owner, I want the report to look like the other reports, in light and dark mode, so that I do not relearn where to look.

**Design:** [Technician Production design canvas, page 9 (Dark mode)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#page-dark-mode); [page 2 (Report at a glance)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#page-overview)

**Jira:** [SV-13763](https://shopview.atlassian.net/browse/SV-13763)

**Form factor:** Desktop only by rule: a detailed report.

**Prerequisites:**

- User must have 'Page Access → Reports' setting enabled.

**Requirements:**

- **S10-R1:** The report uses the reports' shared page layout, as on Sales By Customer and Sales By Representative: the toolbar, column headers, rows and Totals row sit on the page background (#f9fafb), with a thin line under the column headers.
- **S10-R2:** The page keeps a 30px margin left and right and 20px above the title; the table has square corners.
- **S10-R3:** 24px separates the last row of tabs and filters from the column headers.
- **S10-R4:** In dark mode the page, toolbar, column headers and rows all take the app's dark background; the pinned column follows its row.
- **S10-R5:** Labor Delta keeps the same green and red in dark mode.
- **S10-R6:** The "Not clocked" tag shows in the muted text color, smaller than the row text.

**Negative cases:**

- **S10-N1:** Below 1024px wide, the filters show as the mobile chip row under the tabs; no other mobile layout is provided.

### Story 11: My Timesheets summary

As a technician, I want to see my own clocked, completed and invoiced hours on My Timesheets so that I do not have to ask a manager to print Technician Production.

**Design:** [Technician Production design canvas, page 10 (My Timesheets summary)](https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf#page-my-timesheets)

**Jira:** [SV-14146](https://shopview.atlassian.net/browse/SV-14146)

**Form factor:** Mobile-optimized: on a phone the card's sections stack (S11-R14); the card has nothing to tap.

**Prerequisites:**

- The My Timesheets card's switch is on for the shop (S0-R1).
- The user's staff record has the "Time Clock" toggle on, so My Timesheets shows in the profile menu. No role permission is needed.

**Requirements:**

- **S11-R1:** My Timesheets shows one summary card under the title and the Date Range chip, above the table.
- **S11-R2:** The card has up to three sections, in this order: "Clocked Hours", "Completed Hours", "Invoiced Hours". Each is a bold heading over rows with the label on the left and the figure on the right.
- **S11-R3:** Clocked Hours has one row, "WO Hours": the user's own time clocked on work orders in the date range at the signed-in location. Internal time is not counted.
- **S11-R4:** WO Hours always equals the WO Hours figure in the table's Totals row.
- **S11-R5:** The table's Totals row shows the whole date range's WO Hours, Internal Hours and Total Hours (WO Hours plus Internal Hours), whatever rows have loaded so far. Only hours inside the date range count.
- **S11-R5a:** A finished clock-in that reaches or passes midnight at the location has one row per day, for the days inside the date range, each with that day’s hours. Any other clock-in, one still running included, is one row with its whole time.
- **S11-R6:** Completed Hours is the user's own hours on this report's Completed tab for the same dates, with only the signed-in location selected, Lines "All lines" and every labor rate selected (Stories 3 to 5).
- **S11-R7:** Invoiced Hours is the same on this report's Invoiced tab.
- **S11-R8:** For a user whose role has 'Work Orders → View mode → Tech view', Completed Hours and Invoiced Hours each show one row, "Tech Time": the report's figure with Hours "Tech time".
- **S11-R9:** For a user whose role has 'Work Orders → View mode → Full View', each shows two rows, "Tech Time" and then "Estimated Time": the report's figures with Hours "Tech time" and "Estimated time".
- **S11-R10:** Every figure has two decimals; zero shows as "0.00", never blank. Hours of 1,000 or more show a comma (1,668.56), on the card and in the table.
- **S11-R11:** Changing the Date Range updates every figure on the card.
- **S11-R12:** The card shows hours only: no dollars, icons, captions or tooltips, and nothing on it can be clicked.
- **S11-R13:** When the page first opens, the card appears once the Clocked Hours have loaded. After that, each figure shows a loading placeholder while it loads; the card never shows a figure from a previous date range, location or role.
- **S11-R14:** On a phone-width screen the sections stack top to bottom, with a divider line between sections.
- **S11-R15:** A user only ever sees their own figures.

**Negative cases:**

- **S11-N1:** A user whose role has neither view mode (no Work Orders access) sees the Clocked Hours section only.
- **S11-N3:** When picking dates on the calendar, the card and the table keep showing the last applied range until "Apply" is clicked. "Apply" with only one date picked shows that one day. A range over 366 days cannot be applied: the panel shows "Range: N days (max 366)" and Apply is disabled.
- **S11-N4:** A user without the "Time Clock" toggle cannot open My Timesheets, as today.
- **S11-N5:** Completed and Invoiced Hours load together, as one request. One user can have 2 of these running at once, and one organization 6. If it is refused over either limit, the card tries again by itself, 2 to 3 seconds apart, until it loads or has tried three more times.

**Edge cases:**

- **S11-E1:** A clock-in still open 24 hours or more after it started, or flagged as a forgotten clock-out (S4-E2), is listed in the table but not counted in WO Hours or the Totals row, as on Timesheet Activities. While it is still open, it is listed only when the date range includes today.
- **S11-E1a:** That row shows the "Forgotten" tag, with the tooltip "Forgotten clock-out: open more than 24 hours, not counted.", and its hours are struck through with "Not counted" under them, styled as on Timesheet Activities.
- **S11-E1b:** A clock running for less than 24 hours counts up to now, and only when the date range includes today. A range that ends before today, such as Yesterday, leaves it out until it is clocked out, as on Timesheet Activities. After that, each day shows its own hours (S11-R5a). Leaving an open clock out of a date range that is all in the future is a change: before this release, such a range lists and counts any open clock, also one open for 24 hours or more. From this release it does neither, with the card’s switch on or off.
- **S11-E2:** In Completed and Invoiced Hours, a line shared with other technicians counts only this user's share, split as in Story 4.
- **S11-E3:** A top-right location switch takes the user to Work Orders, as it does from My Timesheets today, so the card never shows another location's figures.

**Error handling:**

- If Completed or Invoiced Hours cannot load for any reason except S11-N5, the card shows "Something went wrong loading this report. Please try again." in place of those sections, and Clocked Hours still shows.
- If they are still refused after those tries (S11-N5), the card shows "Too many production hours are loading at once. Please try again in a moment." in place of those sections, and Clocked Hours still shows.

## 8. User Feedback Summary

| Trigger | Message | Behavior |
| --- | --- | --- |
| No rows match the filters | "No record matches these filters" / "Try changing filters to widen your results." | In the table, with "Clear all filters" when Lines, Technician, Labor Rate or Location is not at its default (S9-R2) |
| Export succeeds | "Success" / "Data exported successfully." | Success toast, fades after 5 seconds |
| Export with no rows | "Empty export" / "Export didn't yield any results" | Warning toast, fades after 5 seconds |
| PDF over 1,000 rows (in practice an Expanded View) | "This report is too large for PDF. Export it as CSV, or narrow the filters, then try again." | Red error toast, fades after 5 seconds; no file is made |
| CSV over 50,000 rows, or any other export failure except S9-N3 and S9-N4 | "This report is too large to export. Narrow the date range or filters, then try again." | Error toast, fades after 5 seconds |
| Custom range over 366 days | "Range: N days (max 366)" | Inline in the date panel; the range is not applied |
| Tech time requested without 'Work Orders → View mode → Full View' | "Access denied." | Request refused; on screen the option is not offered, and a link with it opens on Estimated time (S5-N1, S5-N2) |
| Date range over 366 days | "Date range cannot be over one year." | Request refused |
| Link names a location the user cannot access | "A location in this link is not available to you." | The report opens on the default location (S5-N6) |
| Report fails to load (server error) | "Ooooops! An error occurred" / "Contact support for more information" | The app's standard error toast, with "Something went wrong loading this report. Please try again." and "Retry" above the table; the text and "Retry" also show when the connection is lost |
| Too many of these reports running at once (S9-N3) | "Too many reports are running at once. Please wait for one to finish and try again." | Warning toast, fades after 10 seconds; for an export, error toast, fades after 5 seconds |
| More than 4,000 work orders in the report or export (S9-N4) | "This report covers more than 4,000 work orders. Pick a shorter date range or fewer locations." | Above the table, with "Retry"; for an export, error toast, fades after 5 seconds |
| Deleting a staff member who has finished work or any clock record (S4-E5) | "This person can't be deleted because they have work history. Deactivate the account instead." | Tooltip on the greyed-out Delete button; error toast if the work was finished or clocked after the window was opened |
| One technician has more than 50,000 lines | "Too many lines to show. Narrow the date range or filters." | Under that technician, with "Retry" (Story 6) |
| A technician's lines fail to load | "Something went wrong loading these lines." | Under that technician, with "Retry" (Story 6); after a server error, the app’s standard error toast too |
| My Timesheets: Completed or Invoiced Hours fail to load, except over the S11-N5 limit | "Something went wrong loading this report. Please try again." | Inside the summary card; Clocked Hours still shows (S11) |
| My Timesheets: still too many Completed and Invoiced Hours loading at once after three more tries (S11-N5) | "Too many production hours are loading at once. Please try again in a moment." | Inside the summary card; Clocked Hours still shows (S11) |

## 9. Change Log

| Date | Reporter | Change | Notes |
| --- | --- | --- | --- |
|  |  |  |  |

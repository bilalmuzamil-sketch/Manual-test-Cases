## protoTitle [page=prototype kind=title1]
PRD-27 master prototype

## about [page=prototype kind=None]
ABOUT THIS PROTOTYPE
PRD-27 Fast, Flexible Purchase Orders and Receiving (Draft v0.71; Design v2.99z19; epic SV-13714, 19 stories). Parts staff order from one Tasks workspace and receive one vendor invoice across POs without building a PO first.

How to click through: press Play on the master (one continuous experience on one shared data model, starting at Tasks), or play any board and use the dark prototype bar on top to jump to any flow or screen.

The master and the flow boards show every state the PRD names; every control a flow uses is a link.

Built from the Confluence PRD 943128585. Today's ShopView screens are copied from the staging captures listed in production-capture/INDEX.md (2026-12-03/04); only changes are marked with a blue New pill. Acceptance criteria are mapped to boards in design/ac-coverage.md.

## patternReport [page=prototype kind=None]
PATTERN REPORT (full table: design/pattern-report.md)
1 Kept local pattern: Purchase Orders list keeps today's table and adds an Actions ⋮ (Receive, Add Order Item) and the Audit Log button right of New PO; no Follow-up or ETA field anywhere.
2 Kept local pattern: Vendor Invoices keeps today's columns in Title Case; Status shows Pending/Held, Unpaid, Partial or Paid, plus one Needs Export Review badge whose tooltip lists the reasons (S13-R23, S13-R53); an Export filter is added.
3 Kept local pattern: Work Orders list keeps no title and today's Waiting On Parts column.
4 Kept local pattern: Receive Parts opens a window over the page, as today (staging capture 2026-12-05).
5 Roles: nobody picks an assignee; it is set from the signed-in user. The Assignee filter lists the parts staff.
6 DS gap: compact cell input and select (Tasks edit in place, sort) drawn with sv-input.
7 DS gap: Settings left nav drawn with sv-sidenav classes. Also no eye or external-link icon in the DS set (View shown as text; account menu uses an arrow mark).
8 DS gap / question: Tasks selection bar is a toolbar row, not BulkActionsBar; Mark as ordered shows in the bar once a row is ticked.
9 Open question: where Tasks sits in the Parts left nav (placed under Supply Chain). (Answered in the 2026-12-09 round; see checks-2026-12-09/answers-2026-12-09.md.)
10 Open question: can Undo placement, Discard and Cancel quantity be restored? Designed as confirm dialogs. (Answered in the 2026-12-09 round; see checks-2026-12-09/answers-2026-12-09.md.)
11 Open question: no board yet for the alternate part number dialog (S14). (Answered: boards 12.1 to 12.6 now cover the dialog.)
12 Note: blue New pill marks new things per build standards B-11, though the DS skill says no release badges.
13 Prototype only: grey simulation boxes (Delete permission, invoiced work order, teammate order) are not in ShopView.
14 Round 9: Tasks opens collapsed and after Reset; Select all (on this task) and Select all tasks (hidden or filtered rows are not ticked); row Send quote; Vendor stays a drop-down.
15 Round 9: Receive Parts invoice date editable (checked as a real date), + on the left, inventory Sell editable (same rule as Send quote, open question).
16 Round 9: Staff and Edit Staff Member as today (captures 21, 22); Work Orders list and record as today (capture 23), Total Price adds priced parts, labor with shop supplies, and freight (v2.29). Extra staff and WO rows are sample data.
17 DS gap: no map-pin, copy, columns or eye icon, and no danger button for Resend, Deactivate and Delete (shown as notes). Reset prototype is prototype only.
18 Round 10 Tasks: Select all (on this task) and Select all tasks live only in the bar that appears once a row is ticked (staging has no such bar today; new). On this task = every task of the work order, part sale or inventory order of the ticked rows. The row buttons are vertically centred with the row.
19 Round 10 Work Orders list as staging shows it today (capture 27): count bubbles on the Status pill (red Lines in Auth Req'd, blue parts with Requested / Ready to Order / In Stock on hover); Waiting On Parts is only "N Parts Waiting" and opens the purchase order.
20 Round 10 Returns as today (captures 18, 24 to 26): Returns tab with working Search, Show cores only and Vendor; Credits tab; Create Return and Create Credit pages. Open: what Save Return and Post Credit do in ShopView, how Total is worked out, and whether parts leave stock.
21 Round 11 Work order record as staging shows it today (captures 28 to 30): Lines is the default tab; each job line has Story, Labor and Parts rows and an Action column; line Needs Approval shows Approve and Decline, an approved line shows Complete, Labor shows Start; part statuses are Requested (no action), In Stock + Pick, Auth To Order + Order, Awaiting + Receive with a Receive later arrow; part and Labor ⋮ menus; ShopCoach Analysis and Line Builder; Parts tab is a grouped grid. New in this feature, marked: Requested (holds only parts that still need a description, a quantity or a sell price), Freight line, Delete Work Order. Actions use the same shared data as Tasks. Open: Requested rows are tinted in staging (our standard says never tint parts rows; copied from staging); a received part's pill is assumed Received; Pick's result status is assumed Picked; Complete follows Require Receiving Parts Before Completion (replaces the earlier technician-completes-while-waiting demo).
22 Round 14: one PO per work order, numbered like the work order (or one generated number when alternate numbering is on), with one vendor order per vendor on it, each with its own state and Receive; each vendor's invoice is its own bill. Inventory (stock) orders stay one PO per vendor. The second-PO picker is removed.
23 Round 14: Needs quote holds only parts not yet approved; an approved line goes straight to Ready to Order, priced or not. Status names are Title Case: Needs Quote, Ready to Order, Waiting to Receive.
24 Round 14, replaced in z25a: there is no Vendor invoice total to type. Total is calculated, so there is no total mismatch hold and no Reconcile Vendor Invoice. The hold "Line cost missing" means only that a received line has no cost.
25 Round 14: price changes at receipt: Apply/Keep stays for work-order lines only; stock lines take the received cost as Average Cost and the sell price follows the category matrix (display only).
26 Round 14: QuickBooks page (Settings › Integrations) Advanced mapping holds Freight account and Freight income (falls back to the fee income account until set); Record Carrier Bill opens from Vendor Invoices (and still from Receive Parts); the vendor record's Purchase Orders table lists each PO with its status and total.
27 Sample data: Shop supplies (10.5% of labor) is a sample per-shop rate, not a ShopView setting (staging has none); no UI label.

## z25Status [page=prototype kind=None]
v2.99z25c STATUS (built locally, not published)
Master (Main) and the Flow boards are in step for the 16 Dec review: Inventory Min and Max, Order Qty to max, default bin, Created By, the one shared Add Part row (boards 1.17 to 1.24), Requested grouped by Work Order with Cost, Sell Price and Margin and no Send Quote (1.2 to 1.5), Auth To Order hidden when ordering is not required (1.12), the one Receive Parts window (3.x, 4.x, 5.1, 17.13) and the bulk receive page (9.5).
Still drawn by hand, not captured from Master: 17.10 (cost notices, caption says so). Board 17.8 (Reconcile Vendor Invoice) is retired in z25a: Total is calculated, so nothing can mismatch. Continue Receiving is on any unpaid vendor invoice with parts left to receive. Use Master for the live behaviour.
z25c: the Tasks tabs now run Requested, Auth To Order, Inventory, Receive, and Tasks opens on Requested. Flow 1 boards are renumbered to read in click order: Requested 1.1 to 1.6, Auth To Order 1.7 to 1.12, Inventory 1.13 to 1.24, Receive 1.25 and 1.26.

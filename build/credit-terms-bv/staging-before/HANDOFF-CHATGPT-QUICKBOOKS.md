# Handoff — capture the QuickBooks "before" values for one ShopView release test

**What this is for.** ShopView is about to release a feature called Credit Terms. A test checks that the release does not
re-send or change any invoice in QuickBooks. To check that afterwards, we need a "before" picture of the QuickBooks invoice
list, taken now, before the release reaches ShopView's **staging** site (https://app.staging.shopview.com).

**Where.** The QuickBooks Online company that ShopView **staging** is connected to (ShopView staging: Settings →
Integrations → QuickBooks shows it as connected; the page does not name the company — use the company the QA team uses for
staging).

**When.** Now, before the Credit Terms release is deployed to staging. Staging today runs build v26.48.2-9194140, without
Credit Terms. If staging's version has changed by the time you start, stop and tell the QA lead.

**Do not change anything** in QuickBooks: no edits, no new invoices, no sending, no deleting. Look and capture only.

**What to capture.**
1. In QuickBooks, open the invoice list (Sales → Invoices, or the equivalent list of all invoices). Show all dates and all statuses.
2. Write down the **total number of invoices** in the list.
3. Sort the list so the **most recently changed** invoices are at the top (or use "Last modified" if the list offers it), and
   write down, for the newest 20: invoice number, customer, date, amount, status and last-changed date/time.
4. Take screenshots of the list (top of the list, with the total visible) and of the sort/filter you used.
5. Also look for invoices whose customer name starts with "ZZAUTOTEST SV-11638" and note any you find (there may be none).

**How to hand it back.** A short note with: the date and time you captured (with time zone), the QuickBooks company name,
the total count, the table of the newest 20, and the screenshots. Send it to the QA lead, who will attach it to the test
"Nothing is re-sent to QuickBooks at release".

**After the release reaches staging,** the same capture is taken again and compared: same count (apart from invoices other
people created in between), and none of the invoices captured here shows a newer last-changed date because of the release.

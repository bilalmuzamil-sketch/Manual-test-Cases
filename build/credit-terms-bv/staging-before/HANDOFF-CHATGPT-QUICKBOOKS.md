# Script for ChatGPT — QuickBooks "before" capture for the ShopView Credit Terms release

Copy everything between the two lines into ChatGPT.

---

You are helping a QA team. Please do one careful, look-only task in QuickBooks Online and send back the result in the exact format
at the end.

**Why.** ShopView is about to release a feature called Credit Terms to its staging site (https://app.staging.shopview.com).
One test checks that the release does not re-send or change any invoice in QuickBooks. To prove that later, we need a "before"
picture of the QuickBooks invoice list now, before the release reaches staging.

**Where.** The QuickBooks Online company that ShopView staging is connected to. (In ShopView staging, Settings → Integrations →
QuickBooks shows it as connected, but does not name the company. Use the company the QA lead tells you is connected to staging.
If you are not sure which company it is, stop and ask the QA lead.)

**Before you start.** Open https://app.staging.shopview.com in a browser and check the page's version (it is in the page source as
`<meta name="app-version" ...>`). It should be **v26.48.2-9194140**. If it is different, Credit Terms may already be on staging:
do not capture; tell the QA lead the version you saw.

**Rules.**
- Look only. Do not edit, create, send, void, delete or re-sync anything in QuickBooks.
- Do not change any QuickBooks setting, filter you can't put back, or connection.
- Never paste passwords or sign-in codes into your answer.

**Steps.**
1. In QuickBooks Online, open the list of all invoices (Sales → Invoices, or Sales → All sales filtered to Invoices).
2. Set the filters so **all** invoices show: Date = All dates, Status = All. Note any filter you could not set to "all".
3. Write down the **total number of invoices** the list shows (the count at the top or bottom of the list).
4. Sort so the **most recently changed** invoices are first (a "Last modified" / "Last updated" column, or the sort option for it).
   If QuickBooks offers no such column, sort by invoice date, newest first, and say so.
5. For the **top 20** invoices write down: invoice number, customer, invoice date, amount, status, last-changed date and time.
6. Search the customer filter or the list for customers whose name starts with **"ZZAUTOTEST SV-11638"** and list any invoices
   you find for them (there may be none — say "none").
7. Take screenshots: (a) the top of the list with the total visible, (b) the filter/sort settings you used, (c) the search in step 6.
8. Note the date, time and time zone when you captured.

**What to send back.** Send the block below, filled in, plus the screenshots, to the QA lead. He will paste it into the Claude
session that keeps the ShopView tests; that session adds it to the test "Nothing is re-sent to QuickBooks at release".
Use exactly these headings so it can be read without guessing:

```
QB-BEFORE-CAPTURE
Captured at: <YYYY-MM-DD HH:MM, time zone>
ShopView staging version seen: <e.g. v26.48.2-9194140>
QuickBooks company: <company name>
Filters used: <date filter, status filter, anything not set to "all">
Sorted by: <column and direction>
Total invoices: <number>
Top 20 (most recently changed first):
invoice_no | customer | invoice_date | amount | status | last_changed
<one line per invoice>
ZZAUTOTEST SV-11638 invoices: <list, or "none">
Problems or doubts: <anything that did not match these steps, or "none">
END
```

**Later (not now).** After the Credit Terms release reaches staging, the QA lead may ask you to repeat exactly the same steps
with the same filters and sort, and send a block headed `QB-AFTER-CAPTURE` in the same format, so the two can be compared.

---

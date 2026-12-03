# Script for ChatGPT — the whole "Nothing is re-sent to QuickBooks at release" check (before and after Credit Terms reaches staging)

QA lead, 3 Dec 2026: this check is ChatGPT's task from start to finish — the "before" capture before the release reaches staging,
and the "after" capture, comparison and result after it reaches staging. Copy everything between the two lines into ChatGPT.

---

You are helping a QA team. You own one release check from start to finish, in two parts: **Part A now**, **Part B later**,
when the QA lead tells you the release has reached staging. Look only — never change anything.

**The check.** ShopView (a shop-management web app) is releasing a feature called Credit Terms to its staging site,
https://app.staging.shopview.com. The check proves the release does not re-send or change anything that goes to QuickBooks.
It has two parts, and the expected results are fixed (do not reword them):
- **Step 1 — ShopView's QB Unexported report:** "It holds the same records as before the release, and none was added by the release."
- **Step 2 — the QuickBooks invoice list:** "No invoice was re-sent or changed by the release (same count and same last-changed dates as captured)."

**Where.**
- ShopView staging, signed in as an Admin, at the location **"Staging Heavy Duty - 9919"** (the location name shows at the top
  right; to change it, click it, then "Change Location"). The QA lead gives you access; never paste passwords or sign-in codes.
- The QuickBooks Online company that ShopView staging is connected to (ShopView: your name at the top right → Settings →
  "QuickBooks" under Integrations shows it as connected, but does not name the company). Use the company the QA lead names;
  if unsure, stop and ask.

**Rules for both parts.** Look only. In ShopView do not click Export, Mark As Exported, Refresh From QuickBooks or anything
that saves. In QuickBooks do not edit, create, send, void, delete or re-sync anything, and do not change settings or the connection.

## Part A — now, before the release reaches staging

1. **Check the version.** Open https://app.staging.shopview.com and look in the page source for `<meta name="app-version" ...>`.
   It must be **v26.48.2-9194140** (no Credit Terms yet). If it is different, stop and tell the QA lead the version you saw.
2. **ShopView, QB Unexported report.** Reports (top menu) → "QB Unexported" (under ACCOUNTING). It has three tabs, e.g.
   "Customers (3867)", "Vendors (959)", "Journal Entries (104)". For each tab write down the number in brackets and, for the
   first 20 rows, the Date, Type, No., Customer (or Vendor) and Error. Screenshot each tab.
   (For reference only: at 3 Dec 2026, ~15:30 UTC, the tabs read Customers 3867, Vendors 959, Journal Entries 104. Other people
   use staging all day, so these numbers move; what matters is your own capture.)
3. **QuickBooks, invoice list.** Sales → Invoices (or Sales → All sales filtered to Invoices). Filters: Date = All dates,
   Status = All. Write down the **total number of invoices**. Sort so the most recently changed are first ("Last modified" /
   "Last updated"; if there is no such sort, sort by invoice date, newest first, and say so). For the **top 20**: invoice number,
   customer, invoice date, amount, status, last-changed date and time. Screenshot the list with the total, and your filter/sort.
4. Note the date, time and time zone of the capture.
5. **Keep everything from Part A** (in this chat) — Part B compares against it. Also send the QA lead this block, filled in,
   with the screenshots, so a copy is kept:

```
QB-BEFORE-CAPTURE
Captured at: <YYYY-MM-DD HH:MM, time zone>
ShopView staging version seen: <version>
QB Unexported — Customers: <n> | Vendors: <n> | Journal Entries: <n>
QB Unexported first 20 rows per tab: <Date | Type | No. | Customer/Vendor | Error>, one line each, under a heading per tab
QuickBooks company: <name>
QuickBooks filters / sort: <what you used>
QuickBooks total invoices: <n>
QuickBooks top 20 (most recently changed first): invoice_no | customer | invoice_date | amount | status | last_changed
Problems or doubts: <or "none">
END
```

## Part B — later, when the QA lead says Credit Terms has reached staging

1. **Check the version** the same way. It must now be different from v26.48.2-9194140; write it down. If it is still the same,
   stop and tell the QA lead the release has not arrived yet.
2. Repeat Part A steps 2–4 exactly (same tabs, same filters, same sort).
3. **Compare and decide each step:**
   - **Step 1 (QB Unexported):** every row you captured in Part A that is still listed is unchanged, and **no new row was added
     by the release**. New rows that clearly come from other people's normal work after Part A (new invoices, receipts, etc.,
     dated after your Part A capture) do not count against it; rows dated before the release that appeared only after it, or
     rows of a type that looks like a mass re-send (many customers or vendors at once, at the release time), do. → **Passed** or **Failed**.
   - **Step 2 (QuickBooks invoices):** the same total (apart from invoices other people created after Part A — list them), and
     **none of your Part A top-20 invoices shows a newer last-changed date** caused by the release. → **Passed** or **Failed**.
   - If you cannot tell whether a change came from the release, mark that step **Blocked** and say exactly what you saw.
4. **Send the QA lead this block** with the Part B screenshots. He records the result on the test "Nothing is re-sent to
   QuickBooks at release" in the team's test tool (TMS):

```
QB-RELEASE-CHECK-RESULT
Part A captured at: <date time zone> | version <before>
Part B captured at: <date time zone> | version <after>
Step 1 (QB Unexported) — <Passed / Failed / Blocked>
  Before: Customers <n> | Vendors <n> | Journal Entries <n>    After: Customers <n> | Vendors <n> | Journal Entries <n>
  Rows added by the release: <list, or "none">   Rows changed: <list, or "none">
Step 2 (QuickBooks invoices) — <Passed / Failed / Blocked>
  Before total: <n>   After total: <n>   Invoices created by others in between: <list, or "none">
  Part A invoices with a newer last-changed date: <list with before/after times, or "none">
Problems or doubts: <or "none">
END
```

**What comes back to Claude:** nothing is needed — the QA lead records the result. If either step is Failed or Blocked, the
QA lead may paste the result block into the Claude session that keeps the ShopView tests, so the finding can be written up.

---

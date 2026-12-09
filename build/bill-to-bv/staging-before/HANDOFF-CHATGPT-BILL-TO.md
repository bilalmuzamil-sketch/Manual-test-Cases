# Script for ChatGPT — "An invoice sent to QuickBooks before the release is not sent again" (Bill To; before and after Bill To reaches staging)

QA lead, 9 Dec 2026: the QuickBooks side of this release-day check is ChatGPT's task from start to finish — the "before" capture
now, before the Bill To release reaches staging, and the "after" capture, comparison and result once it has. Copy everything
between the two lines into ChatGPT. (The test in the team's test tool: "An invoice sent to QuickBooks before the release is not
sent again".)

---

You are helping a QA team. You own one release check from start to finish, in two parts: **Part A now**, **Part B later**,
when the QA lead tells you the release has reached staging. Look only — never change anything.

**The check.** ShopView (a shop-management web app) is releasing a feature called Bill To to its staging site,
https://app.staging.shopview.com. The check proves the release does not send an invoice to QuickBooks a second time, and does not
change it there. It has two steps, and the expected results are fixed (do not reword them):
- **Step 1 — ShopView, the work order's Finance tab:** "The invoice shows with the customer and total noted before the release."
- **Step 2 — QuickBooks, search invoices for that invoice number:** "QuickBooks has exactly one invoice with that number, on the
  same QuickBooks customer and for the same total as noted before the release: no second copy, and it was not changed on release day."

**The record (made for this check on 9 Dec 2026, read back from the ShopView screen):**
- Customer **"Test-SV-12289 BT-REL-11 Customer"**
- Work order **S2-43583**, invoice **INV-S2-43583**, invoice date Dec 9, 2026, total **$115.50** (including GST).
- ⚠ On 9 Dec 2026 (~17:00 UTC) this invoice had **not** reached QuickBooks: ShopView's Reports → "QB Unexported" → Customers tab
  listed "Today · Invoice · Create · S2-43583 · Test-SV-12289 BT-REL-11 Customer" with the error "An application error has occurred
  while processing your request : System Failure Error: {0}." Pressing that row's Export was not done (it writes to QuickBooks;
  the QA lead decides). So Part A step 3 will probably find no invoice: record that and stop, as step 3 says.

**Where.**
- ShopView staging, signed in as an Admin, at the location **"Staging Heavy Duty - 9919"** (the location name shows at the top
  right; to change it, click it, then "Change Location"). The QA lead gives you access; never paste passwords or sign-in codes.
- The QuickBooks Online company that ShopView staging is connected to (ShopView: your name at the top right → Settings →
  "QuickBooks" under Integrations shows it as connected, but does not name the company). Use the company the QA lead names;
  if unsure, stop and ask.

**Rules for both parts.** Look only. In ShopView do not click Create Invoice, New Payment, Export, Mark As Exported, Refresh From
QuickBooks, or anything that saves. In QuickBooks do not edit, create, send, void, delete or re-sync anything, and do not change
settings or the connection.

## Part A — now, before the release reaches staging

1. **Check the version.** Open https://app.staging.shopview.com and look in the page source for `<meta name="app-version" ...>`.
   On 9 Dec 2026 it was **v26.48.3-a6f7622** (no Bill To yet). Write down what you see. If the Customers → customer page of any customer
   shows a "Bill Invoices To" item, Bill To has already arrived: stop and tell the QA lead.
2. **ShopView, Finance tab.** Top search box → type **S2-43583** → open the work order → **Finance** tab. Write down the invoice
   number, the name under "BILL TO" and the "Total" in the summary. Screenshot the tab. They should read INV-S2-43583,
   "Test-SV-12289 BT-REL-11 Customer" and $115.50; if not, write down what you see.
3. **QuickBooks, the invoice.** Sales → Invoices (or Sales → All sales filtered to Invoices); Date = All dates; search for
   **INV-S2-43583** (try the full number INV-S2-43583 and, if nothing is found, the number without the "INV-" start). Write down: how many
   invoices match that number, and for each: number, customer name, invoice date, amount, status, and the last-changed date and time
   (open the invoice → the history / audit trail or "Last modified", if shown). Screenshot the search result and the open invoice.
   - If QuickBooks has **no** such invoice: in ShopView open Reports (top menu) → "QB Unexported" (under ACCOUNTING) and look for
     INV-S2-43583 on the Customers tab; write down its row (Date, Type, No., Customer, Error) or "not listed". Then stop Part A and tell
     the QA lead — the check needs the invoice to be in QuickBooks before the release.
4. Note the date, time and time zone of the capture.
5. **Keep everything from Part A** (in this chat) — Part B compares against it. Also send the QA lead this block, filled in,
   with the screenshots, so a copy is kept:

```
QB-BILL-TO-BEFORE-CAPTURE
Captured at: <YYYY-MM-DD HH:MM, time zone>
ShopView staging version seen: <version>
ShopView Finance tab of S2-43583: invoice <no.> | Bill To <name> | Total <amount>
QuickBooks company: <name>
QuickBooks search used: <what you typed>
QuickBooks invoices with that number: <n>
  each: invoice_no | customer | invoice_date | amount | status | last_changed
QB Unexported row (only if not in QuickBooks): <row or "not listed">
Problems or doubts: <or "none">
END
```

## Part B — later, when the QA lead says Bill To has reached staging

1. **Check the version** the same way. It must now be different from the Part A version; write it down. If it is still the same,
   stop and tell the QA lead the release has not arrived yet.
2. Repeat Part A steps 2–4 exactly (same work order, same QuickBooks company, same search).
3. **Decide each step:**
   - **Step 1 (ShopView Finance tab):** the invoice is shown, with the same customer under "BILL TO" and the same Total as in
     Part A → **Passed**; otherwise **Failed** (say what differs).
   - **Step 2 (QuickBooks):** exactly one invoice with that number, on the same QuickBooks customer and for the same amount as in
     Part A, and its last-changed date and time is the same as in Part A (not on release day) → **Passed**. A second copy, a
     different customer or amount, or a newer last-changed time on release day → **Failed**.
   - If you cannot tell (for example QuickBooks shows no last-changed time), mark that step **Blocked** and say exactly what you saw.
4. **Send the QA lead this block** with the Part B screenshots. He records the result on the test "An invoice sent to QuickBooks
   before the release is not sent again" in the team's test tool (TMS):

```
QB-BILL-TO-RELEASE-CHECK-RESULT
Part A captured at: <date time zone> | version <before>
Part B captured at: <date time zone> | version <after>
Step 1 (ShopView Finance tab of S2-43583) — <Passed / Failed / Blocked>
  Before: invoice <no.> | Bill To <name> | Total <amount>    After: invoice <no.> | Bill To <name> | Total <amount>
Step 2 (QuickBooks invoice INV-S2-43583) — <Passed / Failed / Blocked>
  Before: <n> match(es) | customer <name> | amount <amount> | last changed <date time>
  After:  <n> match(es) | customer <name> | amount <amount> | last changed <date time>
Problems or doubts: <or "none">
END
```

**What comes back to Claude:** nothing is needed — the QA lead records the result. If either step is Failed or Blocked, the
QA lead may paste the result block into the Claude session that keeps the ShopView tests, so the finding can be written up.

---

**Not handed to ChatGPT, and why (so nobody looks for it here):** the IBS test ("An invoice created before the release reads the
customer's current IBS account") needs the staging organization to be connected to IBS, and on 9 Dec 2026 it is not (Settings →
IBS: not configured). That is a ShopView setting, not an outside-system look, so it stays on hold with the QA lead; see
`build/bill-to-bv/staging-before/BEFORE-VALUES-2026-12-09.md`. No test among the twelve needs AccountingHub.

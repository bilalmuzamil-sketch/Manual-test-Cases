# Request for ChatGPT — v2, 9 Dec 2026 (replaces CHATGPT-REQUEST-2026-12-09.md)

QA lead, 9 Dec 2026: give ChatGPT what it needs, say what it must send back, and cover EVERY test that needs testing after the feature
reaches staging — miss no test that needs anything taken from staging before the feature arrives. Claude takes every ShopView value itself;
ChatGPT is asked only for what Claude cannot reach (QuickBooks, because Intuit refuses sign-in from Claude's machine).
QA lead, 9 Dec 2026: "For chat GPT you wil give me everything related to Quick books ONLY for other things related to the shop view app you will do that part by yourself" — so this request holds QuickBooks steps only; Claude checks staging's ShopView version and every ShopView value itself.
Coverage was checked by reading every Bill To test (385) and every Credit Terms test fresh on 9 Dec 2026 for release / production wording.

---

You are helping a QA team test two ShopView releases on the STAGING site. Your part is **QuickBooks only** — everything in ShopView is
already done by another assistant (Claude). **Look only in QuickBooks: do not create, edit, send, void, delete, sync or change any setting,
and do not touch the ShopView ↔ QuickBooks connection.** Never paste passwords or sign-in codes into this chat. Take a screenshot of every
screen you report on.

## Where to look (proven on 9 Dec 2026)
- QuickBooks host: **https://sandbox.qbo.intuit.com/** (the sandbox, not the regular qbo.intuit.com).
- Company: **STAGING Canada**. To switch company, open `https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=1` — it shows
  **"Choose your company"** — click **STAGING Canada**. If it is not in the list, stop and say so; never use another company.
- Prove it is the right company before anything else: search (top bar "Navigate. Find transactions, contacts, help, reports, and more.")
  for **S2-42835** — it must be an invoice for **$316.05** — and **P2-2515** — **$105.00**. Both were sent there earlier from ShopView
  staging location "Staging Heavy Duty - 9919". Write down what you find.

## Every staging release-day test, and what you do for each
| # | Feature | Test | Your part |
|---|---|---|---|
| 1 | Bill To | An invoice sent to QuickBooks before the release is not sent again | **JOB A now + JOB D later** |
| 2 | Bill To | An invoice created before the release reads the customer's current IBS account | nothing (IBS, not QuickBooks; staging has no IBS connection, so it is on hold) |
| 3–15 | Bill To | the other 13 release-day tests (printed invoices, payments and credits, exports, work orders, asset history, send windows, deposits) | nothing — ShopView only, done by Claude |
| 16 | Credit Terms | Nothing is re-sent to QuickBooks at release | **JOB B now, and JOB C now if JOB B finds a capture** (Credit Terms is already on staging) |
| 17–19 | Credit Terms | the other three release-day tests | nothing — ShopView only, done by Claude on 3 Dec |

## JOB A — now, before Bill To reaches staging: the "before" copy of one invoice
1. In STAGING Canada, search **S2-43583**. If nothing, try **INV-S2-43583**, then Sales → Invoices with Date = **All dates**.
2. ShopView shows this invoice as: date **Dec 9, 2026**, total **$115.50** (GST included), customer **"Test-SV-12289 BT-REL-11 Customer"**.
   It was sent to QuickBooks on 9 Dec 2026 around 19:00 UTC (its first send failed with "System Failure Error"; it was sent again).
3. Open it. Write down: invoice number, Customer, date, total, balance/status, and **how many** invoices have that number.
4. **More** (bottom of the invoice) → **Audit history**: write down every entry (date, time with time zone, user, what changed).
   The newest entry is the "last changed" time.

## JOB B — now: was the Credit Terms "before" snapshot ever taken?
On 3 Dec 2026 you may have been given a script called **"Nothing is re-sent to QuickBooks at release"** (Part A = a capture of the
QuickBooks invoice list before Credit Terms reached staging). If you did Part A, paste its block exactly (it starts `QB-BEFORE-CAPTURE`
and ends `END`) with its screenshots, and say which QuickBooks company you used. If not, say **"Part A was not done"**.

## JOB C — now, only if JOB B found a Part A capture (Credit Terms has already reached staging)
In the same company Part A used: Sales → Invoices, Date = All dates, Status = All, sorted by "Last modified"/"Last updated" newest
first (or invoice date, and say so). Write the total number of invoices and the top 20 (number, customer, date, amount, status,
last changed). Compare with Part A: same total apart from invoices other people created after Part A (list them), and none of Part A's
top 20 changed at Credit Terms' release. Decide: **Passed** / **Failed** / **Blocked** (say exactly what you saw).

## JOB D — LATER, only when the QA lead tells you Bill To has reached staging
Repeat JOB A exactly. Decide: exactly one invoice with that number, same customer, same total, and its newest audit entry is the same as in
JOB A (nothing new on release day) → **Passed**; a second copy, a different customer or total, or a new audit entry on release day →
**Failed**; cannot tell → **Blocked** with what you saw.

## Send back exactly this (now: JOB A, B and C; later: JOB D), plus the screenshots
```
CHATGPT-RESULT-2026-12-09
COMPANY CHECK
Host: sandbox.qbo.intuit.com   Company shown: <name>
S2-42835: <found? amount>   P2-2515: <found? amount>
JOB A
Captured at: <YYYY-MM-DD HH:MM time zone>
Search used: <what found it, or "not found">
Matches ShopView (Dec 9, 2026 / $115.50 / Test-SV-12289 BT-REL-11 Customer): <yes / no — what differs>
Invoices with that number: <n>
Invoice: number <no.> | customer <name> | date <date> | total <amount> | balance/status <...>
Audit history: <date time zone | user | what changed>, one per line
Last changed: <date time time zone>
JOB B
<the QB-BEFORE-CAPTURE block exactly + company used, or "Part A was not done">
JOB C
<"not done — no Part A", or: captured at · total · top 20 · invoices created by others since Part A · Part A invoices changed at release · Passed/Failed/Blocked>
END
```
Later, for JOB D:
```
CHATGPT-RESULT-BILL-TO-AFTER
Captured at: <date time zone>
Company check: S2-42835 <found? amount>
Invoices with number S2-43583: <n>
Invoice: number | customer | date | total | balance/status
Audit history: <entries>
Last changed: <date time zone>
Result: <Passed / Failed / Blocked> — <why>
END
```
---

**What Claude does with the answers:** JOB A → the QuickBooks "before" values go into the Bill To test "An invoice sent to QuickBooks before
the release is not sent again" (C10000846) and `BEFORE-VALUES-2026-12-09.md`. JOB B/C → the Credit Terms test "Nothing is re-sent to
QuickBooks at release" (C724099) gets the snapshot (or "not taken"); a JOB C result goes to the QA lead (Claude's lane does not record
test results). JOB D → the QA lead records it on C10000846.

Coverage list behind the table (all read fresh 9 Dec 2026): Bill To C10000767, C10000785, C10000846, C10000857, C10000860, C10000877,
C10000878, C10000880, C10005191, C10005193, C10005194, C10005484, plus C10005947, C10005354 and Vladimir's C10005180 (staging records taken
by Claude, round 2; C10005180 itself unchanged). Not release-day after reading: C10000959, C10000784, C10005192 (any older customer/invoice
will do; nothing saved). Credit Terms C724041, C724087, C724092, C724099 (taken 3 Dec).

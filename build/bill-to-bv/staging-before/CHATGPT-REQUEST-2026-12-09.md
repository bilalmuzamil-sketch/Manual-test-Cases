# Request for ChatGPT — 9 Dec 2026 (only what Claude cannot reach: Intuit blocks sign-in from Claude's machine)

⛔ SUPERSEDED 9 Dec 2026 (evening) by `CHATGPT-REQUEST-2026-12-09-v2.md` — kept as the record of what was first asked.

QA lead, 9 Dec 2026: "anything that you need from chat GPT give me the request for chat GPT and I will paste it there and once chat gpt
responds I will give it back to you." Everything ShopView-side is already taken by Claude. Copy everything between the two lines.

---

You are helping a QA team. Two small look-only jobs in QuickBooks Online. **Look only: do not create, edit, send, void, delete, sync or
change any setting, and do not switch the ShopView connection.** Never paste passwords or sign-in codes into this chat.

## Job 1 — Bill To: read one invoice in the STAGING Canada sandbox company

1. Sign in at https://sandbox.qbo.intuit.com/ with the QA lead's Intuit account.
2. Open the company **"STAGING Canada"**: gear icon (Settings) at the top right → **Switch company** → **STAGING Canada**. Write down the
   company name shown at the top left. If "STAGING Canada" is not in the list, stop and say so (do not use another company).
3. In the search bar at the top ("Navigate. Find transactions, contacts, help, reports, and more."), type **S2-43583** and look under
   "Transactions". If nothing shows, also try **INV-S2-43583**, then Sales → Invoices with the Date filter set to **All dates**.
4. This invoice was sent from ShopView staging (location "Staging Heavy Duty - 9919") on 9 Dec 2026. ShopView shows: invoice date
   **Dec 9, 2026**, total **$115.50** (GST included), customer **"Test-SV-12289 BT-REL-11 Customer"**. Say whether QuickBooks matches.
5. Open the invoice. Write down: invoice number, Customer, invoice date, total, balance/status, and how many invoices have that number.
6. On the invoice, click **More** (bottom of the screen) → **Audit history**. Write down every entry (date, time with time zone, user, what
   changed). The last entry's date and time is the "last changed" time.
7. Take screenshots of: the company name, the search result, the open invoice, and the audit history.

## Job 2 — Credit Terms: the QuickBooks snapshot from before Credit Terms reached staging

On 3 Dec 2026 you may have been given a script called "Nothing is re-sent to QuickBooks at release" (Part A = a capture of the QuickBooks
invoice list before Credit Terms reached staging). **If you did Part A**, paste its result block exactly as you produced it
(it starts with `QB-BEFORE-CAPTURE` and ends with `END`) with its screenshots. **If you did not**, say "Part A was not done". Do not
take a new capture for this job.

## Send back exactly this (filled in), plus the screenshots

```
CHATGPT-RESULT-2026-12-09
JOB 1
Signed in at: <YYYY-MM-DD HH:MM time zone>
Company shown: <name>   (STAGING Canada listed: yes/no)
Search used: <what found it, or "not found">
Matches ShopView (Dec 9, 2026 / $115.50 / Test-SV-12289 BT-REL-11 Customer): <yes / no — what differs>
Invoices with that number: <n>
Invoice: number <no.> | customer <name> | date <date> | total <amount> | balance/status <...>
Audit history: <date time zone | user | what changed>, one per line
Last changed: <date time time zone>
JOB 2
<the QB-BEFORE-CAPTURE block exactly, or "Part A was not done">
END
```
---

**What Claude does with the answer:** Job 1 → writes the QuickBooks "before" values into the Bill To test "An invoice sent to QuickBooks
before the release is not sent again" (C10000846) and records them in `build/bill-to-bv/staging-before/BEFORE-VALUES-2026-12-09.md`.
Job 2 → writes the snapshot (or "not taken") into the Credit Terms test "Nothing is re-sent to QuickBooks at release" (C724099).

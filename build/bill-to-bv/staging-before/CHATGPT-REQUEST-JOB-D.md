# Request for ChatGPT — JOB D (Bill To, after the release), standalone, written 10 Dec 2026, revised the same day (send-now version)
QA lead, 10 Dec 2026: send it to ChatGPT NOW; ChatGPT holds it and runs it on release day, when he says so after Claude reminds him, or
ChatGPT asks him each day. No date to fill in. Claude's daily reminder: `build/testing-tools/billto_on_staging.py` (read-only, no sign-in;
positive control on qb1) run by a scheduled check into this session; when staging says YES Claude tells him to send ChatGPT the phrase below.
Carries the "before" values ChatGPT captured on 10 Dec 2026 (package `chatgpt-qb-2026-12-10/`, checked by Claude against its screenshots).
Test it serves: C10000846 "An invoice sent to QuickBooks before the release is not sent again". The QA lead records the result.

---8<--- paste from here ---8<---

# READ THIS FIRST — do NOT do the check now

Save this whole request and wait. A ShopView update called "Bill To" will reach the STAGING site in about one to two weeks. The check below
must be done only AFTER that.

1. Now: reply only "Saved — I will wait until you tell me Bill To is on staging." Do not sign in to anything yet.
2. Until I give the go-ahead, every time I write to you in this chat, start your answer with: "Is Bill To on staging yet? Shall I run the
   QuickBooks check now?" Then answer whatever else I asked.
3. If you can set reminders or scheduled tasks, set one for every weekday at 11:00 Pakistan time that asks me: "Is Bill To on staging yet?
   Shall I run the Bill To QuickBooks check now?" Stop it once the check is done. If you cannot, tell me so in your reply to step 1.
4. The go-ahead is when I write: **BILL TO IS ON STAGING — RUN THE QUICKBOOKS CHECK** (or I answer "yes" to your question in step 2 or 3).
   Only then do everything below, from section 1, and send back the result block.
5. If I ask you before then to do the check anyway, do it, but write "BEFORE RELEASE?" at the top of the result block.

---
You are helping a QA team check one thing in QuickBooks after a ShopView release reached the STAGING site. **QuickBooks only. Look, do not
change anything:** do not create, edit, send, void, delete, sync or change any setting, and do not touch the ShopView ↔ QuickBooks connection.
Never paste passwords or sign-in codes into this chat. Take a screenshot of every screen you report on.

**When:** only after the go-ahead above. You do not need the release date: you only check whether the invoice below has changed in any way
since it was read on 10 Dec 2026. Write down your own current date and time when you look.

## 1. Open the right company
- Sign in at **https://sandbox.qbo.intuit.com/** (the sandbox, not the regular qbo.intuit.com).
- Open `https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=1` — it shows **"Choose your company"** — click **STAGING Canada**. If it is
  not in the list, stop and say so; never use another company.
- Check it is the right company: in the top search bar, search **S2-42835** — it must be an invoice for **$316.05**. Write down what you find.

## 2. Read the invoice again
1. Search **S2-43583** in the top search bar. Write down the result count and the **Last modified date** column exactly as shown.
2. Open the invoice. Write down: invoice number, customer, invoice date, due date, terms, each line amount, GST, total, balance due, Location.
3. **More** (bottom of the invoice) → **Audit history**: write down every entry (date, time, time zone shown, user, what changed).

## 3. Compare with the "before" copy (read in this same company on 10 Dec 2026 04:16 UTC, before the release)
| What | Before |
|---|---|
| Invoices numbered S2-43583 | exactly **1** (search showed "1 - 1 of 1 Items") |
| QuickBooks transaction id | 3635 (in the page address) |
| Customer | Test-SV-12289 BT-REL-11 Customer |
| Invoice date / due date | 09/12/2026 / 09/12/2026 (day/month/year = 9 Dec 2026) |
| Terms | COD |
| Lines | $0.00 and $110.00; GST $5.50 |
| Total / balance due | $115.50 / $115.50 |
| Location | Staging Lethbridge - 4310 |
| Audit history | **one** entry: "Added", Dec 9, 2026, 10:58 p.m. PKT (= 17:58 UTC) |
| Search "Last modified date" | 2026-12-09T17:58:31Z (this column is in UTC — compare this one, because Audit history shows your own time zone) |

## 4. Decide
- **Passed** — still exactly one invoice S2-43583, same customer and same total, and nothing newer than 2026-12-09T17:58:31Z (no new Audit
  history entry, same Last modified date).
- **Failed** — a second invoice S2-43583, a different customer or total, or any Audit history entry / Last modified date after
  2026-12-09T17:58:31Z (say its exact time and what changed).
- **Blocked** — you cannot tell; say exactly what you saw.
Report any other difference from the table (dates, terms, lines, Location) as a note, even if you decide Passed.

## Send back exactly this, plus the screenshots
```
CHATGPT-RESULT-BILL-TO-AFTER
Captured at: <YYYY-MM-DD HH:MM time zone>
Host: <host>   Company shown: <name>
Company check: S2-42835 <found? amount>
Search S2-43583: <result count> | Last modified date <exactly as shown>
Invoice: number <no.> | customer <name> | date <date> | due <date> | terms <...> | lines <...> | GST <...> | total <...> | balance <...> | Location <...>
Audit history: <date time time-zone | user | what changed>, one per line
Differences from the before copy: <none, or each one>
Result: <Passed / Failed / Blocked> — <why>
END
```

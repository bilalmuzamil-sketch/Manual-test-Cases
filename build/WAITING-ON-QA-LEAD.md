# Waiting on the QA lead — every question or item I am waiting on him for (Rule 166)

Every question I put to him, and anything I am waiting on him for, gets a row here **the moment it is asked**.
A row is closed only by **his answer** (quote it short) or by **events** (say what happened) — never silently.
**Every message to him ends with "Still waiting on you"** listing each OPEN row in full (what it is, why, the options and my
recommendation, Rule 134), or the words "Nothing — I am not waiting on you for anything." `waiting_on_you.py` prints the OPEN rows.
Items waiting on **other people** (Chris, Dipesh, …) are listed too, marked `on: <name>`, so he can chase them.

| # | Opened (UTC) | Project | on | Status | What I am waiting for | Where it was asked | Closed (UTC) — how |
|---|---|---|---|---|---|---|---|
| W1 | 2026-12-17 09:10 | Bill To | QA lead | CLOSED | A new Staging sign-in (the sv_sso_session cookie) before today's stops working at ~13:14 UTC. Sign in at https://app.staging.shopview.com and send the cookie. | Chat 17 Dec 09:07 | 2026-12-17 ~09:50 — his answer: new cookie sent; works until ~14:34 UTC. |
| W2 | 2026-12-17 04:50 | Bill To | Chris Ward | OPEN | Question 46 (reworded simply 17 Dec 10:00 with production vs Staging vs PRD, at the QA lead's request) in Chris's sheet (Remit To "To this address": should a modern invoice print the Remit Payment To box?). One test (run 62 item 296729, case 10000926) waits on it. | Chris's sheet row 55 (https://docs.google.com/spreadsheets/d/1o55Q5O5kFNV1JWcBX2pFZy741A1enT8BomHWzJH_Vi8) | |
| W4 | 2026-12-17 11:20 | Bill To | QA lead | OPEN | May I ask Dipesh (Bill To Slack thread) to set Staging work order S3-44467 (paid in full, billed to "BT-S3-10 Payer 7564") back to Complete while keeping its invoice and payment, as a developer did on the QA site on 11 Dec, so test 10000673 (run 62 item 296631, old work order: adding a line copies its Bill To) can run on Staging? Staging has no such old record (all 399 Complete work orders checked) and the app refuses the change. | Chat 17 Dec | |
| C6 | 2026-12-17 10:10 | Bill To | QA lead | CLOSED | May I change step 6 of the card-reader refund test (case 10006527, run 62 item 614205) the same way as 10006520: the shop gets one refund email, quoted from PRD v35 S16-E1, instead of naming "Refund Processing" and "Refund Processed"? It passed today against v35. | Chat 17 Dec | QA lead "A" ~10:18 UTC 17 Dec → step 6 changed (case v1→v2, item 614205 kept its 4 results, version refreshed) |
| C1 | 2026-12-11 16:31 | Bill To | QA lead | CLOSED | Re-check 16 failed tests on the newer QA-site version? | Chat 11 Dec | 2026-12-16 — by events: the QA site was destroyed; all tests now run on Staging. Never answered; my default (b) applied. |
| C2 | 2026-12-14 09:03 | Bill To | QA lead | CLOSED | Ask Dipesh in Slack whether the reverse Warning window still exists with Accounting Hub on? | Chat 14 Dec | 2026-12-14 — by events: unblocked myself (Accounting Hub hidden in the test browser only, L0844); the 3 tests passed; SV-14092 QA Complete. Never answered. |
| C3 | 2026-12-14 13:39 | Bill To | QA lead | CLOSED | Post the "point 3" finding (typed address still sends the invoice) in the Bill To Slack thread? | Chat 14 Dec | 2026-12-14 — by events: PRD v33 S9-R3 already says typed addresses work "as today", so no post needed (L0847). Never answered. |
| C4 | 2026-12-17 06:37 | Bill To | QA lead | CLOSED | May I change test 10006520 step 6 to PRD v35's sentence? | Chat 17 Dec | 2026-12-17 08:35 — his answer "A"; done (case v7). |
| C5 | 2026-12-17 08:41 | Bill To | QA lead | CLOSED | Ask Dipesh to move SV-14207 to Ready for Production? | Chat 17 Dec | 2026-12-17 09:00 — he moved it himself. |

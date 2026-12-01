# Bill To in TMS — review of Vladimir's 231 cases against PRD v21, the 1 Dec design and the tech plan (1 Dec 2026)

Read-only review; nothing written to TMS. Inputs: live export `live-cases-2026-12-01.json` (231 cases, folder 10000025), REVIEW-A/B/C.json,
LEARN-A/B/C.md, PO-A/B/C.md, `../currency-2026-12-01/TECH-PLAN-DIGEST.md`. Results snapshot before any write: `results-snapshot-before-2026-12-01.json`
(20 runs hold Bill To cases; 0 results on any Bill To case).

## Verdicts on the 231 live cases
- KEEP 6: 10000699, 10000745, 10005181, 10005182, 10000866, 10000871 (each still needs the AUTOMATION line and its pictures).
- CORRECT 224: **50 change what the tester checks** (PRD v19-v21 after his 27 Nov rework; the design's answer picked while a PO
  question is open; release-only cases without a hold; Rule 141 comparisons; wrong References; DevTools; the removed band) and
  **174 are format-only** (steps with no "Step N:" result, titles over 80 characters, two actions in one step, the banned "mark the test
  Blocked" line, bundled cases split).
- RETIRE 1: 10000703 (deposits from two customers on one work order: a tester cannot set it up).

## New cases
- 44 behaviour cases (A 22, B 22): v19-v21 rules (S5-R1a, S7-R1a, N1/N2, S17-R4b/Q2, S11 Reverse window), tech-plan ADD items a tester can
  run, coverage Vladimir removed without a source reason (our S5-14/S5-15 "both permissions missing"), and parts split out of bundled cases.
- 80 design cases (65 runnable + 15 held, one per open design question) for a new folder "Bill To > Design — how it looks" (none exists now).

## Pictures
187 of the 231 live cases get current design pictures (44: no screen in the design — portal, QuickBooks, AccountingHub, API, export);
every new case gets its pictures. No superseded page 4 picture is used.

## Learn from Vladimir (proposals; see LEARN-A/B/C.md)
Unique per-case record names ("BT-S1-1 Payer"); exact permissions in the sign-in line; data chosen so the result proves itself and a control
record beside it; reload after an immediate save; two browser tabs to test server refusals by hand; screenshot first, then "nothing moved";
a "wait 10 seconds without clicking" step for toasts; short "how" hints in brackets; stress names on every screen group.
Not adopted (conflicts with Rule 113/58): "write today's text in the result comment" when no source gives it.

## New PO questions (drafted; not in the sheet yet)
A-1 locked field on an invoiced self-billed work order after Change Customer (PRD S5-R1a vs tech plan D23) · A-2 Edit Work Order's Credit
Hold prompt wording · B1 the waiting payment's reason after its invoice is marked as exported (S17-R4b) · B2 Reverse with only a deposit
applied (S11-R5 vs S11-N1) · C postal code split across two lines (S8-R3) · digest 38 a payment after Change Customer on a self-billed
invoice (release-day list) · digest 39 which Bill To the portal deposit-link check compares on an invoiced work order.
Recommendations from batch C: withdraw 17 and 20 (the tech plan answers both where the PRD is silent); add the PRD §8 "Title Case"
sentence to question 18.

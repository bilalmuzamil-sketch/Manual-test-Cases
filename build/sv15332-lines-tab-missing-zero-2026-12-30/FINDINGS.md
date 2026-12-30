# SV-15332: work order Lines tab drops the ending zeros of line amounts (30 Dec 2026)

Found while testing ShopCoach lines (SV-12805, round 38). The QA lead asked to check Production and file it.
Recall: "trailing zero", "total", "Lines tab" -> nothing saved about this. Jira searched on 11 phrasings, all statuses: no ticket.

| Where | Data | Shown | Right |
|---|---|---|---|
| Production v26.52.5-725af6b, S2-2321 | 2 h x $149.95 | Total + Labor $299.9 | $299.90 |
| same | 20 h x $149.95 | Total + Labor $2999 | $2,999.00 |
| same | 1 h x $149.95 | $149.95 | $149.95 (ok) |
| Production S2-2320 | 2 h x $118 | Rate $118, Total + Labor $236 | $118.00, $236.00 |
| same | 1.5 h / 1.25 h | $224.93 / $187.44 | ok |
| same | part at $10.50 | $10.50 | ok, part rows are formatted |
| Production, 390 wide, S2-2321 | line 1 opened | Total $299.9 | $299.90 |
| Finance tab S2-2321 | same lines | $299.90, $2,999.00 | ok |
| Staging v26.52.5-16c3ca9, S2-83509 | hand-made and ShopCoach lines | $299.9, $1024.15 | $299.90, $1,024.15 |

All lines were added on screen with New Line. Orders created through the server (set-up only).
Code (at Production's commit 725af6b): WorkOrderLineRow.vue L221, L244, L483 and WorkOrderLineCard.vue L219, L237 print the raw number; `formatCurrencyValue` exists in utils/helpers.ts L928.
Expected: no written rule names the Lines tab's Total column. Sources used: Fixed Line Totals page v1, Invoice UI Refresh v71 G-R5. The ticket says this plainly.
Annotation check: 6 marks, 6 review crops viewed, all clean. Pictures are from Production.
Pre-post check: builds read live, ticket read back (2 pictures stored in Jira, one numbered list, link to SV-12805, Medium, Work Orders). One sentence narrowed after reading back ("everywhere else in the work order" -> "the Finance tab"), because only the Finance tab was checked.
Learning check: `qa-session.mjs` needs its `dir` folder to exist before `open()`; Production sign-in file is line 1 = login, line 2 = password (scripts read it themselves; a variable set in one command is gone in the next).

## Added later the same evening: the Stats tab
Production S2-2321, Stats tab: Sell price and Margin $299.9, $2999, Total $3448.85, Cost $0 (Staging S2-83781: $299.9). Code: Statistics.vue L139, L142, L155 (same in L216 to L220 and L290 to L306). Ticket extended with a third picture and a dated note; title now names both tabs. Annotation check: 3 marks, clean.
Lesson: when a money format is wrong on one tab, open every tab of the same record before filing (Rule 119a). I had checked Finance only.

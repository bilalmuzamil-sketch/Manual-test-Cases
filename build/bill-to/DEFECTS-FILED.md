# Bill To — story defects filed (TMS run 62, QA site qb1.qa.shopview.com)

QA lead, 9 Dec 2026: *"Still test them and create defects as needed but make sure that when creating defects where you need to verify the behavior for comparison on production do that if needed. I just do not want you to create a defect and that is later considered and marked as an expected behavior and bites me."*
Stories SV-12303…SV-12321 all read **Open** on 9 Dec (Rule 112 gate overridden by that instruction). Bill To does not exist on production (new feature), so a production comparison is not possible for these; each is checked against the live story + the Bill To design file (https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd) read the same day, and Jira searched for duplicates first.
**Before every ticket: read the LIVE PRD section for that behavior (PRD v28 read 9 Dec 20:40 UTC, Chris Ward edited it 17:20 UTC the same day) — the story text and the design alone missed S3-R3 (L0773).**
Each ticket: Story Defect · parent = owning story · Medium · relates-to link · one composed QA-site-vs-design picture inline · Sources quoted · Test case link. Unassigned (L0751).

| # | Ticket | What it reports | Story | Test (run 62) | Filed |
|---|---|---|---|---|---|
| 1 | [SV-14072](https://shopview.atlassian.net/browse/SV-14072) | Customer card: "Bill Invoices To" sits above Sales Representative, design puts it under IBS | SV-12303 | 296610 · https://tms.shopview.com/cases/10000626 | 9 Dec |
| 2 | [SV-14073](https://shopview.atlassian.net/browse/SV-14073) | ~~"Bill Invoices To" list pins the current payer second~~ — **WITHDRAWN 9 Dec, OBSOLETE (not a bug)**: the payer was outside the first 50 A to Z, and PRD v28 S3-R3 says such a Bill To "is listed second so the field can show its name" (design page 2 says the same). Comment on the ticket; correction posted in the Slack thread; 296598 re-posted as Retest pending the QA lead | SV-12303 | 296598 · https://tms.shopview.com/cases/10000628 | 9 Dec |
| 3 | [SV-14077](https://shopview.atlassian.net/browse/SV-14077) | "Change Bill To" (the Credit Hold banner button) focuses the Bill To field but does not open its list — work order, part sale and phone; PRD v28 S7-R7 + design page 3 say the list opens | SV-12309 | 296697 / 296696 / 296698 · https://tms.shopview.com/cases/10000739 | 9 Dec |

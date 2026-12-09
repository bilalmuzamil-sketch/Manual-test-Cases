# Bill To — story defects filed (TMS run 62, QA site qb1.qa.shopview.com)

QA lead, 9 Dec 2026: *"Still test them and create defects as needed but make sure that when creating defects where you need to verify the behavior for comparison on production do that if needed. I just do not want you to create a defect and that is later considered and marked as an expected behavior and bites me."*
Stories SV-12303…SV-12321 all read **Open** on 9 Dec (Rule 112 gate overridden by that instruction). Bill To does not exist on production (new feature), so a production comparison is not possible for these; each is checked against the live story + the Bill To design file (https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd) read the same day, and Jira searched for duplicates first.
Each ticket: Story Defect · parent = owning story · Medium · relates-to link · one composed QA-site-vs-design picture inline · Sources quoted · Test case link. Unassigned (L0751).

| # | Ticket | What it reports | Story | Test (run 62) | Filed |
|---|---|---|---|---|---|
| 1 | [SV-14072](https://shopview.atlassian.net/browse/SV-14072) | Customer card: "Bill Invoices To" sits above Sales Representative, design puts it under IBS | SV-12303 | 296610 · https://tms.shopview.com/cases/10000626 | 9 Dec |
| 2 | [SV-14073](https://shopview.atlassian.net/browse/SV-14073) | "Bill Invoices To" list pins the current payer second; design keeps it in its A to Z place, highlighted | SV-12303 | 296598 · https://tms.shopview.com/cases/10000628 | 9 Dec |

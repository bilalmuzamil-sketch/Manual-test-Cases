# Onboarding questions answered (9 Dec 2026)

One-off task (QA lead, 9 Dec 2026): answer the questions two new QA engineers left on the onboarding page
https://claude.ai/artifact/G5nFhfM4Uj98tPf4SXTNfY, each backed by the ShopView code. This session's main lane stays ticket testing.

- Deliverable (private artifact, share from its menu): https://claude.ai/artifact/GjSHg4MXmtaGvLBiRcLQQi
- Source of truth: ShopView/shopview at commit edb936b1b932b21fd527ac06e24d0794bb911964
- 66 questions (Tester 1 = Sanja, 53; Tester 2 = Vedrana, 13), 168 code citations; every quote re-checked against its cited lines: 0 mismatches.
- Code quotes are deliberately NOT committed here: this repo is public and the ShopView repo is private. The page holds them.

## Tally

- Works as designed: 28
- Looks like a bug: 15
- Product decision: 14
- Couldn't confirm from code: 5
- Staging data / environment: 3
- Our onboarding page is wrong: 1

## Verdict per question

| id | stop | verdict | ticket |
|---|---|---|---|
| A-customer-1 | customer | Product decision |  |
| A-customer-2 | customer | Product decision |  |
| A-customer-3 | customer | Product decision |  |
| A-customer-4 | customer | Looks like a bug |  |
| A-customer-5 | customer | Works as designed | SV-9493 |
| A-customer-6 | customer | Product decision |  |
| A-customer-7 | customer | Looks like a bug |  |
| A-customer-8 | customer | Couldn't confirm from code |  |
| A-customer-9 | customer | Staging data / environment |  |
| A-customer-10 | customer | Looks like a bug |  |
| A-customer-11 | customer | Looks like a bug |  |
| A-customer-12 | customer | Works as designed |  |
| A-customer-13 | customer | Product decision |  |
| A-customer-14 | customer | Product decision |  |
| B-customer-1 | customer | Works as designed |  |
| B-customer-2 | customer | Looks like a bug |  |
| B-customer-3 | customer | Works as designed |  |
| A-wo-1 | wo | Looks like a bug |  |
| A-wo-2 | wo | Works as designed |  |
| A-wo-3 | wo | Product decision |  |
| A-wo-4 | wo | Looks like a bug |  |
| A-wo-5 | wo | Product decision |  |
| B-wo-1 | wo | Looks like a bug |  |
| B-wo-2 | wo | Couldn't confirm from code |  |
| B-wo-3 | wo | Works as designed |  |
| B-wo-4 | wo | Works as designed |  |
| A-lines-1 | lines | Product decision |  |
| A-lines-2 | lines | Works as designed |  |
| A-lines-3 | lines | Works as designed | SV-8815 |
| A-lines-4 | lines | Staging data / environment |  |
| A-lines-5 | lines | Works as designed |  |
| A-lines-6 | lines | Works as designed |  |
| B-lines-1 | lines | Couldn't confirm from code |  |
| B-lines-2 | lines | Product decision |  |
| B-lines-3 | lines | Works as designed | SV-9254 |
| A-parts-1 | parts | Works as designed | SV-9315 |
| A-parts-2 | parts | Product decision |  |
| A-parts-3 | parts | Staging data / environment |  |
| A-parts-4 | parts | Our onboarding page is wrong | SV-11145 |
| A-parts-5 | parts | Looks like a bug |  |
| B-parts-1 | parts | Works as designed | SV-9315 |
| A-dvi-1 | dvi | Works as designed |  |
| A-dvi-2 | dvi | Looks like a bug |  |
| A-dvi-3 | dvi | Product decision |  |
| A-dvi-4 | dvi | Looks like a bug |  |
| A-dvi-5 | dvi | Works as designed |  |
| A-dvi-6 | dvi | Couldn't confirm from code |  |
| A-dvi-7 | dvi | Works as designed |  |
| A-approve-1 | approve | Couldn't confirm from code |  |
| A-approve-2 | approve | Product decision |  |
| A-approve-3 | approve | Works as designed |  |
| A-approve-4 | approve | Works as designed | SV-10317 |
| A-approve-5 | approve | Looks like a bug |  |
| A-approve-6 | approve | Product decision | SV-9254 |
| A-approve-7 | approve | Works as designed |  |
| A-approve-8 | approve | Works as designed |  |
| A-approve-9 | approve | Works as designed |  |
| A-invoice-1 | invoice | Works as designed |  |
| A-invoice-2 | invoice | Works as designed | SV-8815 |
| B-invoice-1 | invoice | Works as designed | SV-11665 |
| A-pay-1 | pay | Works as designed |  |
| A-pay-2 | pay | Looks like a bug |  |
| B-pay-1 | pay | Works as designed |  |
| A-after-1 | after | Looks like a bug | SV-13596 |
| A-after-2 | after | Looks like a bug |  |
| A-after-3 | after | Works as designed | SV-10219 |

## Follow-ups for the QA lead

- Our onboarding page says 'When a part is added, stock goes down'; the code takes stock out on Pick (A-parts-4). The page needs a one-line fix.
- 15 'Looks like a bug' items are NOT filed. Search Jira first (Rule 93) before any are raised.

## Personal 'works as designed' sheets (9 Dec 2026)

- Sanja (Tester 1), 20 answers: https://claude.ai/artifact/S1oV7erLjPW7QDBq4ZWcbK
- Vedrana (Tester 2), 8 answers: https://claude.ai/artifact/TCAo7tJ4yyxqdpF6pRNEWw
- Built from `personal-template.html`. Both thank the tester and say plainly that in an ideal world these could work better. Both are signed by Bilal.

## Version 2 (9 Dec 2026): names added, rewritten in Bilal's voice

- The main page now names Sanja and Vedrana (filter "Both / Sanja / Vedrana", cards say "Sanja asked") and opens with a note signed by Bilal.
- All 66 answers were rewritten first person in plain, conversational English (`answers-in-bilals-voice.py`). The facts and the code links are unchanged.
- The colour labels now read: Works as intended / Good catch, worth a ticket / One for the product owner / You're right, our page was wrong / Staging test data / Needs a closer look.
- Each personal sheet opens with its own letter that names that person's specific catches and links to the main page.

## Version 3 (9 Dec 2026): no mention of the code; one simple file each

- QA lead's rulings, verbatim: "do not mention as if I have seen the code" and "keep each ones file simple, I need to address each of them separately."
- Removed every code reference from all three pages: links, quotes, "in the code" wording and test mentions. The answers now state the app's behaviour plainly. The code evidence stays in this session's working files and in version 1 of the main artifact.
- Sanja's and Vedrana's sheets are now a single plain letter plus a numbered Q&A list. They have no link to the combined page and no colours or graphics. The other questions are to be handled "separately".

# Bill To: what PRD v26 and the 8 Dec Slack answers leave open (8 Dec 2026)

Sources: PRD Confluence 1003585538 v26 (7 Dec 2026 20:35 UTC, Chris Ward, "D8 names the first three A to Z"; v25 and v26 are one
change-log row), and Chris Ward's five answers to Nikola Milosevic in #fs-bill-to-ship-to (8 Dec, read only).

## What v26 writes in, of the five Slack points
| Point | In PRD v26? | Matches Slack? |
|---|---|---|
| 4. D8 names three, then "and N more" | Yes (D8 row, change log 2026-12-07) | Yes; v26 adds that the three are the first three A to Z, in the window's link order |
| 5. M7 text, "Open Payments", deposit stays on the payer | Yes (S11-R5a, M7) | Yes, word for word |
| 1. Making a payer internal is refused | No (S15-R4 unchanged; no message in section 8) | Slack only; cases follow Chris's written answer |
| 3. No warning when a payer goes on Credit Hold | No (PRD silent) | Slack only; nothing in the PRD disagrees |
| 2. "Change" link beside Bill Invoices To | Already S1-R2, unchanged | Yes |

Nothing else changed between v24 and v26.

## Questions for Chris Ward (2; to the QA lead first, Rule 139)

**Q1. D8 with two or three customers: what order are the names in?**
- What it is about: v26 says the first three names are "the first three A to Z by customer name, the same order as the window's links"
  only for the "More than three" message. For three or fewer it says only "[names, comma separated]".
- Why it needs a decision: a tester checking the two-customer message cannot tell whether "Zulu, Alpha" is a pass or a fail. Our case
  (two customers) accepts either order today.
- Options: (a) **A to Z in every D8 message, the same order as the window's links (our suggestion)**, then we tighten the two- and
  three-customer cases to A to Z; (b) any order for three or fewer, and the cases stay as they are.
- Recommendation: (a), because the window's links are already A to Z and one rule for both messages is simpler to test and to read.

**Q2. Making a customer internal: which uses of it as a Bill To block the change?**
- What it is about: the built refusal reads "[Name] is the Bill To for other customers or open work orders. Remove it as their Bill To
  before making it internal." Chris confirmed it ("A as built"), but v26 does not carry the message (S15-R4 and section 8 unchanged).
  The message names other customers (a saved default) and open work orders. It does not say what happens when the customer is the
  Bill To only on an open part sale, or only on an invoiced, unpaid work order.
- Why it needs a decision: the two new cases test a saved default and an Estimate work order only; the other two situations cannot be
  tested until the rule is known (Rule 58: we do not take the answer from the build).
- Options: (a) **refused for open part sales too, allowed when the customer is the Bill To only on invoiced work orders (our
  suggestion)**, and the message goes into the PRD's section 8; (b) refused whenever the customer is the Bill To anywhere, invoiced
  included; (c) only saved defaults and open work orders block it, exactly as the message words it.
- Recommendation: (a): an invoice is locked to its Bill To already, so an internal flag cannot change who owes it, while an open part
  sale would lose its payer exactly as an open work order would. Adding the message to section 8 lets testers quote the PRD.

## Not questions (settled, recorded so nobody asks again)
- **Credit Hold with no warning**: Chris answered clearly ("A, no warning ... the banner on each work order explains it"); the PRD is
  silent, which does not contradict it. Two new cases follow the answer.
- **Design board 5 still shows the old M7** (design 1796330709-a76b, picture after-p5-reverse-deposit-only-m7.png: "Reverse the deposit
  before reversing." with "Open Deposits"). Closed by Chris's ruling and PRD v26, which are newer (Rule 32). The cases that attach the
  picture now say it is out of date and use it for the window's layout only. The designer may want to update the picture.
- **"Reverse the payment" (M7) beside "Delete the payment" (M6)**: the action on the payment row is a route detail, checked against the
  build when the cases are verified (Rule 58: a route is settled on the build, an expectation never is). The new case says "Delete the
  payment", as the existing M6 case does.

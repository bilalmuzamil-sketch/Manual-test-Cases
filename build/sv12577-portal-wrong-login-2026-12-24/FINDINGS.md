# SV-12577 - Customer Portal: another customer's invoice and card on an unrelated login

Status: NOT STARTED on screen. Waiting for a fresh QA sign-in and the mode answers (24 Dec 2026).
Recall: customer portal sso login stripe saved card contact invitation -> used playbook BO (portal sign-in), BQ (Stripe fields), lessons 182-187 (portal traps), SV-9697 (a card payment that completed end to end).

## Read live 24 Dec 2026
- Ticket: TESTING QA, priority Highest, Product Area ShopPay, no labels, QA Assignee empty, assignee Stefan Vukovic. Related: SV-13799 (Ready to Fix).
- Chris Ward (Slack 22 Dec): "QA needs to be pretty strong on it ... Correct fix > fast fix".
- Chris agreed (84495) to: any email change loses cards + older payments; a login linked to one company doesn't see its other company's payments.
- OPEN with Chris (84729, unanswered at read time): (1) the same loss for PAST email changes; (2) K.N.T. card access. Our test 12 rests on (1).
- PR shopview-portal #586, head 53ee409d (23 Dec 14:30 UTC), open. Handoff = comment 84756.
- Branch https://sv12577.qa.shopview.com v26.52.3-0ab9196; portal https://shopview-portal-feature-branch-xn74b9.laravel.cloud (Stripe test mode); shop Iron Ridge Truck & Trailer Repair.
- Portal is said to be on the OLD code until Part 1 is done; Stefan then switches it. Not verified yet (first proof = Part 1 step 1 shows the bug).

## Traps to check first
- A portal reads ONE ShopView site. Prove it reads sv12577 by comparing a record, not a number.
- Staff sign-in lands as a portal admin, so customer checks need real customer logins.
- Stripe Pay button: worked on SV-9697 (Sept), did not submit on 21 Dec. Solve before Part 1.

## Checklist (every row needs an observed result)
Part 1 (old code): P1.1 bug recreated on the new Company D login | P1.2 A1 before pictures | P1.3 A3 pays, staff pays for A3, email changed + accepted. Then STOP, tell Stefan.
Part 2 (fix): 1 bug gone + A1 unchanged | 2 staff pay, no contact email | 3 staff pay for A1 (A1 sees + email, A2 neither) | 4 A1 pays | 5 several invoices A and B | 6 card reader A and B | 7 deposit | 8 one person two companies (offer, remove, "Saved for") | 9 access removed | 10 invitation not accepted | 11 refunds of 3 and 2 + emails | 12 email changed before the fix | 13 capitals only vs real change + old login.
If time: Stripe account per location | ACH.
Added by us:
- every check is read on EVERY login (Staff, D-new, A1, A2, A3, C), Payments + Payment Methods + Invoices + receipt opened by its direct link, not only the login named
- PR's own unticked boxes: former staff must accept an invitation first; contact first created by a payment gets ONE invitation; company names when two companies share a Stripe customer
- PR: contact moved to another company; contact deleted; staff can't skip the contact when one with an email exists
- money: invoice paid and balance right in ShopView after every payment; what QuickBooks would receive (Rule 121)

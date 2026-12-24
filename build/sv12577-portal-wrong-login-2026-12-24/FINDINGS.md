# SV-12577 - Customer Portal: another customer's invoice and card on an unrelated login

Status: PART 1 DONE on the old code (24 Dec 2026). Waiting for Stefan to switch the portal to the fix (asked in comment 84763). API mode, no recording, no technical section (QA lead).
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

## Part 1 result (old code, 24 Dec 2026, 11:16-11:40 UTC)
Companies ZZAUTOTEST SV12577 Company A / B / D / E. Logins: Staff (a new shop admin), A1, A2, A3 (old email), A3N (A3's new email), C (A+E, no payments yet), G (A+E, paid on the old code), DN (new person on Staff's Company D contact).
| Invoice | Who paid | For | Card | Portal payment id |
|---|---|---|---|---|
| S12577-19869 $174.04 | Staff | Company B, never asked who | Visa, saved | 43 |
| S12577-19870 $145.04 | Staff, after the D email change | Company B; Stripe OFFERED the saved 4242 from 19869 | saved 4242 | 47 |
| S12577-19852 $145.04 | A1 | itself | Visa, saved | 44 |
| S12577-19853 $406.09 | A3 | itself | Visa, saved | 45 |
| S12577-19854 $174.04 | Staff | picked A3 | saved 4242 | 46 |
| S12577-19855 $203.05 | G | Company A | Visa, saved | 48 |
| S12577-19873 $174.04 | G | Company E; the card saved while paying for Company A was offered | saved 4242 | 49 |
- BUG RECREATED: DN sees payments 43 and 47 (Company B), the Visa 4242, and opens both receipts by direct link. The Stripe page for 19869 showed the STAFF email.
- Receipts by direct link, every login: ev/receipts-before.json. Only DN could open something that isn't theirs.
- Stuck open checkouts on Company B from my own trial runs (never paid): 19858, 19859, 19860, 19861.
- Mails: 19869's customer confirmation went to Staff; 19852 to A1; 19853 and 19854 to A3; every payment also to the shop's address.
- Ready for Part 2: 14 unpaid Company A invoices, 7 unpaid Company B, 2 unpaid Company E, 3 open work orders (19886, 19887 Company A; 19888 Company B).
- Also taken on the old code: card reader payment by Staff, Company B, S12577-19879 $174.04 (payment 52, invoice paid in ShopView, no customer login shows it); a $50 deposit by the shop admin on Company A's work order S12577-19887 (payment 51, no save-card option, no customer login shows it). The first reader try (S12577-19871, $203.05) was declined only because Stripe's test mode declines amounts ending in .05; payment 50 is canceled.
- Card reader "ZZ SV12577 reader" registered at South Dallas Service Center (code simulated-wpe).

## Resume here
1. Wait for Stefan's switch (comment 84763). First proof of the new code: DN no longer shows payments 43 and 47.
2. Part 2 order: 1, 12 (reads) -> 2, 3, 4, 5, 6, 7 -> 8, 10, 9 -> extras -> 11 -> 13 last.
3. Don't use invoices ending in .05 with the card reader.

## Part 2 (fix on since 12:14 UTC 24 Dec; portal manifest 82a9786643f9) - running notes
- 1 PASS: DN shows no Company B payment or card, both receipts 404; A1 same as before.
- 12 first half: A3N card gone, both payments still listed.
- 2 PASS: not asked who; no saved card, no save option; paid; only Staff + shop mail. Stripe now asks Staff to TYPE an email (empty required box; old code pre-filled the staff email).
- Extra: typed A1's email there (19878) - A1 sees nothing, gets no portal mail.
- 3 PASS (19882 for A1, Mastercard saved): A1 sees payment, card, mail. A2 neither. 4 PASS (19883).
- 5 PASS: 19884+19885 for A1 ($580.13), 19880+19872 Company B ($812.18): not asked, no save.
- 6: both reader payments paid. Pay at Terminal NEVER asks who (code: "Skip contact step for terminal", same before the fix), so A1 does NOT see the Company A one (19881). Checklist expects A1 to see it. No leak.
- 7 PASS: $50 on 19886, no save option, no customer sees it.
- 8: C has one card per company under its own heading; paying 19856 offers only Visa, 19874 only Mastercard.
- 10 PASS (19889 Company F, not accepted): pays, sees it, no save option. 9 PASS: Company E access off -> its card, payment, receipt and invoice link gone; A and F stay; access on -> back.
- 8 PASS: remove window says "Saved for: Iron Ridge ... Company E"; only that card removed. (A login with one company shows no "Saved for" line.)
- 11 PASS: refund of 19882 -> A1 and shop mailed; refund of 19877 -> shop only. Needed Stripe balance first: test card 4000 0000 0000 0077.
- 12 PASS second half: after A3 added a card, both older payments disappear from A3; staff still open both receipts.
- 13 PASS: A2 (given a card + payment first) unchanged by a capitals-only change. A1 new email: one invitation, new login sees no cards, payments or receipts; old login empty.
- Extra PASS: full replay on the fix (staff also a Company D contact, pays Company B, contact's email changes, new person accepts): new login sees nothing.
- Extra PASS: contact without portal access, staff pays for them, access then turned on: ONE invitation, own payment visible after accepting.
- Extra PASS: staff can't press Next without choosing a contact. Typing A1's email on the Stripe page gives A1 nothing. Quick Charge lands on no login. Staff's Payment Methods view matches.
- Final matrix (11 logins x receipts 43-72): each customer opens only their own; staff all (matrix-final).
- ShopView: all paid invoices show Paid, balance 0. QuickBooks not connected on this branch.
- G (two old payments): two headings, Visa only under Company E although saved while paying Company A. Same person, no leak. Stefan (84766) expected one shared heading IF both used one Stripe customer.
- Not possible here: bank payment (Canadian Stripe account, card only); one Stripe account per location (shop has one shared account); deleting a contact whose company has vehicles.
- MISMATCH with the handoff: check 6 says pay at the reader "for A1" and A1 sees it. No reader screen asks who (single, several invoices). PayNowButton/BatchPaymentModal/TerminalPaymentStep not in PR #586's diff, so same as before the fix. Payment paid and visible to staff only.

## Separate finding, not from this PR (unverified on production)
Deleting a staff member in ShopView does not remove their staff access to the customer portal. Deleted 12:43 UTC (gone from the staff list); the open session kept the shop's payments, and a fresh sign-in after a password reset also worked at 12:44. The portal has no handler for staff removal (app/Jobs/Webhook has contact/invoice/org/avatar only; same 7 files on main). Jira search: no ticket found. The person also had an accepted Company D contact. Because of this, "former staff must accept an invitation first" from the PR could not be tested.

Recall: portal login, Stripe reader, deposit -> used playbook BU.

## Outcome (24 Dec 2026)
- QA lead's choice: Passed, with the reader point as a question to Stefan. Comment 84767 posted by token, read back (panel, 3 pictures, 16-row table, mention). QAcomplete added, status QA Complete, QA Assignee already Bilal Muzamil.
- Pre-post gate: portal 82a9786643f9 and ShopView v26.52.3-0ab9196 unchanged, PR head 53ee409d, ticket unchanged since 84766, key logins re-read, mails checked, every picture mark reviewed full size.
- Separate finding filed as SV-14855 (Bug, Medium, Customer Portal, Relates SV-12577). Production v26.52.3-937bb3e: deactivated and deleted test staff kept the open portal session with shop-wide invoices (16+ customers); ShopView sign-in refused (401). A deleted person with a customer login can sign in fresh; without one the portal refuses. No duplicate found.
- Production test data left: staff "ZZAUTOTEST SV12577 Deactivated" (deactivated), "Leaver" (deleted), customer "ZZAUTOTEST SV12577 Leaver Co".
- Open: Stefan's answer on reader payments; Chris's answer to 84729 (past email changes).
Learning check: playbook BV, one lessons row, two self-test lines added.
- Stefan answered (84768, 24 Dec 07:51 CST): Pay at Terminal not asking who is how it should work today; his test step 6 was wrong. Reader point closed.
- Chris agreed to both questions in 84729 (comment 84772, 24 Dec 08:24 CST: 'Agreed on both, I think this is the safest route.'), so check 12 is confirmed as intended. SV-14855 assigned to Stefan Vukovic 08:14 CST, no comments yet.

## Staging round (asked 24 Dec 2026, ticket in TESTING STAGE since 10:28 CST)
- PR #586 merged to develop 15:28 UTC (merge b458f325). 53ee409d..97c13c29 adds only SV-13308 (service request emails) and SV-14720 (estimate on phones): payment code same as tested.
- staging.portal.shopview.com runs the fix (Payment Methods page has company headings + "Saved for"; manifest cae40f6ae031). Production still old (fd2ea67b94bc). Staging app v26.52.3-236367c.
- BLOCKED at sign-in 15:45 UTC: staging quick-login 401 sso_required with every saved session. Needs fresh cookies. Scripts for staging are in /tmp/sv12577s (local only).
- 24 Dec: QA lead approved the +sv12577 email variations on staging and its portal, Stripe test mode only.
- Recall: "staging portal login stripe card reader" -> used playbook §BO, §BU, §BV.
- 24 Dec 15:55-16:15 UTC, staging portal cae40f6ae031, app v26.52.3-236367c, shop Foothills / Staging Heavy Duty. Fresh sv_sso_session from the QA lead (that cookie alone is enough).
- Companies "ZZAUTOTEST SV12577 Staging A/B/D/E/F/H"; invoices S2-48917..48945; portal payments 658-675.

| Check | Staging proof | Result |
|---|---|---|
| 1 | Staff paid B (661), then D contact's email changed; two more B payments after it (671 or 672 batch, 675 reader). New D login: no payments, no cards, receipt 661 = Not Found | PASS |
| 2 | S2-48923: never asked who, no saved cards, no save option, Stripe asks for an email | PASS |
| 3 | S2-48920 for Ana One, Mastercard saved: hers only, mail only to her | PASS |
| 4 | S2-48917, S2-48938 | PASS |
| 5 | 48921+48922 for Ana Two; 48942+48943 for B | PASS |
| 6 | Reader: 48936 (A), 48945 (B); both paid after a few seconds; staff only | PASS |
| 7 | Deposits on S2-48933 (A, 667) and S2-48932 (B, 665); no save option; staff only | PASS |
| 8 | Cora: headings per company, only Visa 4242 offered for A, "Saved for ... Staging A", Mastercard kept | PASS |
| 9 | E access off: E card and payments gone, A and F stay; access back on | PASS |
| 10 | Cora pays F S2-48944, not accepted: sees it, no save option. Also Hal: paid for before access, sees only his after accepting | PASS |
| 11 | Refund 662 (A) -> Ana One + shop; refund 661 (B) -> shop only | PASS |
| 13 | Ana Two capitals only: unchanged. Ana One new email: new login and old login both empty | PASS |
| Extra | Receipts 655-680 on each login: own only; staff all | PASS |

- Not done: 12 (needs old code), ACH (off at this shop), Stripe account per location (org uses one shared account).
- Limit: the "all receipts" read of Ana One was taken only after her email change (a script error lost the earlier one); her own list was read before it.
- Pre-post gate: builds unchanged, ticket unchanged since 84772, 4 logins re-read; annotation check: 6 marks, 6 review crops viewed, all clean. Posted 84792 (11:14 CST), read back: panel, 14 table rows, 1 attachment; height fixed in place. Moved to Ready for Production.
- Side effect: the staging shop's payment notification list has colleagues' addresses, so they got the mails for these test payments and refunds.
- Left on staging: all of the above plus staff "Sam StaffAdmin" (Admin), and simulated reader "ZZ SV12577 reader" at Staging Heavy Duty.

## Round 3: the three things first written as "not checked on staging" (QA lead, 24 Dec: never say that before every route is tried)
- Own US shop on staging so the shared shop is untouched: "ZZAUTOTEST SV12577 US Shop" (org 2ef32cb7), locations ZZ US Texas + ZZ US California, customers US P (Pia, email), US Q (no email), US R (Rob), invoices S3001-1006..1012 and S3002-1013..1015. Shared Foothills shop is Canadian: portal code blocks bank payments for Canadian Stripe accounts, and the per-location switch is permanent.
- Set-up facts: a location made by `POST /api/workplaces/create` has no tax, and then `/api/workplaces` and work order create answer 500: send `/api/workplaces/change` with a tax object. ShopPay turned on for this org only: `POST /api/organization/feature-flags` with `Authorization: Bearer <POST /api/token>` of the staging admin (cookie alone = 404). The portal re-reads features every 10 minutes.
- Per-location switch = Team Tools for the Portal > Clients > ⋯ > Per-location payment accounts, needs the permission "Can switch to per location payment account" (Confluence 887521306).
- Check 12: the state (contact keeps a Stripe customer with an older email) can only be left by the old code; staging payments don't store the receipt email, so old staging contacts can't be told apart from there.
- 24 Dec 17:15 UTC: US customers Pia and Rob accepted their invitations. Stripe test account set-up opened (pk_test, "ShopView Inc sandbox"); it shows a human check (hCaptcha) after "Use test phone number", so a person must do that form. Searched tickets + Slack: no US or per-location staging shop found to reuse.
- Left for a person: (1) Stripe test form for ZZ US Texas, (2) Team Tools switch of this shop, keeping Texas, (3) Stripe test form for ZZ US California, (4) check 12: an engineer puts an old-email Stripe customer back on a test contact (e.g. Ana One; the portal's activity log keeps the unlinked customer id).
- Comment 84792: "Not checked on staging" replaced by "Being finished on staging".
- Old staging payments also checked against receipts in Gmail: only one readable (S3-44431), same address then and now. Asked Stefan in comment 84800: (1) Hal NoAccessYet's Stripe customer email -> old-email@example.com, (2) Stripe test form for ZZ US Texas, (3) per-location switch keeping Texas + form for ZZ US California. Then run: 12, ACH, per location.
- Portal Team Tools addresses (opened 24 Dec, sign-in pages only): staging = https://staging.teamtools.portal.shopview.com/ ; https://teamtools.portal.shopview.com/ (the link in Confluence 887521306) has no "staging" in its name, so treat it as live. Both accept only pre-authorized Google accounts; no Google session here, so not signed in.
- Order matters: finish the Stripe form for ZZ US Texas and test ACH BEFORE the per-location switch (with no connected account the switch does not ask which location keeps it).

## Round 3 results (24 Dec 2026, about 17:50-18:10 UTC): all three PASSED, SV-12577 back to Ready for Production
Recall: portal payments staging, per location, ACH -> used playbook BW. Sources read at start 17:50 UTC and again before posting (status Blocked, newest comment 84802 Stefan). Builds unchanged: portal manifest cae40f6ae031, ShopView v26.52.3-236367c. Set-up verified first: shop payments_mode per_location; both accounts US, charges enabled, ACH active. Cards + ACH switched on per location by me.
| Check | What was seen | Result |
|---|---|---|
| 12 | Hal: Visa 4242 listed about 16:05 UTC; after Stefan put an old email on his Stripe customer the card is gone, payment 666 still listed; after he added a Mastercard the payment is gone and its receipt = 404; staff open 666 | PASS |
| ACH customer | Pia S3001-1008, payment 684: Processing, then Succeeded; ShopView = paid | PASS |
| ACH staff, chosen contact | Rob S3001-1009, 687: Rob had 0 payments before, 1 after; ShopView = paid | PASS |
| ACH staff, contact without email | Company Q S3001-1016, 685: only staff open it; ShopView = paid. Control S3001-1017 not paid = invoiced | PASS |
| Receipts by link, ids 676-700 | Pia: only company P. Rob: only 687 | PASS |
| Per location | Visa saved at California: offered at California (1014, 1015, 1020), not at Texas (1007). Mastercard saved at Texas: offered at Texas (1018), not at California (1020). Two groups named by location; dialog "Saved for: ZZ US Texas"; removing Texas card leaves California. Shop list at each location shows only that location's payments | PASS |
- Not a leak test done here: a customer login with the US shop admin's own email (done with cards on the shared shop earlier today).
- New ticket SV-14883: Add Payment Method refused at both locations ("No payment methods are enabled for this shop"); code reads the shop-wide setting. Not tried live on production.
- Seen, already tracked: SV-13709 (an older cancelled try hides a newer open checkout; staff also lose the Cancel button).
- Annotation check: 9 marks, all measured, review crops viewed or seen at full size in the exhibits; clean.
- Pre-post gate run: builds, ticket state, figures, images read back (84792: 17 table rows, 3 images; SV-14883: 1 image). Reply to Stefan 84803. 6-hourly check turned off.

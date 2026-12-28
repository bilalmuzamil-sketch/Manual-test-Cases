# SV-14883 - Customer Portal: can't add a card when a shop has one Stripe account per location
Status 28 Dec 2026: PASSED, posted as comment 84972, moved to QA Complete, QAcomplete label, QA assignee Bilal.
API mode, recording YES (silent), no technical section (QA lead, 28 Dec). No QA branch exists; QA lead approved staging.
Recall: portal per location, saved card, staging sign-in -> used playbook BU/BV/BW and the SV-12577 scripts.

Fix: shopview-portal PR #595 (merge 1d00cc85, 28 Dec 08:39 UTC). Proof it is on staging: the same click that was refused on 24 Dec opened the card form at 08:44 UTC. Staging portal manifest sha 5a38476e; app v26.52.3-2d406f1. Handoff = comment 84965.

| # | Check | Result (staging, 28 Dec, 08:44-09:03 UTC) |
|---|---|---|
| 1 | Pia adds Visa at ZZ US Texas, Mastercard at ZZ US California | PASS: form opens, "Payment method added successfully.", each card only under its own location |
| 2 | Cards off at Texas | PASS: Texas refused (403, right message), California form opens. Shop's own login at Texas refused too. Mirror (California off) PASS |
| 3 | Cards back on | PASS at both |
| 4 | Shop admin adds for Pia at California | PASS: Mastercard 8210, only under California, Pia sees it |
| 5 | Saved card works | PASS: Texas invoice offers Amex 0005 / Visa / MC, not Discover; California offers Discover 1117 / MC / Visa, not Amex. 4 invoices paid (S3001-1018, S3001-1006, S3002-1020, S3002-1015), all `paid` in ShopView |
| 6 | Shared shop (Hal) | PASS: on = card saved; off = refused, same message; back on. Settings read back identical (only updated_at) |
| x1 | Cancel the form | nothing saved |
| x2 | Card declined by Stripe | "Your card was declined", nothing saved |
| x3 | One customer in two shops (Hal), California off | Texas + shared shop open, California refused; all open when on |
| x4 | Not signed in | sent to the sign-in page |
| w1 | Never-saved setting lets a customer add a card | WITHDRAWN by Stefan (84971): his note was wrong, a never-saved shop still refuses; only old records can be in that state, covered by an automated test |
| w2 | Activity entries with the person's name | PASS: Stefan read Audit Logs (84971); the shop's tries show Uma UsShop, Pia's show Pia |

Side note, RAISED as SV-15087 on the QA lead's yes (28 Dec): the refusal message shows at the very top of the page. With several saved cards, a customer clicking the lower location's button doesn't see it (measured 264 px above the visible area at a 760 px high window). Old page behaviour, not this fix.
Data left: Hal is now also a contact of ZZAUTOTEST SV12577 US P (login name shows "Hal TwoShops"). Pia's test cards were cleared and re-added for the film.
Annotation check: 5 marks, 5 review crops viewed, all clean. Film 42.6 s -> 26.6 s, 16.0 s idle removed; email blurred on Stripe's page.
My slip: running set14.mjs with a word other than on/off switched cards OFF at ZZ US California for a few minutes; put back on, and the script now accepts only on/off.
SV-15087 measurements (5 cards, 2 of 2 each): hidden at 1366x650 and 390x664; visible at 1440x700, 1440x800, 1440x900, 1920x1080, 390x844. 7 cards at 1440x760: hidden. Production not possible: our shop there can't take card payments (locationCanTakePayments false).

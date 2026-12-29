# SV-15087 - Customer Portal: refused card message shows out of sight on Payment Methods
29 Dec 2026. Verdict: PASSED, posted as comment 85166, QAcomplete label, moved to Ready for Production (QA Complete not offered). API mode, no recording, no technical section (QA lead).
Recall: portal saved cards -> playbook BU/BV/BW/BX, SV-14883 scripts (set14, us14, extra14, adm14).

**Fix on staging, proven:** shopview-portal PR #601 (merge 16fef06d, back-merge PR #602), one page file `PaymentMethods.vue`. The staging bundle `PaymentMethods-DWRmrsrJ.js` holds the new block (`role="alert"`, `scroll-mt-20`, `scrollIntoView({block:'nearest'})`); page manifest hash b502f530... at 11:43 UTC.
Set-up: ZZAUTOTEST SV12577 US Shop; Pia UsOne (3 cards Texas, 2 cards California), Hal TwoShops (no cards at Texas/California, 2 at Foothills Group Inc). Headless Chromium, real wheel/touch scrolling, real clicks/taps. "Visible" = every sampled point of the box is on top on screen.

| # | Check | Seen |
|---|---|---|
| 1 | Laptop 1366x650, California off | 2/2: one message, under California, 12 px above the button, 100% visible, HTTP 403 |
| 2 | Phone 390x664 touch 2/2, iPhone 12 Pro preset 2/2 | same |
| 3 | Pixel 7, iPad Mini, 1440x700, 1440x800, 1920x1080 | 1/1 each |
| 4 | Texas on while California off | Texas opens the card form |
| 5 | Both off: Texas, California, Texas, Texas (laptop); California, Texas, Texas (iPhone); Texas, California (1920) | 9/9: always 1 message, only under the last clicked |
| 6 | Few cards / none: Hal at Texas and California, laptop and iPhone | 4/4 |
| 7 | Shared shop (Foothills Group Inc) off for 20 s (11:51:14 to 11:51:35 UTC), laptop + iPhone | 2/2 |
| 8 | Shop's own login adds for Pia, California and Texas | 2/2 |
| 9 | Button half cut off at the bottom edge, laptop + iPhone | 2/2 fully visible after the click |
| 10 | Scrolled on during a slowed request; on a 330 px high page the button was behind the header (y -10) | message came to y 88, below the header, 100% visible |
| 11 | Lost connection ("Failed to create payment session.") and stubbed 500 ("Server Error") - induced in the browser | both above the clicked button |
| 12 | Keyboard only (focus + Enter) | message in view |
| 13 | Clears: during a retry, after reload, back from Payments | no message |
| 14 | Cards on again without reloading the page, then click | message gone, card form opens |
| 15 | Cards on: both locations, laptop + phone | 4/4 card form |
| 16 | Same place at the top: "Payment method added successfully." (Discover saved at California); declined card on Stripe ("Your card was declined"); cancel; remove dialog and remove | all as before |

Not tested: a shop that never saved the card setting (the page always saves a value; Stefan's 84971 says such a shop refuses with this same message, so the same code shows it). Production: our shop there can't take card payments. No real phone or real screen reader; the alert role was read from the page.
BEFORE: staging 28 Dec, `/tmp/sv14883/oos-a-after.png` and `real-iphone-lower-1.png` (SV-14883 folder), old bundle, same customer and 5 cards.

Side notes, not from this fix, not filed: (a) after a refusal the keyboard focus goes back to the page, because the button is disabled while waiting (it was before too); (b) when removing a card with the connection cut on purpose, the dialog stays open without a message (code not touched by this PR).
Surprise at the start: Accept Credit/Debit Cards was OFF at ZZ US California. Settings at the end, read back: ON at California, ON at Texas, ON at the shared shop.
Test data: the extra Discover card at California was removed; Pia is back to 5 cards.
Annotation check: 4 marks, 4 review crops viewed, all clean (badges first touched a card border, moved to the side).
Scripts here need `portal.mjs` and the signed-in profiles from the SV-12577 set-up (kept out of the repository).
Gate: ticket re-read (Testing Stage, no new comments), page build b502f530 unchanged, 3 images attached and read back, 13 table rows. Learning check: a separate worker tests, the main session checks pictures and posts (Rule 133).

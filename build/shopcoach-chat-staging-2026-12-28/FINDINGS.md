# New ShopCoach chat on staging (Stefan Mitrovic's Slack request, 28 Dec 2026) - v26.52.3-11911a6
Recall: "ShopCoach line builder" -> used playbook SAL-2, SAC.15 addendum 3. Sources: Slack C09C14ESM6Z/1798456546.825439, PRD 978354179 v62, SV-12805, SV-14442 (held-back list).
| Stefan's check | Result | Observed |
|---|---|---|
| 1 describe, answer, change, Add | PASS except SV-15096 | S2-60455, 60457, 60458, 62661, 62662: lines, hours, parts, changed qty 3 and hours 2.5 all saved; unticked line not added. Lines tab fills in 4-8 s after closing the chat (just loading) |
| 2 role without the permission | PASS | role "ZZAUTOTEST Lines without ShopCoach": no chat yet -> New Line only, no old builder in the window; existing chat readable, "You can read this chat. To add lines, ask your manager."; server 403 on write |
| 3 no prices | PASS | Tech (no See Financial Data): own words "$450" and "two hundred dollars" and admin's "$600" all "[amount removed]"; nothing in the server replies |
| 4 ShopCoach without new chat | PASS | in our own shop ZZAUTOTEST SV12577 US Shop (ShopCoach on, chat off), not an E2E shop: old builder, New Line window, AI Analyze |
| 5 AI Analyze and Story | PASS in Heavy Duty and our own shop with the chat on | Test 001 and AB NOT done: no login for them |
Bug filed: SV-15096 (diagnosis twice after "Diagnose first", 4 of 4).
Seen, already covered: diagnose-or-replace sometimes gets no question (S2-62660, S2-62662: both lines ready to add) = same rule as SV-15092 (Mudassir). Added to SV-15092 as comment 84995. Results posted in the Slack thread.
Left on staging: customer ZZAUTOTEST ShopCoach Fleet, S2-60455..60458, 62659..62663, 62665; user +sv12577coach (role above); our own shop now has ShopCoach, Story, WOReview and the chat on (was DigitalInspections + ShopPay).
SV-15087 re-check (same day): real; with real scrolling the iPhone view shows only "Contact support." - ticket corrected.

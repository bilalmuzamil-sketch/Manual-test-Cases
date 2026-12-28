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

## Second round, unattended (28 Dec 2026, 12:20 to 13:15 UTC, staging v26.52.4-055fbfe)
Recall: shopcoach chat live updates hours part number -> used playbook BY, the "known problems" list in SV-13804 comment 83976 and the switched-off list in SV-13883.

Filed (all Bug, Medium, Stefan Mitrovic; only the link posted in his thread; duplicates searched first):
| Ticket | Bug | Evidence |
|---|---|---|
| SV-15104 | A second person or tab never sees changes until reload | first seen on v26.52.3, again on v26.52.4 (hours change not seen in 42 s) |
| SV-15105 | Hours typed by hand replaced when the same line changes | 6 of 6; safe when another line changes |
| SV-15106 | Tech hours stay old when work is added by message | S2-63382, 63379, 63414; saved as 195 / 135 minutes. Tech does follow when the line is renamed |
| SV-15107 | Part number given in the message not saved on the part | 5 of 5; `part_number` null in the plan |
| SV-15108 | Opening an existing chat first shows "no chat" or the start screen | 10 of 10, about 1 second |

SV-15104 and SV-15096 descriptions corrected: "Also here" is switched off for the first release, so that point was removed.

Passed: typed changes (hours, remove, undo, scope); split, combine, bring back; remove and Undo; optional parts; approving one of two lines; guess choices and "Something else" (500 characters); question with best guess; declined work order (Add refused, chat read-only); part name and quantity limits; Enter, Shift+Enter, Ctrl+Enter, empty message; Back, Forward, Esc, click outside with the discard question; Details, Ask about this line, review window; Tech adds without prices; phone at 390 and 360 wide and a full phone Add; 175% zoom widths; customer-supplied tire; 1-hour diagnosis limit; typed estimated and Tech time; axle change halves the parts; the customer's own labor rate; job already on the work order recognised.

Seen, not filed: a message over 10,000 characters says "The content field must not be greater than 10000 characters."; "on that job" sometimes makes a separate line (4 times), and asking to combine works; the hidden "New Line" window opens by itself on empty declined orders (long-standing behaviour); an existing 0.75 h line is shown as 0.8 h in the "already on the work order" reply.

Left as is: test customer ZZAUTOTEST ShopCoach Fleet now has "After hours CP rate". Not checked: Test 001 and AB shops (no login).

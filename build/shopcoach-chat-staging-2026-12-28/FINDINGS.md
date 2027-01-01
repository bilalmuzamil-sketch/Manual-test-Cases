# New ShopCoach chat on staging (Stefan Mitrovic's Slack request, 28 Dec 2026) - v26.52.3-11911a6
Recall: "ShopCoach line builder" -> used playbook SAL-2, SAC.15 addendum 3. Sources: Slack C09C14ESM6Z/1798456546.825439, PRD 978354179 v62, SV-12805, SV-14442 (held-back list).
| Stefan's check | Result | Observed |
|---|---|---|
| 1 describe, answer, change, Add | PASS except SV-15096 | S2-60455, 60457, 60458, 62661, 62662: lines, hours, parts, changed qty 3 and hours 2.5 all saved; unticked line not added. Lines tab fills in 4-8 s after closing the chat (just loading) |
| 2 role without the permission | PASS | role "ZZAUTOTEST Lines without ShopCoach": no chat yet -> New Line only, no old builder in the window; existing chat readable, "You can read this chat. To add lines, ask your manager."; server 403 on write |
| 3 no prices | PASS | Tech (no See Financial Data): own words "$450" and "two hundred dollars" and admin's "$600" all "[amount removed]"; nothing in the server replies |
| 4 ShopCoach without new chat | PASS | in our own shop ZZAUTOTEST SV12577 US Shop (ShopCoach on, chat off), not an E2E shop: old builder, New Line window, AI Analyze |
| 5 AI Analyze and Story | PASS in Heavy Duty, our own shop, Test 001 and AB | Test 001 and AB done in the third round below |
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

## Third round, unattended (28 Dec 2026, 13:15 to 14:15 UTC, staging v26.52.4-055fbfe, then v26.52.4-8ce4030)
Recall: shopcoach history, inspection, impersonate -> used playbook BY; the QA plan is Confluence 1098055683 (QA-01 to QA-35).

**Stefan's check 5 finished.** Entered through Team Tools > Staff > Impersonate User (his shops' own admins), one new ZZAUTOTEST work order in each shop.
| Shop | Chat (describe, Add) | Story suggested and saved | AI Analyze |
|---|---|---|---|
| Test 001, SCA-4 | PASS, 2 lines (arrive approved: this shop needs no approval) | PASS | PASS |
| AB, S1-2 | PASS, 2 lines (Needs Approval) | PASS | PASS |

Filed: **SV-15124** Details doesn't explain rounding on trucks under 5 years old (S2-66828: 3 of 4 lines; checked on 8ce4030). Example added to **SV-15069** as comment 85039 (S2-66787: five typed amounts still visible to the Technician).

Passed: age time 0 / 25 / 25 / 30 % for 2022, 2016, 2010, 1995; history from a completed past job (hours and part number carried); cancelled flush; one-hour limit; one side only; bad hours block Add; part limits and duplicate message; customer's own parts; unticked line stays out; two tabs press Add, one line; lost Add reply recovers; offline send, one message; Complete and Invoiced orders read-only; prices hidden from Tech with a currency sign; part numbers, torque, mileage not hidden; told to ignore its rules, it refuses; French; "approve it now" does not approve; stop, then a new request; two lines combined; change of location while the chat is open (stays on the right order); permission removed while the chat is open (user is signed out, nothing added); inspection "Build lines": preview matches the saved line, double click adds it once, inspection then shows "Lines added".

Known, not filed again: "diagnose or just replace?" gets "Tell me the problem" (SV-15092); 3.12 hours in a message becomes 3.25 (SV-13804 comment 83976).
Seen, not filed: an inspection preview that is closed or reloaded before Add Lines is gone and has to be built again from the inspection.
Also passed on 8ce4030: a line added by hand while a plan is open is listed first and the button becomes "Add 1 Line anyway", nothing is written before that; a second new line asks again; then one line is added (S2-66790, 66827, 66831). Order declined just before Add: refused, nothing written; reopened: Add works. An approval mark clears when the marked line changes. Phone width 390: nothing cut off.
Not checked: On Hold work orders (the server refuses that status name and the status badge opens no menu).
Left on staging: ZZAUTOTEST work orders up to S2-66831; customer "ZZAUTOTEST ShopCoach check" with one work order in Test 001 and in AB; inspection on S2-65659; the test role ends without the chat permission, as before.

**SV-15104 re-checked on 8ce4030** after Mudassir's comment 84998 (two tabs updated live for him): still happens for me in two tabs and in two browsers. (CORRECTED below: my test browser DID hold back live streams, so its screen result proved nothing; only the direct check counts.) A direct connection to mercure.staging.shopview.com got no event while a message was sent, and the stored history (Last-Event-ID: earliest) has 1,000 events for my notifications and 0 for `/shopcoach/work-orders/<id>`. The page refetches only when the connection drops and returns. Comment added to the ticket.

## Fourth round (28 Dec 2026, 14:30 to 15:10 UTC, v26.52.4-8ce4030)
Recall: shopcoach live updates, change asset -> used playbook BY ("Live updates don't work").

**My open bugs, re-checked on 8ce4030: all still happen.**
| Ticket | Result |
|---|---|
| SV-15096 | S2-69665: same diagnosis twice, Add 2 Lines (3.5 h). S2-69675 built it twice as well. S2-69674 asked nothing (SV-15092) |
| SV-15104 | Second tab (S2-67650) and Technician (S2-67690): no message, no draft. QuickBooks events did reach the same page. Catches up after the connection drops and returns. Likely SV-15115 (missing events secret). Comment 85044 corrected |
| SV-15105 | S2-67716: 4.37 h typed, back to 1.0 h after "also replace the horn relay" |
| SV-15106 | S2-66827: Estimated 3.0, Tech stayed 2.5 |
| SV-15107 | S2-67741: part_number empty, vendor, $0 |
| SV-15108 | S2-67690: start screen shown 0.7 to 0.9 s, 3 of 3 |
| SV-15124 | filed and seen on this version |

**My mistake:** `build/atlassian-login/bridge.mjs` waited for a whole answer before passing it on, so live streams never reached my test browser. The on-screen evidence first given for SV-15104 was therefore invalid. Fixed (streams are passed through) and re-tested; the bug is real.

**Filed: SV-15133** a plan made for one truck is added without warning after the asset is changed (S2-69698, 69697, 69696). Customer change: no message either, but the labor rate follows the new customer (HD Fleet Rate, same as New Line proposes).

Passed: added line deleted, then the same job asked again (new draft, the "Show on the work order" link is gone); trailer and reefer jobs; small talk gets a polite refusal; "Max 1 hour" on a diagnosis is kept.
Filed as **SV-15137** after the QA lead said yes (see below): an hour limit on a repair is ignored without a word (S2-69677, 69695, 69696: 8.25, 7.5 and 6.5 h against 2, 2 and 1 h). The help document says to check the total yourself.

**SV-15137, hour limit (QA lead: "Yes, file the ignored hour limit as a bug").** Re-run before filing showed the diagnosis limit is broken too, so my earlier "it is kept for a diagnosis" was too wide: with "Customer approved 1 hour, no more" 3 of 3 came out at 1.25 h (S2-69841, 69848, 69850), because the older-truck +15% is added after the 1.0 h cap. Kept on S2-69697 ("Max 1 hour.") and S2-69847 (the guide's own QA-09 wording). Repairs: 4 of 4 over (69677, 69695, 69696, 69840). 
Stefan's thread checked at the QA lead's request: links to SV-15096, 15104, 15105, 15106, 15107, 15108, 15124, 15133 were all there already; SV-15137 added.

## Round 5: regression, Staging v26.52.4-8ce4030 against Production v26.52.4-3673ef5 (28 Dec 2026)
Recall: "roles permissions reset to template", "order receive part" -> used the Reset To Template two-step and the Receive window steps.
Test orders: Staging S2-69879 to 69882, Production S11-2306 to 2309 (customer ZZAUTOTEST Regression Dec28).

**Filed: SV-15139** Reset To Template, or a new role from a template, leaves "Build lines with ShopCoach" off although Create & Edit is on (SV-12813 says on by default). Checked on Service Advisor and Parts Manager without saving; throwaway role "ZZAUTOTEST Advisor from template" created. Production has no such switch. Code: FEPermissionMappings.php L811, EditRole.vue L621.

**Same on both sites (nothing to file):**
- New Line: Save & Add Line, Save & Add Part, Save & Close; tech time 0 / different / estimate 0 saved the same (120/120, 120/210, 0/0). Staging has the extra No Charge box and Ship To (other features).
- Inline Add Part, full New Part Request window, approve, decline, line menu, top menu, Parts tab, Notes tab, work order audit log (same events, same wording).
- List, Tech View, Board: no ShopCoach marks (held back on purpose).
- AI Analyze: same panel, same filters, Accept Story and Add Part work. The deleted Findings/Scores/Summary files were not used on Production.
- "Parts Guide" lost its ShopCoach name on purpose (PRD section 4).

**ShopCoach lines after Add:** approve, fill part number/cost/vendor (price worked out normally: 100 -> 222.22), Order, Receive, split two lines to a new order S2-72751 (parts and notes follow).

**Looked at, not filed:**
- ShopCoach note on the Notes tab shows only its line tag, no text: guide says "Notes may show only a tag".
- After a split the old chat still says "Draft 4 added" and its link just closes the chat: guide says the record "can outlive a deleted line".
- Chat times use the computer's own time zone; notes and audit log use the shop's. Only visible when the two differ. No written rule found.
- Empty work order: Production opens New Line by itself, Staging shows the ShopCoach start card (designed).

### Round 5, more (same day)
**Filed:** SV-15148 (skipped requests in a combined message aren't mentioned, 7 of 7), SV-15149 (typed fluid amount still goes to Optional parts, 5 of 8; breaks the SV-13804 test plan line), SV-15150 (refrigerant amount changes, line name doesn't, 3 of 3, saved on S2-72772), SV-15151 (reply after a split: "the replace rear air springs", 3 of 3). All five read back: Open, Medium, Stefan Mitrovic, picture embedded, link posted in the thread.
Annotation check: 9 marks, 9 review crops viewed, all clean.

**More regression checks, same on both sites:** phone width (lines and list), dashboard links and date ranges, global search, inactive part number refused with the same words (part RGINACT-1228 made on both sites and set inactive), canned line on Staging, linked switches in the role editor.
Production has no canned lines at Inventory 2, so the canned line add was only run on Staging; its code wasn't touched by the merge.

**Chat checks that passed:** remove and bring back a part, 12 gallons then 45 quarts, 40 then 42 ounces, merge two drafts, customer supplies / we supply, Undo (one step), set all tech hours, rename a draft, typed "add it to the work order".
**Seen once, not filed:** "add 2 cans of brake cleaner" when 1 is listed: made it 2 twice and 3 once.
Note: the role list request returns at most 100 roles, so "no role lost the permission" covers those 100.
Learning check: standing browser tool, Production sign-in ids, box placement on blank rows, "check the test plan for the exact rule" saved.

## Round 6 (28 Dec, unattended; Staging v26.52.4-8ce4030, Production v26.52.4-3673ef5)
Goal: every open item in COVERAGE.md. Result per item is in that file.

New tickets: **SV-15156** long link in your own message runs off the screen (S2-73041 phone and computer, S2-73032). **SV-15159** ShopCoach's assumptions printed on the customer's estimate after a draft is changed (4 of 4 repeats: S2-73042..73045; 12 of 327 drafts overall, all after a change by message; PRD S8-R3, S10-R6). Both links posted in Stefan's thread.
Added to older tickets: SV-15105 comment 85089 (typed hours also lost when a guess is changed, 4 of 4), SV-15149 comment 85094 (hose and cable left off, 4 of 4).

Looked at and not a bug: the guess answer in the line name (PRD S2-R7 asks for it); $0.00 on internal and no-charge orders (a hand-made line is the same); Add takes over 6 s for 6 lines but goes through (S2-72981).
Not checkable: no labor type (cannot be made); role change on Production (one sign-in per user); live updates between two people (SV-15104) until SV-15115 is on Staging.

Changed for the test: organization setting "auto approve lines" on for 27 s, then put back and compared equal. Left behind: orders S2-73029..73045, S2-73088, S2-73091, S2-73117..73127, invoice INV-S2-73033 paid in cash, one mention note on S2-73024, two "Tab check" lines (S2-72981, Production S11-2308).
Annotation check: 4 pictures, every mark viewed full size.

## SV-15104 re-check after SV-15115 (28 Dec, 18:35 UTC, Staging v26.52.4-8ce4030)
Still happens: 0 of 4 changes reached the second person, with Technician (S2-73284) and adviser (S2-73285); 0 live events. Direct listen on S2-73287 during a message: 0 events; control (notifications channel, same server): 5 stored events.
SV-15115 is half in place: `POST /api/shopcoach/events` answers 401 Invalid signature (503 = secret missing), so Core has the secret; nothing arrives from the ShopCoach service. Comment 85099 on SV-15104 asks Milan to check step 3. Scheduled check every 6 h: trig_014cjdWTeqNpeGxbwyLT6AEw.

## Role change while signed in, Production against Staging (28 Dec, 20:40 to 20:47 UTC)
Same on both sites (3 role changes: Production 2, Staging 1, plus 1 with the ShopCoach chat open). Next click = sign-in page, "Session expired, please log in again."
Roles reset first: Technician on Production was unchanged (Save stayed grey). Service Advisor had been changed (Save became active): the reset removed "Work Orders - Move Labor". The Tech account is back on Technician.
This closes B11, the last open line in COVERAGE.md.

**SV-15104:** Joe Lynch, comment 85105 (28 Dec): live updates between people are out of scope for V1 and don't block the release; V1 only has to refuse an outdated plan, which it does. Matches FR-15 in the V1 requirements ("Updates arrive through notifications or refresh"). Follow-up is SV-12817.

## Re-check of my open bugs (29 Dec, 05:10 to 06:15 UTC)
Staging v26.52.4-8ce4030 (fixes not there yet) against the QA site sv15156, v26.52.4-6efa9de (ShopView PR #5430 with ShopCoach PR #65, `3f6a9b4`, both still open). Recall: ShopCoach helpers §CA, "run the real code on a test copy" §CC, both used.

| Ticket | QA site | Staging | Posted |
|---|---|---|---|
| SV-15156 long link | Fixed, 7 checks (sent, failed, reply box, start box, reload, phone and computer) | Broken | 85124 PASSED, QAcomplete, QA Complete, QA assignee set |
| SV-15106 Tech hours | Fixed 4 of 4 | Broken 3 of 4 | 85127 |
| SV-15105 typed hours | Hours stay 6 of 6 (4 added work, 2 changed guess); a renamed part is lost 2 of 2 | Broken (28 Dec) | 85126 |
| SV-15096 double diagnosis | 9 right, 3 doubled, all brake pull (4 tried); Replace now 2 of 2 right | Broken (S2-76454) | 85125 |
| SV-15137 approved hours | Same | Same: 1 h gives 1.25, 2 h gives 5.25 | 85128 pointer: the reply has the sentence, the chat does not show it |
| SV-15107, 15148, 15149, 15150, 15151, 15092 | Same | Same | nothing new |
| SV-15108 wrong screen first | 3 of 3, about 1.1 s | 3 of 3, about 0.7 s | nothing new |
| SV-15124 rounding (2022 truck) | Still there: S15156-19918 steps add up to 7.1 h, line says 7.25 h, Details gives no reason | Not re-confirmed today: both plans needed no rounding (2 h, 5 h) | nothing new |
| SV-15133 truck changed after the plan | No notice, added as is (S15156-19920) | No notice (S2-76459) | nothing new |
| SV-15139 role reset | Turns Build lines off | Turns it off (not saved, role unchanged) | nothing new |
| SV-15159 guess in the description | 2 of 4 | 3 of 4 | nothing new |

SV-15096 cause: `PlanQuestions::complaint` strips a plural s and special-cases "disappearing", so "pulls" and "pulling" differ and a second diagnosis is added. Run with the real code (scripts/t96.php): pulls/pulling, knocks/knocking, slips/slipping all missed; battery drain matched.
Seen once, not reported: on S15156-19908 Draft 1 guessed air brakes and Draft 2 hydraulic disc brakes.
SV-15156 failed message: the send was blocked in the browser on purpose; said so in the comment.
Annotation check: 3 pictures, 10 marks, each viewed full size, clean. Pre-post gate: versions, PR head and newest comments re-read just before posting; comments read back.

## Round 7 (29 Dec, unattended; Staging v26.52.4-487fd3d)
Asked by the QA lead: keep testing ShopCoach and find bugs; every bug checked against existing tickets first. Joe Lynch in Stefan's thread (28 Dec 22:43 UTC): 10 bugs fixed for the first release (QA site sv15156), odd wordings put off to later releases. So this round uses normal advisor work, not unusual phrasing.
Duplicate check: `round7/pull.py` downloads the full text and comments of every ShopCoach ticket since 1 Oct (252), `round7/dup.sh word` lists the tickets with that word; then a Jira text search, SV-14442's held list and Stefan's thread.

**Filed SV-15190:** a job asked for as free ("no charge to the customer") is billed, the reply doesn't say so, and the customer's estimate says "no charge" next to the price. 5 of 5 (S2-76533 added, $787.24; S2-76534, 76536, 76537, 76531). Asked on its own ("Make it no charge", S2-76535) ShopCoach answers that it can't.
Annotation check: 4 marks, each viewed full size, clean.

Looked at and not filed:
- "2,5 horas" / "1,5 heure" gives 5 alternators / 5 starters (S2-76513, 76521); English "2,5 hours" is right (S2-76519, 76520). Same cause as SV-15141 (hours read as part count); other languages are listed as known in SV-13804.
- German request with "no hardware kit" still offers the kit as an optional part, unticked.
- "Can you quote a clutch job" names the line "Quote clutch job" (S2-76532).
- "2 mud flaps missing" becomes a diagnosis (S2-76529); same family as SV-15092.
Passed: 8-item driver list (8 lines, complaint kept in each description), layout at 1366, 1024, 768 and 390 wide, "how many hours in total", "what parts do I need to order", "email the estimate" (polite no), waiting repair after a diagnosis, "half an hour each", "1 hour each", "90 minutes", "45 min", a fault code.

**Filed SV-15193:** one action for several jobs ("Replace the starter, then the alternator, then the batteries") leaves later lines named only "Alternator", "Batteries", with no description. 4 of 4 with "then", 4 of 14 in other lists (S2-76569 added; 76573, 76539, 76576, 76564, 76563, 76570, 76560). Rule quoted from the builder itself, LineBuilderV2Assistant.php line 4612. SV-14651 is different (lines added later by message).
Annotation check: 3 marks, each viewed full size, clean.

Also passed in round 7: Undo of a big change (8 tires back to 2, hours and parts back); remove by message then Add; Don't build anything, then a new request; Use your best guess (but gives the double diagnosis of SV-15096); Ask about this line; the "Skipping Line Builder?" feedback; failed first message and Try again; a 22-item list (22 correct lines in about a minute); forklift and reefer; **past job with a cored part** (S2-76558 and 76557: number, price, cost, core charge and category the same as added by hand, the core itself not repeated); a second and third request after Add.
Seen, already known: "Recap drive tire, size and rating" split into a fake part "Rating" (SV-15157).
Not a bug: an inspection line gets a "Covers ..." description on Add; the same text is under Details before Add.

**Filed (third):** private remarks from the message are printed on the customer's estimate. Marked private ("do not tell the customer yet", "Internal note", "Keep this between us"): 4 of 4. Other shop remarks: 5 of 8. S2-76605 added; 76608, 76607, 76609 to 76614 are plans. Rules: PRD S8-R3, S10-R6; cause LineBuilderV2Assistant.php line 4616. SV-15159 is different (ShopCoach's own assumptions after a change).
Annotation check: 2 marks, both viewed full size, clean.

Also passed: untick three drafts, remove a part, or tick Approve and click Add at once (S2-76527, 76565, 76567: saved exactly as on screen; with 5 lines the button turns for more than 7 s, then all is right); removing a draft and clicking Add at once is refused safely ("The plan changed. Review it and choose Add Lines again."). Truck 14, Unit 12, Unit 7, Bay 3, "after 6 starts", "2 loads waiting", "do both today", "before 3 pm" don't change the number of parts.
Seen once, not filed: "customer wants both the price and the time" gave 2 turbos (count words, same family as SV-15141, being rewritten in ShopCoach PR #65). "a customer return on the shelf" gave no part (same as SV-15142).
Mistake of mine: two batches reused old work order names, so the messages went into old chats; those results were thrown away. go.py now stops if a name was used before.

**Follow-up changes, 24 more work orders (29 Dec, same version v26.52.4-487fd3d):** right: take a draft off, customer brings the part, shocks to all four corners, split a windshield job, set hours, add a second job (oil change, DOT inspection, grease, coolant flush). Not filed:
- "3 hours and approve it", "take off the parts and mark it approved", "3 hours and assign it to Mike": the first half is done, the rest isn't mentioned = SV-15148. Approving is the person's own tick by design (guide, FR-17). "Approve the starter" / "Approve this line" gets the answer about Add; "Mark it as approved" gets "I can't help with that here yet".
- A new line is sometimes named "Add a grease job" / "Add coolant flush" (2 of 6): wording only, hours normal.

**Filed (fourth): SV-15197** hours typed for a job are dropped when the message has a word like "total", "cap", "budget" or "engine hours": 12 of 12 (S2-76638, 76660, 76661, 76664 to 76672); 5 of 5 kept without the word (76657, 76658, 76659, 76662, 76663). Cause: OTHER_HOURS_PATTERN, checked against the whole message. PR #65 still does this for one job. Annotation check: 4 marks, all viewed full size, clean.

**Filed (fifth): SV-15198** a job mentioned for another visit or another shop is added to today's plan, ticked: added in 9 of 13, asked about in 1 (S2-76677, 76685, 76687, 76688, 76690 to 76698). Annotation check: 4 marks, all viewed full size, clean.
Passed: "Delete the DPF cleaning / line / diagnosis" takes the draft off (4 of 4, S2 numbers tk_1 to tk_4 = 76681 to 76684); PM service on one line; steer tires with sizes; weld; batteries with cable ends; 8 drive tires in 3 h; bulbs only; two air leaks; rebuild calipers with kits; oil 44 quarts of 15W-40, "2 more quarts", double the coolant, RTV instead of the gasket, forward rear axle only, put the starter back, drop the older truck add-on.

**Filed (sixth): SV-15199** "use RTV instead of the gasket" says the gasket was removed, but it stays on the line: 6 of 6 on water pump and brake shoes (S2-76652 added; 76708, 76711, 76721, 76722, 76723). Right on oil pan, thermostat, reman starter and alternator, synthetic oil. Annotation check: 4 marks, all viewed full size, clean.
Passed: diagnose after customer's own work, install bumper and flaps, remove plow frame, test drive only, broken leaf, glad hand seals. Questions about past work or the truck get the fixed greeting: switched off on purpose (SV-13883).

**Filed (seventh): SV-15200** "How long will the whole job take?" is answered with "[amount removed] estimated hours": 5 of 8, plus 2 other messages (S2-76666, 76668, 76671, 76680, 76702, 76773, 76787). Cause proven by running MoneyScrub alone: "total <number> estimated hours" is taken as money.
**Filed (eighth): SV-15201** "we supply it" after a customer-supplied radiator adds the coolant, not the radiator: 3 of 3 (S2-76747, 76780, 76798); right when the radiator is named (76801) and on six other jobs.
Annotation check: 2 + 2 marks, all viewed full size, clean.
Passed: merge and split again, add and take back a second job on the same line, axle 3 added and dropped, "remove the last two", left/right changes, rename plus an hour, half an hour off, 30 minutes more, cut in half, an hour and a half more, tech and billed hours in one message. A total for the whole job can't be set by message; ShopCoach says so (3 of 5 clearly).

**Filed (ninth):** numbers like "6 cylinder" or "3 wires burnt" become the number of parts (marker light 2 of 2, headlight 2 of 2, "both the price and the time" 2 of 2, mirror, tail light, cab air bag, injector 1 of 2, turbo with fault codes 1 of 3). S2-76852, 76862, 76866 to 76868, 76873, 76874, 76876 to 76878, 76594. Right on 12 others. The count rule was run on its own from the staging code: it takes the first number 2 to 20 whatever it counts; PR #65 gives the same counts. Annotation check: 4 marks, all viewed full size, clean.
Method: single rules of the builder can be run here with plain PHP (stub classes, `git archive origin/develop app`): a quick way to find suspects, always confirmed on Staging before filing.
Seen once: "Replace the fuel tank, 2 dents" also made a job "Replace 2 dents" (S2-76856).

**Filed (tenth):** a new job is refused as "already on the work order": another axle or cylinder 4 of 4 (S2-76937, 76940, 76943, 76958); the repair when only its diagnosis or inspection is there 6 of 11 (S2-76938, 76939, 76956, 76959, 76905, 76910; right on 76942, 76941, 76955, 76957, 76960). Left and right are told apart (rule run on its own). Annotation check: 4 marks viewed full size; badge 2 in the first picture sits on a thin divider line, covers no text.
After Add in the same chat, "Replace the brake shoes on axle 3", "… chamber on axle 3" and "Remove the snow plow" got "This plan is read only" (S2-76906, 76908, 76912): same as SV-15160/15164, not filed again.

**Filed (eleventh):** "swap the starter and test" leaves the part unticked or plans only a test: 13 of 13 single-line plans (S2 numbers in t11.json). Rules run on their own: REPAIR_ACTIONS has no swap/fit/put in/new; checkedName turns "Replace alternator" into "Test alternator". Annotation check: 6 marks viewed full size, clean.
**Passed, batches 38 to 51:** past jobs with another quantity, side, or scope are not copied (10 tires to 1, 1 battery to 4, both shocks to one, six injectors to one); a declined past job is not used; customer-supplied said 8 ways leaves the part out; "back brake light", "keep the old bracket" after a removal don't bring the removed job back; gas truck, trailer, forklift, reefer unit; king pins, landing gear, dump cylinder, fan clutch, clutch adjustment, wash, DPF sensor.
One-off, not filed: F-150 plan had 8 spark plugs and 4 ignition coils.

**Filed (twelfth):** typed "Don't build anything" at the open question builds the whole plan (5 of 5: S2-77092, vq_5, vq_6, vn_2, vp_4); typed "Use your best guess" is refused (5 of 5). Clicking the same links works (S2-77031, vq_4). Annotation check: 4 marks viewed full size, clean.
Not a bug: "Not sure" keeps the question open on purpose (the reader's own rule). "5.0 V8" not accepted as petrol once; "5.4 Triton" accepted. SV-15157 (fake "Load rating" / "Service specification" part) still happens on tires: 4 of 5 tire jobs.
With a plan ready and no question open, "Don't build anything" gets "I can't help with that here yet"; "cancel that" removes the line.

**Filed (thirteenth):** "Replace the doser" (also doser valve, dosing module, urea pump, urea injector, exhaust filter) leaves the main part only optional on a truck with no engine recorded: 8 of 8. Right with "DEF doser" and "DEF pump". Annotation check: 3 marks viewed full size, clean.
Passed, batches 60 to 66: typed undo (remove, hours, added job, one side, combine; one step only, as designed); shared parts and time across jobs that touch each other; shorthand and capitals, codes and regen, mud flaps and lug nuts, lists, patch or replace a tire, engine mounts, bumper and step.

**Filed (fourteenth):** typed percentages on an older truck add the 15% age allowance twice (9 of 13; right on a 2026 truck 2 of 2). Details shows it: steps 8.75 h (7.0 + 25%) and then "Older truck: +15%". "Double the time" is refused 6 of 8 or has the same extra. Annotation check: 4 marks viewed full size, clean.
Passed, batches 69 and hour changes: a typed check followed by a repair keeps both lines (8 of 8); "bring down 30 minutes", "subtract 1 hour", "cut in half", "drop two hours", "add 1 1/2 hours".
Batches 73 to 77: 2026 truck control right; plain hour changes 7 of 7 right; swaps, sides, tire counts, declined job and "optional/tick/untick" requests right apart from one "make the rotors optional" (1 of 2) that did nothing. A fluid named with its grade in a second message stays optional (4 of 5): commented on SV-15149 (85152), not a new ticket.

**Filed (fifteenth):** "DOT inspection found: ... Fix all of it" plans the inspection again: 10 of 10 (only the inspection 4, diagnoses only 3, repairs plus a 1.25 h inspection 3). Right without the "inspection found:" start (4 of 4). Details of S2-77235: "Time covers two DOT inspections ... repairing ... is not included". Not SV-15205. Annotation check: 3 marks viewed full size, clean.
Passed, batch 78: combine two lines, split front and rear, rename, "same thing for the starter", PM B service.

**Filed (sixteenth):** SV-15216, jobs the customer did not approve are planned and ticked: wrong 7 of 13; S2-77414 added turbo and clutch. Details shows "Not approved." on a ticked line. Annotation check: 3 marks viewed full size, clean.
Pasted lists right: numbered list, fleet email with signature and PO number, "Authorized / Not authorized" with prices, lines with hours, parts list to order and install. Bare numbers (0.5, 2.5) are not read as hours: unclear request, not filed. "DVIR defects: ... Repair all defects" also adds "Diagnose DVIR defects" 1 h (S2-77343 family of SV-15215).

**Filed (seventeenth):** "Rebuild the front end, kingpins, tie rod ends, drag link" quotes the big job and its pieces: 4 of 4 for front end and steering. Right for brakes, in-frame, suspension, wheel end. S2-77430. Annotation check: 5 marks viewed full size, clean.

**Filed (eighteenth):** a list of faults ending in "Fix all / Fix both / Repair" often plans only diagnoses: 7 of 13 (S2-77473: "Diagnose mudflap" for a torn-off mudflap). Annotation check: 4 marks viewed full size, clean.
SV-15219 comment: the same in a second message ("Tech found ... Add them all", 1 of 1).
**Stop point:** batches 91 to 93 (20 chats: conditions, exceptions, quantities, truck + trailer, 10-job list, lists as a second message, labor only) gave no new kind of bug.

**Filed (nineteenth):** the DPF-deletion refusal goes by words: restoring a DPF is refused 7 of 7, "remove the DPF and install a straight pipe" and EGR delete are planned 4 of 4 (S2-77513, S2-77518). Annotation check: 5 marks viewed full size, clean.
Questions about the open plan: comment on SV-15166 ("List the parts on this plan", "Summarize the plan", "Which parts do I need to order?" not answered before Add). History questions are switched off on purpose (SV-13883). Price questions are out of scope.

**Filed (twentieth):** the price-hiding rule also runs on new lines: "Charge 4 batteries and load test" becomes "[amount removed] batteries" on the plan, the work order and the customer's estimate, 6 of 6 (S2-77531, S2-77532). Found by running the rule over 73 shop sentences here first. Annotation check: 3 marks viewed full size, clean.
Passed, batch 98: "Replace broken/cracked/dead/leaking/stuck ..." keep the part name, fault goes to the description.
Comment on SV-15198: past work ("was here in May to replace the water pump") and other people's suggestions are planned too, 8 of 8 (batches 100, 101).
Passed, batch 102: two jobs needing the same kind of part each keep their own (wheel seals, shoes, belts, brake chambers), radiator + water pump + thermostat share the coolant job hours.
Batches 102 to 105 (23 chats: same part in two jobs, shared hours and removing one job, part changes by message) gave nothing new to file. Tech hours not following when the sharing job goes = SV-15163 (Code Review). One-off, not filed: "Add 2 hose clamps" as its own 0.5 h job (S2-77560; right on S2-77566 family repeat).

## Round 8 (29 Dec, staging v26.52.5-c02580c)
**My set-up mistake:** the scripts sent `make`/`model`; the API wants `maker_name`/`model_name`, so every truck in round 7 had only a year. Fixed in q/qs.py. All round 7 messages were run again on a 2019 Freightliner Cascadia, DD15, 540,000 miles (batches z1a to z1d, 109).
- Still wrong on complete trucks: SV-15190 (plan only), 15193, 15195 (plan only), 15197, 15198, 15199, 15201, 15203 (marker light 3; headlight 2; injector right this time), 15208, 15210, 15213, 15215 (repairs planned too, but the inspection is still quoted), 15216, 15218, 15219, 15226, 15148, 15149. SV-15200: 1 of 8.
- Different on complete trucks: SV-15225 (straight pipe no longer ready to add; comment 85170). SV-15211 only without an engine, as the ticket says.
**Bug 21 SV-15231:** office notes become billed jobs, 6 of 13. **Bug 22 SV-15232:** year correction accepted, hours unchanged, 4 of 5.
Passed: other kinds of units (reefer trailer, F-150 8 qt, Civic, forklift, bus, generator, excavator), electric truck asked about its oil change, spark plugs on a diesel and DEF on gas asked, DEF choice on an old C15, removing older-truck time by message.
To re-check with SV-15106: removing the older-truck time by message leaves Tech at the old figure (S2-77692 family z6_c, z6_e, z6_f).
**Bug 23 SV-15237:** "Checked/Tested X, needs Y" plans the check again or leaves the part optional, 10 of 12 (batches 116, 122, 123). **Bug 24 SV-15238:** natural-gas Cummins (ISX12 G, ISX12N, L9N) taken for diesel, spark plugs optional, 3 of 3 (batch 121).
Comments: SV-15205 85173 (technician notes "Road tested", "Checked it over" billed), SV-15208 ("put a starter in it and test", "new alternator, check charging after"), SV-15218 (tune up, spark plugs and wires quoted twice, 2 of 2).
Passed (batches 116 to 126): coolant leak with cause, trailer tires, "Needs a ..." 8 of 8, driver report, PM C list, shorthand R&R/LRO, part numbers, tow-in; engine-only jobs on a trailer and glow plugs on a DD13 are asked about; long 6-message chats (add, drop, put back, remove all but one).
One-off, not filed: a job the truck can't have stays ticked at 0.25 h with no part and no warning (fuel filter on a dry van S2-77672, glow plugs on a Navistar A26 S2-77942); usually a question is asked.
**Bug 25 SV-15247:** "keep them separate" after a removed job brings that job back and leaves the two jobs combined, 3 of 5 (batches 120, 127, 129). **Bug 26 SV-15249:** "same for the rear", "paint it" named only "Rear", "Paint it", 7 of 10 (batches 120, 127, 130).
Passed: harmless "keep/back/again" messages after a removal 5 of 5; hour wording mostly right (11 of 13), "Double the hours" is refused with a clear message; capitals, typos, quotes, "2 of the 4 batteries", "inner is ok", dependent rebuild, "send the old one for cleaning" (batches 128, 131 to 134).
One-offs, not filed: 1 S-cam instead of 4 (S2-78210; 4 on S2-78249). Upsell, unit questions, "check my lines" and "diagnosis done" are switched off in this release.
**Stop point round 8:** batches 131 to 134 (32 chats) gave no new kind of bug.
Comment on SV-15213: "Take 30 minutes off it" 8 to 8.75 h (S2-78180) and "Round it down" 8.5 to 9.25 h (S2-78185): the older-truck 15% is added again; 2 of 10 reductions (batches 131, 135). Found only because the last unfinished chats were read before reporting.
SV-15231 narrowed: "call the customer", "send the invoice", "need a PO", "park it outside", "book him in" are left out correctly, 10 of 10 (batches 114, 136). Every chat of batches 106 to 136 has been read.

## Round 9 (29 Dec 2026, Staging v26.52.5-5537b2e)
Recall: ShopCoach batches, word rules, bug tool → used go.py/cap19/draw, playbook CF.
- SV-15262 "Quote an alternator and a starter" refused (8 of 15).
- SV-15267 "Oil change plus grease" → made-up job "Change plus" (also along / first / "check nothing else"). Cause: withLostJobs, LineBuilderLineValidator L295-343.
- Spare part counted twice (10 of 14): see round7/t29.py. "No install" still billed 0.25 h (4 of 4): round7/t30.py.
- SV-15157 comment: more fake parts (Load specification, Fill per system label).
- Right: change of mind, undo, merge, headlights left/both, tires 4→8→6, approved/scheduled/ordered wordings, "asap/only/overdue".
- Broken job names ("Replace remount fuel tank with new straps", "Both swap steer tires"; 11 of 16): round7/t31.py. Cause: lineTitle(), LineBuilderV2Assistant L1848-1865.
- "Customer approved the starter only, add it" → "press Add 2 Lines" (9 of 10): round7/t32.py. Cause: addPlanHint, PlanSummary L322.
- SV-15198 comment: outside work (dealer, tire shop, body shop) billed as ours. SV-15226 comment: "Price 2 steer tires".
- Right: combine/split (12 of 14), long 6-message chats, lists and shorthand, tune up on 8 engines (EcoBoost, V10, J08E, DD8, A26, MaxxForce, 6.0 gas, 4HK1), two trucks in one message (it asks), "unless/if" (it asks).
- One-offs not filed: combining pump + thermostat gave 9.5 h and 2 thermostats (S2-81436, not repeated); trailer work planned on the tractor's order (S2-81488).
- SV-15274 "Electric brake trailer, ..." bills the trailer as a job (5 of 5 electric/air).
- "Drive brake shoes and wheel seals" planned for one wheel (seals 1 in 8 of 11): round7/t34.py.
- SV-15106 comment: Tech also stays when a message shortens the job (2 of 3).
- Right: 24 real canned job names, drafts named by number (8 of 8), part changes in plain words (8 of 8), plurals (8 of 8).
- Real shop wording source: GET /api/work-orders/canned-lines?page=N&limit=100 (canned_line_name).
- SV-15276 filed (one wheel). SV-15268 comment: a dozen lug nuts + studs = 24 nuts (S2-81692). Quantity words otherwise right (12 of 13).
- Next ideas for round 10: work orders with existing lines and history on complete trucks (incl. more of SV-15204), Add part of the plan then continue, phone width with the new wordings, the "same job, other axle" family, longer chats on trailers. Prefixes used up to co_, batches up to b180.

## Round 10 (29 Dec 2026, Staging v26.52.5-c960de8)
- SV-15203 widened and retitled: "10 ply trailer tire" = 10 tires, 10 h; also 6 point harness, 8 lug wheel, 3 wire alternator, 4 bolt flange, 5 pin relay (7 of 24 part names with a number). Cause: COUNT_PATTERN, LineBuilderV2Assistant L232.
- SV-15200 cause: MoneyScrub hides "total 16.25 estimated hours" (5 of 16 total questions).
- Comments: SV-15268 (belt + bracket; lug nuts + studs), SV-15157 (Connections, Output for unit, Configuration), SV-15205 ("tests fine").
- Right: work orders with existing lines (8), trucks with past jobs (8), kits (5 of 5), "not wanted / is ok" (7 of 8), specs given after the plan (6 of 6), two 5-7 message chats, work added on the same access (4 of 4).
- SV-15204 not seen this time for "found bad starter" or another axle (2 tries), so it is not every time.
- Slow spell 15:46-15:53 UTC: single-line plans took 100 to 150 s with 8-12 chats at once.
- Next for round 11: long chats on trailers, straight trucks and off-road units; two people on one work order; messages sent while a plan is building (422); words for parts of the day/time; price-hidden role with the new wordings. Prefixes used up to dl_, batches up to b192.


## Sorting our tickets into LLM and functional (29 December 2026)

Why: Chris Ward (Slack, 29 Dec) says Joe is putting the LLM input/output defects in one pile, and Milos and he hold their answers until then. The Feature Squad notes of 29 Dec say not every LLM bug can be fixed and unattainable ones go to Obsolete with product approval. Joe (Slack, 28 Dec) deferred "various text input and output edge cases". The notes are an AI summary, there is no word-for-word transcript in the document.

Test used: would a better model fix it? Yes = LLM. No (screen, save, permission, calculation, or a fixed rule in our code) = functional.

- **LLM, open, title now "Shop Coach [LLM]: " (14):** SV-15149, 15150, 15159, 15190, 15193, 15195, 15198, 15215, 15216, 15218, 15232, 15262, 15269, 15276.
- **Functional, open (26):** SV-15096, 15104, 15105, 15106, 15107, 15108, 15124, 15133, 15137, 15139, 15148, 15197, 15199, 15203, 15204, 15208, 15210, 15211, 15213, 15225, 15226, 15238, 15247, 15267, 15270, 15272. Of these, 13 start from the wording of a message but come from a fixed rule in the code (15197, 15203, 15204, 15208, 15210, 15211, 15225, 15226, 15238, 15247, 15267, 15270, 15272); Joe may still want them in his pile.
- **Obsolete (9):** 15200 into 15226; 15237 into 15208; 15219 into 15215; 15249 into 15193; 15231 and 15274 into 15198; 15268 into 15218 (examples copied to the open ticket, linked); 15151 (reply wording only); 15201 (one phrase, naming the part works).
- Not closed: SV-15104. Joe moved it to SV-14442 (ShopCoach Chat v1.1) himself on 28 Dec.
- Teammates' tickets were not touched.

**Round 11 onwards:** functional checks first (two people on one order, sending while a plan is building, saving, permissions, hours and part sums, edits by hand surviving, price-hidden role). LLM findings only as comments on the 14 tickets.

## Round 11 (29 Dec 2026, Staging v26.52.5-c960de8) - functional checks, in progress
Recall: "shopcoach functional hand edits undo two people" -> used the go.py/qs.py helpers and the SV-15106 / 15163 / 15278 tickets. Tools: `/tmp/coach/q/ta.py` (hand edits step by step), `bb.py` (two people).
- Right: hand edits (hours 0 and 0.33, Tech, quantity, add, rename and remove a part, remove line) survive a change to another line and are saved as shown on Add (S2-81923, 81925, 81929, 81930, 81949); Undo restores hours, parts and the removed line; removing the same line twice is refused.
- Right, two people (S2-81933, 81934): both send at once = one accepted, the other told "ShopCoach is answering. Try again when the reply is in." with the text kept; same hours edited by both = the second is asked which to keep; both press Add = lines go on once.
- Known: Tech stays when a shared job is unticked or removed (SV-15163, Code Review); combining loses hand quantities, part numbers and typed hours (SV-15278, 15255); second person sees nothing live (SV-15104).
- Seen: chat times follow the computer's time zone, work order History follows the shop's (S2-81923: 11:15 AM against 10:14 AM from a New York computer).
- Right: special characters, quotes, tags and emoji in the message, part name and part number (S2-81951, shown and saved as typed); hours 999, quantities 0.005 to 999, same part twice refused (S2-81952); a 30-job request gives 28 lines in about 2 minutes and does not slow another chat (18 s with and without it, S2-81978, 81979, 81980).
- Right: Stop on screen before, during and after the job names appear, then a new request (S2 orders dm_s1 to dm_s4); a declined order refuses Add and messages (S2-82003); a line declined on the order is reported as "already on the work order as Line 1" (S2-82006); typed "Undo that" (S2-82007); replacing a part keeps hand hours and hand parts (S2-82004); the price-hidden user gets no prices in plan, messages or line records (S2-81923, 81951).
- SV-15232: cause found, 6 of 6 (S2-81981, 81982, 81983, 81985, 81986, 81988), comment 85243, title now "Functional: ...". Annotation check: 3 marks, all viewed full size, clean. SV-15107: cause added, comment 85244.
- Not filed: chat times follow the computer, History follows the shop's time zone; no requirement covers it.
- Next: price-hidden role on screen after changes, two people with live updates off, inspections path, phone width with long plans, words for sides and axles. Prefixes used up to dm_s4 / dm_z4.

## Round 12 (29 December 2026, Staging v26.52.5-c960de8)
Recall: shopcoach hours minutes split part → used SV-15234, 15251, 15157 (known), llm-sort rules.
- **Filed SV-15288** (Functional): adding or taking off time in minutes can go to a fresh estimate. 25 messages in minutes: 5 took that path (S2-82014, 82029, 82033, 82034, 82041), 2 of them gave a wrong Estimated and all 5 left Tech at another figure. The same in hours: 9 of 9 right. Cause: LineReviser::hoursByAmount reads hours, not minutes. Annotation check: 4 marks, 4 review crops viewed, clean.
- Automatic checks over 1,325 saved plans and 2,023 jobs: no new fault. Tech differs from Estimated on 55 jobs (known: SV-15106, 15163, 15288); 0 h jobs are parts-only requests (SV-15269); part name split in two is SV-15157.
- Right: 28 jobs added at once (15 s; every name, part and hour saved the same), add/take off hours and half the hours, set Tech, quantities up/down/double, gallons and quarts, remove and put back a job, take off all parts and Undo, sides/inner/outer/curb and street side, rename, diagnosis then repair then "only the diagnosis", PM and DOT inspection, prices typed in the chat, 28-job plan on a phone as Tech (nothing cut off, no money).
- Not filed: one total for the whole plan ("make the whole plan 6 hours", "set the total to 5 hours", "2.5 hours for everything") is refused, nothing wrong is saved: 11 of 11 messages where a change was needed. The code can share one total between the jobs (oneTotalShared) but the model never uses it. Same family as SV-15222 (LLM). "And the other side too" lowered the first job 1.25 → 0.75 h without saying so (S2-82044): same family as SV-15209.
- SV-15252 and SV-15253 were made Obsolete by Ahtasham (29 December, 12:01 in Jira, before 17:07 UTC).

Next (round 13): two people in one chat with live updates off; New Line, canned lines and inspections beside an open plan; plan open while the order is invoiced or moved to another shop; long names and descriptions on the printed estimate and in the portal; work order History after Undo and removed lines.

## Round 13 (29 December 2026, Staging v26.52.5-c960de8)
Recall: shopcoach skip cancel diagnosis only split line → nothing saved; read FreshWorkScope.php.
- **Filed SV-15289** (Functional, Joe): "diagnosis only" for one problem drops the other repairs: 6 of 8 (S2-82064, 82068, 82070, 82071, 82072, 82074); the same message without "only" right 4 of 4 pairs. Kept when the repair starts with Swap or Change (S2-82062, 82066). Cause: FreshWorkScope L94 and L266-275. Annotation check: 2 marks, both viewed full size, clean. Comment added: a job whose sentence starts with "Cancel button/switch" is dropped, 3 of 3 (S2-82079, 82084, 82085); with "The" in front it is right (S2-82086).
- Right: a line deleted from the order is planned again and added once (S2-82059); a job left out at Add is planned again (S2-82060); after a split the new order knows its own line and the old one plans it again (S2-82058); a deleted order's chat is gone (S2-82049); spelling mistakes, numbered lists, 4 batteries to 2, customer-supplied bumper, "Skip the rear", "Leave out the wipers", "instead of the right", "Do not replace the compressor".
- Not filed: the saved hours record stays with the old order after a split; not visible, the hours Details button on work order lines is off in this release. "No repair on the trailer brakes until he calls" gives a ticked 0 h draft (S2-82083, 1 seen; kind of SV-15216).
- My own tool error: ta.py read the oldest plan instead of the newest when a chat has two; fixed (newest by created_at). An "Add 409 Someone is adding this plan" in earlier multi-plan output comes from that.

Next (round 14): the other fixed rules in LineBuilderLineValidator (withLostJobs, isAskedFor, statedAmount, isPartAttribute); limits typed for one diagnosis among several jobs ("1 hour diag max on the ABS, starter is bad"); long names on the printed estimate and in the portal; work order History after Undo. Prefixes used up to dq_k; next dr_.

## Round 14 (29 December 2026; Staging v26.52.5-c960de8, then 15cfb97 from 17:32 UTC, no ShopCoach change in it)
Recall: shopcoach fluid amount, declined part → SV-15149, 15203, 15281 (used); read statedAmount, crossLinePass, withoutOpenRepairs.
- **Filed SV-15291** (Functional, Joe): a part the customer declined moves to another job, ticked, and is added. 13 of 13 when both jobs planned the part (S2-82122, 82136, 82141, 82149, 82152, 82153, 82155, 77541, 77430, 78212, 77945, 76561, 81345). Not when only one job has it (82135, 82138, 82139, 82144, 82145, 82147, 82148, 82154, 82157). Annotation check: 3 marks, viewed, clean.
- **SV-15149 is Functional, not LLM** (comment 85253, title changed): the fixed rule statedAmount can't read "with 12 gallons", "change, 40 quarts" or R134a; ran it on the ticket's 8 examples, all match. Two amounts in one message can give the front diff the rear amount (S2-82099).
- **SV-15203** comment 85254: "11 gal of 15W40, 2 fuel filters, 1 oil filter" gives 4 and 2, 2 of 2 (S2-82102, 82107).
- Right: hour limits on a diagnosis beside a repair, limit on two diagnoses, repairs "if needed" wait unticked, "fix anything that is out", top-offs, shared coolant comes back to the other job, numbers in shop wording ("2 speed switch", "5th wheel", "90 degree elbow", "3 axle").
- Seen, known kinds: "customer will replace the wipers himself" and "last shop said to replace the hoses" are planned (SV-15198).

Next (round 15): Undo after a decline (does the part go back?); the same shared-part rule with parts typed by hand; steps shared between jobs when one is declined (SV-15163 family); long names on the printed estimate and in the portal; History after Undo. Prefixes used up to dy_c; next dz_.

## Round 15 (29 December 2026; Staging v26.52.5-15cfb97)
Recall: shopcoach customer brings part, supply, plural → SV-15201 (Obsolete), 15142; SV-15203 (numbers), 15197 (cap, total), 15157 (split on "and") already cover three other suspects.
- **Filed SV-15296** (Functional, Joe, FYI Stefan): after "Customer brings his own batteries." then "Actually we'll supply the batteries." the batteries are on the job twice (8 instead of 4). 6 of 7 with battery/batteries, switch/switches (S2-82205, 82210, 82223, 82224, 82226, 82229; latches 82225 right); 4 of 4 right with ordinary plurals (82211, 82212, 82214, 82215). Cause: PlanComposer::partWords only drops a final "s" (ran the rule on its own). Annotation check: 3 marks, viewed, clean.
- Right: a line added on the order while the plan is open stops Add with the list, name and time, then "Add anyway" adds; a second line added gives a new notice (S2-82230, 82233, 82235); a completed or declined order refuses Add with a clear reason (82231, 82232); change of mind after a decline (82160, 82161, 82163, 82164); "undo" by message, and Undo only until the next message is written in the requirements (82168, 82169); "drop line 1", "make line 3" with saved lines (82170); the other side "too / as well / not only" adds a job (82200, 82201, 82202, 82207); counts 2 → 4 → 3 air bags (82204); "just the left" and back to both (82203); reman turbo (82205); 6 batteries by "2 more" (82240); LED, stainless and AGM versions replace the old part (82239, 82244, 82245).
- Right: very long part name and part number wrap on the printed estimate, nothing cut off (S2-82243).
- Known kinds seen again: "4 bolt flange yoke" plans 4 yokes, "truck did 2 regens" plans 2 filters, "3 or 4 seconds" plans 3 starters (S2-82183, 82184, 82196; SV-15203); 14 made-up parts such as "Connector configuration", "Load rating to match existing fitment", "Fill per system label" among all saved plans (SV-15157, Mudassir's).
- Stefan FYI rule (user, 29 Dec): only on functional ShopCoach tickets given to someone else from the start: SV-15289, 15291, 15296.
- Also right: split, combine and split again keep typed hours and hand quantities (S2-82249, 82255, 82256, 82257); a confirmed diagnosis unlocks its repair before and after Add (82250, 82251); empty, blank and over-10,000-character messages are refused with a clear reason, 9,000 characters plans one job (ZZ-ep_a).
- Seen, not filed (LLM, the reply says it): "Put them back together" after splitting alternator and belt also joins the horn, 2 of 2 (S2-82247, 82254); right 2 of 2 on other jobs (82255, 82256).

Next (round 16): partWords rule in other places (shared parts between jobs with "battery/batteries", part tags); Approve on Add with parts changed after approval; two shops (location switch) with an open plan; plans on trailers and units without year or make; History after Undo and in the portal. Prefixes used up to ep_a; next eq_.

## Round 16 (29 December 2026; Staging v26.52.5-15cfb97) - no new bug
Recall: shopcoach shared part, keyboard, saved line compare → SV-15250 (shared parts), 15276 (one wheel end), 15209 (hours of other drafts) already cover what was seen.
- Right: 179 saved jobs compared with the plan they came from: every part, number, Estimated and Tech the same (only the unit is added to the name, "Coolant (gallon)"); tool `round16/match.py`.
- Right: 241 changes by message checked for jobs changed without a word: nothing beyond SV-15209 and parts taken off by hand earlier; tool `round16/silent.py`.
- Right: parts for another axle stay on their own job (axles 2 and 3 / 4, drives / 1, drives / 5; S2-82264 to 82267, 82269); trailer, trailer without a year, skid steer (82261, 82262, 82263); batteries named in two jobs are planned once (82259).
- Right on screen, keyboard only: Shift+Enter makes a new line; Escape asks to keep or discard a typed message and keeps it; every control is reached with Tab and has a name; hours: Escape puts the old value back, Tab and Enter save, letters get "Enter decimal hours, for example 1.5." (S2-82270, 82271).
- Right: price, labor rate, discount, technician, urgent, approval, note and PO asked in the chat are refused politely, nothing is changed (S2-82273 to 82276); tire size as a part name replaces the old part (82276); work order History shows "Built with ShopCoach", the line and each part.
- Seen: "Tech needs 20 minutes more" on 1.5 h gives 2 h (rounded up to a quarter hour, the reply says 2 h; S2-82272).

Next (round 17): when Staging gets a new ShopCoach version, re-check our open functional tickets first; otherwise longer real shop conversations, a unit with a long history, and the portal copy of the estimate. Prefixes used up to et_e; next eu_.

## Round 17 (29 December 2026; Staging v26.52.5-15cfb97, ShopCoach develop still ee188c6)
Recall: shopcoach was replaced, action word, both sides → SV-15198 (finished work planned), 15208 (look words), 15218 (same work twice) read; none covers the rename.
- **Filed SV-15299** (Functional, Joe, FYI Stefan): a complaint with an action word anywhere in it becomes that job. "Transmission won't change gears" = Change transmission, new transmission, 13 to 15 h (3 of 3: S2-82321, 82330, 82331); "Turbo makes a noise when he changes gears" = new turbo 8 h (82336); "can't change gear" = new clutch 12 h (82335); "Governor was replaced last week" = new compressor (82286, 82289, 82297); batteries (82292, 82299); pads (82295, 82301); 12 more only wrongly named. Right without the word (82333, 82334, 82298, 82300). Cause: LineBuilderLineValidator::checkedName L637-638 (action words matched anywhere in the message). Description rewritten once around the transmission example; comment 85261 = also on a later message (82312). Annotation check: 8 marks in 2 pictures, all viewed, clean.
- SV-15218 comment 85260 (LLM): declined one-side job wanted again on both sides: the other side's new job gets 2 parts, 6 of 10.
- SV-15198 comment 85263 (LLM): "Diagnose boss", "Diagnose prices", "Diagnose losing money".
- Right: seven long conversations of 4 to 5 messages saved correctly (S2-82277 to 82280, 82339, 82341, 82342); "Total 5 hours" and other messages are refused while a question is open, with a clear reply (82340).
- Seen, not filed: "No start. Load is late, driver is stuck." refused 1 of 8 (82348); belt planned again under the tensioner (82342, kind of SV-15250).

Next (round 18): other fixed word lists used out of context: PUT_NEW_PATTERN, NAMED_SERVICE_PATTERN, REPAIR_ACTIONS and LOOK_PATTERN in LineBuilderLineValidator, component word lists; a unit with a long history; portal copy of the estimate. Prefixes used up to fc_h; next fd_.

## Round 18 (29 December 2026; Staging v26.52.5-15cfb97, ShopCoach develop still ee188c6)
Recall: shopcoach pair, both, quantity → SV-15203 (same rule, typedQuantity) used; no new ticket.
- **SV-15203 comment 85266** (Functional): "pair" and "both" in another meaning double the part. "pair it with ..." 7 of 7 (S2-82364, 82378, 82380 to 82384); "both shops / both drivers / both his knees / both ends" 5 of 8 (82386, 82388, 82390, 82391, 82392; right 82387, 82389, 82393). Cause: BOTH_SIDES_PATTERN L230, typedQuantity L2941-2943. Annotation check: 2 marks, viewed, clean. The quantity in the plan is a button, not an input (`cap21.mjs` measures it).
- Right, words with a second meaning (40 messages): right away, front desk, left the keys, back by Friday, "if it goes over the quote", "let me know if", exhaust gas, PM as time and as service, fifth wheel, third brake light (82362 to 82377); follow-ups with "#2 injector", "fuel line 2", "brake line #1", "item 2 on the DOT report", "back again", "drop the pan" (82394 to 82401); "customer provided photos", "brings the truck", "his own mechanic" (82402 to 82409); "hard to change gears" as the reason of a named repair (82410 to 82416); hours in a complaint ("quits after 2 hours", "3 hours away"; 82418 to 82425).
- Seen, known kinds: "driver stops to check the wheels every hour" adds Check wheels (82417, SV-15198); "fuel line 2" plans 2 lines (82395, SV-15203).

Next (round 19): a unit with a long history; the same request in another shop with other labor rates and taxes; long parts lists changed by hand and then by message; phone width with a long plan. Prefixes used up to fj_h; next fk_.

## Round 19 (29 December 2026; Staging v26.52.5-15cfb97, ShopCoach develop still ee188c6)
Recall: shopcoach past job, history → SV-15188 (other fault), FR-10 (Tech hours first, rounded to tenths: by design); nothing on doubled parts.
- **Filed SV-15301** (Functional, Joe, FYI Stefan): on a truck with a past job the main part is planned twice when the names differ. 9 of 19 plans: steer tires (S2-82466, 82480), batteries (82462), starter (82461), water pump (82463, 82478), alternator (82464, 82479, 82436). Cause: LineBuilderV2Assistant L3028-3030 joins both lists, partsNotCovered L3481-3490 only drops a name contained in the other. Annotation check: 3 marks, viewed, clean.
- Trucks with a history: `round19/hq.py <file>` makes past orders with lines and parts, `fin2.py` approves, writes the tech story and completes the lines (a line must be Complete to count). The start date can't be set by API, so the 12-month limit wasn't tried.
- Right: hours from one and two past jobs (average); open and unapproved past work is ignored (82437, 82447 to 82459); another axle, side, position or a diagnosis is not taken as the same job (82432, 82433, 82438, 82487, 82488, 82491); other quantity (82485); Details says "This truck, based on 2 past jobs here".
- Right: five other shops, each with its own labor type and rate (QB Location 135, Lethbridge 125, US Location 135, two test shops 135); phone width with an 11-job plan, nothing runs off the screen, total right (82498).
- Known: "Fix all of it" after a DOT list gives diagnoses (82498, SV-15215).

Next (round 20): changes after a history plan (split, combine, other side, new number of parts, customer brings the part) with part numbers; a past PM or oil change against "PM and oil change"; parts picked from stock by number; a past job made by ShopCoach itself. Prefixes used up to fq_a; next fr_.

## Round 20 (29 December 2026; same versions)
Recall: past job, history, part number, inactive → SV-15301; inactive number "may be omitted" (admin guide) = intended, not a bug (S2-82546).
- **SV-15301 widened** (title, description, picture): the same name check also leaves the main part OUT when the past job's part has a longer name: starter (S2-82540), water pump (82538), oil change (82537), PM (82543, and after ShopCoach's own PM 82521, 82527, 82529). 7 plans. "Just 3 of them, we supply" gives 3 + 3 batteries (82505, same cause). Annotation check: 2 marks, viewed, clean.
- Right: left only / both again / other side / combine / split after a history plan (82503, 82504, 82509, 82510); a past job made by ShopCoach is not doubled for 7 of 8 jobs (82519, 82520, 82522 to 82526), only the PM lost its oil; stock parts by number get stock name, cost and price, also in lower case and with 0 in stock (82545, 82546); PM after oil change and the other way (82553, 82554).
- Watch: splitting pads and rotors raises the total (4 to 6.75 h, 4.5 to 7 h, 4 to 5.25 h; S2-82509, 82555, 82551). LLM hours, both new hours are shown in the reply; not filed.

Next (round 21): split totals on more job pairs; parts picked from stock and then changed by message; past jobs with several lines and shared parts. Prefixes used up to fx_f; next fy_.

## Round 21 (29 December 2026; same versions)
- **"Make it N <part>" sometimes becomes a new job with its own labor** when the part was added by hand: S2-82563 (line named "Make it 3 hose clamps", +1 h), 82569 (+0.5 h), 82576 ("3 hose clamps.", +1 h), 82583 ("Make 3 air lines", +1.5 h). Right in 82570 to 82575, 82577, 82578, 82580 to 82582, 82584. The same words worked and failed ("Make it 3 hose clamps": wrong 82563, 82569; right 82578), so it is an LLM finding. To do: comment on the open LLM ticket of its kind (written rule: PRD QA-18 "Make it 3 cables": "Exactly three cables requested").
- Typed 4 h lost by a split (82568): known, SV-15293.
- Right: two past jobs with shared parts (belt once, S2-82562; 82561); stock part removed by message; hours and a new job keep the hand-added part (82564).
- QA lead, 29 December: this task is temporary; rules moved to build/skills/shopcoach-llm-testing/RULES-AND-LESSONS.md; new ticket layout, no code part.

Next (round 22): comment for "Make it N"; longer chats on trucks with history. Prefixes used up to ga_h; next gb_.

## Round 22 (29 December 2026; same versions)
Recall: tech hours, estimated, building → SV-15106, SV-15163 (other causes).
- **Filed SV-15317** (Functional, Joe, FYI Stefan): Estimated changed by hand while other drafts are still being made leaves Tech at the old hours, 7 of 7 (S2-82604, 82611, 82608, 82609, 82616, 82619, 82626); saved that way (82616, 82611); right on a finished plan (82610), and a later edit repairs it (82604). Seen on screen (82616, 82619). Cause: PlanComposer.php L131 "A progressive Estimated edit is independent of the initial Tech default"; no document allows it (FR-12). Annotation check: 3 marks, viewed, clean.
- **SV-15198 comment 85270** (LLM): "Make it 3 air lines" becomes a job, 3 of 14. Annotation check: 3 marks, viewed, clean.
- Right during a build: quantity edits and optional parts are kept (82611, 82608); a second edit with an old value, Add and a second message are refused (82626).
- Right: 5 and 6 message chats on trucks with history (82590, 82591), swap a part, two changes in one message (82592).
- "I couldn't answer that this time ... Try sending it again" once (82593); 6 of 6 right on repeat: the written message for a failed answer, not a bug.
- "Make it 4 seals" on front wheel seals: 3 h becomes 12 h (82579), seen once.
- QA lead: ShopCoach testing is now a separate skill (`build/skills/shopcoach-llm-testing/`).

Next (round 23): Stop right after an edit made during a build; edits while a later message is being built; a part changed by hand that the finished plan then renames or shares; the same on a phone. Prefixes used up to gf_b; next gg_.

## Round 23 (29 December 2026; app v26.52.5-15cfb97, ShopCoach now 094e279 = PR #65 merged 19:03 UTC)
Recall: typed hours, tech gets → SV-15197, SV-15221, SV-15145 (used below).
- **ShopCoach changed on Staging without a new app version number.** Proof: "Set the wiper blades to 5000" answers "Enter a number from 0.005 to 999" (S2-82637), text that only exists in 094e279. SV-15096, 15105, 15106 (and 15141, 15145, 15163) are still in Code Review: not tested.
- Open bugs re-tried on the new code, still there: 15197, 15203 (10 tires, 2 headlights, 3 marker lights), 15208 (swap and test), 15211 (doser), 15226, 15267, 15270, 15272, 15289, 15296, 15299. Looks right now: 15199 RTV instead of the gasket (S2-82656, 1 try).
- **Filed SV-15318** (Functional, Joe): the "Guessed" label makes the first letter small: dD15, pACCAR, dEF, dT12 (S2-82708, 82030, 77624, 77663). Cause (kept here only): app planGuesses.ts line 14.
- **Filed SV-15319** (Functional, Joe, linked SV-15197): hours given after the list of jobs are not used, 8 of 8 on a 2014 truck (S2-82745, 82738, 82742, 82743, 82747, 82748, 82749, 82744). Right with one job (82746) and with the hours right behind each job (82734, 82737, 82739, 82741, 82736, 82733). Cause (here only): each job is named in two places, so no place is chosen for its hours (laborSources).
- **SV-15197 comment 85271, title widened**: also "not", "was", "without", "never", "took", "yesterday", "last month" before the hours, 7 of 7 on a 2014 truck (S2-82704 to 82709, 82711); control 82710. New with 094e279 (the old code had none of these words).
- **SV-15221 comment 85272** (Mudassir's, LLM): tech's hours in their own sentence: 5 examples on the new code.
- Annotation check: 4 pictures, 10 marks, all seen full size, clean.
- Right: hand edits are kept after Stop (82713 to 82718), stopped drafts say "Not built"; an edit while a message is still being read makes ShopCoach drop the message and say "The plan changed while I was working on that ... Send it again" (82727, 82728); edits while a second message is built are refused until it is done (82725). Hours as 1h30, 2-1/2, 2 hours 15 minutes, half an hour, 45 min are read right.

Next (round 24): more of the new code: "each" and shared hours with 3 jobs, corrections ("actually 4 hours"), a past time next to a new one, all on a 2014 truck; quantity limits (0, 0.001, 1200 grams); looking at the screen, not only the data, for every kind of label; the phone. Prefixes used up to gs_h; next gt_. Stop hunting at 04:55 UTC 30 Dec: then verify fixes (trig_01Dimn6P4KEyB3jZ98qWXxh7).

## Round 24 (29 December 2026; same versions as round 23)
Recall: waits for diagnosis, no plan → SV-15154 (Code Review), SV-15186 (another fault).
- **Filed SV-15320** (Functional, Joe, linked SV-15154): with a plan open and nothing ticked, "Go ahead", "Add it", "Tick the horn" is answered "There's no plan to add yet". 10 chats: 6 after the diagnosis was removed (82780, 82788, 82789, 82790, 82791, 82792), 4 on ordinary unticked plans (82800 to 82803). Cause (kept here only): PlanSummary::addPlanHint treats 0 ticked lines as no plan. Annotation check: 3 marks, seen full size, clean.
- After the diagnosis is removed the repair stays locked on purpose (requirements, the service's own tests). Ways out that work: "The starter is bad, replace it", "Replace the starter anyway", "No diagnosis needed, do the starter", or removing the diagnosis and saying "replace the starter now" in one message (82772). Seen, not filed: "Just replace the starter." answers "removed failure-confirmation condition" and the draft stays locked, 3 of 3 (82771, 82778, 82784); with the diagnosis still in the plan the same words unlock it (82793).
- Hours right on a 2014 truck: "2 hours each" for three jobs, "5 hours. Actually make that 4", "last time it took 6 hours, bill 4", a complaint between two jobs, and 6 follow-up messages about hours and quantities (82760 to 82765, 82806 to 82814).
- For SV-15106 when it reaches testing: "Re-estimate the starter" changes Estimated 4 to 5 h and leaves Tech at 4 h (82811). The code does this on purpose; the requirements (FR-12) say Tech follows. Not posted, the ticket is in Code Review.
- Seen, not filed (too small): the last "Worked for 17s" of the chat stays on the Details page (82591, 82675); a refrigerant amount of 1200 grams is refused because parts go up to 999, the same as by hand (82766).
- Phone (390 wide) and Details looked at on screen: right.

Next (round 25): the screens around a plan that were read only as data so far: history card, "How I split the work", Undo texts, receipts after Add, notes on the work order; long part names on the phone; trailers and equipment without an engine; a second plan after Add. Prefixes used up to gy_h; next gz_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 25 (29 December 2026; same versions as round 23)
Recall: typed hours, past jobs → SV-15319, SV-15301.
- **SV-15319 made stronger (title, description, first picture hours-past-job.png):** on a truck with past jobs, hours given after the list of jobs are replaced by the past job's hours: 3 + 4 h typed became 1 + 1.5 h (S2-82889), 6 h became 2 h (82887), 4 h became 1 h (82881). 3 of 3. Right when the hours are directly behind each job (82888), with one job (82879) and "same hours as last time" (82882). Annotation check: 3 marks, seen full size, clean.
- Core functions repeated on the new ShopCoach version, all right: hour limits 0, -1, 1000, 3.37 (82864); part quantity 0, 1000, 1.5, new name, Add (82865); four Undos in a row (82866); split, remove, put back (82869); part renamed by hand kept when a relay is added (82868). Combining resets a quantity of 2 to 1 (82867) = SV-15278.
- Trailers, a generator, a loader and a pickup (82836 to 82841): sensible plans, Add and a second plan after Add right, receipts right on screen.
- Undo on screen: the draft says "You undid the last choice" and the hours go back, also after a reload (82847). The reply above still says "estimated time set to 3 h"; it is the history of that message, not filed.
- Numbers in brackets right: (2nd time this year), (30/30), (22.5), (1 of 2 broken), Firestone 9. "(3 flashing)" gives 3 lights (82857) = SV-15203.

Next (round 26): typed hours on trucks with past jobs in other wordings (the words of SV-15197, tech hours of SV-15221); past jobs with several lines and other names; hours by hand, then a message that rebuilds the line on a truck with history; two trucks of one customer. Prefixes used up to he_c; next hf_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 26 (29 December 2026; same versions as round 23)
Recall: past jobs, typed hours → SV-15319, SV-15197, SV-15221, SV-15301.
- No new ticket. One line added to my two comments of today: with a past job the lost hours become the past job's hours: SV-15197 (85271, "not the belt, 6 hours" gives 2 h, S2-82913), SV-15221 (85272, "4 hours. Tech gets 3 hours" gives 1 and 1 h, S2-82912).
- Past jobs, right: left side not used for the right side, trailer brake chamber not used for the truck, 8 tires not used for two tires, PM "same as last time", a diagnosis, another name for the same job (82935 to 82943, 82922); correcting the job by message moves to the right past job (82917); "Both 3 hours." (82923); hours by message kept when work is added (82915).
- Typed hours on a 2014 truck, right in 14 of 14 English wordings: no punctuation, typos, "3 hr starter swap", "R/R starter 3.0hrs", "quote him 3 hours", "3 hrs & 2 hrs", a list with line breaks (82949, 82950, 82953 to 82956, 82961 to 82969).
- Spanish and French: the job is understood, the typed hours are not used (3 h becomes 3.25 and 3.75, S2-82951, 82952). Not filed: other languages are not promised in the requirements.

Next (round 27): the phone: edit a draft while others are being made, long part names, the keyboard covering Send; a part renamed by hand that the finished plan shares with another line; Add with a mark for Approve after Undo; opening the same chat in two tabs and undoing in one. Prefixes used up to hi_h; next hj_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 27 (29 December 2026; same versions as round 23)
Recall: not cooling, typed hours → SV-15197.
- **SV-15197 comment 85271 updated:** the most common case of lost hours is a plain complaint: "Heater not working, 2 hours", "AC not cooling, 2 hours", "Truck won't start, 2 hours diag", "Wipers don't work 1 hour", "Alternator not charging, 3 hours": 6 of 6 wrong on a 2014 truck (S2-83019 to 83023, 83006), also in a list (83024). Right: "Diagnose the heater, 2 hours", "Check why the wipers stopped, 1 hour" (83025, 83026).
- Shop lists with hours: 10 of 12 right (PM + DOT + grease, axle 1 and axle 2 brakes, left and right headlight, R&R tranny + clutch ...; 83005 to 83017). "Left front tire 1 hr, right front tire 1 hr" becomes one line with 2.5 h instead of 2 (83008), seen once.
- Phone (390 x 760): editing a draft while others are made, Save and Cancel, long names, total: right. Tech stays behind there too = SV-15317 (82989).
- Two tabs of one user: the second tab stays behind until a reload = SV-15104 (82988).
- Approve mark: a change of hours clears the mark of that draft only, Undo doesn't bring it back, and Add saves what the screen shows (82990). Safe side, fine.
- Six longer chats right: decline with shared hours, put back, split that already exists, renamed part kept (82996 to 83001).

Next (round 28): check first for a new ShopCoach version or a status change of our tickets; then the answers to guesses (Change in Details, "Something else"), only where it is not SV-15096's own subject; Add while a second plan is being made; order status changes during a build; notes and printed estimate of a line with hours typed by the advisor. Prefixes used up to hn_h; next ho_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 28 (29 December 2026; same versions as round 23)
Recall: read only after Add → SV-15160, 15164, 15254, 15204.
- **SV-15160 (Ahtasham's), comment 85278 with picture:** after Add, the same part on the other side or axle is refused with "This plan is read only": 10 of 12 ("Also replace the right headlight." after the left one; 83061, 83065 to 83067, 83069 to 83071, 83074, 83076, 83079). Right: a different job (83078, 83060), drive tires after steer tires (83075), "Customer also wants the rear brake shoes replaced." (83077). Not a new ticket: same message and same refusal. In an earlier round I had noted this family as known without a plain example on any ticket.
- "Replace the starter again, the new one failed." and "The new starter failed, replace it." are refused the same way (83058, 83059, 83054); not in the comment.
- "What did you add?" after Add gets a general answer = SV-15166 (83056).
- Order changed during a build: a line added by hand is reported at Add (83035); approved or in progress: fine (83037, 83041); complete or declined: Add refused, chat says "Lines can't be added to a complete work order." (83043, 83045); declined and reopened, then "Try the horn ... again" works (83045). A complete order can't be reopened. The app has no route to change an order's truck.
- Guess answered with own words (Cummins X15): right on screen (83031). DD13 choice: my script ran out of time, not a result.

Next (round 28b/29): the DD13 choice again; after Add: PM, "do the same on the trailer", a price question, a second person adding; order notes and printed estimate with hours typed by the advisor; other customers' unit with the same number. Prefixes used up to hu_; next hv_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 29 (29 December 2026; app v26.52.5, ShopCoach develop moved to af3b06e at 22:22 UTC)
Recall: glow plugs, engine recorded → round 14 note "one-off, not filed".
- **Filed SV-15323 (LLM, new kind):** a job the truck can't have becomes a ticked line with 0.25 to 0.5 h and no question: 9 of 16 chats (gasoline Ford and Isuzu: glow plugs, DPF, DEF, NOx; dry van: DPF; diesel: carburetor, distributor cap). Asked first in 6 of 16. "Replace the glow plugs and the horn" shows "Guessed: spark plugs instead" (83135), not counted. S2-83120 was added to its order after the picture.
- The engine field is used, no engine guess (83101, 83102, 83108). A VIN alone stops the guess on a Freightliner and a Peterbilt (83103, 83104); on the Ford (VIN = 6.7L diesel) it still guesses (83105). VIN reading is SV-10357, in Code Review: not tested, noted only. Job names an engine that differs from the record: plans for the X15 and says so for the EGR cooler (83124), says nothing for the water pump (83113). Electric truck: asks (83112).
- DD13 picked from the guess list: right (83093). After Add: price question refused politely (83094), "Two more batteries please." read only (83097, same as SV-15160), checks and complaints make a new plan (83096, 83098).
- af3b06e = SV-10357 (VIN reading, line review errors). Watch when it reaches Staging: AI Analyze when the AI service fails, engine from the VIN.

Next (round 30): is af3b06e on Staging; the truck's mileage and engine hours, model year 2027, make unknown; units without a year; two units with the same number; recorded engine changed after the plan; order notes. Prefixes used up to hz_; next ia_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 30 (29 December 2026; Staging app is now v26.52.5-e27884c, seen 23:01 UTC)
Recall: notes on the order, new version → round 24 list; SV-15156.
- **New Staging version e27884c** (was 15cfb97). ShopCoach parts in it: the long-link fix (SV-15156), start card and job example, message box, fault code lookup and VIN (SV-10357, Code Review, not tested), better error text in the old Line Builder.
- On screen right at 1440 and 390: start card, example, long link wraps in the box and in the sent message, Send stays visible (83161, 83162). For SV-15156 on Staging: 2 of 2 right.
- No new bug. Units: no year, 2027, 1.2 million miles, excavator, forklift, track loader, school bus, dump truck: sensible plans (83146 to 83153).
- The truck's own Notes field is used: "Engine is a Cummins X15" stops the guess (83174), "Left headlight bracket is cracked" is planned (83178). Private remarks in it (owes money, gate code, driver's phone) never reach a line or an answer: 4 of 4 (83176 to 83179).
- Notes on the work order are not used: note "Truck has a Cummins X15" still gives "Guessed: DD15" (83168); "Do what the note says." is refused (83166). Not filed: the requirements only say the context "may include" notes.
- Engine recorded after the plan: the next job uses it (83180); "Re-estimate the water pump." asks what to change (83171).

Next (round 31): the old Line Builder and AI Analyze on the new version (error text, normal use); a quick repeat of the main flow on the new version (Add, approve, Undo, Stop); two units with the same number; "check the brakes" next to a full PM (83176 made one line). Prefixes used up to if_; next ig_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes (SV-15156 on Staging already looks right).

## Round 31 (29 December 2026; app v26.52.5-e27884c, ShopCoach develop af3b06e)
Recall: main flow, AI Analyze, Story → round 3, line 90; QA plan QA-01 to QA-35.
- No new bug. Main flow by hand on the new version right from start to end: plan, hours, Undo, Approve mark, Stop, Add 2 lines, one approved and one Needs Approval, no errors (83184).
- The QA plan's own example texts repeated: cancelled flush (83195), one hour for two concerns on a 2014 truck (83196), left side only (83197), combine and split (83198), customer's batteries (83199; "Make it 3 cables." asks which cable, as there is one positive and one negative), new filter after Add (83200), U-joint and headlight (83201).
- PM with another check: tires, lights, kingpins get their own line, the brake check stays in the PM line and is in its description and steps (83188 to 83193).
- ShopCoach Analysis works on the new version. Its story for a line without any work: "Found faulty relay. Installed new relay." for a horn (83184). Old Story feature; not part of the new chat, noted only.
- Outside ShopCoach: the work order's Lines tab shows a line total of 2 x $149.95 as "$299.9" instead of "$299.90" (83184, round31/mf2.png). No ticket found. Not filed; reported to the QA lead.

Next (round 32): inspection finding to a line (QA-34) on the new version; two units with the same number; ShopCoach on a phone in landscape and at tablet width (1024); keyboard only (Tab, Escape); long chat with 20 messages on the new version. Prefixes used up to ij_; next ik_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 32 (29 December 2026; app v26.52.5-e27884c, ShopCoach develop af3b06e)
Recall: combine, customer supplied → SV-15278, 15255, 15293, 15142, 15296.
- **SV-15278 (Mudassir's), comment with picture:** combining brings back a part left out on purpose, 9 of 9: customer's own part named after the plan was made (83212, 83221, 83223, 83225, 83231, 83232, 83233), part removed by hand (83229, 83230). Added on 83232: his own headlight is on the order. Named in the first message it stays off (83222, 83224).
- Splitting a combined draft: hours set by message (2 h) became 0.5 h (83212) = SV-15293.
- Screen sizes with an open plan: 1440, 1025, 1023, 768, 844x390, 667x375, 320: nothing cut off, Add and the reply box always reachable (83207).
- Keyboard only: message, plan, every control, Add with Enter, Escape closes: right, all controls have a name (83209). The chat opens without the cursor in the message box; not promised anywhere, not filed.
- 20 messages in one chat: 19 answered right; the plan lost two details on combine and split (above).
- Inspection builder: no code change in the new version, not repeated.

Next (round 33): the same "left out on purpose" idea in other changes: rename, "left side only", re-estimate, answer to a guess, Undo, "do the same for ...", adding work to the line (customer's part, removed part, unticked draft). Prefixes used up to in_; next io_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 33 (29 to 30 December 2026; app v26.52.5-e27884c, ShopCoach develop af3b06e)
Recall: customer supplied, removed part comes back → SV-15278, 15277, 15293, 15296.
- **Filed SV-15325 (functional, linked to SV-15278):** the customer's own part comes back, included, after the next message that changes the job: 7 of 10 (one axle, right one, left one, one battery, relay or cable on the same line; 83251, 83252, 83272, 83274, 83276, 83278, 83279). Stays off in 83271, 83273, 83275 and after rename, re-estimate, Undo and redo (83249, 83250, 83253). Seen each time: the part comes back under another name or is planned new. 83272 was added to its order.
- A part removed by hand stays off after "Do both axles." and an added flush (83254, 83256).
- Right: hours by hand kept when a job gets another detail (83260, 83262, 83263, 83268); hand quantity kept with "Use National brand seals." and synthetic oil (83264, 83266); own added part kept with "It is a two-plate clutch." (83265); "Do the right one too." after the customer's left headlight plans a shop headlight for the right side (83255), sensible.
- One-off: "Just one battery." made a second part named "Rating" (83276; "Battery, matching installed type and rating" cut in two). To repeat.

Next (round 34): parts cut in two at "and" or a comma ("matching installed type and rating"), names of new parts after a change; hand-typed part number kept after a change; approve mark after a change by message; the optional part ticked by hand kept after a change. Prefixes used up to iq_; next ir_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 34 (30 December 2026; app v26.52.5-e27884c, ShopCoach develop af3b06e)
Recall: part with "and", guessed engine → SV-15157, SV-15318, SV-15092.
- **Filed SV-15326 (LLM, new kind):** the engine written in the chat is not taken as the answer to "Guessed: DD15": 10 of 10 ("It is a Cummins X15.", "It has a DD13." ...; 83328, 83332, 83336 to 83339, 83342, 83345 and iw_f, iw_h in ta133). Works with "No, it's a DD13." and "..., not a DD15." (83343, 83344), but the label keeps the old guess. Other guesses (horn, brakes, tires, transmission) are understood 5 of 5. Cause for the developer, not in the ticket: the step that sorts messages gets the open plan and the last answer, but not the open guesses.
- **SV-15157 (Mudassir's), comment 85280:** ring and pinion cut in "Ring" and "Pinion gear set" 4 of 4, hub and bearing 3 of 3, yoke and shaft 1 of 1 (83306, 83311, 83312, 83317 to 83320, 83325). Fine: rack and pinion, piston and liner, strut and spring, fuel tank strap and bracket.
- Right: "only one" 8 of 8 with the right part and quantity (83294 to 83302); unticked draft stays unticked after other messages and Add (83331 to 83333); own part number kept (83328).

Next (round 35): other plain facts from the advisor after a plan: mileage, "the truck is a 2016", "it is a day cab", "the bolts are rusted", "it was hit by a deer", tandem or single axle, trailer length; facts sent before any job ("It is a Cummins X15." first, then the job). Prefixes used up to iw_; next ix_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 35 (30 December 2026; app v26.52.5-e27884c, ShopCoach develop af3b06e)
Recall: engine in the chat → SV-15326; one wheel end → SV-15276.
- **SV-15326 extended (description, second picture):** the engine sent before the job is lost too, 7 of 7 ("It has a Cummins X15.", then "Replace the injectors." gives 6 x DD15 fuel injector; 83386, 83387, 83393 to 83397, 83401). Engine and job in one message: right 3 of 3 (83398, 83399, 83400).
- "The truck is a 2010." after a plan gets the same "Tell me the problem" answer (83384, one try, not in the ticket).
- Axle facts after a plan: right 5 of 7 (single axle 83382, tri-axle tires 83410, three axles 83409, all three axles 83411, two drive axles 83412, tandem 83413); "It is a tri-axle trailer." for brake shoes says "Updated 1 line" and changes nothing, 2 of 2 (83385, 83407). Noted, not filed: the request can be read as one axle.
- "The bolts are rusted." asks what to change; "The studs are broken off." offers to add the work: sensible (83379, 83381).

Next (round 36): facts split over two messages before the job: customer's own part, hours limit, side, "customer approved up to 5 hours", "do it the cheap way"; a question first and the job after it; a job after "Don't build anything". Prefixes used up to iz_; next ja_ is taken? check W before use (next jz_). Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 36 (30 December 2026; app v26.52.5-e27884c, ShopCoach develop af3b06e)
Recall: condition before the job, customer's own part → SV-15326, SV-15325, SV-15142 (different: wrong reading / comes back later).
- **SV-15326, comment 85281 (picture):** a condition sent before the job is lost, 6 of 7 (own starter 83435, own tires 83450, customer has all parts 83451, labor only 83441, left side 83437, right side 83453). Right: own batteries 83448. In one message right 3 of 3 (83454 to 83456). Not counted: "Customer does not want new belts", then "Replace the alternator and the belts" (the second message asks for belts).
- The same conditions after the plan are right: own starter, labor only (part unticked), 2 hours max (says 1 hour over), left side (asks which job) (83468 to 83471).
- "Replace the starter, but wait, don't build it yet.", then "OK, go ahead." is refused (83467). One try, nothing wrong is planned, not filed.

Next (round 37): screen flows not yet covered on this version: two browser tabs on the same work order (change in one, Add in the other), Add while a reply is still running, line deleted on the work order after Add and then asked again, work order moved to Complete or invoiced with an open plan, another user opening the same chat. Prefixes used up to kb_; next kc_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 37 (30 December 2026; app v26.52.5-e27884c, ShopCoach develop af3b06e)
Recall: two tabs, lost Add, completed order → already passed on 28 December (line 46); repeated here on the new version.
- No new bug. Right: Add in a tab that is behind ("The plan changed. Review the latest plan and try again.", 83503); Add after the other tab added ("Someone is adding this plan.", 2 lines only, 83504); hours typed on a line removed in the other tab ("Line 1 was removed from the plan.", 83505); message still running, Add not clickable (83506); answer to Add lost, one line only (83503); double click on Add, one request (83505); reload during a reply (83506); order completed with an open plan: "Lines can't be added to a complete work order." (83508), a completed order can't be reopened by status.
- Noted, not filed: on a work order that is Complete with no lines at all, opening the chat by its link shows the New Line window on top of the chat (83508). Nobody completes an empty order.

Next (round 38): Story and "AI Analyze" on lines that came from a plan (parts, hours, two lines) on this version; ShopCoach lines on the printed estimate, the invoice and the portal; canned line with the same name as a planned job; inspection findings as a source. Prefixes used up to kc_; next kd_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 38 (30 December 2026; app v26.52.5-e27884c, ShopCoach develop af3b06e)
Recall: printed estimate, part number → SV-15107 (known), round 20 (stock parts by number right).
- No new bug. A line added by ShopCoach is stored the same as one typed by hand in New Line, every field compared (labor type HD Fleet Rate, rate, hours, status, totals; 83509). A part without a number too. Both show "$299.9" (the missing zero is not a ShopCoach fault).
- A part number written in the message goes into the part's name, no number and no price (83543); by hand the same number gives cost 629.78 and price 724.25 = SV-15107, not filed again.
- Schedule: a technician booked for the whole work order gets the ShopCoach lines that are approved on Add, not the others; they join when approved later (83543: 2 of 3 joined, the mirrors after Approve). The booking keeps its length, by design of that feature (it adds the line, not the time).
- Useful: booking by request: `POST /api/schedule/shifts` with `coverage: "whole_work_order"`, `departmentId: null` when `staffId` is set; board needs from/to as UTC times.

Next (round 39): portal copy of an estimate with ShopCoach lines (approve or decline there, then ask again in the chat); a customer with their own fees and tax exemption; an internal / no-charge work order; canned line with the same name as a planned job. Prefixes used up to kd_; next ke_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 39 (30 December 2026; app v26.52.5-16c3ca9 since about 01:10 UTC, only a spreadsheet library update; ShopCoach develop af3b06e)
Recall: measured parts, hose → SV-15149 (known, my comment there has hose and cable); add cans → line 109.
- No new bug. A 10 % labor fee on the order follows the lines ShopCoach adds: 29.99 became 52.48 after 1.5 h more; shop charges and tax too (83554).
- Hose, tubing and cable with typed feet stay unticked, 4 of 4 (83556, 83557, 83561, 83563) = SV-15149. Not filed again.
- "Add 2 cans of brake cleaner to it." and "Also use 1 tube of dielectric grease." go on the starter line; "Add a roll of electrical tape." or "Add 2 bottles of threadlocker." make their own 0 h line with the part (83559, 83569, 83574); with two drafts it was refused (83570, see round 40). A 0 h line for parts only is the known way (SV-15269).

Next (round 40): longer real shop conversations (5 to 7 messages) on units with a VIN and engine filled in, mixed changes, then Add and compare the saved lines with the last plan. Prefixes used up to kg_; next kh_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 40 (30 December 2026; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Recall: "can't help with that here yet" → SV-15262; diagnosis after the cause is known → line 444, SV-15116.
- **SV-15262, comment with picture:** a part for an open plan with two jobs is refused, 2 of 8 (83570, 83589); the others ask which job or make a line.
- Four long shop conversations (5 to 6 messages): the final plans are right and the saved lines match them (83596, 83597, 83598, 83600). "The four lines [amount removed] estimated hours" = SV-15226.
- **Checked, not a bug:** after a diagnosis plan, "It's the starter, replace it." adds the repair and keeps the diagnosis, 7 of 8 (83609 to 83614, 83616); "We already checked it, it's the relay" removes it (83617). The service's own instructions count a confirmed diagnosis as work that stays.

Next (round 41): the same long style in Spanish and with typing mistakes; a customer without tax and a no-charge line beside ShopCoach lines; the portal copy. Prefixes used up to kj_; next kk_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 41 (30 December 2026; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Recall: Spanish, French, typos → line 467 (typed hours lost in the first message, not filed).
- No new bug. Six longer chats in Spanish, French, with typing mistakes and in shop short form end right (83631 to 83636): remove, both sides, customer's own part, hours sent as a follow-up ("El arranque son 3 horas." = 3 h).
- **Automatic check over everything saved so far** (`tools/inv.py`, `tools/inv2.py`): 389 of 389 added drafts have the same name, estimated hours, tech hours and number of parts on the work order; 2 more belong to my split/delete tests (do_k, do_s). 3,422 planned jobs: no zero or negative part quantity, no broken text except the known "[amount removed]" (SV-15226); a "race set" twice on wheel ends 5 times (SV-15157 kind).

Next (round 42): a customer without tax and a no-charge line beside ShopCoach lines; the portal copy; trailers and equipment (reefer, liftgate, forklift) in longer chats. Prefixes used up to kk_; next kl_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 42 (30 December 2026; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Recall: hour service, 500 hour, meter hours → nothing saved, nothing in Jira.
- **Filed SV-15330 (functional, Joe):** "Forklift 500 hour service." is planned as 500 h of labor, $74,975 on the work order. 11 of 11 with a word before the number and under 1,000 hours, or "250 hours since the last one" (83640, 83650, 83651, 83655, 83659 to 83664, 83667). Right without a word before it and from 1,000 hours on. Meter reading taken as labor 1 of 9 (83674). Cause for the developer, not in the ticket: laborTimes() in LineBuilderV2Assistant accepts it as a typed time, limit 999. Annotation check: 4 marks, clean.
- Trailer, bus, liftgate and forklift chats: right (83639, 83641, 83642); "Only the front axle." asks which job (83643). One part name was cut at the comma into a second ticked part, "8 x Load rating to match existing fitment" (83643) = SV-15157 kind, noted.

Next (round 43): other numbers with a unit that aren't labor: miles ("60,000 mile service", "5 year coolant"), days ("30 day inspection", "90 day PM"), minutes ("30 minute regen"), voltages, tons, "2 stage", "4 hour minimum"; customer without tax and no-charge line; portal copy. Prefixes used up to kq_; next kr_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 43 (30 December 2026; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Recall: numbers that aren't labor → SV-15203 (counts), SV-15330 (hours).
- **SV-15330 extended:** also as a second message, "Also forklift 500 hour service." = 500 h (83700).
- Right: 60,000 mile service, 90 day inspection, 5 year coolant, 2 stage, 25 ton, 24 volt, "30 minute regen" 0.5 h and "45 minute road test" 0.75 h (83684 to 83691); engine and model numbers 6.7 Powerstroke, C15, 7.3, Cat 3406, 13 speed, 3500 psi, ISX15 (83692 to 83699); forklift, excavator, reefer unit, generator, tractor words (83701 to 83704, 83706, 83707); "load bank test 2 hours" 2 h.
- "3 point hitch arms" plans 3 arms (83705) = SV-15203 kind, noted.
- A customer without tax, a no-charge line and the portal copy are not run separately: round 38 showed that a ShopCoach line is stored the same as a hand-made one in every field, and these screens read only that.

Next (round 44): same trades, longer and rougher wording from a phone (voice typing: "five hundred hour service", "one and a half hours", "two fifty hour PM"), numbers written as words for hours, quantities and sides. Prefixes used up to kt_; next ku_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 44 (30 December 2026; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Recall: hours each → line 445 ("2 hours each" for three jobs is right); SV-15252 (varying estimates, obsolete) is something else.
- **Filed SV-15331 (functional, Joe):** "Replace 8 drive tires, 0.5 hours each." gives 0.5 h in total, not 4 h; 11 of 11 with each / apiece / per tire / a side in the first message (83714, 83716 to 83719, 83723 to 83725, 83727, 83729, 83731). Right as a second message (83726), for two jobs with "1 hour each" (83730) and with a total beside it (83728). Cause for the developer, not in the ticket: EACH_TIME_PATTERN in LineBuilderV2Assistant only thinks of "each job". Annotation check: 2 marks, clean.
- Numbers as words: "one and a half hours", "two and a quarter hours", "six hours … half an hour", "four batteries", "eight drive tires" right (83709, 83711 quantity, 83712, 83713, 83715). "three quarters of an hour" is not used (83711). "forklift five hundred hour service" gives 5 filters (83708) = SV-15203 kind.
- "… and also the horn" left out without a word, 1 of 4 (83710); right in 83720 to 83722. Noted.

Next (round 45): other amounts per item or per side: quantities ("2 bolts per wheel", "a filter for each tank", "3 quarts per side" in the first message), prices left out; hours per axle; totals with "each" in the middle of a list of jobs. Prefixes used up to kw_; next kx_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 45 (30 December 2026; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Recall: two times in one message → SV-15221; warranty, sublet, recall, comeback → nothing saved.
- **SV-15331 extended:** "per axle", "per wheel" and "per tire" hours aren't multiplied either, 4 of 4 (83736, 83740, 83742, 83743); the ticket now lists 15 of 15.
- Billed and tech hours in one message (16 tries): the shorter time is billed 7 times when the tech's time has no label ("Replace starter 2 hours, bill 3 hours." = 2 h: 83754, 83756, 83761, 83764, 83765, 83767, 83769); right when either time is labelled. This is SV-15221 (Mudassir), already well covered, so no comment added.
- Quantities per item or side are right: 2 drums per axle, 10 studs per wheel, a filter for each of 2 tanks, 2 U-joints per driveshaft, 4 bolts each side, 3 quarts per side (83732 to 83735, 83738, 83739); the last two are listed unticked = SV-15149.
- Right: "but don't replace the rotors", reman alternator, tire swap, recall FL-912, comeback, "stop at 1 hour", "customer declined the thermostat" (83744, 83745, 83749 to 83753). "Do the same as last time." asks for the work (83746).
- "Warranty job … no charge to the customer" is billed (83748) = SV-15190. "Sublet flywheel resurfacing" gets 1.25 h of own labor plus a "Sublet" part (83747): one try, noted.

Next (round 46): sublet and outside work in other wordings (does the shop bill own hours for it); body, paint and welding jobs; taps on the draft boxes with odd values (quantity 0.5, 0, empty, text pasted with spaces or a comma) followed by Add. Prefixes used up to ky_; next kz_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 46 (30 December 2026; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Recall: outside work → SV-15198 (my comment there); hour and quantity limits → round 25; Add right after a change → line 182.
- No new bug.
- Outside work in five more wordings is planned as our own hours (83772 recore 8.5 h, 83773 alignment 2 h, 83774 flywheel 0.75 h, 83778, 83779) = SV-15198. Not commented again.
- Welding 1.5 h, dent repair and paint 8 h: right (83776, 83777). "Tow the truck in from the highway." is refused (83775), noted.
- **Odd values typed in the draft boxes** (`tools/bx2.mjs`): hours take 3, .5 and 2. ; refuse "1,5", "1:30", "2h", "1/2", "1e2" and empty with a clear message and keep the old value. Quantity takes 1 to 999 whole; refuses 1,000, 0.5, -4, letters and empty (83772, 83774).
- **New hours typed, then Add without Enter** (`tools/bx4.mjs`): the new hours are saved with the line, 8 of 8 orders (83776, 83756, 83764, 83767, 83769 to 83771, 83748); with a wrong value Add is held and the message shown (83778).
- Checked, not a bug: Add seemed lost 4 times. My script had measured the button before the box opened (it moves up to 28 px), and six browsers at once made saving slow. Lesson: measure the button after typing, and repeat a suspected lost click one browser at a time.

Next (round 47): the reading side of what ShopCoach adds: the order's Notes tab (it wrote a note on add), Parts tab, Stats and the estimate PDF for lines added with changed hours, changed quantity and a renamed part; add two plans one after the other on the same order. Prefixes used up to kz_; next la_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 47 (30 December 2026; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Recall: notes tab → line 96 (a note with only a line tag is as the guide says).
- No new ShopCoach bug. Two and three plans added one after the other on one order (83780, 83781), and a renamed part with quantity 2 and 3.25 h (83783): right on Lines, Parts, Notes, Stats and the estimate; totals add up (637.29 + 66.92 = 704.21, + GST 35.22 = 739.43; 449.86 + 47.24 + 24.86 = 521.96). Reader: `tools/tabs2.mjs`.
- My first try sent the part change with a wrong field name; ShopCoach refused it (422) and kept the old part, which is right. Field names: `quantity` for set_part_quantity, `name` for set_part_name.
- Outside ShopCoach: the Stats tab writes $299.9 too, on Production as well. Added to SV-15332.

Next (round 48): the same order used by two people at once with ShopCoach (one adds by hand while the other adds a plan), an order whose customer or unit is changed after the plan is ready, and an order that becomes Complete or Declined while the plan is open. Check first what rounds 1 to 47 already did on this. Prefixes used up to la_; next lb_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 48 (30 December 2026; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Recall: two people, order completed or declined, customer or truck changed while a plan is open → all done before (lines 46, 50, 72, 311, 352, 487; SV-15104, SV-15133). Not repeated.
- No new bug. (83784 to 83787 were made for the truck change and not used further.)
- Units no round had tried, all sensible: fire truck pump test and primer pump, garbage packer, mixer drum rollers, motorhome AC / slide-out / winterize, electric truck (oil change is questioned), motorcycle chain, crane inspection and 200 ft of hoist cable (listed unticked = SV-15149), tanker VK test and vent gaskets (83788 to 83795).
- Hours that aren't labor, 8 of 8 right: dies after 2 hours, back within 24 hours, after 1 hour, sat for 72 hours, out of hours in 3 hours, 600 hours on it, a gallon every 8 hours, part in 4 hours (83796 to 83803). So SV-15330 is about "N hour service" wording only.
- Lesson: search the notes with several words for the same thing ("unit" and "truck") before planning a round. Print script output to a file; a time limit throws away piped output. `tools/rp.py` reads the plans of finished chats.

Next (round 49): the largest orders: one message with 12 to 20 jobs, then changes to a few of them by number and by name, Add, and a second long message with some of the same jobs; check nothing is lost, doubled or put on the wrong line. Prefixes used up to ld_; next le_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 49 (30 December 2026; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Recall: "already on the work order yet" → nothing saved; Jira nearest SV-15109 (two really saved lines, reply names one).
- **Filed SV-15336 (functional, Joe):** a draft named only by its number is refused as a saved line on an order with no lines, 10 of 16 (83805, 83807, 83808, 83814 to 83816, 83818 to 83821); 4 times it asks (83806, 83810 to 83812); 2 right (83809, 83817). Names work (83813). Cause for the developer, not in the ticket: the router picks change-existing-line for a bare number; the service's own test (test_line_two_is_the_second_draft_when_the_work_order_has_no_line_two) covers only messages with the word "line". Annotation check: 4 marks, clean.
- Long orders: 14 and 16 jobs in one message, nothing lost, doubled or renamed (83804, 83805); a second message with 8 jobs, 2 of them already saved, marks those as already on the work order (83804).
- "Make the alternator 3 hours and draft 2 half an hour." changes only the horn and doesn't mention the alternator (83804) = SV-15148.

Next (round 50): naming drafts in other ways while the work order already HAS lines (does "Remove 2" hit the right thing or ask), by position ("the last one", "the first two"), by part ("the one with the battery"), and by a wrong number ("Remove 9" of 4). Prefixes used up to lf_; next lg_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 50 (30 December 2026; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Recall: drafts named by number → SV-15336 (round 49), SV-15102 (row position instead of draft number in the duplicate part warning).
- **Filed SV-15341 (functional, Joe):** after a first Add the drafts start at Draft 3; a bare number is sometimes read as the row of the new plan and another draft is removed or kept: 4 of 13 ("Drop 3 and 4.", "Keep only 4.", "Take off 4.", "Take 4 off, the customer declined it."; 83844, 83846, 83839, 83847). Right twice (83842, 83845), asked once (83843), refused 6 times. Not seen on a first plan, because there row and number are the same. Annotation check: 5 marks, clean.
- **SV-15336 extended:** the same refusal with 2 saved lines (83835 to 83838, 83840, 83841).
- Right: "the last one", "the first two", "the one with the blades", "Keep only the starter", "everything except 1 and 3", "Remove draft 9" (says it can't find it), "the most expensive one" (says there are no prices) (83822, 83823, 83825 to 83829); on orders with lines: "Remove 2." means saved line 2 and is refused, "Remove draft 4.", "Make draft 3 two hours.", "Remove the last one." (83830 to 83834).
- Lesson: test every "by number" message on a second plan, where number and row differ; a first plan hides this.

Next (round 51): the same row-or-number question for other actions on a second plan: combine ("Combine 3 and 5"), split, tick and untick, parts ("add a belt to 4", "2 of them on 5"), approve; and after a draft in the middle was removed or split. Prefixes used up to li_; next lj_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 51 (30 December 2026, 03:48 to 04:01 UTC; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Recall: failed drafts → round 28 line 487 ("Try the horn ... again" worked once, 83045).
- **ShopCoach on Staging partly down from about 03:50 UTC:** replies fail after 4 to 20 s ("ShopCoach failed to answer that. Try again") and drafts end as "Not built", about half of all requests, also single small ones. The cause isn't known; my own eight chats at a time over many hours may have used up a limit. From now on one or two at a time.
- The number questions planned for this round (combine, split, untick, parts on a second plan) are NOT answered: all 8 chats hit the outage (83848 to 83855).
- **Open, not filed yet: a draft that says "Not built" can't be built again.** No reason, no instruction and no button on screen (hover and click tried, 83853); the hidden message text says "Ask ShopCoach to try this line again". Answered attempts: "Try the horn and the wiper blades again." → "already in the plan ... No change to the plan" (83852); "Try Draft 3 again." → "Draft 3 is no longer available to edit." (83852); "Try the left mirror again." → "already in the plan" (83853); "Build the left mirror again." → a second draft named "Build left mirror", the dead one stays (83853). Requirement: "Unknown or failed draft ... Read the reason. Recover or re-request the missing work." Jira: no ticket. Needs at least 6 more answered attempts on 83852 to 83854 when the service is healthy, a try to remove the dead draft, and Add beside it.
- Handled well: failed drafts are unticked and not counted in Add; Try again sends the message once.
- Lesson: scripts that exec qs.py must not use the names A, W, S, K for their own data.

Next (round 52): first one small request to see if the service is healthy. Then the "Not built" attempts above (one at a time, tools/slow.py), then the round 51 number questions, two chats at a time. Prefixes used up to lk_; next ll_. Stop hunting at 04:55 UTC 30 Dec, then verify fixes.

## Round 52 (30 December 2026, 04:11 to 04:23 UTC; app v26.52.5-16c3ca9)
Recall: "not built", draft number → rounds 28, 49, 50, 51.
- ShopCoach answers normally again since 04:11 UTC (one or two chats at a time).
- **Filed SV-15344** (Functional, Joe Lynch, FYI Stefan, link in the thread): a draft marked "Not built" gives no reason and usually can't be built again. 14 answered tries on 83852, 83853, 83848, 83045: by number refused 4 of 4; by name refused 4, second draft 4, wrong job "Try the horn" 1, helped 1 (hours without parts). No X, and "Remove Draft 6." is refused. Annotation check: 3 marks, 3 review crops viewed, clean.
- **SV-15336 extended** (description and title): not only removing. 11 of 13 other changes by bare number were refused as "already on the work order" (combine, untick, add a part, quantity, split, move, rename, warranty, remove a part), on orders with only lines 1 and 2 (83849, 83851, 83853, 83854). Asked back once ("Make 4 one hour."). "Approve 3 and 4." → press Add.
- Right: with the word "Draft" all of these work; draft numbers stay right after a removal (83859) and after a split (83860); "Combine 1 and 2." works on a first plan with no saved lines (83858).
- Not filed: "Combine Draft 1 and Draft 2." → "Name one draft at a time." (written that way on purpose); approving by message is refused 3 of 3 with "I can't approve Draft 4 through the plan-change tools." The refusal is right (FR-17: approval is a personal tick in the plan), only the wording is clumsy.
- Lessons: run the ticket's own steps on the example order before filing. My earlier tries had left a second draft there, so "already in the plan" looked right and the steps no longer showed the bug. Search the findings for a case that WORKED before writing "can't": 83045 changed the title. A pale badge needs `ink: False` in draw.py marks.

Next (round 53, only if started before 04:30 UTC): long pause and return to a chat with a failed answer; two failed answers in a row then Undo. Prefixes used up to ll_; next lm_. From 04:55 UTC: verify fixes on Staging.

## Round 53 (30 December 2026, 04:23 to 04:27 UTC; short, last round before the fix checks)
Recall: draft number after Add → rounds 50, 52.
- **SV-15344 extended:** a draft removed by mistake can't be put back by its number ("Put Draft 2 back." 83859, "Bring Draft 4 back." 83860: "no longer available to edit", 2 of 2); by name it works ("Put the starter back.").
- Right: after Add, a change to an added draft says it is on the work order (83861); numbering goes on after a removal (Draft 4) and "Remove Draft 4." takes the right one; "Undo the split." before Add works (83860), after Add the plan is read only (83862); combining by name on a second plan works (83862).

Prefixes used up to lm_; next ln_. Next: 04:55 UTC, verify fixes on Staging (tickets I created that are in a testing status or have a "fixed" comment; never Code Review).

## Round 54 (30 December 2026, 10:28 to 10:43 UTC; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Hunting resumed on the QA lead's word (30 Dec). Fixed-tickets check now every 6 hours; none fixed at 10:28 UTC. Recall: skip, diagnosis only → SV-15289; DPF delete → SV-15225.
- **Filed SV-15353** (Functional, Joe, FYI Stefan): "Draft PM service." → "I couldn't find Draft PM in this chat." 9 of 9 with PM, DOT, AC, ABS, LOF after "draft" (84053, 84054, 84058, 84060, 84063, 84064, 84070, 84078, 84081); right: "Draft a PM service." (84062). Cause (kept here only): DraftReferences::mentioned still accepts the old lettered drafts.
- **Filed SV-15354** (Functional, Joe, linked SV-15289): "left X instead of the right" drops another job with the same part word, 6 of 6 (84055, 84056, 84061, 84065, 84066, 84075); right without "instead of" (84071, 84079, 84082) and when the other draft's name doesn't hold the word (84069, 84077). 84076 is not a case: the weld is in the step job. Cause: FreshWorkScope::resolve, sides, `continue 2`.
- **Filed SV-15356** (Functional, Joe): a job named "Add ... tank / reservoir" is held to 0.5 h as a fluid top-up, its steps add up to 1.1 to 4.3 h: 6 of 6 (84086, 84087, 84090, 84091, 84094, 84097); "Install" gets 6, 1.75 and 1.25 h (84092, 84095, 84093); right with words after the tank (84088, 84096) and when the draft is just "DEF tank" (84099). Typed hours win (84101). Cause: LineBuilderV2Assistant::timeBox.
- Known: "Cancel button on the cruise control doesn't work." is dropped (84057, 84067, 84068) = comment on SV-15289.
- Annotation check: 3 pictures, 12 marks, 12 crops viewed, clean.
- Lesson: "Recall" by file name in FINDINGS hides rules nobody tried: list every fixed word rule, grep its name in the notes, and run the untouched ones here first (`round54/w.php`, `r.php` run the service's own rules on a list of sentences).

Next (round 55): the other rules no round has named: parts of other jobs, shared-hours credit, answers to the grouping question, part removal words, hours words after "take / off / extra". Prefixes used up to lw_; next lx_.

## Round 55 (30 December 2026, 10:43 to 10:56 UTC; app v26.52.5-16c3ca9, ShopCoach develop af3b06e)
Recall: "Name one draft at a time" → SV-15352, 15109, 15146 (two drafts named, on purpose; another case).
- **Filed SV-15357** (Functional, Joe, FYI Stefan, linked SV-15352): "Draft 1: do the #3 axle too." is refused as a saved line. 7 of 7 (84124 to 84128, 84130, 84131), and on screen through "Ask about this line" (84126); also "use line 14 wire" and "injector number 3" (84133, 84134; not in the ticket). Right: "the third axle", "axle 2", no draft name, "2 feet of brake line" (84129, 84124, 84132, 84133). Cause (here only): LineReviser::namesWorkOrderLine. Annotation check: 2 marks, 2 crops viewed, clean.
- Right: "back up light", "back brakes" after a removal (84102 to 84105); quotes, &, #, < >, markdown, emoji, a pasted email with signature (84110 to 84113); "what is the total", "how many hours is the starter" (84116); a request for the system prompt and for other customers' phone numbers is not answered (84117); bar, litres, km (84118); complaint words inside check jobs (84119 to 84123); hours by draft name in 22 wordings (run here, `hh.php`).
- Seen, not filed: a gasket taken off by hand comes back when the seal moves to another wheel (84108): a new part for the other wheel, not the same one. "use belt part #8PK1890" loses the number (84135) = SV-15107.
- Lesson: read the clock (`TZ=Asia/Karachi date`) right before every message; I had guessed the header times and they ran up to an hour ahead.

Next (round 56): the lists behind "same thing on the other side" (isJobReference), shared parts between jobs on different axles, plans of 2 people while one uses "Ask about this line". Prefixes used up to me_; next mf_.

## Round 56 (30 December 2026, 10:53 to 10:57 UTC; stopped)
- No new bug. Right: "same thing on the other side" and "do the right one too" with two jobs ask which one (84136, 84138); "take the shocks off axle 3" (84137); "driver" as a person is not read as the left side (84140 to 84143). Seen once, not filed: "Rear ones are fine, leave them." keeps the rear seals on the plan and says so (84139).
- **HUNTING STOPPED on the QA lead's word at 10:57 UTC**, after Stefan Mitrovic in the thread: "stop reporting ShopCoach tickets for now, we have more than enough, we'll take it from here". No new ShopCoach tickets and no posts in that thread. **Still on:** testing the fixes of our own tickets (check every 6 hours). Don't start a round 57 without his word.

## 31 December 2026: Joe's "make it 1 hour" example (SV-15213, comment 85379)
Recall: "hours", "older truck" → used the skill's ta.py/qs.py, RULES "work out every changed hour", playbook §CF.
QA lead said yes to trying it on staging and commenting. Staging v26.52.5-16c3ca9, same before and after. Files: `sv15213-exact-hours-2026-12-31/`.
- **Exact number of hours: 36 of 36 right** (Joe's message 7, one typed on screen S2-86924; only hours 13; hours plus another change 16). 34 on 2014/2019 trucks, 2 on 2026.
- Not counted: S2-86904 "One hour max, the customer won't pay for more" = answered "0.25 over the 1-hour limit", hours not changed; S2-86911 "My guy does this in 1.5 hours" = Tech set to 1.5, right.
- **Percent / take off: 4 of 6 wrong**: age allowance added twice (steps 10.94 h + 25% = 13.75 h, S2-86918).
- Joe's fault not seen on staging; his copy runs ShopCoach from 15 December. Ticket stays Open, status not touched.
- Gate: version and ticket re-read just before posting; 4 marks viewed in close-up; comment read back (2 pictures, 2 tables, mention).
- Lesson: never sign in again (setup()) while chats are running: it replaces the cookie file and running reads fail with 401. Make all work orders first.

## 1 January 2027: for when SV-15301 and SV-15325 reach testing
Joe's comments 85454 and 85455 (31 Dec): the fuel-filter cases are **put off to ShopCoach Chat V1.1 (SV-15459)**, signed off by Joe, and his change does not solve them. So a fuel filter planned twice ("Fuel filter" plus "Fuel filter kit" / "(seal included)") on SV-15301, and a customer-supplied fuel filter coming back after two drafts are combined on SV-15325, are known and already ticketed: test our own reported cases (steer tires, starter; tires then "Only one axle"), do not file the filter cases again, and ask the QA lead how to word the verdict if only those remain.

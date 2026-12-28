# ShopCoach coverage list (28 Dec 2026)
Sources: guide QA-01..35 and FR-01..20 (Confluence 1098055683), test plan SV-13804 comment 83976, the 144 existing files changed by PR #5070.
Status: DONE (seen on screen), BUG (key), OPEN (not run yet), EXTERNAL (can't be reached, reason given).

## A. ShopCoach itself
| # | Check | Status | Where / result |
|---|---|---|---|
| A1 | QA-01/02/03 open, send, back, reload, old link, discard question | DONE | rounds 1-3 |
| A2 | QA-04 question, reload with it open, Something else, blank | DONE / SV-15092, 15096 | |
| A3 | Engine: long block or complete engine question | DONE: shown as a "Guessed: long block" chip (5 of 5); choosing a dressed engine updates the line (S2-72974) | |
| A4 | Wet kit hours realistic | DONE: 14.5 h and 19.5 h (S2-72975, 72959) | |
| A5 | DEF pump is a part on the line | DONE: on the line (S2-72976) | |
| A6 | Water pump + thermostat + belt + tensioner, no part twice | DONE: 4 lines; shared coolant marked "Listed once for this build, on the radiator" (S2-73004, 72977) | |
| A7 | Same on the right side keeps the left | DONE S2-72978 | |
| A8 | QA-18 batteries and cables, 3 cables | DONE 3 of 4; the miss is SV-15142 (S2-72979) | |
| A9 | QA-10 both sides, Tech 1.75, then left only | DONE, Tech kept with a "check Tech" note (S2-72980) | |
| A10 | QA-11 split by side, combine, correct a side | DONE S2-72981; wording SV-15151 | |
| A11 | QA-21 waiting repair can't be ticked, then result given | DONE S2-72982 (waits, then ready after the result) | |
| A12 | 2.5 h / tech 2 h; make it 14 hours; tech 1.5 | DONE S2-72984 | |
| A13 | Remove by message, put it back with labor | DONE S2-72985 | |
| A14 | QA-09 two symptoms in one hour, then cause named | DONE: 1.0 h first, both symptoms; merged with the repair after the cause was named (known) S2-72983 | |
| A15 | QA-05 guess changed in Details | OPEN | |
| A16 | QA-06 leave, reopen, Stop, new request | DONE | round 3 |
| A17 | QA-07 long chat: load older, folded results, Jump to latest | OPEN | |
| A18 | QA-08 cancelled work; unsupported work alone and next to a real job | DONE: hotel refused; wiper kept, lunch ignored (S2-72990, 72991) | |
| A19 | QA-12 age time, cap, rounding, shared time | DONE / SV-15124 | |
| A20 | QA-13 history from past work | DONE (cap on tech not run) | |
| A21 | QA-14/15 hours limits, 3.12, zero, -1, 1.234, 1000; type then Add at once | OPEN (limits DONE) | |
| A22 | QA-16 quantity/name + Enter, remove, Undo | DONE | |
| A23 | QA-17 part quantity 0, 1.5, 1000; fractional fluid; duplicate; 256 letters | OPEN (part) | |
| A24 | QA-19 part numbers: exact, missing, several matches, unit mismatch | OPEN / SV-15107 | |
| A25 | QA-22 review list, Edit selection, Add, reload | OPEN (re-run) | |
| A26 | QA-23 approve on Add; marks personal; setting off; can't approve | OPEN (part) | |
| A27 | QA-24 one of two added, then a new job | OPEN | |
| A28 | QA-25/26 line added meanwhile; two people same change, Add together | DONE | round 3 |
| A29 | QA-27/28 lost answers, offline send | DONE | round 3 |
| A30 | QA-29 no labor type; invoiced; status change after review | OPEN (no labor type) | |
| A31 | QA-30 roles: advisor, reader (View only), manual editor, no approve; revoked | DONE: advisor, view only, manual editor, Tech View, no prices, all by a real user of that role | |
| A32 | QA-31 other location user opens the chat address | DONE: lands on the list, server says not found | |
| A33 | QA-32 no prices: chat, Details, review, notes, history | DONE: no money for the no-prices and Tech View users in chat, Details, Lines, Notes, Audit Log | SV-15069 |
| A34 | QA-33 phone, 1024 resize, Tab, Escape | DONE except Tab order OPEN | |
| A35 | QA-34 old builder, AI Analyze, inspection | DONE; old builder in New Line for a Build user OPEN | |
| A36 | QA-35 re-open everything saved and compare | OPEN | |
| A37 | How I split the work; Details next/previous | OPEN | |
| A38 | Double click Add | OPEN | |
| A39 | On Hold and other statuses | OPEN | |
| A40 | Second location (Lethbridge) | OPEN | |
| A41 | Live updates | BUG SV-15104, waits for SV-15115 | |

## B. Regression, Staging against Production, by changed file
| # | Area (files) | Status |
|---|---|---|
| B1 | New Line, Add Part, New Part Request, inactive part (CreateLine, MakePartRequest, InactivePartGuard) | DONE same |
| B2 | Approve / decline / other line statuses (ChangeLineStatus) | DONE same: complete, back, decline, needs approval, wrong value refused |
| B3 | Part category default (CataloguePartCategory, UncategorizedCategory) | DONE same: stocked, known number, unknown number, no number |
| B4 | Line menus, line card, phone card (WorkOrderLineRow/Card, ContextMenuList) | DONE same |
| B5 | List columns, board, Tech View, phone list (displays/*) | DONE same as admin, no prices, view only, Tech View |
| B6 | AI Analyze panel (shop-coach-review/*) | DONE same, also without prices |
| B7 | Amount hiding (DollarAmountMasker, sanitizer): Story and Analyze without prices | DONE: no amounts in Analyze; torque, km and part numbers not hidden |
| B8 | Notes: who sees and writes them (NotePermissionResolver, ListedNoteScope) | DONE same for 4 roles |
| B9 | Audit log, names in history (AuditLogDialog, UserFullName, HistoryEvents) | DONE same entries and names |
| B10 | Role editor: switches, new role, change role, difference window | BUG SV-15139; difference window OPEN |
| B11 | Role change signs people out; page reload re-reads rights (user.ts, SessionValidator, security.yaml) | OPEN against Production |
| B12 | Sign out, expired session, failed request message (axios.ts, main.ts) | DONE same messages (failed request, session ended) |
| B13 | Page shell: menus, clock, page titles, browser back (Main.vue, router) | DONE same: 11 pages, titles, back and forward |
| B14 | Building lines from an inspection (Inspections/*) | DONE same: draft, preview, Add Lines, rate = shop default, history entry, "Lines added" |
| B15 | Keyboard shortcuts (keyboard.ts) | DONE same (Ctrl+K, Ctrl+Enter in a note) |
| B16 | Dashboard, date ranges, report links, search | DONE same |
| B17 | Old ShopCoach tools: Parts Guide, Estimate, Story, vehicle lines (shopcoach/*.vue) | OPEN against Production |
| B18 | Colours and icons (tokens.scss, icons) | OPEN, side by side |
| B19 | Switching a feature flag, queues, events (FeatureFlag/Change, messenger, mercure) | flag DONE own shop; other live updates OPEN |
| B20 | Quick actions that open New Line (work order list, board, inspections) | OPEN |

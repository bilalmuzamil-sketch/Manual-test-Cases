# Ship To (FM) — tech plan revisions 8-10 (file of 22 Dec 2026): running reading notes

Source: `../sources/TECH-PLAN-Ship-To-2026-12-22.md` — 1,654 lines, 267,374 bytes, sha256 665de889e1c94fa2…; readiness stamp
2026-12-21 (68/68) against PRD page version 33; plan revisions 1-10. Previous copy held: `../sources/TECH-PLAN-Ship-To-2026-12-09.md`
(rev 7, 1,457 lines). Line-level diff (difflib, this pass): 1,394 of 1,654 lines unchanged; 76 changed/added blocks (260 lines), the
largest being lines 1249-1379 (new Phase 9 and Phase 10 sections). Every line was read in this pass (not only the diff); notes below are
written chunk by chunk as read. "NEW" = text not in rev 7.

## Chunk 1 — lines 1-200 (read 22 Dec 2026)
- L4 readiness 2026-12-21, 68/68, PRD v33. L8 PRD status "In development - 2026-12-11". L14 188 requirements.
- L22-27 Execution State (NEW): Phases 1-10 done; PR #5170 against develop (SV-14691; E2E owned by QA, Bilal).
  - L27 NEW, **tester-visible**: "CustomerDialog's close guard waits for `beforeShow` (race with the lazy dialog shell)" — a close-guard race
    on New/Edit Customer just after the window opens. → timing check (Rule 147 check 6/7): see verdicts (question 37 / case).
  - L27 NEW, **tester-visible**: follow-up fix `b6a895811f` (22 Dec): "the Add Address window's duplicate checks keep the saved-address list
    as it was at Save, so a new address saved to the customer no longer flags itself ("Name already used" / "Already saved as") while the
    Customer card re-reads the lists and the work order." → race/"refetch" line → NEW case (Customer card Add Address, ticked, saves without
    flagging itself; reopen check).
  - L27 NEW: invoice email capture records `ship_to` / `ship_to_prints`, "so a sent version replays the Ship To it printed" → tester-visible
    where the app shows a sent invoice version (email history / sent PDF). PRD silent on sent versions; S11-R10 "An invoice prints the Ship To
    it was created with" covers the outcome. → check existing email/sent-version case; ADD if none.
  - L27 NEW: suggestions read from a reader-only repository (replica). Not tester-visible beyond the existing NOT HAND-TESTABLE replica-lag row.
  - L27 NEW: customer page profile returns `default_ship_to_address_id` (customer page card), tier write test — not tester-visible by itself
    (S2-R1 cases cover the card).
- L29 NEW (rev 8): **Bug fix B2** — deleting a saved address cleared the pointer and stamped `updated_at`/`updated_by` on every work order that
  used it, Invoiced/Paid included; fixed so deleting stamps nothing. S10-R7 "Deleting a saved address never changes a document". Visible only
  through the Public API's `updated_at` cursor (S15-R2: the Public API returns no Ship To). → case check (S10-R7 cases) + whether a manual
  tester can see "last updated" anywhere (no screen named in plan) → API-only: case with Public API not hand-runnable → recorded as FYI/ADD.
- L30 NEW: Q8 answered (PRD v33 S9-N2: taxable fee still taxed at customer's own tax). D40: PRD v32 timing rules planned as Bill To's rule
  "without a PRD comment, by the user's choice" → question 35 (already drafted) stands and is strengthened.
- L36-38 NEW: baseline v33; audit of v32 "2 partial (S5-E3, S11-R9's wait) — the two partials are D40's Bill To reading, kept by the user".
  **S11-R9's wait** (Print Work Order while a Ship To save runs) is a second place of the same difference → question 35 must name S11-R9 too.
- L39 design baseline `1796614122-dde8` (plan's own record; our design check uses 1797919764-a259 — the canvas has moved since the plan's
  record; design-vs-PRD is our own check, not a plan contradiction). FYI.
- L43-56 revision history; rows 8, 9, 10 NEW. Row 8: Phase 9 (S9-R8/S9-N2 via `getCustomerTaxSettings()`, S1-N2 hides field on Counter Sale,
  S11-R9 hides a Print WO Ship To equal to customer's own address via `sameAddress()`), B2, history mode `narrowCompany()` fix (S5-N2),
  "preload parity case". Row 9: Phase 10 — S5-E3 "Create Invoice and Continue wait for a Ship To save, as SV-14445 did for Bill To; D40 adopts
  Bill To's behaviour for all four v32 rules"; "a click during a save is not taken". Row 10: v33 S9-N2 already met.
- L76-594 Section 1: the PRD's requirements. **Checked by script: all 188 requirement texts are verbatim PRD v33** (0 differences).
  Release-day list, state table, M-table and clarifications as in v33.

## Chunk 2 — lines 201-600 (read 22 Dec 2026)
- Section 1 Stories 4-15, release day, state-by-action table, User Feedback Summary (M1-M3, every message): identical to PRD v33 (script above;
  messages read line by line against our message cases — no new wording).
- L595-600 Clarifications table header and intake directives 1-2 (unchanged from rev 7).

## Chunk 3 — lines 601-770 (read 22 Dec 2026)
- L601-613 Clarifications. NEW rows: Q6 (L608, Counter Sale hides field, PRD v28), QA q47 (L609, S2-R2 v27), QA questions 17 Dec (L610, v29),
  Q7 (L611, portal shows printed invoice, v31), Q8 (L612, v33), QA questions 18 Dec (L613, v30/v32 timing "Same rule as the Bill To fix SV-14445").
  All agree with PRD v33 text; no new contradiction except the D40 reading (below).
- L615-621 Additions: ADD-1 unchanged. L621 (unchanged since rev 7): StateSelect not refreshing regions and Canadian phone mask in the Customer
  and Vendor windows "found and surfaced, not planned" — already handled in the 7 Dec findings (out of Ship To scope; S3-R12 is the only shared-picker change).
- L625-702 Architecture (unchanged except L689 SV-14040 Change Customer file names). Tester-visible: "integration events: synchronous ... a failure
  rolls the whole save back" (S1-R9, S7-R7 — covered by the not-hand-runnable rollback cases).
- L706-751 Decisions. Changed/NEW lines:
  - D1 (L712) count 188. D4 (L715) charges-nothing step + S9-R8 settings (PRD v29/v33 agree).
  - D8 amendment (L719, NEW): match keys hashed "so the column width never limits the address fields, which keep the customer address lengths
    (255)". Tester-visible: a Ship To address line can be as long as a customer address line (255). PRD silent on lengths → ADD (FYI-level):
    long-text stress already in our design/stress cases? → checked in verdicts.
  - D11 amendment (L722, NEW): "`:persistent="false"` also makes QDialog close on a route change; the two windows add `no-route-dismiss` ... to keep
    today's 'never closes on a route change'". Tester-visible invariant (New/Edit Customer, New/Edit Work Order): a route change (browser Back)
    never closes the window. PRD silent → Rule 96 invariant → NEW case(s) cited to the plan.
  - D31 amendment (L742, NEW): asset save takes the customer's address-book lock (`ShipToAddressBookLock`) before it reads — "lock" line
    (Rule 147 check 7) → two-tab case Edit Asset vs Edit Customer adding the same Name → see verdicts/risk map.
  - D33 (L744) wording only (charges-nothing customer).
  - D37 (L748, NEW): `getCustomerTaxSettings()`; "A customer with no `tax_company` row is never 'charges nothing' (S9-N2) and turns nothing
    off" = PRD S9-N2 "A customer with no tax of their own is not included". CONFIRM.
  - D38 (L749, NEW): Print Work Order uses the card's `sameAddress()` rule (S11-R9/S5-N6). CONFIRM.
  - D39 (L750, NEW): mutation key; no visible behaviour of its own.
  - **D40 (L751, NEW) — the main plan-vs-PRD difference of revisions 9-10**: "Create Invoice shows busy and can't be pressed while a Ship To change
    saves; Continue in the 'Discount exceeds subtotal' window waits for the save, then creates the invoice, or shows 'Invoice not created. The
    Ship To change could not be saved.' / 'Invoice not created. The Ship To change is waiting for a connection.' ... Print Work Order stays
    unavailable until the save and the re-read finish ... the Ship To field stays locked while a pick saves and during a Create Invoice run ...
    the Edit Address window stays over the page until the edit and the re-read finish ... Not asked of Product. How this reads against the PRD's
    words: S5-E3 and S11-R9 say a click during a save 'waits for the save'; here a Create Invoice or Print Work Order click during a save is not
    taken". → draft question 35 must name S11-R9 (Print Work Order) and say Continue keeps the PRD's wait; draft question 36 must carry BOTH
    messages (36 had only the connection one).

## Chunk 4 — lines 771-950 (read 22 Dec 2026)
- L771-789 DB/migrations: L780-782 NEW index `(organization_id, ship_to_tax_id)` for the D20 "tax in use by an Open document's Ship To" check (S9-E1;
  covered by our S9-E1 cases). "Data migrations: None" (release-day cases). Every write stores State/Province full name (S12-R4/S13-R1 cases).
- L793-826 API: L809 wording only (charges-nothing customer, v29). Error lists per endpoint = PRD messages (M1 409; "Already saved as";
  "Name already used" never for a one-off; S4's two tax refusals). The open-documents list re-filters ids and skips a document the user can't edit
  (M3) — CONFIRM S10-N1 cases. Public API unchanged (S15-R2/R3).
- L830-933 Phase 0 and Phase 1: L866 NEW (CI hash of the country JSON; not tester-visible). L877 NEW: suggestions' cheap filters in SQL and
  "a safety cap of 20 batches (1,000 customers)" — only reachable with more than 1,000 matching customers filtered out before 5 survive; not a
  manual scenario (FYI; S6-R7's 5-cap cases stand). L884-886 NEW files added in implementation (Tax existence query = S4-N2 "That tax no longer
  exists" server side; covered). L921-927 tests (unchanged): "son" does not find "Johnson" — our S6-R6 word-start cases.

## Chunk 5 — lines 951-1110 (read 22 Dec 2026)
- Phase 2 (L936-1037): L951, L962, L1005, L1025-1026 wording only (charges-nothing customer, SV-14040 file names). Unchanged behaviour lines
  re-read: changer is a no-op on the same value (S12-N1), deposits untouched (S9-R7), defaulter skips a pointer to another customer's address,
  Change Customer reset runs once before its three exit paths, split/reopen copy with no log entry (D21), log search covers "Ship To" (S12-R1).
  "race (invoiced between check and lock)" (L1026, unchanged) → risk map row 994 (C10005629).
- **L967-970 NEW (review SR-16, 9 Dec, user-accepted): `ShipToTaxDeletabilityRefresher`** — "Recomputes `tax.is_deletable` ... when a document
  carrying a Ship To tax changes lifecycle: at creation (opener and part-sale create), and from the two invoice subscribers": `InvoiceCreatedEvent`
  ("Create Invoice and Close") and `InvoiceReversedEvent` ("reversal and Close reopen"). PRD S9-E1: in use while Open; no longer blocks once
  Invoiced. Tester-visible: (a) a document that STARTS with a Ship To tax (customer default / asset) blocks deleting that tax at once; (b) Close
  (not only Create Invoice) frees it; (c) reversing the invoice (or Close reopen) makes the document Open again and the tax is in use again.
  PRD's state table: "Reverse the invoice ... The work order is Open again". → check S9-E1 cases; NEW where missing.
  EffectiveTaxSnapshot (L969): Change Customer compares against the old customer's tax (S12-R3 one tax entry) — covered by S12-R3 cases.
- Phase 3 (L1040-1074): L1059-1062 NEW: Edit Customer loads the default (covered); Edit Asset payload preselects the asset's Ship To (S7-R1 cases);
  **L1061 `ShipToAddressBookLock`**: customer row lock first in asset create/change/merge/split "so the order is customer → asset → link → work
  orders" ("lock" line, Rule 147 check 7) → two-tab case: the same Name added in Edit Asset and in Edit Customer of the same customer at the same
  time — the second save is refused "Name already used" (S3-N6). L1062: an "Update All" id the user can't edit / no longer Open is skipped
  silently (S10-N1/S10-R4 cases); a foreign id fails the save with 404 ("the UI never sends one" — not tester-reachable, FYI).
  L1066 (unchanged) "two held creates with the same Name ... in one customer save are refused" (our S3-N6 held cases).
- Phase 4 (L1077-1110): **L1094 NEW (Phase 4 review, user decision 10 Dec): "in the four-block banner the phone is kept on one line too ... so
  '(250) 555-0100' never splits."** PRD S11-R5 silent on the phone → ADD (tech plan) → our banner case that keeps the city whole (TP-69 case)
  gains the phone check, or a NEW case if that case is not live. L1095 (unchanged): a package of invoices takes its styles from the first
  document — the 9 Dec "several invoices printed together" row. L1097: a pre-release snapshot has no Ship To key → prints none (S11-N4 cases).
  L1105-1109 NEW files from review: one shared same-address rule for every document (S11-N2 cases), QuickBooks address built once for three sync
  paths (S13 cases). L1110 AccountingHub payload unchanged (S14 cases).

## Chunk 6 — lines 1111-1248 (read 22 Dec 2026)
- L1112-1123 Phase 4 tests (unchanged): "after a reversal, re-invoicing creates a new invoice carrying the document's current Ship To";
  banner keeps a multi-word city whole; "&"/"<" escaped; QA retests QuickBooks Automated Sales Tax (S13-R4/R5 cases).
- Phase 5 (L1127-1155, unchanged but for L1144 test file): close guard "reformatting fields don't count as a change" (masked phone, notes,
  currency) — covered by our "closes at once when nothing changed" cases (watch-list 10005540/42/44).
- Phase 6 (L1159-1185): L1167 NEW wording (Add/Edit Address window's close decided by the close guard; M2 step before save) — no new behaviour.
  **L1170 NEW (Phase 6 review SR-10/SR-1, user decision): the S4-R2 pre-select happens "in Add Address only; on Edit Address a saved 'Default Tax
  Settings' is a choice and gets the hint alone, and a Default the user picks in the window is always a choice".** PRD S4-R2: "the most recently
  updated one's tax is pre-selected, only if no tax is picked yet"; S4-R1: "'Default Tax Settings' means no Ship To tax." The PRD does not limit
  the pre-select to Add Address, and reads "Default Tax Settings" as no tax. → Rule 144 contradiction → PO question 37; cases follow the PRD.
  L1173-1175 NEW: silent-fail list for the tax suggestion and the other-customer suggestions (S4-N1 no error; S6 "If the suggestions cannot load,
  nothing shows") — CONFIRM.
- Phase 7 (L1189-1221): L1191 S5-E4/S5-E5 met by the field lock and the Edit Address window staying up (D40, question 35).
  **L1199 NEW (Phase 7 review SR-14): "A refused pick shows the app's standard error toast with the server's text (e.g. "'Ship To address' was not
  found."), and only that Ship To address 404 re-reads the address book"; L1209 NEW SR-13: "a refused card pick puts the previous value back in
  the field".** PRD Story 5 Error Handling: "If a save fails, the app's standard error toast shows and the field keeps its previous value." →
  tester-visible failure path (Rule 147 check 7): picking a saved address deleted in another tab → NEW case unless covered.
  **L1209 NEW SR-2: "the field names the document's own (frozen) Ship To while list rows show the live names"** → S10-R3/S5-R2 (document keeps its
  copy after "Just The Saved Address" rename) → check cases.
  L1200/L1201 superseded notes (S1-N2 v28, S2-R2 v27) — PRD v33 agrees. L1206-1210 test/model files.
  L1220-1221 browser walks (unchanged).
- Phase 8 (L1225-1246): L1235-1238 S11-R9 same-address rule (Phase 9), header layout (SR-1), Sales Tax spec shift. CONFIRM (C10006540-42, S12-R4 cases).

## Chunk 7 — lines 1249-1379, NEW Phase 9 and Phase 10 (read 22 Dec 2026)
- L1251-1254 Phase 9 scope; "already built": S2-R2 v27, S8-R5 v29 (deleted tax resolves as none, no toast, copy writes no log entry), S9-E1 v29,
  **S12-R3 v29 "with no Ship To change the changer returns early and writes nothing"**, S11-R9 header wrap. All = PRD v33. CONFIRM (cases from the
  17-18 Dec passes).
- L1259-1261, L1275-1301 D37 logic: charges-nothing (Exempt name, 0% total, all three settings off) keeps the customer's tax; S9-R8 turned-off
  settings; "a customer with no tax of their own gets the Ship To tax as it is". = PRD S9-R8/S9-N2 v33. CONFIRM (S9 cases + the 16 drafts' 10006533/34, N1, N2).
- **L1262 B2 fix**: deleting a saved address must not move the Public API `updated_at` of old Invoiced and Paid documents (S10-R7, S15-R2). Only
  visible through the Public API → case in "Not runnable by a manual tester" (AUTOMATION HOLD) — NEW.
- L1264 changer needs no change; charges-nothing customer: "a Ship To pick leaves the tax the same, so no toast and no tax entry" (S9-N2/S9-N4/S12-R2)
  → CONFIRM: check the drafts 10006533/10006534 say no toast (they do: "No 'Tax changed' toast shows").
- L1269 S1-N2 v28 field and help line hidden on Counter Sale (S1-N2 cases from 17 Dec).
- L1270 S11-R9: "With no customer address loaded (no object, or one with no address fields) the row prints" → consistent with "only when it differs".
  FYI (a customer with no address of their own: any Ship To differs).
- **L1271 history mode (S5-N2) fix**: `narrowCompany()` kept only id/name/credit fields, "so `sameAddress()` never matches there and the card shows
  every Ship To as different"; fix keeps the address fields "when the history payload's company carries them (check the stored snapshot shape
  first). If it doesn't, treat a company with no address fields as 'not loaded' ... and say so in the phase report." Walk L1325: "A work order's
  history view: a Ship To equal to the customer's address isn't shown on the card (S5-N2)." → PRD S5-N2 already says so; the plan records a
  real defect class here → our history-mode cases must include a Ship To EQUAL to the customer's own address (different capitals/commas/ZIP spacing)
  → check; NEW if missing.
- L1315-1320 Phase 9 tests: "same setting off in both leaves the Ship To tax to decide"; buildPrintModel "Ship To equal to the customer's address
  (different capitals, commas and ZIP spacing) prints no row ... one equal only to the Bill To prints".
- Phase 10 (L1329-1377): L1334 "Already built": Print Work Order unavailable "during any save, the Ship To pick and its re-read included, and prints
  from the re-read work order"; field disabled while a pick saves; Edit Address window "refuses to close, until the edit and the re-read finish";
  **part sales**: "use `Invoice.vue`'s Create Invoice ... have no discount window and no Print Work Order". L1336 the gap: "a pick followed by a
  quick Create Invoice can invoice the old Ship To, and the pick then fails with M1" (C10006550 covers the work order).
  L1343 field locked during a Create Invoice run (D40, question 35). L1344/L1358-1364 the two "Invoice not created ..." messages (paused offline /
  failed) — question 36 revised to carry both. **L1368-1369: "Create Invoice is held until the Ship To save settles (work order and part sale)";
  "the header button and the lines bulk bar are held"** → the PRD's S5-E3 covers Create Invoice on a part sale too → check for a part-sale timing case;
  NEW if missing (follows the PRD; question 35 names the part sale and the lines' bulk bar). L1376 browser walk = D40 reading ("the button is
  busy and takes no click until the pick saved"; "Print Work Order right after a pick: unavailable until the save finishes").

## Chunk 8 — lines 1380-1654 (read 22 Dec 2026)
- §7 Testing (L1380-1401): L1385 edge cases (unchanged). Manual checklist NEW items: L1394 step 2 (v33 S9-N2/S9-R8), L1398 step 6 Print WO no row
  when equal, **L1400 step 8 "Deleting a saved address leaves `updated_at` of the documents that used it unchanged (B2)"**, **L1401 step 9: Create
  Invoice "on a work order and a part sale: the button is busy until the pick saved"; Continue creates once; "Print Work Order right after a pick
  prints the new Ship To"; second pick locked; Edit Address window stays up** (D40 reading, question 35).
- §8 Rollback (L1403-1417, unchanged): rollback-window behaviours "acceptable for a short window" — not a release-state scenario; FYI.
- §9 Performance/Security (L1419-1438): L1423 the tax suggestion orders by the document's last update, "a Ship To change counts as an update"
  (S4-R2 "most recently updated" — our S4-R2 cases). **L1424-1425 NEW: D20 refresh points (SR-16) and "**Not** on document deletion (SR-5,
  accepted): ... the existing manual-tax flag has the same gap, and a stale flag only ever blocks a delete ... The flag corrects itself at the next
  recompute in the organization."** → "stale" line (Rule 147 check 7). PRD S9-E1 counts only an Open document's Ship To as in use; once the only
  such document is deleted the tax is no longer used by any Open document. → PO question 38 (Rule 144) + NEW case following the PRD.
  L1427 suggestions cap (FYI, as L877). L1430 replica lag (NOT HAND-TESTABLE, agreed 18 Dec). L1437 locks = risk-map row (C10005629, C10005628, C10005677).
- §10 Traceability (L1440-1634): 188 IDs + ADD-1; NEW status notes: S5-E3 "Planned as Bill To's rule (D40): Create Invoice busy during a save,
  pressed again after; Continue waits"; S5-E4/E5 met by lock/window; S9-N2 v33 met; S10-R7 B2; S11-R9 "Print Work Order unavailable during a save,
  pressed again after". All feed question 35.
- §11 Verification tickets (L1636-1654): L1652-1654 NEW: Phase 9 checks on SV-13852/57/58; Phase 10 checks on SV-13857 ("the Create Invoice and
  Continue waits and the field lock during a Create Invoice run") and SV-13858 ("S11-R9's Print Work Order during a Ship To save").

## Reading coverage (Rule 119)
| File | Size | Lines read | Coverage |
|---|---|---|---|
| `../sources/TECH-PLAN-Ship-To-2026-12-22.md` | 267,374 bytes, 1,654 lines | 1-200, 201-400, 401-600, 601-770, 771-950, 951-1110, 1111-1248, 1249-1379, 1380-1519, 1520-1654 | **100%** (every line, in 10 sequential chunks; notes above written after each) |
| `../sources/TECH-PLAN-Ship-To-2026-12-09.md` (rev 7) | 206,089 bytes, 1,457 lines | used only as the diff base (read in full on 9 Dec) | diff base |
| `../sources/TECH-PLAN-DIFF-2026-12-09-to-12-22.txt` | 479,734 bytes, 3,115 lines | not read whole: it is a whole-file `diff` (1,458 lines out, 1,654 in) that carries no more than the two files; replaced by a line-level difflib map (76 blocks, 260 new lines) and word-level diffs of every replaced line, all of whose new lines were read in the chunks above | the 260 changed lines read in full |
| PRD v33 copy (`../sources/CONFLUENCE-1044676610-v33-read-2026-12-22.md`) | 67,495 bytes | read in full by the 22 Dec source check; this pass compared the plan's Section 1 with it by script: 188/188 requirement texts verbatim | script |

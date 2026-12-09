import json
VF = '/home/user/Manual-test-Cases/build/founder-mode/bill-to/verify-2026-12-09/'
d = [c for c in json.load(open(VF + 'tms-live-2026-12-09.json')) if c['folder_path'].endswith('how it looks')]
P = 'PRD v27 (Confluence 1003585538, 8 Dec 2026)'
G = 'design 1796737277-68ef'
R = {
10005355: ('CONFIRMED', 'Field reads "This customer", sits after Credit Limit and before Sales Representative, no help line in New Customer, empty Address 2 behind +; 1536 px step. The "else under State/Province and Country" branch rests on tech plan rev 4 Phase 2 ("after Country (New - no Credit Terms there today)"), PRD silent.', f'{P} S2-R1, S2-R2, S2-N2, S2-R6; {G} DefaultBillTo "Bill Invoices To, empty" (after-p1-new-customer-field-empty.png); tech plan rev 4 Phase 2 CustomerDialog.vue row'),
10005356: ('CONFIRMED', 'First row "[name typed so far] (this customer)" highlighted, then A to Z, list over the fields below: matches PRD and picture.', f'{P} S2-R4, S3-R3 (A to Z); {G} DefaultBillTo "Open" (after-p1-new-customer-field-open.png)'),
10005357: ('CONFIRMED', '(this customer) stays first while typing; pick shows in full; nothing saved until Save.', f'{P} S2-R4, S2-R5; {G} DefaultBillTo "Searching", "Picked"'),
10005358: ('CONFIRMED', 'Help line text is verbatim v27 S2-R3; Address 2 with x (S2-R7/R8); field place S2-R2.', f'{P} S2-R1, S2-R2, S2-R3, S2-R7, S2-R8; {G} DefaultBillTo "Saved default"'),
10005359: ('CONFIRMED', 'Current pick highlighted in its A to Z place, (this customer) first.', f'{P} S1-R5, S3-R3 ("The current Bill To sits in its A to Z place"); {G} DefaultBillTo "Open", "Searching" (Edit Customer)'),
10005360: ('CONFIRMED', 'No field on Counter Sale; window closes up (Credit Terms/Limit then Sales Representative in the picture).', f'{P} S2-N3, S2-N1; {G} DefaultBillTo "Edit Customer, Counter Sale customer"'),
10005361: ('CONFIRMED', 'Line under IBS: bold label, name, blue Change on its own line; counters below.', f'{P} S1-R1, S1-R2; {G} DefaultBillTo "Bill Invoices To line" (after-p1-buda-page.png)'),
10005362: ('CONFIRMED', 'Self-billing customer: no line, no Change, no Pays for; counters follow IBS.', f'{P} S1-N1, S1-N4; {G} DefaultBillTo caption "A customer that bills itself shows nothing here."'),
10005363: ('CONFIRMED', 'Window title, x, help line verbatim v27 S1-R3, one field, Save; Cancel is checked by 10005422.', f'{P} S1-R2, S1-R3, S1-R4; {G} DefaultBillTo "Change" (after-p1-buda-change-dialog.png)'),
10005364: ('CONFIRMED', 'Third counter "Pays for" with the count, blue number.', f'{P} S1-R7; {G} DefaultBillTo "Pays for counter"'),
10005365: ('CONFIRMED', 'Tooltip text verbatim v27 S1-R8; placed under the counter as drawn.', f'{P} S1-R8, section 8 "Pays for"; {G} DefaultBillTo "Tooltip"'),
10005366: ('CONFIRMED', 'Window title "[customer] pays for", line verbatim, links, Close.', f'{P} S1-R9, S1-R10; {G} DefaultBillTo "Pays for list"'),
10005367: ('CONFIRMED', 'Without AP/AR: no field, window closes up.', f'{P} S2-N1; {G} DefaultBillTo mary.moore "New Customer"'),
10005368: ('CONFIRMED', 'Line shown without Change; Edit Customer without the field.', f'{P} S1-N2, S2-N1; {G} DefaultBillTo mary.moore "Customer page", "Edit Customer"'),
10005369: ('CONFIRMED', 'Phone: label under IBS, name and Change on one line.', f'{P} S1-R1, S1-R2; {G} DefaultBillTo "Phone" (after-p1-phone-buda-page.png)'),
10005370: ('CONFIRMED', 'Payer on a phone: its own Bill Invoices To line and Pays for 1 (one hop).', f'{P} S1-R1, S1-R7, S1-E1; {G} DefaultBillTo "Pays for counter", GettingPaid "Phone"'),
10005371: ('CONFIRMED', 'Bill To under Authorizer reading "This customer", above IBS#, no border at rest.', f'{P} S3-R1, S3-R2; tech plan rev 4 Phase 3 (Bill To block "after Authorizer phone, before IBS#"); {G} BillJob "This customer"'),
10005372: ('CHANGE', 'Step 4 typed only the first word of the Counter Sale name, which can match other customers and fail the step for the wrong reason (L-15). Now types the full name with a precondition that no other customer name contains it. Expected results unchanged.', f'{P} S3-R3 ("except Counter Sale"), S3-R4, S1-N5; {G} Blocked "Counter Sale not offered"'),
10005373: ('CONFIRMED', 'Pick saves at once with no message; nothing added to headers. The picture\'s cut name (no "...") is older than S3-R10 but this case uses a short name.', f'{P} S3-R2, S3-R5; {G} BillJob "Picked", "S2-17579"'),
10005374: ('CONFIRMED', 'No authorizer, customer\'s contacts then the Bill To\'s, each with its customer on a second line.', f'{P} S4-R1, S4-R2; {G} BillJob "Authorizer list, top/bottom"'),
10005375: ('CONFIRMED', 'Self-billing: exactly today\'s list, one line each.', f'{P} S4-N1; {G} BillJob caption "When the customer pays for itself the list is exactly today\'s"'),
10005376: ('CONFIRMED', 'Part sale card shows Bill To under Authorizer, same style.', f'{P} S3-R1; {G} BillJob "Part sale P2-256"'),
10005377: ('CONFIRMED', 'New Work Order unchanged, no Bill To.', f'{P} S3-R8; {G} BillJob "New Work Order, unchanged"'),
10005378: ('CONFIRMED', 'Phone card shows Bill To under Authorizer.', f'{P} S3-R1, Story 3 form factor; {G} BillJob phone "S2-17579"'),
10005379: ('CONFIRMED', 'Log entry "Bill To changed", Details "Bill To:" old -> new as links.', f'{P} S13-R1, S13-R2; {G} BillJob "Work Order Log"'),
10005380: ('CONFIRMED', 'Invoiced field read-only; tooltip M4 verbatim. Tooltip place is not asserted here (see 10005419 and QUESTIONS-C question 2).', f'{P} S5-R1, section 8 M4; {G} Blocked "Read-only", "Hover"'),
10005381: ('CONFIRMED', 'Click shows red toast with M4, "Go To Invoice" and "Close"; Go To Invoice opens the Finance tab, nothing reversed.', f'{P} S5-R2, S5-R3, section 8 intro (v23: "show their action button and "Close""); {G} Blocked "Click" (invoiced)'),
10005382: ('CONFIRMED', 'Deposit-held field read-only with M1 tooltip; Change Customer icon still shown.', f'{P} S5-R4, S5-R7, S6-R3, section 8 M1; {G} Blocked "Read-only", "Hover" (deposit)'),
10005383: ('CONFIRMED', 'Toast with M1, "Open Deposits" and "Close"; opens the payer\'s Deposits tab (largest share).', f'{P} S5-R5, S5-R6, section 8 intro; {G} Blocked "Click" (deposit)'),
10005384: ('CONFIRMED', 'Without AP/AR the M1 toast has "Close" only.', f'{P} S5-N2, S5-N3, section 8 intro ("a user without the button\'s permissions sees "Close" only"); {G} Blocked mary.moore "Click"'),
10005385: ('CONFIRMED', 'Phone tap shows the same toast, Close only, no hover needed.', f'{P} S5-R5, S5-N3, Story 5 form factor; {G} Blocked "Phone, tap"'),
10005386: ('CONFIRMED', 'Banner text M2 (no full stop), place under the tab bar above the lines, Credit Hold pill describes the Bill To.', f'{P} S7-R6 (v22 place), S7-R11, section 8 M2; {G} Blocked "Banner"'),
10005387: ('CONFIRMED', 'Change Bill To scrolls to and opens the card\'s Bill To list with (this customer) first.', f'{P} S7-R7, S3-R3; {G} Blocked "Change Bill To"'),
10005388: ('CONFIRMED', 'Modern three boxes in one row, headings, Customer box with no phone or vehicle, asset strip below. The picture splits "British / Columbia" (made before S8-R3a); this case does not check line breaks (10005525, 10005478 do).', f'{P} S8-R1, S8-R2, S8-R4, S8-R5, S8-R9, S7-R1; {G} ServiceFor "This build Modern" (v5-modern-invoice-4-paid-by-other-remit.png)'),
10005389: ('CHANGE', 'Its last bullet expects the Customer and Bill To address lines in the same format, but the attached picture (25 Nov) shows the Customer block without the comma and the Bill To postal code split over two lines, the state the 2 Dec design row "Province and postal code never split" fixed. Picture added, note added, bullet rewritten to S8-R3/S8-R3a.', f'{P} S8-R3, S8-R3a, S8-R6, S8-R7, S7-R1, S8-R4; {G} ServiceFor "Province and postal code never split" (after-p4-legacy-postal-together.png)'),
10005390: ('CONFIRMED', 'Modern, no Remit To: two boxes, no Remit box.', f'{P} S8-R5, S8-R1; {G} ServiceFor "no Remit To set" modern'),
10005391: ('CONFIRMED', 'Legacy, no Remit To: Remit Payment To filled with the shop\'s details; alignment left/centre/right. Picture\'s postal split is not checked here.', f'{P} S8-R6, S8-R7; {G} ServiceFor "no Remit To set" legacy'),
10005392: ('CONFIRMED', 'Modern estimate: same three boxes; Customer address as on the customer page now.', f'{P} S8-R8, S8-R10; {G} ServiceFor "Modern estimate"'),
10005393: ('CONFIRMED', 'Modern part sale invoice: three boxes, no asset strip, Terms pill and PARTS follow.', f'{P} S8-R8, S8-R4; {G} ServiceFor "Modern part sale"'),
10005394: ('CONFIRMED', 'Legacy estimate follows the legacy row (design: "covered by render tests, not shown"); no phone in Customer or Bill To.', f'{P} S8-R6, S8-R8, S7-R1, S8-R4; {G} ServiceFor caption "Legacy estimate, legacy part sale and batch follow the same rules"'),
10005395: ('CONFIRMED', 'Legacy part sale with a vehicle: legacy row, no unit/year/make/model in the Customer block.', f'{P} S8-R6, S8-R8, S8-R4; {G} ServiceFor same caption'),
10005396: ('CONFIRMED', 'Self-billed modern with Remit To: one joined box with a divider, no Customer box.', f'{P} S8-N1; {G} ServiceFor "Modern, Remit To set" (pays for itself)'),
10005397: ('CONFIRMED', 'Self-billed modern, no Remit To: one Bill To box.', f'{P} S8-N1, S8-R5; {G} ServiceFor "Modern, no Remit To"'),
10005398: ('CONFIRMED', 'Self-billed legacy: heading reads "Remit Payment To"; no Customer block.', f'{P} S8-N1, S8-N3, S8-R7; {G} ServiceFor "Legacy, Remit To set"'),
10005399: ('CONFIRMED', 'Self-billed legacy, no Remit To: shop\'s own details.', f'{P} S8-N1, S8-R6, S8-R7; {G} ServiceFor "Legacy, no Remit To"'),
10005400: ('CONFIRMED', 'Long no-space and special-character payer names with "(IBS#: number)" stay inside the BILL TO box (checklist line 9 stress data).', f'{P} S7-R1, S19-R3; skill 21 section 6d line 9; {G} ServiceFor modern row'),
10005401: ('CHANGE', 'Expects heading "Customer" "as in the picture", but the current pictures (changed after 1 Dec) read "Service For". PRD v27 S10-R6 and the board caption both say "Customer", so the case keeps "Customer" and gains a note; it no longer points at the picture for the heading words.', f'{P} S10-R6, S10-N1; {G} GettingPaid caption "header "Customer" ... Renamed from "Service For""; pictures after-p5-aj-invoices.png, after-p5-valders-invoices-all.png'),
10005402: ('CONFIRMED', 'No Customer column when no row is billed for someone else; the customer\'s own tab does not list the invoice.', f'{P} S10-N1, S10-N2; {G} GettingPaid "Orchard City, Invoices"'),
10005403: ('CONFIRMED', 'New Customer Payment window unchanged for the payer; totals both. (Its row picture shows the out-of-date "Service For" heading, which this case does not check.)', f'{P} S10-R4; {G} GettingPaid "New Customer Payment"'),
10005404: ('CONFIRMED', 'Send window lists the Bill To\'s Billing contact ticked; attachments box unticked.', f'{P} S9-R1, S9-R2, S9-R4; {G} GettingPaid "Sending invoice (S2-17581)"'),
10005405: ('CHANGE', 'Results expect capitals (PRD v27 S11-R6) while the attached picture shows "Open Payments" and "Close" in title case; a note now tells the tester which to follow. Settled 1 Dec 2026 (question 18 withdrawn as answered by the PRD); no new question.', f'{P} S11-R5, S11-R6, section 8 M6; tech plan rev 4 ("Open Payments" (uppercase), accepted item 12); {G} GettingPaid "Reverse, billed to someone else"'),
10005406: ('CHANGE', 'Same picture-letter-case note as 10005405.', f'{P} S11-R5, S11-R6; {G} GettingPaid "Reverse, pays for itself (S2-17510)"'),
10005407: ('CONFIRMED', 'Open Payments lands on the Bill To\'s Payments tab with its columns.', f'{P} S11-R6; {G} GettingPaid "Open Payments"'),
10005408: ('CHANGE', 'Same picture-letter-case note as 10005405 (phone, stacked buttons).', f'{P} S11-R5, S11-R6; {G} GettingPaid "Phone" (reverse)'),
10005409: ('CONFIRMED', 'Delete Customer window: D8 text for one dependent (v27 A to Z rule has one name), link, Cancel then Remove As Default Bill To.', f'{P} S12-R1, S12-R2, S12-R3, S12-R8, section 8 D8; {G} DeletePayer "Delete Customer refused"'),
10005410: ('CONFIRMED', 'Confirmation title and D8 confirm text; Cancel and Remove.', f'{P} S12-R4, section 8 D8 confirm; {G} DeletePayer "Remove as default Bill To"'),
10005411: ('CONFIRMED', 'Back on Confirmation; Pays for gone; dependent shows no line.', f'{P} S12-R5, S12-R6, S1-N4; {G} DeletePayer "After Remove", "Result" and caption "Fixed after these shots"'),
10005412: ('CONFIRMED', 'Whole history; toolbar Search, Status, Customer chip, New on one line; 1536 step.', f'{P} S14-R1, S14-R2; {G} AssetTab "Whole history"'),
10005413: ('CONFIRMED', 'Chip panel: All customers ticked, help text, customers A to Z, no search under 9 options.', f'{P} S14-R2, S14-R3, S14-R5; {G} AssetTab "Customer chip open"'),
10005414: ('CONFIRMED', 'One picked: "1 selected", chip light blue with "..."; list narrows.', f'{P} S14-R4; {G} AssetTab "One customer picked", "Applied"'),
10005415: ('CONFIRMED', 'At 1600 with search the toolbar stays on one line.', f'{P} S14-R1; {G} AssetTab "1600 wide, search"'),
10005416: ('CONFIRMED', 'Bill To column right after Customer; blank on self-billed rows.', f'{P} S14-R6; {G} AssetTab "Work Orders tab, top/scrolled"'),
10005417: ('CONFIRMED', 'No Bill To column when every row bills itself.', f'{P} S14-R6; {G} AssetTab "Whole history" caption'),
10005418: ('CONFIRMED', 'Sorting keeps the Bill To column and the headings in place (checklist line 10).', f'{P} S14-R1, S14-R6; skill 21 section 6d line 10; {G} AssetTab'),
10005419: ('CONFIRMED', 'Lock tooltip next to the value with an arrow, not from the window\'s left edge: rests on the design library tooltip rule that closed question 11 (12 Nov 2026). The newest design picture (2 Dec, long-name hover) again draws a tooltip from the window\'s left edge with no arrow: QUESTIONS-C question 2. Kept as is (not held) until answered.', f'design library Shopview Design System components.css TOOLTIP ("a tooltip above the trigger carries an arrow"; .sv-tt-pop placements); {G} BillJob "Long name, hover", Blocked "Hover"'),
10005421: ('CONFIRMED', 'Invoiced toast shows Go To Invoice then Close (design version released 2 Dec when PRD v23 adopted it).', f'{P} section 8 intro (v23); {G} Blocked "Click" (invoiced)'),
10005422: ('CONFIRMED', 'Cancel (grey) then Save (blue).', f'{P} S1-R4 (v22 lists Cancel); {G} DefaultBillTo "Change"'),
10005423: ('CONFIRMED', 'Cancel then Remove.', f'{P} S12-R4 (v22 order); {G} DeletePayer "Remove as default Bill To"'),
10005425: ('CONFIRMED', 'With a Bill To column the table scrolls sideways at 1440 (accepted by Chris Ward, sheet answer 10, 2 Dec 2026).', f'{P} S14-R6; sheet answer 10 (CHRIS-ANSWERS-2026-12-02.md); {G} AssetTab "Work Orders tab, top"'),
10005426: ('CONFIRMED', 'Bill To list drawn wider than the card (released on sheet answer 12: "As drawn").', f'{P} S3-R3; sheet answer 12; {G} BillJob "Open"'),
10005427: ('CONFIRMED', 'Upward list over the top bar (released on sheet answer 12).', f'{P} S1-R4; sheet answer 12; {G} DefaultBillTo "Change, open"'),
10005428: ('CONFIRMED', 'Banner under the tab bar, not in the page header (PRD v22 S7-R6 reworded to the design).', f'{P} S7-R6; sheet answer 13; {G} Blocked "Banner"'),
10005429: ('CHANGE', 'Its picture\'s on-screen estimate still prints the old full-width "SERVICE FOR" strip that design page 4 says was replaced; a note tells the tester to ignore the document and compare banner, pill and toolbar only.', f'{P} S7-R6, S7-R11, S8-R1/S8-R2; {G} Blocked "This build Finance" (after-p3-credit-hold-finance.png); ServiceFor intro "The layout replaces the earlier full-width Customer band."'),
10005430: ('CONFIRMED', 'Phone: pill in the summary card, banner wraps above the first line; Change Bill To opens details and the list.', f'{P} S7-R6, S7-R7; {G} Blocked "Phone", "Phone, Change Bill To"'),
10005431: ('CHANGE', 'Same "Service For" picture note as 10005401; behaviour (column goes when Open only hides the only such invoice) unchanged.', f'{P} S10-R6, S10-N1; tech plan rev 4 section 5 has_service_customer_rows; {G} GettingPaid pictures'),
10005432: ('CONFIRMED', 'Bill To column goes when the Customer filter leaves only self-billed rows (tech plan D9 settled question 17).', f'{P} S14-R4, S14-R6; tech plan rev 4 D9; {G} AssetTab'),
10005482: ('CONFIRMED', 'Page never scrolls sideways; only the table does (sheet answer 10: "Check that the page itself never scrolls sideways").', f'sheet answer 10; {P} S14-R6; {G} AssetTab'),
10005483: ('CONFIRMED', 'Upward list readable and clickable to its top (sheet answer 12: "Check that the whole list is readable and clickable").', f'sheet answer 12; {P} S1-R4, S1-R5; {G} DefaultBillTo "Change, open"'),
10005522: ('CONFIRMED', 'Locked long name: "..." in the field, tooltip with the full name first, then M4 (design note; PRD S3-R10 silent on locked fields, no conflict).', f'{P} S3-R10, S5-R1, M4; {G} BillJob caption "On a locked field the same tooltip shows the full name first, then the lock reason."'),
10005523: ('CONFIRMED', 'Current Bill To highlighted in its A to Z place.', f'{P} S3-R3; {G} BillJob "Current Bill To in its A to Z place"'),
10005524: ('CONFIRMED', 'Legacy: city line, then province, comma, postal code together.', f'{P} S8-R3, S8-R3a; {G} ServiceFor "Province and postal code never split" legacy'),
10005525: ('CONFIRMED', 'Modern: province and postal code together, no comma.', f'{P} S8-R3, S8-R3a; {G} ServiceFor same row, modern'),
}
out = []
miss = []
for c in sorted(d, key=lambda c: c['id']):
    if c['id'] not in R: miss.append(c['id']); continue
    v, why, src = R[c['id']]
    out.append({'tms_id': c['id'], 'title': c['title'], 'verdict': v, 'reason': why, 'source_places': src,
                'owner': 'ours (created_by 4)', 'checked_against': 'PRD v27; Jira SV-12289 + 19 stories + 11 tasks read 9 Dec; tech plan rev 4; design 1796737277-68ef (8 boards, canvas, 150 pictures)'})
assert not miss, miss
extra = set(R) - {c['id'] for c in d}
assert not extra, extra
for k in ('NEW-D-88', 'NEW-D-89', 'NEW-D-90'):
    out.append({'tms_id': None, 'key': k, 'title': None, 'verdict': 'NEW', 'reason': 'Province and postal code rule (PRD v27 S8-R3a) had cases for invoices only; S8-R8 applies the layout to the estimate, part sale invoice and batch invoice, and the design note says the rule covers them. See DRAFTS-C.json.', 'source_places': f'{P} S8-R3a, S8-R8; {G} ServiceFor "Province and postal code never split"'})
import collections
cnt = collections.Counter(x['verdict'] for x in out)
json.dump({'created': '2026-12-09, worker C', 'scope': 'the 82 cases in "Design — how it looks" (folder 10000165) + new design cases', 'counts': dict(cnt), 'rows': out}, open(VF + 'VERDICTS-C.json', 'w'), indent=1, ensure_ascii=False)
print(dict(cnt), len(out))

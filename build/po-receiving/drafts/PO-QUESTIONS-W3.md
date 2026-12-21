# PO questions — W3 (PO and Receiving: Stories 6, 7, 8 and 12), 21 Dec 2026

For: Ammar Mughamis (PO). Feature squad: PO and Receiving. Source: PRD v146 as copied in `build/po-receiving/requirements/RQ-part2.md`.
Each question says what is unclear, why it matters to a tester, what each answer would mean, the drafts it holds and our recommendation (first option recommended unless stated).

## W3-Q1 — Title of Receive opened from a Purchase Orders row (Story 6)
- **Unclear:** S6-R25 says *"Opened from a PO, it is titled “Purchase Order [number]” and shows the Purchase Order Details card … From every other entry point it is titled “Receive Parts”."* The entry list names "PO detail" and "a row’s Receive button on the Purchase Orders list" separately, so it is not clear which group a list row belongs to.
- **Why it matters:** the tester needs to know which title and whether the details card should show.
- **Answers:** (a) a list row counts as "opened from a PO": title "Purchase Order [number]" with the details card; (b) a list row counts as "every other entry point": title "Receive Parts", no card.
- **Held:** PR-S6-12.
- **Recommendation:** (a). The row acts on one PO, so it behaves like the PO receive page it replaces.

## W3-Q2 — Where saving returns after a PO's final receipt (Story 6)
- **Unclear:** S6-R25 says *"Saving or closing it returns staff to that page, for example the work order, or Tasks."* S6-R10 says *"After its final receipt, open Vendor Invoices searched by that PO’s number, with all linked vendor invoices."*
- **Why it matters:** after a PO's last receipt from PO detail the tester needs one expected page.
- **Answers:** (a) S6-R10 applies: the final receipt opens Vendor Invoices searched by the PO number (staff without access return to PO detail); (b) S6-R25 applies: always back to PO detail.
- **Held:** PR-S6-31.
- **Recommendation:** (a). S6-R10 is the more specific rule and names this exact case.

## W3-Q3 — Where staff search for a PO line by part number, and the unpicked-match message (Story 6)
- **Unclear:** S6-R5 *"Staff can find an existing PO by vendor or part number … staff pick one under S6-R6."* S6-R6 *"Search suggestions show outstanding ordered parts first, then requested parts on open jobs and part sales. When an invoice line matches more than one PO or need, show every match and require staff to pick one before saving."* No screen is named for the suggestions and pick step, and no message is given while a match is unpicked.
- **Why it matters:** the tester cannot find the suggestions or judge the "must pick" result without the screen and the words.
- **Answers:** (a) the Purchase Orders list search (listed in the changes from today) holds the S6-R5 search, and the S6-R6 suggestions and pick are on Receive Parts — please give the screen and the disabled-button tooltip words; (b) both are on the Purchase Orders list only; (c) another screen.
- **Held:** PR-S6-42. (PR-S6-41 tests the Purchase Orders list search and is not held.)
- **Recommendation:** (a), with a tooltip in the S6-R38 style such as "Choose which order this part is for."

## W3-Q4 — Quick Receive tooltip words for a missing vendor and line details (Story 6)
- **Unclear:** S6-R46 *"Its tooltip says what is still needed, as in S6-R38."* S6-R38's list has no words for a missing vendor, part number, description, quantity, destination, Sell Price or a negative amount.
- **Why it matters:** the tester cannot check the tooltip without its words.
- **Answers:** (a) give the words for each gap and their order; (b) use one general tooltip such as "Fill in every part line."
- **Held:** PR-S6-74.
- **Recommendation:** (a), in the order of the fields on screen.

## W3-Q5 — Where a five-decimal unit cost is reopened, and a sixth decimal (Story 6)
- **Unclear:** S6-R22 *"$1.23456 remains $1.23456 when staff save and reopen the receipt."* It does not name where a saved receipt is reopened (vendor invoice page, Edit Vendor Invoice, Continue Receiving), nor what a sixth decimal does.
- **Why it matters:** the tester needs the screen to check the reopened value.
- **Answers:** (a) the vendor invoice page and Edit Vendor Invoice both show five decimals; a sixth decimal cannot be typed; (b) only Continue Receiving shows it; (c) a sixth decimal is rounded.
- **Held:** PR-S6-49.
- **Recommendation:** (a).

## W3-Q6 — One supplier line for a work order and stock, and the job-assignment correction screen (Stories 6 and 7)
- **Unclear:** S6-R3 *"If a single supplier line serves a work order and stock, prefill the matched split …"*; S7-R10 *"A job-assignment correction requires the new destination’s ordering permission … Ten filters matched six to a job and four to stock may be changed to five and five."*; S7-R18 *"Moving, splitting or reassigning a line to another job keeps it on its original vendor order and PO."* No screen or steps are given for making such a line, splitting it, or moving it to another job.
- **Why it matters:** the tester cannot set up or perform these cases.
- **Answers:** (a) name the screen and steps (for example a Destination split on the Receive Parts line, and a reassign action on the work order part); (b) this is not in the first release and these rules describe later behaviour.
- **Held:** PR-S6-82, PR-S7-09.
- **Recommendation:** (a) if it is in scope; otherwise (b) so the cases can be removed.

## W3-Q7 — Where a vendor credit names its vendor invoice and line (Story 7)
- **Unclear:** S7-R9 *"The vendor credit is a separate record that names the vendor invoice it started from and the line it credits."* The screen and field are not named.
- **Why it matters:** the tester needs to know where to look.
- **Answers:** (a) on the Returns › Credits row and the credit's own page, as "Vendor invoice [number]" and the part; (b) on the vendor invoice page only (linked credits, S13); (c) both.
- **Held:** PR-S7-07.
- **Recommendation:** (c), so a credit can be traced from either side.

## W3-Q8 — How a receipt stops matching its vendor or location, and how staff resolve it (Story 6)
- **Unclear:** S6-E2 *"If an entry-point context no longer matches the selected vendor or location, staff see “This receipt no longer matches the vendor or location you started from.” and must resolve it before saving."* It does not say what causes this (another tab switching location, a teammate changing the PO's vendor) or what "resolve" means.
- **Why it matters:** the tester needs a trigger and a way out to test the message.
- **Answers:** (a) switching location in another tab, or another user changing the PO's vendor, triggers it; staff close the window and start again from the current location; (b) a different trigger or resolution — please describe.
- **Held:** PR-S6-59.
- **Recommendation:** (a).

## W3-Q9 — Closing Receive Parts during a save, and Try Again pressed twice (Story 6)
- **Unclear:** S6-N1 *"Retrying must not receive the same units twice."* The PRD does not say what X or Cancel does while a save is running, or whether Try Again is disabled while a retry runs.
- **Why it matters:** a tester can press X during a slow save; the expected result is needed.
- **Answers:** (a) X and Cancel are disabled until the save finishes; Try Again is disabled while retrying; (b) closing is allowed and the save finishes in the background.
- **Held:** PR-S6-62.
- **Recommendation:** (a). It keeps the receipt from being saved without staff seeing the result.

## W3-Q10 — What vendor tax is worked out on (Story 6)
- **Unclear:** S6-R28 *"Vendor tax fills from the vendor’s tax rate and stays editable, as today."* It does not say whether the rate applies to parts only or also to freight and vendor charges.
- **Why it matters:** the tester needs the exact Tax figure.
- **Answers:** (a) parts only (5% of $200.00 parts with $40.00 freight = $10.00); (b) parts and freight ($12.00); (c) parts, freight and vendor charges.
- **Held:** PR-S6-65.
- **Recommendation:** (a), as staff then adjust Tax to the vendor's invoice.

## W3-Q11 — Which PO "N Parts Waiting" opens when a work order has several POs (Story 12)
- **Unclear:** S12-R10 *"“N Parts Waiting” opens Receive Parts (S6-R25) for the work order’s PO."* A work order can list more than one PO after a line is moved (S7-R18, S13-R8).
- **Why it matters:** the tester needs to know which parts should show.
- **Answers:** (a) it opens the work order's own PO only; (b) it opens Receive Parts with the waiting parts of every PO the work order lists, one vendor at a time.
- **Held:** PR-S12-05.
- **Recommendation:** (a), matching the review decision that the link always opens the work order's PO.

## W3-Q12 — Quick Receive and "an unordered part isn't received" (Stories 6 and 7) — not held
- **Unclear:** S7-R4 *"An unordered or wrong part delivered to this shop … isn’t received."* S6-R42 *"Quick Receive … receives parts that arrived with a vendor invoice before any PO was made."*
- **Why it matters:** both rules are tested; a reader could see them as opposite.
- **Answers:** (a) Quick Receive is the deliberate exception for parts the shop bought without a PO; S7-R4 covers parts the shop did not buy; (b) S7-R4 also limits Quick Receive.
- **Held:** none; drafts follow (a).
- **Recommendation:** (a).

## W3-Q13 — Wording of the Quick Receive History entry (Story 6) — not held
- **Unclear:** S6-R47 *"its History records that Quick Receive created it."* The words are not given.
- **Answers:** (a) "Created by Quick Receive" with the user and time; (b) other words.
- **Held:** none; PR-S6-75 checks that the History says Quick Receive created the PO.
- **Recommendation:** (a).

## W3-Q14 — When "More than ordered" shows, and whether Qty Ordered changes (Story 6) — not held
- **Unclear:** S6-R9 *"On an open vendor invoice, if the vendor delivers and bills more of the same ordered part than remains on the PO, the line shows “More than ordered …”."* "On an open vendor invoice" could mean only Continue Receiving, or any receipt. It also does not say whether Qty Ordered changes after confirming.
- **Answers:** (a) any receipt that is not on a paid or closed vendor invoice; Qty Ordered stays at the original figure and the extra shows as received; (b) only Continue Receiving.
- **Held:** none; PR-S6-45 follows (a) on a new receipt.
- **Recommendation:** (a).

## W3-Q15 — Which bin the bulk page uses for a part with several bins (Story 6) — not held
- **Unclear:** S6-R4 says staff choose the bin on Receive Parts, *"not on the bulk receive page"*, without saying where the quantity goes there.
- **Answers:** (a) the part's default bin; (b) the bin last used.
- **Held:** none; PR-S6-40 checks only that the bulk page has no bin choice.
- **Recommendation:** (a).

## W3-Q16 — What Receive Parts shows for an inventory PO with no lines (Story 6) — not held
- **Unclear:** S6-R15 *"Receive is offered on such a PO even with no lines. Staff add the parts with Add Part on PO detail."* Receive Parts has no Add Part (S6-R37).
- **Answers:** (a) Receive Parts opens with an empty table and the save button disabled, tooltip "Tick the parts you received."; (b) Receive points staff back to Add Part.
- **Held:** none; PR-S6-50 adds the part before opening Receive.
- **Recommendation:** (a).

## W3-Q17 — Who can change Vendor on Receive Parts (Story 6) — not held
- **Unclear:** S6-R37 *"Staff can change Vendor, as on today’s PO receive page."* No permission is named, while S6-R2 names permissions per entry point for a missing vendor.
- **Answers:** (a) the S6-R2 entry-point rules apply to changing a vendor too; (b) anyone who can receive the lines.
- **Held:** none; PR-S6-27 uses a user with Vendor and order management › Create & Edit, which satisfies both.
- **Recommendation:** (a).

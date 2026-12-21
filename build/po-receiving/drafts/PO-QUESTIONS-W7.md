# PO questions — W7 (Stories 16-19), for Ammar Mughamis

Feature squad: **PO and Receiving** ("Fast, Flexible Purchase Orders and Receiving"), epic SV-13714, PRD Confluence 943128585 **v146** (Draft v1.3, 20 Dec 2026).
Format chosen for this suite: claude.ai question page (the coordinator merges these into it). Each question names the story, quotes the PRD and gives a recommendation.

---

### W7-Q1 · Story 16 "Preserve page permissions and financial visibility" · what "release" means in S16-R9
**What is unclear.** S16-R9: *"Apply existing financial and document permissions to freight allocation, a separate carrier payable and customer sell-price changes … Enforce the same checks on save, release and retry."* No screen or button in the PRD is called "release" for a vendor invoice or a receipt.
**Why it matters to a tester.** A tester has to do the "release" step with a user who lacks the right, and see it refused. Without knowing which action it is, the case cannot be written.
**Possible answers.** (a) "Release" means clearing a hold on the vendor invoice (for example Confirm Correction, Confirm Separate Documents, Correct Printed Total) — the same freight and financial checks apply to whoever clears it. (b) It means the moment a held vendor invoice posts or exports once its holds clear (no person acts). (c) It is a leftover word and only save and retry are meant.
**Held drafts.** PR-S16-21.
**Recommendation.** (a). Clearing a hold is the only staff action between save and retry that changes money, so it is the one a missing permission must stop.

### W7-Q2 · Story 16 · which permission decides Add Part on a placed work-order PO (S16-R1 and S16-R4)
**What is unclear.** S16-R1: *"normal purchase-order actions use Vendor and order management › Create & Edit."* S16-R4: *"Apply that destination’s existing ordering permission at the active location to add a confirmed original-order omission to a placed PO. Work-order placement and undo use Work orders › Order parts for the relevant PO."* A user with Vendor and order management › Create & Edit but without Work orders › Order parts meets one rule and not the other when using Add Part on a placed work-order PO.
**Why it matters.** The case needs one expected result: Add Part works, or it cannot be used.
**Possible answers.** (a) Work orders › Order parts is needed (destination rule wins) — the user cannot add the part. (b) Vendor and order management › Create & Edit is enough. (c) Both are needed.
**Held drafts.** PR-S16-16.
**Recommendation.** (a). S16-R4 is the more specific sentence and S16-R8 says gathering needs grants no new job access.

### W7-Q3 · Story 16 · what a Part Library viewer sees of a PO (S16-E2)
**What is unclear.** S16-E2: *"A staff member with Part Library and Inventory › View but no purchasing view can open the workspace for permitted inventory context without gaining full PO details."* The PRD does not list which PO details show and which do not (PO number, vendor, quantities, link to PO detail).
**Why it matters.** The tester has to judge what is visible on Tasks rows and whether the PO can be opened.
**Possible answers.** (a) Rows show part, quantity and PO number, but the PO number is not a link and PO detail does not open. (b) Rows show part and quantity only; no PO number or vendor. (c) PO detail opens read-only without money.
**Held drafts.** PR-S16-24.
**Recommendation.** (a). It keeps the inventory context the sentence promises and matches S16-R11 ("Opening the workspace does not grant the other area’s record access").

### W7-Q4 · Story 16 · where Receive Later sits on Tasks (S16-R14)
**What is unclear.** S16-R14: *"A user without it cannot use the exception through Tasks or another entry point."* The PRD shows Receive Later on the work order today but does not place it anywhere on Tasks.
**Why it matters.** A tester cannot check "not available on Tasks" without knowing where it would be for a user who has the right.
**Possible answers.** (a) Tasks has no Receive Later at all; the sentence only means Tasks must not offer a way round it. (b) The Receive tab row or bar offers Receive Later for users with the right. (c) Receive Parts offers it.
**Held drafts.** PR-S16-36.
**Recommendation.** (a). No Tasks board in the design shows it, and S8-R4 only marks deferred parts "Awaiting Vendor Invoice" on the Receive tab.

### W7-Q5 · Story 17 "Keep QuickBooks bills complete and recoverable" · the new reference made on Retry (S17-R1)
**What is unclear.** S17-R1: *"If that shortened reference is already used … show the vendor invoice in QB Unexported … and generate a distinct shortened reference on retry."* How the new reference is made, and where staff see it, is not stated.
**Why it matters.** The tester must check the reference in QuickBooks and on the vendor invoice after Retry.
**Possible answers.** (a) A suffix such as "-2" replaces the last characters so it stays 21 characters; shown as "QuickBooks reference" on the vendor invoice. (b) The first characters are dropped further. (c) Staff type a reference before Retry.
**Held drafts.** PR-S17-05.
**Recommendation.** (a), with the reference shown on the vendor invoice as "QuickBooks reference", because S17-R1 already shows it there.

### W7-Q6 · Story 18 "Keep Accounting Hub bills and credits aligned" · when "Accounting completion still needs attention." shows (S18-R7)
**What is unclear.** S18-R7: *"“Receipt saved. Accounting completion still needs attention.” Keep the saved receipt and outstanding financial state visible."* It does not say which states show it: any hold from S13-R23 (for example Line cost missing), only the account holds (Freight account needed, Vendor charges account needed), or a failed send to Accounting Hub.
**Why it matters.** A tester needs a trigger to see the message, and must know when the plain "Receipt saved" shows instead.
**Possible answers.** (a) Every receipt whose vendor invoice is held or cannot be sent to Accounting Hub. (b) Only the account holds and a failed send. (c) Only a failed send to Accounting Hub.
**Held drafts.** PR-S18-03.
**Recommendation.** (a). The words "accounting completion" fit every case where the vendor invoice did not post, and staff then always know to look.

### W7-Q7 · Story 18 · how a vendor invoice held for an Accounting Hub account posts once the account is set (S18-R5, S18-R14)
**What is unclear.** S18-R5: *"Only staff with See Financial Data and Vendor and order management › Create & Edit at the vendor invoice location may retry after other checks clear. Post the same vendor invoice once."* There is no Retry button for Accounting Hub in the PRD (Retry is only in QB Unexported), and it does not say whether setting the account clears the hold by itself. S18-R14 also does not say where "Choose Vendor Charges Account" goes.
**Why it matters.** The tester needs the step that posts the vendor invoice and a place to check it posted once.
**Possible answers.** (a) Setting the account clears the hold for every vendor invoice waiting on it and they post once, with no Retry. (b) A Retry appears on the vendor invoice once the account is set. (c) Staff open each vendor invoice and save it.
Also: does "Choose Vendor Charges Account" open Accounting settings and return to the same vendor invoice, as Open Accounting Hub settings does?
**Held drafts.** PR-S18-07, PR-S18-15.
**Recommendation.** (a), and yes for the button: no Retry exists for Accounting Hub in the PRD, and the design (board 5.5) says "88433 exports once it is set."

### W7-Q8 · Story 18 · Retry before Other Vendor Charges is mapped in QuickBooks (S18-R15)
**What is unclear.** S18-R12 gives a message for Retry before the freight account is mapped: *"Freight Account Needed. Set the freight account in Administration › Integrations › QuickBooks, then Retry."* S18-R15 says only *"Retry exports it once the account is mapped, as S18-R12 does for freight"* and gives no message for Retry before mapping.
**Why it matters.** Rule of no silent failure: the tester needs the exact words.
**Possible answers.** (a) "Vendor Charges Account Needed. Set the Other Vendor Charges account in Administration › Integrations › QuickBooks, then Retry." (b) The same freight message. (c) No message; Retry is disabled until mapped.
**Held drafts.** PR-S18-17.
**Recommendation.** (a), the same shape as the freight message, added to §8.

### W7-Q9 · Story 19 "Expose truthful vendor invoice line destinations" · where "Vendor invoice information could not be loaded." shows (S19-R7)
**What is unclear.** S19-R7: *"“Vendor invoice information could not be loaded.” shows with a Try Again button."* Story 19 is about the Open API, but a Try Again button is a ShopView screen element. No screen is named.
**Why it matters.** A tester needs to know which ShopView page to open and how the failure would appear.
**Possible answers.** (a) The vendor invoice page in ShopView when its lines cannot load. (b) The Vendor Invoices list. (c) Only an API error, with no ShopView message (then the Try Again words are not for ShopView).
**Held drafts.** PR-S19-11.
**Recommendation.** (a); it is the only screen that shows line destinations to staff.

### W7-Q10 · Stories 13, 17 and 18 · letter case of the account-missing reasons (no draft held)
**What is unclear.** Accounting Hub hold reasons are in sentence case (S13-R53: *"Freight account needed"*, *"Vendor charges account needed"*); the QuickBooks reasons are in title case (S18-R12: *"Freight Account Needed"*, S18-R15: *"Vendor Charges Account Needed"*).
**Why it matters.** Testers check on-screen words exactly; a difference that is not meant would be reported as a defect.
**Possible answers.** (a) Deliberate: each system keeps its own style. (b) Both should be sentence case. (c) Both title case.
**Held drafts.** None — drafts follow each sentence as written.
**Recommendation.** (b). S13-R53 says the reasons use plain sentence-case words, and one style reads more consistently across the Vendor Invoices list.

### W7-Q11 · Story 17 · which missing setups put a vendor invoice in QB Unexported (no draft held)
**What is unclear.** S17-R4: *"If an intended export fails or required setup is missing, retain the saved receipt and show the vendor invoice in QB Unexported."* Only two setups are named (freight account, Other Vendor Charges) and one data case (reference already used). Other mappings (parts, tax, vendor not in QuickBooks) are not listed with their reason words.
**Why it matters.** Without the reason words a tester cannot check other failures word for word.
**Possible answers.** (a) Only the named reasons exist; other failures show QuickBooks' own message as the reason. (b) There is a list of reasons to add to §8. (c) Other failures show a general reason.
**Held drafts.** None — drafts use the named reasons only.
**Recommendation.** (b), so every reason a tester can meet is in §8.
